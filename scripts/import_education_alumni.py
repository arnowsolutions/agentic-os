#!/usr/bin/env python3
"""Build the Agentic OS education-verification dataset from local workbooks.

The historical workbook is the only source treated as a training record. The
2025 graduation workbook is an event guest list; its rows are kept separately
and never promoted to alumni status.

Sensitive columns (DOB, payroll identifiers, dinner choice) are deliberately
excluded from the output.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import unicodedata
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path
from typing import Any

from openpyxl import load_workbook


def _text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    return re.sub(r"\s+", " ", str(value)).strip()


def _year(value: Any) -> int | None:
    if value is None or value == "":
        return None
    if isinstance(value, (datetime, date)):
        return value.year
    if isinstance(value, (int, float)):
        return int(value)
    text = _text(value)
    match = re.search(r"(?:19|20)\d{2}", text)
    return int(match.group(0)) if match else None


def _name_key(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", value.casefold())


def _display_name(first: str, middle: str, last: str) -> str:
    return " ".join(part for part in (first, middle, last) if part)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _rows_by_header(ws) -> tuple[dict[str, int], list[tuple[int, dict[str, Any]]]]:
    raw_headers = next(ws.iter_rows(min_row=1, max_row=1, values_only=True))
    headers = {_text(value): idx for idx, value in enumerate(raw_headers) if _text(value)}
    rows: list[tuple[int, dict[str, Any]]] = []
    for row_number, values in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
        row = {name: values[idx] if idx < len(values) else None for name, idx in headers.items()}
        if any(_text(row.get(name)) for name in ("Last Name", "First Name", "Name")):
            rows.append((row_number, row))
    return headers, rows


def _parse_historical(path: Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    wb = load_workbook(path, data_only=True, read_only=True)
    grouped: dict[tuple[str, str], dict[str, Any]] = {}
    sheet_stats: dict[str, Any] = {}

    for ws in wb.worksheets:
        if ws.title.strip().casefold() == "scratch":
            continue
        headers, rows = _rows_by_header(ws)
        if not rows:
            continue

        is_early = "Year Started" in headers
        sheet_stats[ws.title] = {
            "source_rows": len(rows),
            "headers": sorted(name for name in headers if name not in {"DOB", "Date Of Birth", "Payroll"}),
        }

        for row_number, row in rows:
            last = _text(row.get("Last Name"))
            first = _text(row.get("First Name"))
            middle = _text(row.get("Middle Initial")) or _text(row.get("Middle Name"))
            full_name = _display_name(first, middle, last)
            program = _text(row.get("Program"))
            if not full_name or not program:
                continue

            if is_early:
                start = _year(row.get("Year Started"))
                end = _year(row.get("Year Ended"))
                start_basis = "Year Started"
                end_basis = "Year Ended"
            else:
                start = _year(row.get("Residency Start")) or _year(row.get("Contract start"))
                end = _year(row.get("Residency End")) or _year(row.get("Contract End"))
                start_basis = "Residency Start" if _year(row.get("Residency Start")) else "Contract start"
                end_basis = "Residency End" if _year(row.get("Residency End")) else "Contract End"

            key = (_name_key(full_name), _name_key(program))
            item = grouped.setdefault(
                key,
                {
                    "name": full_name,
                    "program": program,
                    "start_years": [],
                    "end_years": [],
                    "all_years": [],
                    "notes": [],
                    "titles": [],
                    "sites": [],
                    "sources": [],
                    "source_sheets": [],
                    "source_rows": 0,
                    "review_flags": [],
                    "_row_refs": [],
                },
            )
            item["source_rows"] += 1
            item["_row_refs"].append(f"{ws.title}:{row_number}")
            if start is not None:
                item["start_years"].append(start)
                item["all_years"].append(start)
            if end is not None:
                item["end_years"].append(end)
                item["all_years"].append(end)
            if not is_early:
                for contract_field in ("Contract start", "Contract End"):
                    contract_year = _year(row.get(contract_field))
                    if contract_year is not None:
                        item["all_years"].append(contract_year)
            if start is None:
                item["review_flags"].append("missing_start_year")
            if end is None:
                item["review_flags"].append("missing_end_year")
            if start is not None and end is not None and end < start:
                item["review_flags"].append("end_before_start")
            if not is_early and not _year(row.get("Residency End")):
                item["review_flags"].append("residency_end_missing_contract_used")
            if not is_early and not _year(row.get("Residency Start")):
                item["review_flags"].append("residency_start_missing_contract_used")

            for field, target in (
                ("Notes", "notes"),
                ("Title", "titles"),
                ("PGY", "titles"),
                ("Hospital", "sites"),
                ("Payroll", "sites"),
                ("Source", "sources"),
            ):
                value = _text(row.get(field))
                if value and value not in item[target]:
                    item[target].append(value)
            if ws.title not in item["source_sheets"]:
                item["source_sheets"].append(ws.title)

    records: list[dict[str, Any]] = []
    for item in grouped.values():
        start_years = sorted(set(item["start_years"]))
        end_years = sorted(set(item["end_years"]))
        all_years = sorted(set(item["all_years"]))
        name = item["name"]
        program = item["program"]
        training_title = re.compile(r"\b(resident|pgy|fellow|chief|intern)\b", re.IGNORECASE)
        record_type = "Training" if any(training_title.search(title) or title.isdigit() for title in item["titles"]) else "Other program record"
        record_id = "EDU-" + hashlib.sha1(f"{_name_key(name)}|{_name_key(program)}".encode()).hexdigest()[:10].upper()
        records.append(
            {
                "id": record_id,
                "name": name,
                "program": program,
                "start_year": min(start_years) if start_years else None,
                "end_year": max(end_years) if end_years else None,
                "years": all_years,
                "record_type": record_type,
                "notes": item["notes"],
                "titles": item["titles"],
                "sites": item["sites"],
                "sources": item["sources"],
                "source_sheets": item["source_sheets"],
                "source_rows": item["source_rows"],
                "source_refs": item["_row_refs"],
                "review_flags": sorted(set(item["review_flags"])),
                "verification_status": "Historical training record",
            }
        )

    records.sort(key=lambda row: (row["name"].casefold(), row["program"].casefold()))
    stats = {
        "file": path.name,
        "sha256": _sha256(path),
        "sheets": sheet_stats,
        "aggregated_records": len(records),
        "unique_people": len({_name_key(row["name"]) for row in records}),
        "programs": sorted({row["program"] for row in records}),
        "records_with_review_flags": sum(bool(row["review_flags"]) for row in records),
    }
    return records, stats


def _name_tokens(value: str) -> list[str]:
    normalized = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode().casefold()
    return re.findall(r"[a-z0-9]+", normalized)


def _parse_graduation_guests(path: Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    wb = load_workbook(path, data_only=True, read_only=True)
    ws = wb.active
    if ws is None:
        raise ValueError(f"No active sheet in {path}")
    headers, rows = _rows_by_header(ws)
    guests: list[dict[str, Any]] = []
    for row_number, row in rows:
        name = _text(row.get("Name"))
        if not name:
            continue
        guests.append(
            {
                "id": "EVT-2025-" + hashlib.sha1(name.casefold().encode()).hexdigest()[:8].upper(),
                "name": name,
                "table": _text(row.get("Table")),
                "seat": _text(row.get("Seat")),
                "verification_status": "Event attendee only — role not specified",
                "note": "Listed on the 2025 Urology graduation guest list; not treated as a verified alumnus/alumna.",
                "source_ref": f"{ws.title}:{row_number}",
            }
        )
    guests.sort(key=lambda row: row["name"].casefold())
    return guests, {
        "file": path.name,
        "sha256": _sha256(path),
        "sheet": ws.title,
        "source_rows": len(rows),
        "attendees": len(guests),
    }


def _parse_staff_education(
    staff_csv: Path,
    data_csv: Path,
    crm_json: Path,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Merge safe staff-education fields; never import address/tax/visa data."""
    crm_by_name: dict[tuple[str, str], dict[str, Any]] = {}
    for contact in json.loads(crm_json.read_text(encoding="utf-8")):
        tokens = _name_tokens(_display_name(contact.get("first_name", ""), "", contact.get("last_name", "")))
        if len(tokens) >= 2:
            crm_by_name[(tokens[0], tokens[-1])] = contact

    staff: dict[tuple[str, str], dict[str, Any]] = {}
    source_rows: dict[str, int] = {}

    with staff_csv.open(encoding="utf-8-sig", newline="") as handle:
        for row_number, row in enumerate(csv.DictReader(handle), start=2):
            first = _text(row.get("First Name"))
            last = _text(row.get("Last Name"))
            tokens = _name_tokens(_display_name(first, _text(row.get("Middle Name")), last))
            if len(tokens) < 2:
                continue
            key = (tokens[0], tokens[-1])
            staff[key] = {
                "name": _display_name(first, _text(row.get("Middle Name")), last),
                "program": _text(row.get("Program")),
                "status": _text(row.get("Status")),
                "school": _text(row.get("School")),
                "source_refs": [f"{staff_csv.name}:{row_number}"],
                "sources": [staff_csv.name],
            }
            source_rows[staff_csv.name] = source_rows.get(staff_csv.name, 0) + 1

    safe_elements = {"EZ ID", "Current Status", "*Type of Program"}
    sensitive_elements_skipped = 0
    with data_csv.open(encoding="utf-8-sig", newline="") as handle:
        for row_number, row in enumerate(csv.DictReader(handle), start=2):
            element = _text(row.get("Data Element"))
            if element not in safe_elements:
                if element:
                    sensitive_elements_skipped += 1
                continue
            first = _text(row.get("First Name"))
            last = _text(row.get("Last Name"))
            tokens = _name_tokens(_display_name(first, _text(row.get("Middle Name")), last))
            if len(tokens) < 2:
                continue
            key = (tokens[0], tokens[-1])
            item = staff.setdefault(
                key,
                {
                    "name": _display_name(first, _text(row.get("Middle Name")), last),
                    "program": "",
                    "status": "",
                    "school": "",
                    "source_refs": [],
                    "sources": [],
                },
            )
            value = _text(row.get("DataValue"))
            if element == "EZ ID" and value:
                item["ez_id_source"] = value
            elif element == "Current Status" and value and not item.get("status"):
                item["status"] = value
            elif element == "*Type of Program" and value and not item.get("program"):
                item["program"] = value
            ref = f"{data_csv.name}:{row_number}"
            if ref not in item["source_refs"]:
                item["source_refs"].append(ref)
            if data_csv.name not in item["sources"]:
                item["sources"].append(data_csv.name)
            source_rows[data_csv.name] = source_rows.get(data_csv.name, 0) + 1

    records: list[dict[str, Any]] = []
    crm_matches = 0
    for key, item in staff.items():
        contact = crm_by_name.get(key)
        if contact:
            crm_matches += 1
        flags = []
        if not item.get("school"):
            flags.append("school_missing")
        if not contact:
            flags.append("crm_match_missing")
        if not item.get("program"):
            flags.append("program_missing")
        name = item["name"]
        records.append(
            {
                "id": "STAFF-" + hashlib.sha1(f"{key[0]}|{key[1]}".encode()).hexdigest()[:10].upper(),
                "name": name,
                "ez_id": (contact or {}).get("ez_id") or item.get("ez_id_source") or "",
                "program": item.get("program") or "",
                "status": item.get("status") or (contact or {}).get("category") or "",
                "school": item.get("school") or "",
                "crm_category": (contact or {}).get("category") or "",
                "crm_role": (contact or {}).get("role") or "",
                "pgy": (contact or {}).get("pgy") or "",
                "program_start": (contact or {}).get("program_start") or "",
                "urology_start": (contact or {}).get("urology_start") or "",
                "graduation_year": (contact or {}).get("graduation_year") or "",
                "sources": item.get("sources") or [],
                "source_refs": item.get("source_refs") or [],
                "review_flags": flags,
                "verification_status": "Staff education record — New Innovations + CRM" if contact else "Staff education record — New Innovations",
            }
        )

    records.sort(key=lambda row: row["name"].casefold())
    stats = {
        "staff_csv": {"file": staff_csv.name, "sha256": _sha256(staff_csv), "source_rows": source_rows.get(staff_csv.name, 0)},
        "data_csv": {"file": data_csv.name, "sha256": _sha256(data_csv), "source_rows": source_rows.get(data_csv.name, 0)},
        "crm_snapshot": {"file": crm_json.name, "sha256": _sha256(crm_json), "contacts": len(json.loads(crm_json.read_text(encoding="utf-8")))},
        "staff_records": len(records),
        "crm_matches": crm_matches,
        "sensitive_data_elements_skipped": sensitive_elements_skipped,
    }
    return records, stats


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("alumni_workbook", type=Path)
    parser.add_argument("graduation_workbook", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--staff-csv", type=Path)
    parser.add_argument("--staff-data-csv", type=Path)
    parser.add_argument("--crm-json", type=Path)
    args = parser.parse_args()

    if bool(args.staff_csv) != bool(args.staff_data_csv) or bool(args.staff_csv) != bool(args.crm_json):
        parser.error("--staff-csv, --staff-data-csv and --crm-json must be supplied together")

    alumni, alumni_stats = _parse_historical(args.alumni_workbook)
    guests, guest_stats = _parse_graduation_guests(args.graduation_workbook)

    alumni_by_name: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for record in alumni:
        tokens = _name_tokens(record["name"])
        if len(tokens) >= 2:
            alumni_by_name[(tokens[0], tokens[-1])].append(record)

    matched_alumni_guests: list[dict[str, Any]] = []
    excluded_unverified = 0
    for guest in guests:
        tokens = _name_tokens(guest["name"])
        matches = alumni_by_name.get((tokens[0], tokens[-1]), []) if len(tokens) >= 2 else []
        if not matches:
            excluded_unverified += 1
            continue
        matched_alumni_guests.append(
            {
                "id": guest["id"],
                "name": guest["name"],
                "verification_status": "Alumni guest — matched to historical training record",
                "match_method": "First and last name match; middle names/initials ignored",
                "note": "Only guests matched to a historical alumni record are retained. Event attendance alone is not treated as alumni verification.",
                "source_ref": guest["source_ref"],
                "alumni_matches": [
                    {
                        "id": match["id"],
                        "name": match["name"],
                        "program": match["program"],
                        "start_year": match["start_year"],
                        "end_year": match["end_year"],
                    }
                    for match in matches
                ],
            }
        )

    guest_stats["matched_alumni"] = len(matched_alumni_guests)
    guest_stats["excluded_unverified"] = excluded_unverified

    staff_records: list[dict[str, Any]] = []
    staff_stats: dict[str, Any] = {}
    if args.staff_csv:
        staff_records, staff_stats = _parse_staff_education(args.staff_csv, args.staff_data_csv, args.crm_json)

    payload = {
        "schema_version": 1,
        "title": "Montefiore Urology Education Verification",
        "imported_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "human_review_required": True,
        "coverage": {
            "historical_records": "1933–2016 workbook supplied by the program",
            "current_records": "2008–present remains in New Innovations per Peter Maggio (House Staff Office); not included in this import",
            "event_list": "2025 graduation guest list is filtered to guests matched to a historical alumni record; unmatched attendees are excluded",
        },
        "sources": {"alumni": alumni_stats, "graduation_guests": guest_stats, "staff": staff_stats},
        "alumni": alumni,
        "staff_education": staff_records,
        "graduation_alumni_2025": matched_alumni_guests,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "output": str(args.output),
                "alumni_records": len(alumni),
                "unique_people": alumni_stats["unique_people"],
                "programs": len(alumni_stats["programs"]),
                "review_flagged_records": alumni_stats["records_with_review_flags"],
                "graduation_alumni_matches": len(matched_alumni_guests),
                "graduation_unverified_excluded": excluded_unverified,
                "staff_records": len(staff_records),
                "staff_crm_matches": staff_stats.get("crm_matches", 0),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()

"""
Agentic OS — CRM Module
CRM contacts management, access logging, and GME reimbursement tracking.
Extracted from server.py for maintainability.
"""
import csv as _csv_module
import io as _io
import json
import os
import re
import socket as _socket
import urllib.request as _urlrequest
import uuid as _uuid
import time as _time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel

from modules.config import get_settings

router = APIRouter(prefix="/api/crm", tags=["crm"])

# ─── Settings-based Paths ─────────────────────────────────────

def _get_crm_paths():
    settings = get_settings()
    crm_file = settings.CRM_PATH
    # Place access log in same directory as CRM file
    crm_access_log = crm_file.parent / "crm_access_log.json"
    return crm_file, crm_access_log

CRM_ACCESS_LOG_DAYS = 30
GME_ANNUAL_LIMIT = 1250
EDUCATION_ALUMNI_FILE = Path(__file__).resolve().parent.parent / "data" / "education_alumni.json"

# ─── AY Filtering ────────────────────────────────────────────────

def _current_ay() -> str:
    """Current academic year (Jul 1 – Jun 30), computed at import time."""
    now = datetime.now()
    if now.month >= 7:
        return f"{now.year}-{str(now.year + 1)[-2:]}"
    return f"{now.year - 1}-{str(now.year)[-2:]}"

CURRENT_AY = _current_ay()

def _compute_ay(date_str: str) -> str:
    """Compute academic year from a date string (MM/DD/YYYY format).
    AY runs July 1 - June 30.
    """
    if not date_str:
        return CURRENT_AY
    try:
        parts = date_str.split("/")
        if len(parts) == 3:
            month = int(parts[0])
            year = int(parts[2])
            if month >= 7:
                return f"{year}-{str(year+1)[-2:]}"
            else:
                return f"{year-1}-{str(year)[-2:]}"
    except (ValueError, IndexError):
        pass
    return CURRENT_AY

def _ay_filter(reimbursements, ay: str) -> list:
    """Filter reimbursements by academic year.
    
    AY runs July 1 - June 30. Current is 2025-26.
    - ay='all': return all (capped per-resident by GME_ANNUAL_LIMIT)
    - ay='2025-26' etc: only transactions from that AY
    """
    if not ay or ay == "all":
        return reimbursements
    return [rem for rem in reimbursements if rem.get("ay") == ay]

def _calc_total_used(reimbursements, ay: str) -> float:
    """Calculate total used amount for a resident, filtered by AY, capped."""
    filtered = _ay_filter(reimbursements, ay)
    raw = sum(rem.get("amount", 0) for rem in filtered)
    return round(min(raw, GME_ANNUAL_LIMIT), 2)

# ─── Helpers ──────────────────────────────────────────────────

def _log_crm_access(action: str, contact_id: str = "", contact_name: str = "",
                    endpoint: str = "", method: str = "", agent: str = "dashboard"):
    now = _time.time()
    dt = datetime.now(timezone.utc)
    entry = {
        "timestamp": now,
        "datetime": dt.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "action": action,
        "contact_id": contact_id,
        "contact_name": contact_name,
        "endpoint": endpoint,
        "method": method,
        "agent": agent,
    }
    try:
        _, crm_access_log = _get_crm_paths()
        crm_access_log.parent.mkdir(parents=True, exist_ok=True)
        entries = []
        if crm_access_log.exists():
            try:
                entries = json.loads(crm_access_log.read_text())
                if not isinstance(entries, list):
                    entries = []
            except:
                entries = []
        cutoff = now - (CRM_ACCESS_LOG_DAYS * 86400)
        entries = [e for e in entries if e.get("timestamp", 0) >= cutoff]
        entries.append(entry)
        if len(entries) > 5000:
            entries = entries[-5000:]
        tmp = crm_access_log.with_suffix('.tmp')
        tmp.write_text(json.dumps(entries, indent=2))
        os.replace(tmp, crm_access_log)  # atomic rename
    except Exception as e:
        print(f"CRM access log error: {e}")

def _load_crm():
    """Load contacts from Supabase Postgres, fall back to JSON file."""
    try:
        from modules.crm_db import get_contacts as _db_contacts
        db_contacts = _db_contacts()
        if db_contacts:
            return db_contacts
    except Exception:
        pass
    crm_file, _ = _get_crm_paths()
    if crm_file.exists():
        try:
            return json.loads(crm_file.read_text())
        except:
            return []
    return []

def _save_crm(contacts):
    """Atomically save CRM contacts to disk — prevents corruption on crash."""
    crm_file, _ = _get_crm_paths()
    crm_file.parent.mkdir(parents=True, exist_ok=True)
    tmp = crm_file.with_suffix('.tmp')
    tmp.write_text(json.dumps(contacts, indent=2))
    os.replace(tmp, crm_file)  # atomic rename on same filesystem

@router.get("/cron-jobs")
def crm_cron_jobs():
    """Return all Hermes cron jobs (routed via CRM prefix for proxy forwarding)."""
    import json
    from pathlib import Path
    try:
        jobs_file = Path("/home/hermeswebui/.hermes/cron/jobs.json")
        if not jobs_file.exists():
            jobs_file = Path("/var/lib/docker/volumes/hermes-webui-gsga_hermes-home/_data/cron/jobs.json")
        if not jobs_file.exists():
            return {"jobs": [], "count": 0}
        payload = json.loads(jobs_file.read_text())
        jobs = payload.get("jobs", [])
        return {"jobs": jobs, "count": len(jobs)}
    except Exception as e:
        return {"jobs": [], "count": 0, "error": str(e)}


# ─── Pydantic Models ──────────────────────────────────────────

class ReimbursementRequest(BaseModel):
    resident_id: str
    date: str
    amount: float
    category: str
    status: str = "paid"

# ─── Routes: Access Log ────────────────────────────────────────

@router.get("/access-log")
def crm_access_log():
    try:
        _, crm_access_log = _get_crm_paths()
        if crm_access_log.exists():
            entries = json.loads(crm_access_log.read_text())
            if not isinstance(entries, list):
                entries = []
            entries.reverse()
            return {"entries": entries[:50]}
        return {"entries": []}
    except Exception as e:
        return {"entries": [], "error": str(e)}

@router.post("/access-log/clear")
def crm_access_log_clear(confirm: bool = False):
    if not confirm:
        return {"success": False, "error": "confirm=true parameter required"}
    try:
        _, crm_access_log = _get_crm_paths()
        crm_access_log.write_text("[]")
        return {"success": True, "message": "Access log cleared"}
    except Exception as e:
        return {"success": False, "error": str(e)}

# ─── Routes: Contacts CRUD ─────────────────────────────────────

@router.get("/contacts")
def crm_list():
    contacts = _load_crm()
    for c in contacts:
        _log_crm_access(
            action="read",
            contact_id=c.get("id", ""),
            contact_name=f"{c.get('firstName', '')} {c.get('lastName', '')}".strip(),
            endpoint="/api/crm/contacts",
            method="GET",
            agent="dashboard"
        )
    return {"contacts": contacts}

@router.post("/contacts")
def crm_add(data: dict):
    contact = {k: (v.strip() if isinstance(v, str) else v) for k, v in data.items()}
    contact["id"] = str(_uuid.uuid4())[:8]
    cid = contact["id"]
    cname = f"{contact.get('firstName', '')} {contact.get('lastName', '')}".strip()
    contacts = _load_crm()
    contacts.append(contact)
    _save_crm(contacts)
    # Sync to Supabase
    try:
        from modules.crm_db import upsert_contact
        upsert_contact(contact)
    except Exception:
        pass
    _log_crm_access(
        action="add", contact_id=cid, contact_name=cname,
        endpoint="/api/crm/contacts", method="POST", agent="dashboard"
    )
    return {"success": True, "id": contact["id"]}

@router.put("/contacts/{contact_id}")
def crm_update(contact_id: str, data: dict):
    contacts = _load_crm()
    for c in contacts:
        if c.get("id") == contact_id:
            cname = f"{c.get('firstName', '')} {c.get('lastName', '')}".strip()
            for k, v in data.items():
                c[k] = v.strip() if isinstance(v, str) else v
            _save_crm(contacts)
            # Sync to Supabase
            try:
                from modules.crm_db import upsert_contact
                upsert_contact(c)
            except Exception:
                pass
            _log_crm_access(
                action="write", contact_id=contact_id, contact_name=cname,
                endpoint=f"/api/crm/contacts/{contact_id}", method="PUT", agent="dashboard"
            )
            return {"success": True}
    raise HTTPException(status_code=404, detail="Contact not found")

@router.delete("/contacts/{contact_id}")
def crm_delete(contact_id: str):
    contacts = _load_crm()
    deleted_name = ""
    for c in contacts:
        if c.get("id") == contact_id:
            deleted_name = f"{c.get('firstName', '')} {c.get('lastName', '')}".strip()
            break
    new_contacts = [c for c in contacts if c.get("id") != contact_id]
    if len(new_contacts) == len(contacts):
        raise HTTPException(status_code=404, detail="Contact not found")
    _save_crm(new_contacts)
    _log_crm_access(
        action="delete", contact_id=contact_id, contact_name=deleted_name,
        endpoint=f"/api/crm/contacts/{contact_id}", method="DELETE", agent="dashboard"
    )
    return {"success": True}

# ─── Routes: GME Reimbursement (source of truth: unified.reimb_* in Postgres) ──

def _gme_pg():
    """Shared Postgres connection (modules.crm_db), or None."""
    try:
        from modules.crm_db import _get_pg_connection
        return _get_pg_connection()
    except Exception:
        return None


def _gme_fetch_rows(ay: str):
    """All reimbursement submissions (any fund) joined to person identity.
    Resident filtering happens in Python (contacts roster + beneficiary_type)."""
    conn = _gme_pg()
    if conn is None:
        raise HTTPException(status_code=503, detail="Reimbursement database unavailable")
    ay_clause = "" if (not ay or ay == "all") else "AND rs.academic_year = %s"
    params = [] if not ay_clause else [ay]
    sql = f"""
        SELECT LOWER(rp.email) AS email, rp.name AS person_name, rp.cls AS person_cls,
               LOWER(COALESCE(rp.beneficiary_type, '')) AS person_type,
               rs.id AS txn_id, rs.date AS txn_date, rs.amount, rs.status,
               rs.description, rs.category, rs.academic_year,
               fa.code AS fund_code, fa.name AS fund_name
        FROM unified.reimb_submissions rs
        JOIN unified.reimb_persons rp ON rp.id = rs.person_id
        LEFT JOIN unified.reimb_fund_accounts fa ON fa.id = rs.fund_account_id
        WHERE COALESCE(rs.is_deleted, false) = false
          {ay_clause}
        ORDER BY rs.date, rs.id
    """
    cur = conn.cursor()
    try:
        cur.execute(sql, params)
    except Exception:
        conn.rollback()
        cur.execute(sql, params)
    cols = [d[0] for d in cur.description]
    return [dict(zip(cols, r)) for r in cur.fetchall()]


def _gme_resident_payload(ay: str):
    """Per-resident reimbursement payload built from the unified platform data."""
    rows = _gme_fetch_rows(ay)
    contacts = _load_crm()
    roster = {}
    for c in contacts:
        if c.get("category") == "Resident":
            em = (c.get("email") or "").strip().lower()
            if em:
                roster[em] = c

    residents = {}
    for em, c in roster.items():
        residents[em] = {
            "id": c.get("id") or em,
            "firstName": c.get("firstName", ""),
            "lastName": c.get("lastName", ""),
            "pgy": c.get("pgy", ""),
            "email": c.get("email", ""),
            "total_used": 0.0,
            "reimbursements": [],
        }

    for r in rows:
        em = (r.get("email") or "").lower()
        if em not in roster and r.get("person_type") != "resident":
            continue  # skip non-resident spend (faculty/staff)
        if em not in residents:
            # Resident with activity not on the current contacts roster (alumni)
            name = (r.get("person_name") or "").strip()
            first, _, last = name.partition(" ")
            residents[em] = {
                "id": em, "firstName": first, "lastName": last,
                "pgy": r.get("person_cls") or "", "email": r.get("email") or "",
                "total_used": 0.0, "reimbursements": [],
            }
        amount = float(r.get("amount") or 0)
        status = (r.get("status") or "").lower()
        fund_code = (r.get("fund_code") or "").upper()
        if fund_code == "GME" and status in ("approved", "paid"):
            residents[em]["total_used"] += amount
        txn_date = r.get("txn_date")
        residents[em]["reimbursements"].append({
            "date": txn_date.isoformat() if hasattr(txn_date, "isoformat") else str(txn_date or ""),
            "amount": amount,
            "description": r.get("description") or r.get("category") or "",
            "account": r.get("fund_name") or r.get("fund_code") or "",
            "account_type": fund_code,
            "status": status,
            "ay": r.get("academic_year") or "",
        })

    return sorted(
        residents.values(),
        key=lambda x: ((x["lastName"] or "").lower(), (x["firstName"] or "").lower()),
    )


@router.get("/gme/summary")
def gme_summary(ay: str = CURRENT_AY):
    _log_crm_access(
        action="read", contact_id="", contact_name="GME Summary",
        endpoint="/api/crm/gme/summary", method="GET", agent="dashboard"
    )
    residents = _gme_resident_payload(ay)
    total_pool = len(residents) * GME_ANNUAL_LIMIT
    total_used = sum(r["total_used"] for r in residents)
    residents_with_funds = sum(1 for r in residents if r["total_used"] < GME_ANNUAL_LIMIT)
    return {
        "total_pool": total_pool,
        "total_used": total_used,
        "total_remaining": total_pool - total_used,
        "residents_with_funds": residents_with_funds,
        "total_residents": len(residents),
        "ay": ay,
    }


@router.get("/gme/residents")
def gme_residents(ay: str = CURRENT_AY):
    _log_crm_access(
        action="read", contact_id="", contact_name="GME Residents",
        endpoint="/api/crm/gme/residents", method="GET", agent="dashboard"
    )
    return {"residents": _gme_resident_payload(ay), "ay": ay}


@router.post("/gme/reimbursement")
def gme_add_reimbursement(req: ReimbursementRequest):
    """Add a GME reimbursement directly into unified.reimb_submissions."""
    conn = _gme_pg()
    if conn is None:
        return {"success": False, "error": "Reimbursement database unavailable"}
    contacts = _load_crm()
    contact = next((c for c in contacts if c.get("id") == req.resident_id), None)
    email = ((contact or {}).get("email") or "").strip().lower()
    if not email:
        return {"success": False, "error": "Resident not found"}
    try:
        y, mo, da = (int(x) for x in req.date.split("-"))
        iso_date = f"{y:04d}-{mo:02d}-{da:02d}"
    except Exception:
        return {"success": False, "error": "Invalid date (expected YYYY-MM-DD)"}
    ay = f"{y}-{str(y + 1)[-2:]}" if mo >= 7 else f"{y - 1}-{str(y)[-2:]}"

    try:
        cur = conn.cursor()
        cur.execute("SELECT id FROM unified.reimb_persons WHERE LOWER(email) = %s LIMIT 1", [email])
        row = cur.fetchone()
        if not row:
            return {"success": False, "error": "Resident is not linked to the reimbursement system"}
        person_id = row[0]
        cur.execute("SELECT id FROM unified.reimb_fund_accounts WHERE UPPER(code) = 'GME' LIMIT 1")
        row = cur.fetchone()
        if not row:
            return {"success": False, "error": "GME fund account not found"}
        fund_id = row[0]

        cur.execute(
            """SELECT COALESCE(SUM(rs.amount), 0)
               FROM unified.reimb_submissions rs
               JOIN unified.reimb_fund_accounts fa ON fa.id = rs.fund_account_id
               WHERE rs.person_id = %s AND UPPER(fa.code) = 'GME' AND rs.academic_year = %s
                 AND COALESCE(rs.is_deleted, false) = false
                 AND LOWER(rs.status) IN ('approved', 'paid')""",
            [person_id, ay],
        )
        used = float(cur.fetchone()[0] or 0)
        if used + req.amount > GME_ANNUAL_LIMIT:
            return {"success": False, "error": f"Exceeds remaining funds (${GME_ANNUAL_LIMIT - used:.2f})"}

        status = (req.status or "paid").lower()
        db_status = {"paid": "paid", "pending": "pending", "denied": "rejected"}.get(status, "approved")
        cur.execute(
            """INSERT INTO unified.reimb_submissions
                 (date, academic_year, description, amount, status, fund_account_id, person_id,
                  category, created_at, updated_at, is_deleted, payment_confirmed_at)
               VALUES (%s::date, %s, %s, %s, %s, %s, %s, %s, NOW(), NOW(), false,
                       CASE WHEN %s = 'paid' THEN NOW() ELSE NULL END)
               RETURNING id""",
            [iso_date, ay, req.category or "GME reimbursement", req.amount, db_status,
             fund_id, person_id, req.category or "GME", db_status],
        )
        new_id = cur.fetchone()[0]
        conn.commit()
    except Exception as e:
        try:
            conn.rollback()
        except Exception:
            pass
        return {"success": False, "error": f"Database error: {e}"}

    cname = f"{(contact or {}).get('firstName', '')} {(contact or {}).get('lastName', '')}".strip()
    _log_crm_access(
        action="write", contact_id=req.resident_id, contact_name=cname,
        endpoint="/api/crm/gme/reimbursement", method="POST", agent="dashboard"
    )
    return {"success": True, "id": new_id, "remaining": GME_ANNUAL_LIMIT - used - req.amount}


# ─── Email Groups (Grand Rounds / Resident Conference) ────────────

EMAIL_GROUPS_FILE = Path(__file__).resolve().parent.parent / "data" / "email_groups.json"

DEFAULT_EMAIL_GROUPS = {
    "grand_rounds": {
        "label": "Grand Rounds (Fridays)",
        "emails": [],
        "test_mode": True,
        "test_email": "sfrasier@montefiore.org",
    },
    "resident_conference": {
        "label": "Resident Conference (Mondays)",
        "emails": [],
        "test_mode": True,
        "test_email": "sfrasier@montefiore.org",
    },
    "faculty": {
        "label": "Faculty (All Attendings)",
        "emails": [],
        "test_mode": True,
        "test_email": "sfrasier@montefiore.org",
    },
    "faculty_meeting": {
        "label": "Faculty Meeting Only",
        "emails": [],
        "test_mode": True,
        "test_email": "sfrasier@montefiore.org",
    },
    "supervisors": {
        "label": "Supervisors (Staff/Management)",
        "emails": [],
        "test_mode": True,
        "test_email": "sfrasier@montefiore.org",
    },
}


def _load_email_groups():
    if EMAIL_GROUPS_FILE.exists():
        with open(EMAIL_GROUPS_FILE) as f:
            return json.load(f)
    _save_email_groups(DEFAULT_EMAIL_GROUPS)
    return dict(DEFAULT_EMAIL_GROUPS)


def _save_email_groups(data):
    EMAIL_GROUPS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(EMAIL_GROUPS_FILE, "w") as f:
        json.dump(data, f, indent=2)


class EmailGroupUpdate(BaseModel):
    emails: list[str] | None = None
    test_mode: bool | None = None
    test_email: str | None = None
    attendance_link: str | None = None


@router.get("/email-groups")
def get_email_groups():
    return _load_email_groups()


@router.put("/email-groups/{group_key}")
def update_email_group(group_key: str, update: EmailGroupUpdate):
    if group_key not in DEFAULT_EMAIL_GROUPS:
        raise HTTPException(404, f"Unknown group: {group_key}")
    data = _load_email_groups()
    if update.emails is not None:
        data[group_key]["emails"] = update.emails
    if update.test_mode is not None:
        data[group_key]["test_mode"] = update.test_mode
    if update.test_email is not None:
        data[group_key]["test_email"] = update.test_email
    if update.attendance_link is not None:
        data[group_key]["attendance_link"] = update.attendance_link
    _save_email_groups(data)
    return data[group_key]


# ─── Archive ───────────────────────────────────────────────────

@router.patch("/contacts/{contact_id}/archive")
def archive_contact(contact_id: str, archived: bool = True):
    contacts = _load_crm()
    for c in contacts:
        if c.get("id") == contact_id:
            cname = f"{c.get('firstName', '')} {c.get('lastName', '')}".strip()
            c["archived"] = archived
            _save_crm(contacts)
            # Sync to Supabase
            try:
                from modules.crm_db import upsert_contact
                upsert_contact(c)
            except Exception:
                pass
            _log_crm_access(
                action="archive" if archived else "unarchive",
                contact_id=contact_id, contact_name=cname,
                endpoint=f"/api/crm/contacts/{contact_id}/archive",
                method="PATCH", agent="dashboard"
            )
            return {"success": True, "archived": archived}
    raise HTTPException(status_code=404, detail="Contact not found")

@router.post("/contacts/bulk-archive")
def bulk_archive_contacts(graduation_year: str = "", category: str = "Resident"):
    """Archive all contacts matching graduation_year and category.
    Default: archives Residents whose graduationYear matches the current year (2026).
    Pass graduation_year='all' to archive all Residents regardless of year."""
    from datetime import datetime as _dt
    contacts = _load_crm()
    if not graduation_year:
        graduation_year = str(_dt.now().year)
    archived = []
    for c in contacts:
        if c.get("archived"):
            continue
        if category and c.get("category") != category:
            continue
        if graduation_year != "all":
            gy = str(c.get("graduationYear", "")).strip()
            if gy != graduation_year:
                continue
        c["archived"] = True
        cname = f"{c.get('firstName', '')} {c.get('lastName', '')}".strip()
        archived.append({"id": c.get("id"), "name": cname})
    if archived:
        _save_crm(contacts)
        for a in archived:
            _log_crm_access(
                action="bulk_archive", contact_id=a["id"], contact_name=a["name"],
                endpoint="/api/crm/contacts/bulk-archive", method="POST", agent="dashboard"
            )
    return {"success": True, "archived_count": len(archived), "archived": archived}

# ─── CSV Export ────────────────────────────────────────────────

@router.get("/contacts/export/csv")
def export_contacts_csv(include_archived: bool = False):
    """Export all contacts as CSV."""
    contacts = _load_crm()
    if not include_archived:
        contacts = [c for c in contacts if not c.get("archived")]
    if not contacts:
        return {"error": "No contacts to export"}
    fieldnames = ["id", "firstName", "lastName", "category", "pgy", "email",
                  "mobile", "pager", "ezid", "npi", "address", "proximity",
                  "birthday", "programStart", "urologyStart", "graduationYear",
                  "parkingChip", "archived"]
    output = _io.StringIO()
    writer = _csv_module.DictWriter(output, fieldnames=fieldnames, extrasaction='ignore')
    writer.writeheader()
    for c in contacts:
        writer.writerow({k: c.get(k, "") for k in fieldnames})
    csv_text = output.getvalue()
    return {"csv": csv_text, "count": len(contacts)}

# ─── Resend Invite ─────────────────────────────────────────────

class ResendInviteRequest(BaseModel):
    date: str  # YYYY-MM-DD
    group: str = "grand_rounds"  # grand_rounds or resident_conference
    test_mode: bool = True  # True = send only to test_email

@router.post("/email-groups/{group_key}/resend")
def resend_invite(group_key: str, req: ResendInviteRequest):
    """Queue a calendar invite resend for a specific conference date.
    Triggers the existing send script for the given date.
    Supports test_mode and passes attendance_link from email_groups.json."""
    import subprocess, sys
    if group_key not in ("grand_rounds", "resident_conference"):
        raise HTTPException(400, f"Unknown group: {group_key}")
    data = _load_email_groups()
    group = data.get(group_key)
    if not group:
        raise HTTPException(400, "Group not configured")
    if not group.get("emails") and not req.test_mode:
        raise HTTPException(400, "No recipients configured for this group")
    
    # Pick the right script
    if group_key == "resident_conference":
        script_path = Path(__file__).resolve().parent.parent / "send_monday_sasp_email.py"
    else:
        script_path = Path(__file__).resolve().parent.parent / "send_grand_rounds_email.py"
    
    if not script_path.exists():
        raise HTTPException(500, f"{script_path.name} not found")
    
    recipients = group["emails"]
    test_email = group.get("test_email", "sfrasier@montefiore.org")
    
    env = {**__import__("os").environ,
           "TEST_MODE": "true" if req.test_mode else "false",
           "TEST_EMAIL": test_email,
           "PROD_RECIPIENTS": ",".join(recipients),
           "SINGLE_DATE": req.date}
    try:
        result = subprocess.run(
            [sys.executable, str(script_path), "--date", req.date],
            capture_output=True, text=True, timeout=60, env=env
        )
        return {
            "success": result.returncode == 0,
            "output": result.stdout.strip()[-500:],
            "error": result.stderr.strip()[-200:] if result.returncode != 0 else "",
            "recipients": 1 if req.test_mode else len(recipients),
            "test_mode": req.test_mode,
            "attendance_link": group.get("attendance_link", ""),
        }
    except subprocess.TimeoutExpired:
        raise HTTPException(504, "Resend timed out after 60s")
    except Exception as e:
        raise HTTPException(500, str(e))

# ─── Task List (reads task-list.json, not intercepted by WebUI proxy) ───

TASK_FILE_PATH = Path(__file__).resolve().parent.parent.parent / "task-list.json"

def _load_task_list():
    if TASK_FILE_PATH.exists():
        return json.loads(TASK_FILE_PATH.read_text())
    return []

@router.get("/tasks")
def get_task_list():
    """Return tasks from /workspace/task-list.json — CRM prefix avoids proxy interference."""
    return _load_task_list()

@router.post("/tasks")
def create_task(data: dict):
    import uuid as _uuid
    tasks = _load_task_list()
    task = {
        "id": data.get("id") or str(_uuid.uuid4())[:8],
        "content": data.get("content", data.get("title", "")),
        "status": data.get("status", "pending"),
    }
    tasks.append(task)
    TASK_FILE_PATH.write_text(json.dumps(tasks, indent=2))
    return {"ok": True, "task": task}

@router.put("/tasks/{task_id}")
def update_task(task_id: str, data: dict):
    tasks = _load_task_list()
    for t in tasks:
        if t.get("id") == task_id:
            if "content" in data: t["content"] = data["content"]
            if "status" in data: t["status"] = data["status"]
            TASK_FILE_PATH.write_text(json.dumps(tasks, indent=2))
            return {"ok": True, "task": t}
    raise HTTPException(404, "Task not found")

@router.delete("/tasks/{task_id}")
def delete_task(task_id: str):
    tasks = _load_task_list()
    tasks = [t for t in tasks if t.get("id") != task_id]
    TASK_FILE_PATH.write_text(json.dumps(tasks, indent=2))
    return {"ok": True}


# ─── Workflow Runner ────────────────────────────────────────────

from modules.workflow_runner import list_workflows, run_workflow, save_uploaded_file

@router.get("/workflows")
def get_workflows():
    """List available workflow definitions."""
    return {"workflows": list_workflows()}

@router.post("/workflows/upload")
async def upload_workflow_file(file: UploadFile = File(...)):
    """Upload a file for workflow processing. Returns the saved file path.

    Supported formats: PDF, DOCX, TXT, MD, CSV, MP3, WAV, M4A
    """
    try:
        contents = await file.read()
        file_path = save_uploaded_file(contents, file.filename or "upload")
        return {"success": True, "file_path": file_path, "filename": file.filename, "size": len(contents)}
    except Exception as e:
        return {"success": False, "error": str(e)}

@router.post("/workflows/run")
def execute_workflow(data: dict):
    """Run a workflow pipeline.

    Body:
        workflow_id: str — "meeting-report" (currently the only one)
        file_path: str (optional) — path to uploaded file (from /upload)
        text: str (optional) — direct meeting text/transcript
        email_recipients: str (optional) — comma-separated emails
    """
    workflow_id = data.get("workflow_id", "")
    if not workflow_id:
        return {"success": False, "error": "workflow_id is required"}

    # Build kwargs from the request data, excluding workflow_id
    kwargs = {k: v for k, v in data.items() if k != "workflow_id" and v is not None}
    result = run_workflow(workflow_id, **kwargs)
    return result


# ─── Weekly Conference Schedule Editor ───────────────────────
# NOTE (2026-09-09): the schedule now lives ONLY in unified.grand_rounds
# (canonical). Editing happens through PUT /api/conference/schedule/{id}
# (server.py -> unified.grand_rounds). The old GR_DATA-in-JS editor was removed;
# never restore embedded schedule arrays in dashboard pages.


# ─── Launchpad — VPS service registry with live health probes ──

LAUNCHPAD_FILE = Path(__file__).resolve().parent.parent / "data" / "launchpad.json"
LAUNCHPAD_TTL_SECONDS = 60
_launchpad_cache = {"ts": 0.0, "payload": None}


def _probe_service(svc: dict) -> dict:
    """Probe one launchpad registry entry. Returns {state, latency_ms, detail}."""
    probe = svc.get("probe") or {}
    ptype = probe.get("type")
    t0 = _time.time()
    state, detail = "unknown", ""
    try:
        if ptype == "tcp":
            with _socket.create_connection((probe["host"], int(probe["port"])), timeout=1.5):
                pass
            state = "up"
        elif ptype == "https":
            req = _urlrequest.Request(probe["url"], headers={"User-Agent": "aos-launchpad/1.0"})
            try:
                with _urlrequest.urlopen(req, timeout=5) as resp:
                    code = resp.status
            except _urlrequest.HTTPError as he:
                code = he.code  # 401/403/404 still means the server is alive
            if code < 500:
                state = "up"
            else:
                state, detail = "down", f"HTTP {code}"
        else:
            detail = "no probe configured"
    except Exception as e:
        state, detail = "down", f"{type(e).__name__}: {e}"[:140]
    return {"state": state, "latency_ms": int((_time.time() - t0) * 1000), "detail": detail}


@router.get("/launchpad")
def get_launchpad(refresh: int = 0):
    """Service tiles for the dashboard Launchpad + live health from data/launchpad.json."""
    now = _time.time()
    if not refresh and _launchpad_cache["payload"] is not None and (now - _launchpad_cache["ts"]) < LAUNCHPAD_TTL_SECONDS:
        return _launchpad_cache["payload"]
    if not LAUNCHPAD_FILE.exists():
        raise HTTPException(status_code=500, detail="data/launchpad.json missing")
    registry = json.loads(LAUNCHPAD_FILE.read_text())
    services = registry.get("services", [])
    with ThreadPoolExecutor(max_workers=min(20, max(4, len(services)))) as pool:
        results = list(pool.map(_probe_service, services))
    tiles = []
    for svc, status in zip(services, results):
        tile = {k: svc.get(k) for k in ("id", "label", "desc", "kind", "group", "host", "url")}
        tile["status"] = status
        tiles.append(tile)
    payload = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "ttl_seconds": LAUNCHPAD_TTL_SECONDS,
        "groups": registry.get("groups", []),
        "services": tiles,
    }
    _launchpad_cache["ts"] = now
    _launchpad_cache["payload"] = payload
    return payload


@router.get("/education-alumni")
def get_education_alumni():
    """Return the locally imported education-verification dataset."""
    if not EDUCATION_ALUMNI_FILE.exists():
        raise HTTPException(status_code=404, detail="Education dataset has not been imported")
    try:
        return json.loads(EDUCATION_ALUMNI_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise HTTPException(status_code=500, detail="Education dataset is unreadable") from exc



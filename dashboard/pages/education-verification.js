"use strict";

let educationVerificationData = null;
let educationVerificationTab = "alumni";
const educationVerificationState = {
  search: "",
  program: "all",
  recordType: "training",
  reviewOnly: false,
  sort: "name_asc",
  staffSearch: "",
  staffStatus: "all",
};

function educationEscape(value) {
  return escapeHtml(value == null ? "" : String(value));
}

function educationYears(record) {
  if (record.start_year && record.end_year) {
    return record.start_year === record.end_year ? String(record.start_year) : `${record.start_year}–${record.end_year}`;
  }
  if (record.start_year) return String(record.start_year);
  if (record.end_year) return String(record.end_year);
  return "—";
}

function educationSourceLabel(record) {
  const sheets = (record.source_sheets || []).join(", ");
  return sheets ? `${sheets} · ${record.source_rows || 0} row${record.source_rows === 1 ? "" : "s"}` : "—";
}

function educationFlagLabel(flag) {
  return {
    missing_start_year: "Missing start year",
    missing_end_year: "Missing end year",
    end_before_start: "Source end precedes start",
    residency_end_missing_contract_used: "Contract end used; residency end blank",
    residency_start_missing_contract_used: "Contract start used; residency start blank",
    school_missing: "Medical school missing",
    crm_match_missing: "No CRM match",
    program_missing: "Program missing",
  }[flag] || flag.replaceAll("_", " ");
}

async function renderEducationVerification() {
  const content = document.getElementById("pageContent");
  content.innerHTML = `
    <div class="page-header">
      <div class="page-header-left">
        <div class="page-title">Education Verification</div>
        <div class="page-subtitle">Montefiore Urology alumni and staff education records, program years and source notes</div>
      </div>
      <div class="btn-group">
        <button class="btn btn-ghost" onclick="renderEducationVerification()">Refresh</button>
        <button class="btn btn-primary" onclick="exportEducationVerificationCsv()">Export CSV</button>
      </div>
    </div>

    <div class="ev-notice">
      <div>
        <strong>Verification scope</strong>
        <span>Historical training records are imported from the 1933–2016 workbook. Current staff education fields are merged from the supplied New Innovations exports and CRM IDs. Records from 2008 to present remain in New Innovations per the House Staff Office. The 2025 graduation guest list is filtered to historical alumni matches; unmatched attendees are excluded.</span>
      </div>
      <span class="ev-badge ev-badge-warn">Human review required</span>
    </div>

    <div id="educationStats" class="ev-stats"></div>

    <div class="ev-tabs" role="tablist" aria-label="Education verification views">
      <button class="ev-tab active" data-tab="alumni" role="tab" aria-selected="true" onclick="setEducationVerificationTab('alumni')">Alumni records</button>
      <button class="ev-tab" data-tab="staff" role="tab" aria-selected="false" onclick="setEducationVerificationTab('staff')">Staff education</button>
      <button class="ev-tab" data-tab="guests" role="tab" aria-selected="false" onclick="setEducationVerificationTab('guests')">2025 alumni guests</button>
      <button class="ev-tab" data-tab="sources" role="tab" aria-selected="false" onclick="setEducationVerificationTab('sources')">Source coverage</button>
    </div>

    <div id="educationPanel" class="ev-panel">
      <div class="loading"><div class="loading-spinner"></div><span>Loading education records...</span></div>
    </div>

    <style>
      .ev-notice { display:flex; align-items:flex-start; justify-content:space-between; gap:16px; padding:14px 16px; margin:14px 0; border:1px solid var(--border); border-radius:var(--radius-lg); background:var(--bg-card); }
      .ev-notice strong { display:block; font-size:13px; margin-bottom:4px; }
      .ev-notice span:not(.ev-badge) { display:block; color:var(--text-secondary); font-size:12px; line-height:1.55; max-width:980px; }
      .ev-badge { display:inline-flex; align-items:center; white-space:nowrap; padding:4px 9px; border-radius:999px; font-size:10px; font-weight:700; letter-spacing:.04em; text-transform:uppercase; }
      .ev-badge-warn { color:var(--yellow); background:var(--yellow-dim); }
      .ev-badge-ok { color:var(--green); background:var(--green-dim); }
      .ev-badge-muted { color:var(--text-secondary); background:var(--fill-muted); }
      .ev-stats { display:grid; grid-template-columns:repeat(6,minmax(0,1fr)); gap:10px; margin:14px 0; }
      .ev-stat { padding:14px; border:1px solid var(--border); border-radius:var(--radius-lg); background:var(--bg-card); }
      .ev-stat-label { color:var(--text-secondary); font-size:10px; font-weight:700; letter-spacing:.08em; text-transform:uppercase; }
      .ev-stat-value { margin-top:6px; font-size:24px; font-weight:700; letter-spacing:var(--heading-tracking); }
      .ev-stat-detail { margin-top:3px; color:var(--text-muted); font-size:11px; }
      .ev-tabs { display:flex; gap:4px; border-bottom:1px solid var(--border); margin:18px 0 14px; }
      .ev-tab { appearance:none; border:0; border-bottom:2px solid transparent; background:transparent; color:var(--text-secondary); padding:10px 14px; font:inherit; font-size:13px; cursor:pointer; }
      .ev-tab:hover { color:var(--text-primary); }
      .ev-tab.active { color:var(--accent-light); border-bottom-color:var(--accent); }
      .ev-filters { display:flex; gap:8px; flex-wrap:wrap; align-items:center; margin-bottom:12px; }
      .ev-input, .ev-select { border:1px solid var(--border); border-radius:var(--radius); background:var(--bg-input); color:var(--text-primary); padding:9px 11px; font:inherit; font-size:12px; }
      .ev-input { flex:1 1 260px; min-width:200px; }
      .ev-select { min-width:150px; }
      .ev-check { display:inline-flex; align-items:center; gap:7px; color:var(--text-secondary); font-size:12px; white-space:nowrap; }
      .ev-table-wrap { overflow-x:auto; border:1px solid var(--border); border-radius:var(--radius-lg); background:var(--bg-card); }
      .ev-table { width:100%; border-collapse:collapse; min-width:960px; font-size:12px; }
      .ev-table th { position:sticky; top:0; z-index:1; text-align:left; padding:11px 12px; border-bottom:1px solid var(--border); background:var(--bg-secondary); color:var(--text-secondary); font-size:10px; letter-spacing:.07em; text-transform:uppercase; }
      .ev-table td { padding:11px 12px; border-bottom:1px solid var(--border-soft); vertical-align:top; line-height:1.45; }
      .ev-table tr:last-child td { border-bottom:0; }
      .ev-table tbody tr:hover td { background:var(--hover-bg); }
      .ev-name { font-weight:650; color:var(--text-primary); }
      .ev-sub { display:block; margin-top:3px; color:var(--text-muted); font-size:10px; }
      .ev-notes { max-width:340px; white-space:pre-wrap; }
      .ev-empty { padding:44px 20px; text-align:center; color:var(--text-secondary); }
      .ev-source-grid { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:12px; }
      .ev-source-card { padding:16px; border:1px solid var(--border); border-radius:var(--radius-lg); background:var(--bg-card); }
      .ev-source-card h3 { margin:0 0 8px; font-size:14px; }
      .ev-source-card p { margin:5px 0; color:var(--text-secondary); font-size:12px; line-height:1.55; }
      .ev-mono { font-family:var(--font-mono); font-size:10px; color:var(--text-muted); word-break:break-all; }
      @media (max-width:900px) { .ev-stats { grid-template-columns:repeat(2,minmax(0,1fr)); } .ev-source-grid { grid-template-columns:1fr; } .ev-notice { flex-direction:column; } }
      @media (max-width:520px) { .ev-stats { grid-template-columns:1fr; } .ev-tab { flex:1; padding:10px 6px; } .ev-input,.ev-select { width:100%; } }
    </style>
  `;

  try {
    const response = await fetch("/api/crm/education-alumni", { headers: { Accept: "application/json" } });
    if (!response.ok) throw new Error(`Education records request failed (${response.status})`);
    educationVerificationData = await response.json();
    renderEducationStats();
    renderEducationPanel();
  } catch (error) {
    document.getElementById("educationPanel").innerHTML = `
      <div class="empty-state">
        <div class="empty-state-icon">!</div>
        <div class="empty-state-title">Couldn't load education records</div>
        <div class="empty-state-desc">${educationEscape(error.message)}</div>
        <button class="btn btn-primary mt-3" onclick="renderEducationVerification()">Try again</button>
      </div>`;
  }
}

function renderEducationStats() {
  const data = educationVerificationData;
  if (!data) return;
  const training = data.alumni.filter(record => record.record_type === "Training").length;
  const other = data.alumni.length - training;
  const flagged = data.alumni.filter(record => (record.review_flags || []).length).length;
  const programs = new Set(data.alumni.map(record => record.program)).size;
  document.getElementById("educationStats").innerHTML = [
    ["Training records", training, "Resident, fellow and chief records"],
    ["Other source records", other, "Attending / other program entries"],
    ["Programs", programs, "Exact source program names"],
    ["Review flags", flagged, "Source gaps or date anomalies"],
    ["Staff records", (data.staff_education || []).length, "School + EZ ID + CRM dates"],
    ["2025 alumni guests", data.graduation_alumni_2025.length, "Matched to historical records"],
  ].map(([label, value, detail]) => `
    <div class="ev-stat">
      <div class="ev-stat-label">${educationEscape(label)}</div>
      <div class="ev-stat-value">${educationEscape(value)}</div>
      <div class="ev-stat-detail">${educationEscape(detail)}</div>
    </div>`).join("");
}

function setEducationVerificationTab(tab) {
  educationVerificationTab = tab;
  document.querySelectorAll(".ev-tab").forEach(button => {
    const active = button.dataset.tab === tab;
    button.classList.toggle("active", active);
    button.setAttribute("aria-selected", active ? "true" : "false");
  });
  renderEducationPanel();
}

function renderEducationPanel() {
  const panel = document.getElementById("educationPanel");
  if (!panel || !educationVerificationData) return;
  if (educationVerificationTab === "staff") renderEducationStaff(panel);
  else if (educationVerificationTab === "guests") renderEducationGuests(panel);
  else if (educationVerificationTab === "sources") renderEducationSources(panel);
  else renderEducationAlumni(panel);
}

function renderEducationAlumni(panel) {
  const data = educationVerificationData;
  const programs = [...new Set(data.alumni.map(record => record.program))].sort((a, b) => a.localeCompare(b));
  panel.innerHTML = `
    <div class="ev-filters">
      <input id="educationSearch" class="ev-input" type="search" placeholder="Search name, program, title, site or note" value="${educationEscape(educationVerificationState.search)}" oninput="updateEducationFilter('search', this.value)">
      <select id="educationProgram" class="ev-select" onchange="updateEducationFilter('program', this.value)">
        <option value="all">All programs</option>
        ${programs.map(program => `<option value="${educationEscape(program)}" ${educationVerificationState.program === program ? "selected" : ""}>${educationEscape(program)}</option>`).join("")}
      </select>
      <select id="educationType" class="ev-select" onchange="updateEducationFilter('recordType', this.value)">
        <option value="training" ${educationVerificationState.recordType === "training" ? "selected" : ""}>Training records</option>
        <option value="other" ${educationVerificationState.recordType === "other" ? "selected" : ""}>Other source records</option>
        <option value="all" ${educationVerificationState.recordType === "all" ? "selected" : ""}>All source records</option>
      </select>
      <select id="educationSort" class="ev-select" onchange="updateEducationFilter('sort', this.value)">
        <option value="name_asc" ${educationVerificationState.sort === "name_asc" ? "selected" : ""}>Name A–Z</option>
        <option value="year_desc" ${educationVerificationState.sort === "year_desc" ? "selected" : ""}>Newest end year</option>
        <option value="year_asc" ${educationVerificationState.sort === "year_asc" ? "selected" : ""}>Oldest start year</option>
        <option value="program" ${educationVerificationState.sort === "program" ? "selected" : ""}>Program</option>
      </select>
      <label class="ev-check"><input type="checkbox" ${educationVerificationState.reviewOnly ? "checked" : ""} onchange="updateEducationFilter('reviewOnly', this.checked)"> Review flags only</label>
    </div>
    <div id="educationTable"></div>`;
  renderEducationAlumniTable();
}

function updateEducationFilter(key, value) {
  educationVerificationState[key] = value;
  renderEducationAlumniTable();
}

function filteredEducationRecords() {
  const query = educationVerificationState.search.trim().toLowerCase();
  let records = educationVerificationData.alumni.filter(record => {
    if (educationVerificationState.recordType === "training" && record.record_type !== "Training") return false;
    if (educationVerificationState.recordType === "other" && record.record_type !== "Other program record") return false;
    if (educationVerificationState.program !== "all" && record.program !== educationVerificationState.program) return false;
    if (educationVerificationState.reviewOnly && !(record.review_flags || []).length) return false;
    if (!query) return true;
    const haystack = [record.name, record.program, ...(record.titles || []), ...(record.sites || []), ...(record.notes || [])].join(" ").toLowerCase();
    return haystack.includes(query);
  });
  records = [...records];
  if (educationVerificationState.sort === "year_desc") records.sort((a, b) => (b.end_year || 0) - (a.end_year || 0) || a.name.localeCompare(b.name));
  else if (educationVerificationState.sort === "year_asc") records.sort((a, b) => (a.start_year || 9999) - (b.start_year || 9999) || a.name.localeCompare(b.name));
  else if (educationVerificationState.sort === "program") records.sort((a, b) => a.program.localeCompare(b.program) || a.name.localeCompare(b.name));
  else records.sort((a, b) => a.name.localeCompare(b.name) || a.program.localeCompare(b.program));
  return records;
}

function renderEducationAlumniTable() {
  const target = document.getElementById("educationTable");
  if (!target) return;
  const records = filteredEducationRecords();
  if (!records.length) {
    target.innerHTML = `<div class="ev-table-wrap"><div class="ev-empty">No records match the current filters.</div></div>`;
    return;
  }
  target.innerHTML = `
    <div class="ev-table-wrap">
      <table class="ev-table">
        <thead><tr><th>Name</th><th>Program</th><th>Years</th><th>Titles / sites</th><th>Notes</th><th>Source</th><th>Review</th></tr></thead>
        <tbody>${records.map(record => {
          const flags = record.review_flags || [];
          const refs = (record.source_refs || []).join(", ");
          return `<tr>
            <td><span class="ev-name">${educationEscape(record.name)}</span><span class="ev-sub">${educationEscape(record.id)}</span></td>
            <td>${educationEscape(record.program)}<span class="ev-sub">${educationEscape(record.record_type)}</span></td>
            <td>${educationEscape(educationYears(record))}<span class="ev-sub">${educationEscape((record.years || []).join(", "))}</span></td>
            <td>${educationEscape((record.titles || []).join(" · ") || "—")}<span class="ev-sub">${educationEscape((record.sites || []).join(" · "))}</span></td>
            <td class="ev-notes">${educationEscape((record.notes || []).join(" | ") || "—")}</td>
            <td title="${educationEscape(refs)}">${educationEscape(educationSourceLabel(record))}<span class="ev-sub">${educationEscape((record.sources || []).join(", "))}</span></td>
            <td>${flags.length ? `<span class="ev-badge ev-badge-warn" title="${educationEscape(flags.map(educationFlagLabel).join("; "))}">${flags.length} flag${flags.length === 1 ? "" : "s"}</span>` : `<span class="ev-badge ev-badge-ok">No flags</span>`}</td>
          </tr>`;
        }).join("")}</tbody>
      </table>
    </div>
    <div class="ev-sub" style="margin-top:8px">Showing ${records.length} of ${educationVerificationData.alumni.length} source records. Exact source program names are preserved.</div>`;
}

function educationStaffYears(record) {
  const start = record.program_start || record.urology_start || "";
  const end = record.graduation_year || "";
  if (start && end) return `${start}–${end}`;
  return start || end || "—";
}

function renderEducationStaff(panel) {
  const staff = educationVerificationData.staff_education || [];
  const statuses = [...new Set(staff.map(record => record.status).filter(Boolean))].sort((a, b) => a.localeCompare(b));
  panel.innerHTML = `
    <div class="ev-filters">
      <input id="educationStaffSearch" class="ev-input" type="search" placeholder="Search name, EZ ID, school, program or role" value="${educationEscape(educationVerificationState.staffSearch)}" oninput="updateEducationStaffFilter('staffSearch', this.value)">
      <select id="educationStaffStatus" class="ev-select" onchange="updateEducationStaffFilter('staffStatus', this.value)">
        <option value="all">All statuses</option>
        ${statuses.map(status => `<option value="${educationEscape(status)}" ${educationVerificationState.staffStatus === status ? "selected" : ""}>${educationEscape(status)}</option>`).join("")}
      </select>
      <span class="ev-check">${staff.length} staff records · ${staff.filter(record => record.ez_id).length} with EZ ID</span>
    </div>
    <div id="educationStaffTable"></div>`;
  renderEducationStaffTable();
}

function updateEducationStaffFilter(key, value) {
  educationVerificationState[key] = value;
  renderEducationStaffTable();
}

function filteredEducationStaff() {
  const query = educationVerificationState.staffSearch.trim().toLowerCase();
  return (educationVerificationData.staff_education || []).filter(record => {
    if (educationVerificationState.staffStatus !== "all" && record.status !== educationVerificationState.staffStatus) return false;
    if (!query) return true;
    return [record.name, record.ez_id, record.school, record.program, record.status, record.crm_role, record.pgy].join(" ").toLowerCase().includes(query);
  }).sort((a, b) => a.name.localeCompare(b.name));
}

function renderEducationStaffTable() {
  const target = document.getElementById("educationStaffTable");
  if (!target) return;
  const records = filteredEducationStaff();
  if (!records.length) {
    target.innerHTML = `<div class="ev-table-wrap"><div class="ev-empty">No staff records match the current filters.</div></div>`;
    return;
  }
  target.innerHTML = `
    <div class="ev-table-wrap">
      <table class="ev-table" style="min-width:1100px">
        <thead><tr><th>Name</th><th>EZ ID</th><th>Program / status</th><th>Medical school</th><th>Training dates</th><th>CRM role</th><th>Review</th></tr></thead>
        <tbody>${records.map(record => {
          const flags = record.review_flags || [];
          return `<tr>
            <td><span class="ev-name">${educationEscape(record.name)}</span><span class="ev-sub">${educationEscape(record.id)}</span></td>
            <td>${educationEscape(record.ez_id || "—")}</td>
            <td>${educationEscape(record.program || "—")}<span class="ev-sub">${educationEscape(record.status || "—")}${record.pgy ? ` · ${educationEscape(record.pgy)}` : ""}</span></td>
            <td class="ev-notes">${educationEscape(record.school || "—")}</td>
            <td>${educationEscape(educationStaffYears(record))}<span class="ev-sub">Program start ${educationEscape(record.program_start || "—")} · Urology start ${educationEscape(record.urology_start || "—")}</span></td>
            <td>${educationEscape(record.crm_role || record.crm_category || "—")}</td>
            <td>${flags.length ? `<span class="ev-badge ev-badge-warn" title="${educationEscape(flags.map(educationFlagLabel).join("; "))}">${flags.length} flag${flags.length === 1 ? "" : "s"}</span>` : `<span class="ev-badge ev-badge-ok">Complete</span>`}<span class="ev-sub" title="${educationEscape((record.source_refs || []).join(", "))}">${educationEscape((record.sources || []).join(", "))}</span></td>
          </tr>`;
        }).join("")}</tbody>
      </table>
    </div>
    <div class="ev-sub" style="margin-top:8px">Showing ${records.length} of ${(educationVerificationData.staff_education || []).length} staff records. Address, tax, visa and alien-number fields are excluded.</div>`;
}

function renderEducationGuests(panel) {
  const guests = educationVerificationData.graduation_alumni_2025;
  const source = educationVerificationData.sources.graduation_guests;
  panel.innerHTML = `
    <div class="ev-notice"><div><strong>Only matched alumni retained</strong><span>${guests.length} of ${source.attendees} names on the 2025 guest list match a historical alumni record by first and last name. ${source.excluded_unverified} unmatched attendees were excluded as unverified associates, family or guests.</span></div></div>
    <div class="ev-table-wrap">
      <table class="ev-table" style="min-width:960px">
        <thead><tr><th>Name</th><th>Matched program(s)</th><th>Years</th><th>Verification status</th><th>Note</th></tr></thead>
        <tbody>${guests.map(guest => `<tr>
          <td><span class="ev-name">${educationEscape(guest.name)}</span><span class="ev-sub">${educationEscape(guest.id)}</span></td>
          <td>${educationEscape((guest.alumni_matches || []).map(match => match.program).join(" | ") || "—")}</td>
          <td>${educationEscape((guest.alumni_matches || []).map(match => match.start_year && match.end_year ? `${match.start_year}–${match.end_year}` : (match.start_year || match.end_year || "—")).join(" | "))}</td>
          <td><span class="ev-badge ev-badge-ok">Historical alumni match</span><span class="ev-sub">${educationEscape(guest.match_method)}</span></td>
          <td class="ev-notes">${educationEscape(guest.note)}</td>
        </tr>`).join("")}</tbody>
      </table>
    </div>`;
}

function renderEducationSources(panel) {
  const data = educationVerificationData;
  const alumni = data.sources.alumni;
  const guests = data.sources.graduation_guests;
  const staff = data.sources.staff || {};
  panel.innerHTML = `
    <div class="ev-source-grid">
      <section class="ev-source-card">
        <h3>Historical training workbook</h3>
        <p><strong>File:</strong> ${educationEscape(alumni.file)}</p>
        <p><strong>Coverage:</strong> ${educationEscape(data.coverage.historical_records)}</p>
        <p><strong>Imported:</strong> ${alumni.aggregated_records} program records for ${alumni.unique_people} people across ${alumni.programs.length} exact program names.</p>
        <p><strong>Sheets:</strong> ${Object.entries(alumni.sheets).map(([name, info]) => `${educationEscape(name)} (${info.source_rows} source rows)`).join(" · ")}</p>
        <p><strong>Review:</strong> ${alumni.records_with_review_flags} records carry source/date flags.</p>
        <p class="ev-mono">SHA-256 ${educationEscape(alumni.sha256)}</p>
      </section>
      <section class="ev-source-card">
        <h3>Current staff education exports</h3>
        ${staff.staff_csv ? `
          <p><strong>Staff file:</strong> ${educationEscape(staff.staff_csv.file)} (${staff.staff_csv.source_rows} rows)</p>
          <p><strong>Data-element file:</strong> ${educationEscape(staff.data_csv.file)} (${staff.data_csv.source_rows} safe rows used)</p>
          <p><strong>CRM matches:</strong> ${staff.crm_matches} of ${staff.staff_records} staff records matched to CRM IDs and education dates.</p>
          <p><strong>Excluded:</strong> ${staff.sensitive_data_elements_skipped} tax, visa, alien-number and other non-education data-element rows were skipped. Address fields were not imported.</p>
          <p class="ev-mono">Staff SHA-256 ${educationEscape(staff.staff_csv.sha256)}</p>
          <p class="ev-mono">Data SHA-256 ${educationEscape(staff.data_csv.sha256)}</p>
        ` : `<p>No staff education export was supplied in this import.</p>`}
      </section>
      <section class="ev-source-card">
        <h3>2025 graduation guest workbook</h3>
        <p><strong>File:</strong> ${educationEscape(guests.file)}</p>
        <p><strong>Coverage:</strong> ${educationEscape(data.coverage.event_list)}</p>
        <p><strong>Matched alumni:</strong> ${guests.matched_alumni} of ${guests.attendees} attendees matched a historical training record by first and last name.</p>
        <p><strong>Excluded:</strong> ${guests.excluded_unverified} unmatched attendees were removed from the alumni dataset. Dinner choices and other event-only fields are not copied.</p>
        <p class="ev-mono">SHA-256 ${educationEscape(guests.sha256)}</p>
      </section>
      <section class="ev-source-card">
        <h3>Current-record handoff</h3>
        <p>${educationEscape(data.coverage.current_records)}</p>
        <p>To extend verification beyond the historical workbook, obtain the New Innovations export and run the local importer against the approved source. Do not infer missing years from event attendance.</p>
      </section>
      <section class="ev-source-card">
        <h3>Data handling</h3>
        <p>The importer runs locally with openpyxl and CSV readers. It excludes DOB, payroll identifiers, dinner choices, addresses, tax, visa and alien-number fields. Names, program terms, years, schools and notes are preserved from the source with whitespace trimmed.</p>
        <p><strong>Imported:</strong> ${educationEscape(data.imported_at)}</p>
        <p><strong>Human review:</strong> required before an official verification letter or external release.</p>
      </section>
    </div>`;
}

function educationCsvCell(value) {
  let text = value == null ? "" : String(value);
  if (/^[=+\-@]/.test(text)) text = `'${text}`;
  return `"${text.replaceAll('"', '""')}"`;
}

function exportEducationVerificationCsv() {
  if (!educationVerificationData) return;
  let headers;
  let rows;
  let filename;
  if (educationVerificationTab === "staff") {
    headers = ["Name", "EZ ID", "Program", "Status", "PGY", "Medical School", "Program Start", "Urology Start", "Graduation Year", "CRM Category", "CRM Role", "Review Flags", "Verification Status"];
    rows = filteredEducationStaff().map(record => [record.name, record.ez_id, record.program, record.status, record.pgy, record.school, record.program_start, record.urology_start, record.graduation_year, record.crm_category, record.crm_role, (record.review_flags || []).map(educationFlagLabel).join(" | "), record.verification_status]);
    filename = "Montefiore_Urology_Staff_Education.csv";
  } else if (educationVerificationTab === "guests") {
    headers = ["Name", "Matched Programs", "Years", "Verification Status", "Match Method", "Note"];
    rows = educationVerificationData.graduation_alumni_2025.map(guest => [
      guest.name,
      (guest.alumni_matches || []).map(match => match.program).join(" | "),
      (guest.alumni_matches || []).map(match => match.start_year && match.end_year ? `${match.start_year}–${match.end_year}` : (match.start_year || match.end_year || "")).join(" | "),
      guest.verification_status,
      guest.match_method,
      guest.note,
    ]);
    filename = "Montefiore_Urology_2025_Alumni_Guests.csv";
  } else {
    const records = filteredEducationRecords();
    headers = ["Name", "Program", "Record Type", "Start Year", "End Year", "Years", "Titles", "Sites", "Notes", "Source Sheets", "Source Rows", "Review Flags", "Verification Status"];
    rows = records.map(record => [record.name, record.program, record.record_type, record.start_year, record.end_year, (record.years || []).join(", "), (record.titles || []).join(" | "), (record.sites || []).join(" | "), (record.notes || []).join(" | "), (record.source_sheets || []).join(" | "), record.source_rows, (record.review_flags || []).map(educationFlagLabel).join(" | "), record.verification_status]);
    filename = "Montefiore_Urology_Education_Verification.csv";
  }
  const csv = [headers, ...rows].map(row => row.map(educationCsvCell).join(",")).join("\r\n");
  const blob = new Blob(["\uFEFF" + csv], { type: "text/csv;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = filename;
  document.body.appendChild(anchor);
  anchor.click();
  anchor.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

/**
 * Home Screen Bookmarks — Agentic OS page
 *
 * Turns a URL into a shareable "add to home screen" link with an icon: an iOS
 * web-clip profile plus an Android installable PWA, behind one link and a QR.
 *
 * API: /api/bookmarks/*
 * Public kit pages: /k/<slug>/
 */
async function renderBookmarks(target) {
  const root = target || document.getElementById('pageContent');
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g,
    c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  if (!document.getElementById('bmStyles')) {
    const st = document.createElement('style');
    st.id = 'bmStyles';
    st.textContent = `
      .bm-head { display:flex; align-items:flex-start; gap:16px; flex-wrap:wrap; margin-bottom:18px; }
      .bm-head h1 { margin:0 0 4px; font-size:22px; letter-spacing:-.02em; }
      .bm-sub { color: var(--text-secondary); font-size:13.5px; }
      .bm-head .bm-actions { margin-left:auto; display:flex; gap:8px; }

      .bm-card { background: var(--bg-card); border:1px solid var(--border);
                 border-radius:14px; padding:18px; margin-bottom:14px; }
      .bm-grid { display:grid; gap:14px; }
      @media (min-width:760px) { .bm-form-grid { grid-template-columns:1fr 1fr; } }
      .bm-field { display:flex; flex-direction:column; gap:6px; }
      .bm-field label { font-size:12px; font-weight:650; letter-spacing:.02em;
                        color: var(--text-secondary); text-transform:uppercase; }
      .bm-field .hint { font-size:11.5px; color: var(--text-muted); font-weight:400;
                        text-transform:none; letter-spacing:0; }
      .bm-input, .bm-select {
        width:100%; padding:10px 12px; border-radius:10px;
        border:1px solid var(--border); background: var(--bg-input);
        color: var(--text-primary); font:inherit; font-size:14px;
      }
      .bm-input:focus { outline:none; border-color: var(--accent); }
      .bm-row { display:flex; gap:10px; align-items:center; }
      .bm-check { display:flex; gap:9px; align-items:flex-start; font-size:13px;
                  color: var(--text-secondary); }
      .bm-check input { margin-top:2px; }

      .bm-kit { display:grid; grid-template-columns:52px 1fr auto; gap:14px;
                align-items:center; padding:14px; border:1px solid var(--border);
                border-radius:14px; background: var(--bg-card); }
      .bm-kit:hover { border-color: var(--border-hover); }
      .bm-kit img.bm-ico { width:52px; height:52px; border-radius:13px; }
      .bm-kit .nm { font-weight:650; font-size:14.5px; }
      .bm-kit .u { font-size:12.5px; color: var(--text-secondary);
                   overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
      .bm-kit .bm-mini { font-size:11.5px; color: var(--text-muted); margin-top:2px; }

      .bm-link { display:flex; gap:8px; align-items:center; margin-top:10px; }
      .bm-link input { flex:1; max-width:560px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
                       font-size:12px; padding:8px 10px; border-radius:9px;
                       border:1px dashed var(--border-hover); background: var(--bg-input);
                       color: var(--text-primary); min-width:0; }
      .bm-qr { width:150px; height:150px; border-radius:10px; background:#fff; padding:5px; }

      .bm-btn { display:inline-flex; align-items:center; gap:7px; padding:9px 14px;
                border-radius:10px; border:1px solid var(--border);
                background: var(--bg-input); color: var(--text-primary);
                font:inherit; font-size:13px; font-weight:600; cursor:pointer;
                text-decoration:none; white-space:nowrap; }
      .bm-btn:hover { border-color: var(--border-hover); background: var(--bg-card-hover); }
      .bm-btn.primary { background: var(--accent); border-color: var(--accent); color:#fff; }
      .bm-btn.primary:hover { background: var(--accent-light); }
      .bm-btn.danger { color: var(--red); border-color: rgba(239,68,68,.35); }
      .bm-btn.sm { padding:6px 10px; font-size:12px; }

      .bm-empty { text-align:center; padding:44px 20px; color: var(--text-secondary); }
      .bm-note { font-size:12.5px; color: var(--text-secondary); line-height:1.5;
                 background: var(--accent-dim); border:1px solid rgba(13,148,136,.25);
                 border-radius:12px; padding:12px 14px; margin-bottom:14px; }
      .bm-steps { font-size:12.5px; color: var(--text-secondary); line-height:1.6; }
      .bm-steps b { color: var(--text-primary); }
      .bm-toggle { display:none; }
      .bm-toggle.open { display:block; }
    `;
    document.head.appendChild(st);
  }

  root.innerHTML = `
    <div class="bm-head">
      <div>
        <h1>Home Screen Bookmarks</h1>
        <div class="bm-sub">Each kit is one shareable link that puts an icon on someone's phone — iPhone and Android.</div>
      </div>
      <div class="bm-actions">
        <button class="bm-btn" onclick="bmReload()">Refresh</button>
        <button class="bm-btn" onclick="bmRebuildAll(this)" title="Re-render every kit from the current page templates">Rebuild pages</button>
        <button class="bm-btn primary" onclick="bmToggleForm()">+ New kit</button>
      </div>
    </div>

    <div class="bm-card bm-toggle" id="bmForm">
      <div class="bm-grid bm-form-grid">
        <div class="bm-field" style="grid-column:1/-1">
          <label>Web address <span class="hint">Where the icon opens. https:// is optional.</span></label>
          <input class="bm-input" id="bmUrl" placeholder="example.com/appointments" autocapitalize="none">
        </div>
        <div class="bm-field">
          <label>Name <span class="hint">Shown under the icon.</span></label>
          <input class="bm-input" id="bmName" placeholder="My App" maxlength="40">
        </div>
        <div class="bm-field">
          <label>Short name <span class="hint">Android only, ~12 chars.</span></label>
          <input class="bm-input" id="bmShort" placeholder="MyApp" maxlength="16">
        </div>
        <div class="bm-field">
          <label>Icon <span class="hint">Square works best. Empty = letter tile.</span></label>
          <input class="bm-input" id="bmIcon" type="file" accept="image/*" style="padding:7px">
        </div>
        <div class="bm-field">
          <label>Background colour</label>
          <input class="bm-input" id="bmBg" type="color" value="#0B1030" style="height:40px;padding:4px">
        </div>
        <div class="bm-field">
          <label>Organisation <span class="hint">Optional, iOS profile only.</span></label>
          <input class="bm-input" id="bmOrg" placeholder="e.g. Arnow Solutions">
        </div>
        <div class="bm-field" style="justify-content:flex-end">
          <label class="bm-check">
            <input type="checkbox" id="bmBleed">
            <span>Icon is already a finished square tile — don't pad or round it.</span>
          </label>
        </div>
      </div>
      <div class="bm-row" style="margin-top:16px;justify-content:flex-end">
        <button class="bm-btn" onclick="bmToggleForm()">Cancel</button>
        <button class="bm-btn primary" id="bmCreateBtn" onclick="bmCreate()">Create kit</button>
      </div>
    </div>

    <div class="bm-note">
      <b>How it works:</b> the link is public and opens step-by-step instructions for the
      phone that visits it. <b>iPhone</b> gets Add-to-Home-Screen plus an optional one-tap
      profile; <b>Android</b> gets Chrome's real install prompt.
    </div>

    <div id="bmList"><div class="bm-empty">Loading…</div></div>
  `;

  await bmReload();
}

function bmToggleForm() {
  document.getElementById('bmForm').classList.toggle('open');
}

async function bmRebuildAll(btn) {
  if (!confirm('Re-render every kit from the current templates? Icons are untouched.')) return;
  const old = btn.textContent;
  btn.disabled = true; btn.textContent = 'Rebuilding…';
  try {
    const res = await fetch('/api/bookmarks/rebuild', { method: 'POST' });
    const d = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(d.detail || ('HTTP ' + res.status));
    showToast('Rebuilt ' + d.rebuilt + ' kit' + (d.rebuilt === 1 ? '' : 's'), 'success');
    await bmReload();
  } catch (e) {
    showToast(String(e.message || e), 'error');
  } finally {
    btn.disabled = false; btn.textContent = old;
  }
}

async function bmReload() {
  const box = document.getElementById('bmList');
  if (!box) return;
  try {
    const res = await fetch('/api/bookmarks/kits');
    if (!res.ok) throw new Error('HTTP ' + res.status);
    const kits = await res.json();
    if (!kits.length) {
      box.innerHTML = `<div class="bm-card bm-empty">
          <div style="font-size:15px;font-weight:600;color:var(--text-primary);margin-bottom:4px">No kits yet</div>
          <div style="font-size:13px">Create one — it takes about ten seconds.</div>
        </div>`;
      return;
    }
    box.innerHTML = kits.map(bmRow).join('');
  } catch (e) {
    box.innerHTML = `<div class="bm-card bm-empty">Could not load kits: ${String(e)}</div>`;
  }
}

function bmRow(k) {
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g,
    c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  return `
    <div class="bm-card" style="padding:16px">
      <div class="bm-kit" style="border:0;background:transparent;padding:0">
        <img class="bm-ico" src="/k/${k.slug}/icons/icon-192.png" alt="">
        <div style="min-width:0">
          <div class="nm">${esc(k.name)}</div>
          <div class="u">${esc(k.url.replace(/^https?:\/\//, ''))}</div>
          <div class="bm-mini">Created ${esc((k.created || '').slice(0, 10))}</div>
        </div>
        <div style="display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end">
          <a class="bm-btn sm" href="/k/${k.slug}/" target="_blank" rel="noopener">Open</a>
          <a class="bm-btn sm" href="/k/${k.slug}/webclip.mobileconfig">iOS profile</a>
          <button class="bm-btn sm" onclick="bmQr('${k.slug}')">QR</button>
          <button class="bm-btn sm danger" style="margin-left:6px" onclick="bmDelete('${k.slug}','${esc(k.name).replace(/'/g, '')}')">Delete</button>
        </div>
      </div>

      <div class="bm-link">
        <input id="bmLink-${k.slug}" value="${esc(k.share)}" readonly onclick="this.select()">
        <button class="bm-btn sm" onclick="bmCopy('${k.slug}', this)">Copy</button>
      </div>

      <div class="bm-toggle" id="bmQr-${k.slug}" style="margin-top:12px">
        <div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap">
          ${k.qr ? `<img class="bm-qr" src="${k.qr}" alt="QR">` : ''}
          <div class="bm-steps">
            <b>iPhone:</b> open in Safari → Share → Add to Home Screen, or tap the iOS profile above.<br>
            <b>Android:</b> open in Chrome → Install.<br>
            <span style="color:var(--text-muted)">Have them scan this code to open the right steps.</span>
          </div>
        </div>
      </div>
    </div>`;
}

function bmQr(slug) {
  document.getElementById('bmQr-' + slug).classList.toggle('open');
}

async function bmCopy(slug, btn) {
  const input = document.getElementById('bmLink-' + slug);
  try {
    await navigator.clipboard.writeText(input.value);
  } catch (e) {
    input.select();
    document.execCommand && document.execCommand('copy');
  }
  const old = btn.textContent;
  btn.textContent = 'Copied';
  setTimeout(() => { btn.textContent = old; }, 1500);
}

async function bmDelete(slug, name) {
  if (!confirm(`Delete "${name}"? The shared link stops working.`)) return;
  const res = await fetch('/api/bookmarks/kits/' + slug, { method: 'DELETE' });
  if (!res.ok) { showToast('Delete failed', 'error'); return; }
  showToast('Kit deleted', 'success');
  bmReload();
}

async function bmCreate() {
  const btn = document.getElementById('bmCreateBtn');
  const fd = new FormData();
  fd.append('url', document.getElementById('bmUrl').value.trim());
  fd.append('name', document.getElementById('bmName').value.trim());
  fd.append('short_name', document.getElementById('bmShort').value.trim());
  fd.append('org', document.getElementById('bmOrg').value.trim());
  fd.append('bg', document.getElementById('bmBg').value);
  if (document.getElementById('bmBleed').checked) fd.append('full_bleed', 'on');
  const icon = document.getElementById('bmIcon').files[0];
  if (icon) fd.append('icon', icon);

  if (!fd.get('url') || !fd.get('name')) {
    showToast('Web address and name are required', 'error');
    return;
  }

  btn.disabled = true;
  btn.textContent = 'Creating…';
  try {
    const res = await fetch('/api/bookmarks/create', { method: 'POST', body: fd });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data.detail || ('HTTP ' + res.status));
    showToast('Kit created', 'success');
    ['bmUrl', 'bmName', 'bmShort', 'bmOrg'].forEach(id => document.getElementById(id).value = '');
    document.getElementById('bmIcon').value = '';
    document.getElementById('bmForm').classList.remove('open');
    await bmReload();
    document.getElementById('bmQr-' + data.slug)?.classList.add('open');
  } catch (e) {
    showToast(String(e.message || e), 'error');
  } finally {
    btn.disabled = false;
    btn.textContent = 'Create kit';
  }
}

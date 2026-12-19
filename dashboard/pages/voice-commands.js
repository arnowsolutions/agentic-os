/* Montefiore Urology — Voice Command Catalog */
/* Live catalog read from the Unified Urology Data Assistant (/commands). */
/* Health badges also read the assistant's /health; system badges keep /api/status. */

const VC_ASSISTANT_BASE = 'https://data-assistant.srv1738752.hstgr.cloud';

function vcEsc(v) {
  return String(v == null ? '' : v)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}

async function renderVoiceCommands() {
  const content = document.getElementById('pageContent');
  content.innerHTML = `
    <style>
      .vc-header { margin-bottom: 20px; }
      .vc-header h1 { font-size: 1.6rem; font-weight: 700; margin: 0 0 4px; }
      .vc-header p { margin: 0; color: var(--text-muted); font-size: 13px; line-height: 1.55; }
      .vc-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 16px; margin-bottom: 20px; }
      .vc-card { background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; overflow: hidden; }
      .vc-card-header { padding: 14px 20px; font-weight: 600; font-size: 14px; border-bottom: 1px solid var(--border); display: flex; align-items: center; justify-content: space-between; gap: 8px; }
      .vc-card-count { font-size: 11px; font-weight: 500; color: var(--text-muted); }
      .vc-card-body { padding: 8px 20px 14px; }
      .vc-command { padding: 12px 0; border-bottom: 1px solid var(--border-dim); }
      .vc-command:last-child { border-bottom: none; }
      .vc-cmd-label { font-weight: 600; font-size: 13px; display: flex; align-items: center; gap: 8px; margin-bottom: 4px; }
      .vc-cmd-examples { font-size: 12px; color: var(--accent); margin-bottom: 4px; line-height: 1.5; }
      .vc-cmd-what { font-size: 11.5px; color: var(--text-muted); line-height: 1.5; }
      .vc-new { display: inline-flex; align-items: center; font-size: 9.5px; font-weight: 700; letter-spacing: .04em; padding: 2px 7px; border-radius: 10px; background: rgba(52,199,89,.15); color: #34c759; }
      .vc-badge { display: inline-flex; align-items: center; gap: 6px; padding: 6px 14px; border-radius: 20px; font-size: 12px; font-weight: 500; margin-bottom: 12px; }
      .vc-badge-green { background: rgba(52,199,89,.15); color: #34c759; }
      .vc-badge-blue { background: rgba(0,122,255,.15); color: #007aff; }
      .vc-badge-yellow { background: rgba(255,204,0,.15); color: #b8860b; }
      .vc-badge-red { background: rgba(255,59,48,.15); color: #ff3b30; }
      .vc-badge-gray { background: rgba(142,142,147,.15); color: #8e8e93; }
      .vc-health-row { display: inline-flex; align-items: center; gap: 8px; padding: 4px 0; font-size: 12px; margin-right: 14px; }
      .vc-health-dot { width: 8px; height: 8px; border-radius: 50%; display: inline-block; flex-shrink: 0; }
      .vc-health-dot.online { background: #34c759; }
      .vc-health-dot.offline { background: #ff3b30; }
      .vc-health-dot.warning { background: #ff9f0a; }
      .vc-health-dot.loading { background: #8e8e93; animation: vc-pulse 1s ease-in-out infinite; }
      @keyframes vc-pulse { 0%,100% { opacity: 0.4; } 50% { opacity: 1; } }
      .vc-empty { color: var(--text-muted); font-size: 13px; padding: 18px 4px; }
      .vc-note { font-size: 11.5px; color: var(--text-muted); line-height: 1.6; margin-top: 4px; }
    </style>

    <div class="vc-header">
      <h1>Voice Commands</h1>
      <p>Unified Urology Data Assistant — reach it from the Employee Call-Out Line with your assistant transfer code, then key in your EZ ID and PIN. After verification, say any command below. Identity digits are keypad-only, never spoken.</p>
    </div>

    <div id="vcHealthBadges" style="display:flex;flex-wrap:wrap;gap:10px;margin-bottom:4px">
      <div class="vc-badge vc-badge-gray">Loading assistant status...</div>
    </div>
    <div id="vcHealthDetails" style="display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px 4px;font-size:11px;color:var(--text-muted)"></div>

    <div id="vcCatalog"><div class="vc-empty">Loading command catalog...</div></div>
  `;

  loadVoiceHealth();
  loadVoiceCatalog();
}

/** Live command catalog from the assistant's public /commands route. */
async function loadVoiceCatalog() {
  const root = document.getElementById('vcCatalog');
  if (!root) return;
  try {
    const r = await fetch(VC_ASSISTANT_BASE + '/commands', { cache: 'no-store' });
    if (!r.ok) throw new Error('HTTP ' + r.status);
    const data = await r.json();
    const cmds = Array.isArray(data.commands) ? data.commands : [];
    if (!cmds.length) throw new Error('empty catalog');

    const groups = [];
    for (const c of cmds) {
      let g = groups.find(x => x.name === c.group);
      if (!g) { g = { name: c.group || 'Commands', items: [] }; groups.push(g); }
      g.items.push(c);
    }

    root.innerHTML = `
      <div style="margin-bottom:12px"><span class="vc-badge vc-badge-blue">${cmds.length} commands · live from assistant</span></div>
      <div class="vc-grid">
        ${groups.map(g => `
          <div class="vc-card">
            <div class="vc-card-header"><span>${vcEsc(g.name)}</span><span class="vc-card-count">${g.items.length}</span></div>
            <div class="vc-card-body">
              ${g.items.map(c => `
                <div class="vc-command">
                  <div class="vc-cmd-label">${vcEsc(c.label)}${c.is_new ? ' <span class="vc-new">NEW</span>' : ''}</div>
                  <div class="vc-cmd-examples">${(c.examples || []).map(e => `&ldquo;${vcEsc(e)}&rdquo;`).join(' · ')}</div>
                  <div class="vc-cmd-what">${vcEsc(c.description)}</div>
                </div>`).join('')}
            </div>
          </div>`).join('')}
      </div>
      <div class="vc-note">Commands reflect the assistant's allowlisted intent catalog; a request is checked against your access profile before any data is returned.</div>
    `;
  } catch (e) {
    root.innerHTML = `<div class="vc-card"><div class="vc-card-body"><div class="vc-empty">Could not load the command catalog from the assistant (${vcEsc(e.message)}). The assistant may be restarted or unreachable.</div></div></div>`;
  }
}

/** Assistant health + dashboard system status. */
async function loadVoiceHealth() {
  const badges = document.getElementById('vcHealthBadges');
  const details = document.getElementById('vcHealthDetails');
  if (!badges) return;

  const parts = [];
  try {
    const r = await fetch(VC_ASSISTANT_BASE + '/health', { cache: 'no-store' });
    if (!r.ok) throw new Error('HTTP ' + r.status);
    const h = await r.json();
    const on = h.enabled === true;
    parts.push(`<div class="vc-badge ${on ? 'vc-badge-green' : 'vc-badge-yellow'}">${on ? '✓' : '○'} Assistant: ${on ? 'enabled' : 'kill switch off'}</div>`);
    parts.push(`<div class="vc-badge vc-badge-blue">Phone + chat</div>`);
    parts.push(`<div class="vc-badge vc-badge-gray">TTS: ${vcEsc(h.tts || 'unknown')}</div>`);
    parts.push(`<div class="vc-badge vc-badge-gray">Mail: ${vcEsc(h.mail_mode || 'unknown')}</div>`);
    const ls = h.last_success ? `${String(h.last_success.intent || 'request')} · ${new Date(h.last_success.at).toLocaleString()}` : 'none yet';
    details.innerHTML = `<span class="vc-health-row"><span class="vc-health-dot ${h.checks && h.checks.db ? 'online' : 'offline'}"></span>DB ${h.checks && h.checks.db ? 'ok' : 'unreachable'}</span>` +
      `<span class="vc-health-row">Last success: ${vcEsc(ls)}</span>`;
  } catch (e) {
    parts.push(`<div class="vc-badge vc-badge-red">✕ Assistant unreachable</div>`);
    details.innerHTML = `<span class="vc-health-row" style="color:#ff3b30">${vcEsc(e.message)}</span>`;
  }
  badges.innerHTML = parts.join('');
}

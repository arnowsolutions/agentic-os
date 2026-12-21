#!/usr/bin/env python3
"""Seed the Sub-I / Medical Student onboarding packet on FormForge."""
import json, os, re, urllib.request, urllib.error, urllib.parse, uuid
from pathlib import Path

ENV = {}
for line in Path('/opt/formforge/.pdf-service.env').read_text().splitlines():
    if '=' in line and not line.lstrip().startswith('#'):
        k, v = line.split('=', 1)
        ENV[k.strip()] = v.strip()
SERVICE = ENV['SUPABASE_SERVICE_KEY']
ANON = ENV['SUPABASE_ANON_KEY']
REST = 'https://supabase.srv1738752.hstgr.cloud/rest/v1'
STORAGE = ENV.get('SUPABASE_STORAGE_URL', 'http://172.16.2.3:5000').rstrip('/')
OWNER = '284841b2-f2dd-4a38-a3a4-c5d2fb0d41b9'
RES_DIR = Path('/tmp/subi-resources')

def req(method, url, body=None, headers=None, raw=False):
    h = dict(headers or {})
    if raw:
        data = body
    else:
        data = json.dumps(body).encode() if body is not None else None
        h.setdefault('Content-Type', 'application/json')
    r = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            t = resp.read().decode()
            return resp.status, (json.loads(t) if t.strip() else {})
    except urllib.error.HTTPError as e:
        t = e.read().decode()
        try: parsed = json.loads(t)
        except Exception: parsed = t
        raise RuntimeError(f'{method} {url} -> {e.code}: {str(parsed)[:500]}')

SVC = {'apikey': SERVICE, 'Authorization': f'Bearer {SERVICE}', 'Prefer': 'return=representation'}

# 1) Rename, approve, and publish the three split access forms.
DOCS = [
    ('3f1aa401-2eb1-4098-bd39-b7fcbb035507', 'MIT System Access Form'),
    ('e37a750f-594e-4a3e-b327-89d926d3ae0b', 'Patient Information Confidentiality Agreement'),
    ('00d55212-7758-4123-a2b2-1cd9f35c390e', 'Scrub Access & ID Badge Form'),
]
for doc_id, title in DOCS:
    req('PATCH', f'{REST}/form_fields?document_id=eq.{doc_id}', {'review_status': 'approved'}, SVC)
    req('PATCH', f'{REST}/pdf_documents?id=eq.{doc_id}', {'original_filename': title, 'published': True}, SVC)
    print('published', doc_id, title)

# 2) Create (or find) the packet.
name = 'Sub-I & Medical Student Onboarding'
desc = ('Welcome to the Montefiore Urology Sub-Internship! Complete the required forms, '
        'upload your CV and photo ID, and review the welcome materials below. Everything is online — no email or printing needed.')
rows = req('GET', f'{REST}/form_packets?user_id=eq.{OWNER}&name=eq.{urllib.parse.quote(name)}&select=*', headers=SVC)[1]
if rows:
    packet = rows[0]
    req('PATCH', f'{REST}/form_packets?id=eq.{packet["id"]}', {'description': desc, 'status': 'active'}, SVC)
else:
    packet = req('POST', f'{REST}/form_packets', {'user_id': OWNER, 'name': name, 'description': desc}, SVC)[1][0]
pid = packet['id']
print('packet', pid, name)

# 3) Add the three forms in order.
for pos, (doc_id, title) in enumerate(DOCS):
    existing = req('GET', f'{REST}/form_packet_items?packet_id=eq.{pid}&document_id=eq.{doc_id}&select=id', headers=SVC)[1]
    if not existing:
        req('POST', f'{REST}/form_packet_items', {'packet_id': pid, 'document_id': doc_id, 'position': pos, 'required': True}, SVC)
print('forms added', len(DOCS))

# 4) Required upload slots.
SLOTS = [
    ('CV', 'Upload your current CV (PDF or DOCX).', True),
    ('Photo ID (front)', 'Front of your government-issued photo ID for scrub access.', True),
    ('Photo ID (back)', 'Back of your government-issued photo ID.', True),
]
for pos, (label, help_text, required) in enumerate(SLOTS):
    existing = req('GET', f'{REST}/form_packet_upload_slots?packet_id=eq.{pid}&label=eq.{urllib.parse.quote(label)}&select=id', headers=SVC)[1]
    if not existing:
        req('POST', f'{REST}/form_packet_upload_slots', {'packet_id': pid, 'label': label, 'description': help_text, 'required': required, 'position': pos}, SVC)
print('slots', len(SLOTS))

# 5) Reference documents.
RESOURCES = [
    ('Welcome Letter', '1._Welcome_Letter_Updated_2026.docx'),
    ('Meet the Residents', '2._Meet_The_Residents_Updated.docx'),
    ('Meet the Faculty', '3._Meet_the_Faculty_2026.docx'),
    ('Montefiore ID Badge Info', '5._Montefiore_ID_Badge_Info_-_Hours.pdf'),
    ('Parking Information', '6._Montefiore_Parking_Info_for_Sub-Interns.pdf'),
    ('Einstein Shuttle Schedule', '7._Montefiore_Einstein_Shuttle_Schedule_2024.pdf'),
    ('Sub-Intern Reading List', '8._Sub-Intern_Reading_Material_List.pdf'),
]
MIME = {'.pdf': 'application/pdf', '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        '.doc': 'application/msword', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg'}
for pos, (title, filename) in enumerate(RESOURCES):
    existing = req('GET', f'{REST}/form_packet_resources?packet_id=eq.{pid}&filename=eq.{urllib.parse.quote(filename)}&select=id', headers=SVC)[1]
    if existing:
        continue
    path = RES_DIR / filename
    data = path.read_bytes()
    ext = path.suffix.lower()
    safe = re.sub(r'[^A-Za-z0-9._-]+', '_', filename).lstrip('.')
    stored = f'{pid}/{uuid.uuid4().hex}-{safe}'
    req('POST', f'{STORAGE}/object/packet-resources/{urllib.parse.quote(stored, safe="/")}', data,
        {'apikey': SERVICE, 'Authorization': f'Bearer {SERVICE}', 'Content-Type': MIME.get(ext, 'application/octet-stream')}, raw=True)
    req('POST', f'{REST}/form_packet_resources', {
        'packet_id': pid, 'title': title, 'filename': filename, 'storage_path': stored,
        'mime_type': MIME.get(ext, 'application/octet-stream'), 'size_bytes': len(data), 'position': pos,
    }, SVC)
print('resources', len(RESOURCES))

print(json.dumps({'packetId': pid, 'owner': OWNER, 'adminUrl': 'https://forms.srv1738752.hstgr.cloud/?packets=1'}))

"""
Home Screen Bookmark kits — Agentic OS feature module.

Creates a shareable link that puts an icon on someone's iPhone or Android home
screen, optionally with a one-tap iOS profile. Two routers:

  api     /api/bookmarks/*   authenticated by the app's session middleware
  public  /k/<slug>/…        must be allowlisted in server.py — these are the
                             links handed to end users, so they cannot require a
                             login

Storage is a plain directory (kits/<slug>/) plus an index.json, resolved to the
first writable candidate — the personal box mounts /app/data read-write while the
rest of the container is read-only.
"""

import base64
import io
import json
import os
import re
import secrets
import shutil
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

from fastapi import APIRouter, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from PIL import Image, ImageDraw, ImageFont

from modules import bookmark_kit as kit

# ── storage ────────────────────────────────────────────────────────────────

_APP_DIR = Path(__file__).resolve().parent.parent


def _storage() -> Path:
    """First writable location. /app/data on the personal box, <app>/data on Monte."""
    for cand in (_APP_DIR / "data" / "bookmarks", Path("/app/data/bookmarks")):
        try:
            cand.mkdir(parents=True, exist_ok=True)
        except OSError:
            continue
        if os.access(cand, os.W_OK):
            return cand
    raise RuntimeError("no writable directory for bookmark kits")


STORAGE = _storage()
INDEX = STORAGE / "index.json"

MIME = {
    ".html": "text/html",
    ".mobileconfig": "application/x-apple-aspen-config",
    ".webmanifest": "application/manifest+json",
    ".js": "application/javascript",
    ".json": "application/json",
    ".css": "text/css",
    ".png": "image/png",
    ".svg": "image/svg+xml",
}

api = APIRouter(prefix="/api/bookmarks", tags=["bookmarks"])
public = APIRouter(tags=["bookmarks-public"])


# ── helpers ────────────────────────────────────────────────────────────────

def _read_index() -> list:
    try:
        return json.loads(INDEX.read_text())
    except Exception:
        return []


def _write_index(rows: list) -> None:
    tmp = INDEX.with_suffix(".tmp")
    tmp.write_text(json.dumps(rows, indent=2))
    tmp.replace(INDEX)


def _base_url(request: Request) -> str:
    host = request.headers.get("x-forwarded-host") or request.headers.get("host", "")
    proto = request.headers.get("x-forwarded-proto") or "https"
    return f"{proto}://{host}".rstrip("/")


def _slug(name: str) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:28] or "app"
    taken = {r["slug"] for r in _read_index()}
    for _ in range(50):
        s = f"{base}-{secrets.token_hex(2)}"
        if s not in taken and not (STORAGE / s).exists():
            return s
    raise HTTPException(500, "could not allocate a slug")


def _normalise_url(raw: str):
    raw = (raw or "").strip()
    if not raw:
        return None
    if not re.match(r"^https?://", raw, re.I):
        raw = "https://" + raw
    parts = urlsplit(raw)
    if not parts.netloc or "." not in parts.netloc:
        return None
    return raw


def _letter_tile(name: str, bg_hex: str, out_png: Path) -> None:
    """Fallback icon: first letter on a gradient tile."""
    bg = bg_hex.lstrip("#")
    top = tuple(int(bg[i:i + 2], 16) for i in (0, 2, 4))
    bottom = tuple(max(0, int(c * 0.78)) for c in top)
    size = 512
    img = Image.new("RGB", (size, size))
    draw = ImageDraw.Draw(img)
    for y in range(size):
        t = y / (size - 1)
        draw.line([(0, y), (size, y)],
                  fill=tuple(int(top[i] * (1 - t) + bottom[i] * t) for i in range(3)))

    letter = (name.strip()[:1] or "A").upper()
    # A slim container may have no system fonts at all: load_default() then
    # renders a ~10px bitmap glyph on a 512px canvas, i.e. an invisible letter.
    # load_default(size=) gives a scalable font on Pillow >= 10.1.
    font = None
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
                 "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
                 "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"):
        if Path(path).exists():
            font = ImageFont.truetype(path, int(size * 0.62))
            break
    if font is None:
        try:
            font = ImageFont.load_default(size=int(size * 0.62))
        except TypeError:          # Pillow < 10.1
            font = ImageFont.load_default()

    box = draw.textbbox((0, 0), letter, font=font)
    w, h = box[2] - box[0], box[3] - box[1]
    draw.text(((size - w) / 2 - box[0], (size - h) / 2 - box[1]), letter,
              font=font, fill=(255, 255, 255))
    img.save(out_png, "PNG")


def _qr_svg_data_uri(url: str) -> str:
    """Inline QR as a data URI, so the page needs no extra request or library."""
    import sys
    vendor = _APP_DIR / "vendor"
    if str(vendor) not in sys.path:
        sys.path.insert(0, str(vendor))
    import segno
    buf = io.BytesIO()
    segno.make(url, error="m").save(buf, kind="svg", scale=6, border=2,
                                    dark="#0b1030", light="#ffffff")
    return "data:image/svg+xml;base64," + base64.b64encode(buf.getvalue()).decode()


def _decorate(row: dict, request: Request) -> dict:
    share = f"{_base_url(request)}/k/{row['slug']}/"
    out = {**row, "share": share}
    try:
        out["qr"] = _qr_svg_data_uri(share)
    except Exception:
        out["qr"] = ""
    return out


def _icon_bg(icon_path: Path) -> str:
    """Recover the tile colour from the icon (kits made before meta kept it)."""
    try:
        im = Image.open(icon_path).convert("RGB")
        r, g, b = im.getpixel((2, 2))
        return "#%02X%02X%02X" % (r, g, b)
    except Exception:
        return "#0B1030"


def rebuild_kit(slug: str) -> bool:
    """Rewrite HTML/manifest/profile from stored meta, reusing the existing icons.

    Kits are static output: a template fix does not reach kits created earlier
    until this runs. Icons are left alone.
    """
    row = next((r for r in _read_index() if r["slug"] == slug), None)
    out = STORAGE / slug
    icon = out / "icons" / "webclip-icon.png"
    if not row or not icon.exists():
        return False
    name = row.get("name", slug)
    url = row.get("url", "")
    short = row.get("short_name") or name
    org = row.get("org", "")
    bg = row.get("bg") or _icon_bg(icon)
    kit.build_manifest(url, name, short, bg, bg, out, hosted=True)
    kit.build_webclip(url, name, org, icon, out, True)
    kit.build_pages(url, name, short, org, bg, bg, out, hosted=True)
    return True


# ── authenticated API ──────────────────────────────────────────────────────

@api.get("/kits")
async def list_kits(request: Request):
    return JSONResponse([_decorate(r, request) for r in _read_index()])


@api.post("/create")
async def create_kit(
    request: Request,
    url: str = Form(...),
    name: str = Form(...),
    short_name: str = Form(""),
    org: str = Form(""),
    bg: str = Form("#0B1030"),
    full_bleed: str = Form(""),
    icon: UploadFile | None = File(None),
):
    target = _normalise_url(url)
    if not target:
        raise HTTPException(400, "That doesn't look like a web address.")
    name = (name or "").strip()
    if not name:
        raise HTTPException(400, "Give the icon a name.")
    if not re.match(r"^#[0-9a-fA-F]{6}$", bg or ""):
        bg = "#0B1030"

    slug = _slug(name)
    out = STORAGE / slug
    out.mkdir(parents=True)

    src = out / "_source.png"
    try:
        if icon is not None and icon.filename:
            raw = await icon.read()
            im = Image.open(io.BytesIO(raw)).convert("RGBA")
            if im.width < 64 or im.height < 64:
                raise ValueError("too small")
            side = min(im.width, im.height)
            left, top = (im.width - side) // 2, (im.height - side) // 2
            im.crop((left, top, left + side, top + side)).save(src, "PNG")
        else:
            _letter_tile(name, bg, src)

        icons = kit.build_icons(src, out / "icons", bg, 0.62, bool(full_bleed))
        kit.build_manifest(target, name, short_name or name, bg, bg, out, hosted=True)
        kit.build_webclip(target, name, org, icons["webclip_icon"], out, True)
        kit.build_pages(target, name, short_name or name, org, bg, bg, out, hosted=True)
    except Exception as exc:
        shutil.rmtree(out, ignore_errors=True)
        raise HTTPException(500, f"Generation failed: {exc}")
    finally:
        src.unlink(missing_ok=True)

    row = {
        "slug": slug,
        "name": name,
        "url": target,
        "created": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        # kept so pages can be regenerated when a template changes
        "short_name": short_name or name,
        "org": org,
        "bg": bg,
        "full_bleed": bool(full_bleed),
        "created_by": getattr(getattr(request.state, "user", None), "get", lambda k, d=None: d)("email", ""),
    }
    rows = _read_index()
    rows.insert(0, row)
    _write_index(rows)
    return JSONResponse(_decorate(row, request))


@api.post("/rebuild")
async def rebuild_all():
    """Re-render every kit's pages from the current templates."""
    done = sum(1 for r in _read_index() if rebuild_kit(r["slug"]))
    return {"rebuilt": done}


@api.delete("/kits/{slug}")
async def delete_kit(slug: str):
    if not re.match(r"^[a-z0-9-]{1,64}$", slug):
        raise HTTPException(404)
    shutil.rmtree(STORAGE / slug, ignore_errors=True)
    _write_index([r for r in _read_index() if r["slug"] != slug])
    return {"ok": True}


@api.get("/health")
async def health():
    return {"ok": True, "kits": len(_read_index()), "storage": str(STORAGE)}


# ── public kit pages (no auth — allowlisted in server.py) ──────────────────

@public.get("/k/{slug}")
async def kit_root(slug: str):
    return RedirectResponse(f"/k/{slug}/", status_code=307)


@public.get("/k/{slug}/")
async def kit_index(slug: str):
    return await kit_file(slug, "index.html")


@public.get("/k/{slug}/launch")
async def kit_launch(slug: str):
    # Manifest start_url is "./launch" (Chrome requires same-origin) but the
    # built file is launch.html — serve it at the extensionless path.
    return await kit_file(slug, "launch.html")


@public.get("/k/{slug}/{filename:path}")
async def kit_file(slug: str, filename: str):
    if not re.match(r"^[a-z0-9-]{1,64}$", slug):
        raise HTTPException(404)
    folder = (STORAGE / slug).resolve()
    if not folder.is_dir():
        raise HTTPException(404)
    target = (folder / filename).resolve()
    if not str(target).startswith(str(folder)):
        raise HTTPException(403)
    if not target.is_file():
        raise HTTPException(404)

    ext = target.suffix.lower()
    resp = FileResponse(target, media_type=MIME.get(ext, "application/octet-stream"))
    if ext in (".html", ".mobileconfig"):
        resp.headers["Cache-Control"] = "no-store, max-age=0"
    if target.name == "sw.js":
        resp.headers["Cache-Control"] = "no-cache"
        resp.headers["Service-Worker-Allowed"] = f"/k/{slug}/"
    # No Content-Disposition on .mobileconfig: Safari keys the profile flow off
    # the MIME type, and attaching it turns the tap into a plain file download.
    return resp

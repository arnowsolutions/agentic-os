"""
Home Screen Bookmark — kit builder.

Vendored into Agentic OS so the dashboard can generate add-to-home-screen kits
without depending on the standalone tool at /workspace/home-screen-bookmark.
That tool remains the canonical source; keep the two in sync when changing
templates or icon geometry.

No CLI here — modules/bookmarks.py drives these functions per kit.
"""

#!/usr/bin/env python3
"""
build.py — Home Screen Bookmark Kit.

Give it a URL, a name and an icon. It emits a complete, deployable folder that
puts that link on an iPhone or Android home screen, with the right icon.

    python3 build.py --url https://app.example.com \
                     --name "My App" --org "Acme" \
                     --icon assets/icon-source.png

Output (dist/):
    index.html              <- the link you hand out (auto-detects the phone)
    ios.html                <- the iPhone path
    android.html            <- the Android path
    manifest.webmanifest    <- what makes Android's install prompt appear
    sw.js                   <- service worker (Android install requires one)
    webclip.mobileconfig    <- iOS web-clip profile: icon + link in one install
    icons/                  <- all generated PNGs

No external dependencies beyond Pillow + stdlib.
"""

import argparse
import base64
import json
import plistlib
import re
import shutil
import sys
import uuid
from pathlib import Path
from urllib.parse import urlsplit

from PIL import Image, ImageDraw

TEMPLATES = Path(__file__).resolve().parent / "bookmark_kit_templates"


# --------------------------------------------------------------------------
# icons
# --------------------------------------------------------------------------

def hex_rgb(h: str):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def gradient(size: int, top, bottom) -> Image.Image:
    """Vertical gradient, drawn 1px wide then stretched (fast, no banding tricks needed)."""
    strip = Image.new("RGB", (1, size))
    px = strip.load()
    for y in range(size):
        t = y / max(size - 1, 1)
        px[0, y] = tuple(int(top[i] * (1 - t) + bottom[i] * t) for i in range(3))
    return strip.resize((size, size), Image.BILINEAR).convert("RGBA")


def compose_icon(mark: Image.Image, size: int, bg_hex: str,
                 mark_ratio: float, rounded: bool, maskable: bool) -> Image.Image:
    """
    Build one canvas.

    rounded=True  -> app-store style rounded square with transparent corners (for `any` / iOS)
    maskable=True -> full-bleed square, mark shrunk into the safe zone (Android crops this)
    """
    bg_top = hex_rgb(bg_hex)
    # slightly darker bottom so the tile has depth instead of looking flat
    bg_bottom = tuple(max(0, int(c * 0.82)) for c in bg_top)

    canvas = gradient(size, bg_top, bg_bottom)

    if rounded and not maskable:
        # punch transparent rounded corners
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).rounded_rectangle(
            [0, 0, size - 1, size - 1], radius=int(size * 0.2237), fill=255
        )
        canvas.putalpha(mask)

    target = max(1, int(size * mark_ratio))
    m = mark.copy()
    m.thumbnail((target, target), Image.LANCZOS)
    canvas.alpha_composite(
        m, ((size - m.width) // 2, (size - m.height) // 2)
    )
    return canvas


def flatten(img: Image.Image, bg_hex: str) -> Image.Image:
    """iOS renders a transparent apple-touch-icon as a black tile. Flatten to RGB."""
    flat = Image.new("RGB", img.size, hex_rgb(bg_hex))
    flat.paste(img, (0, 0), img)
    return flat


def build_icons(src: Path, out: Path, bg_hex: str, mark_ratio: float,
                full_bleed: bool) -> dict:
    mark = Image.open(src).convert("RGBA")
    if not full_bleed:
        # trim dead transparent margin so the mark fills its box predictably
        bbox = mark.getbbox()
        if bbox:
            mark = mark.crop(bbox)

    out.mkdir(parents=True, exist_ok=True)
    rounded = not full_bleed
    ratio = 1.0 if full_bleed else mark_ratio
    mask_ratio = 1.0 if full_bleed else mark_ratio * 0.86  # tighter safe zone

    specs = [
        ("icon-192.png",          192, ratio,      rounded, False),
        ("icon-512.png",          512, ratio,      rounded, False),
        ("icon-maskable-192.png", 192, mask_ratio, False,   True),
        ("icon-maskable-512.png", 512, mask_ratio, False,   True),
        ("apple-touch-icon.png",  180, ratio,      False,   False),
        ("favicon-32.png",         32, ratio,      False,   False),
        ("webclip-icon.png",      180, ratio,      rounded, False),
    ]
    for fname, size, r, rnd, msk in specs:
        img = compose_icon(mark, size, bg_hex, r, rnd, msk)
        if fname in ("apple-touch-icon.png", "webclip-icon.png", "favicon-32.png"):
            img = flatten(img, bg_hex)  # no alpha on iOS icons
        img.save(out / fname, "PNG", optimize=True)

    return {"webclip_icon": out / "webclip-icon.png"}


# --------------------------------------------------------------------------
# iOS: web clip configuration profile
# --------------------------------------------------------------------------

def build_webclip(url: str, name: str, org: str, icon_png: Path,
                  out: Path, full_screen: bool) -> Path:
    """
    A .mobileconfig carrying a com.apple.webClip.managed payload. Installing it
    puts the icon and link on the Home Screen — the closest iOS gets to a real
    programmatic bookmark.
    """
    icon_b64 = base64.b64encode(icon_png.read_bytes()).decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "app"
    domain = re.sub(r"^https?://", "", url).split("/")[0] or "localhost"

    profile_id = f"com.homescreenbookmark.{slug}.profile"
    clip_id = f"com.homescreenbookmark.{slug}.webclip"

    payload = {
        "PayloadType": "Configuration",
        "PayloadVersion": 1,
        "PayloadIdentifier": profile_id,
        "PayloadUUID": str(uuid.uuid4()).upper(),
        "PayloadDisplayName": f"{name} Home Screen Icon",
        "PayloadDescription": f"Adds the {name} icon to your Home Screen.",
        "PayloadOrganization": org,
        "PayloadRemovalDisallowed": False,
        "PayloadContent": [
            {
                "PayloadType": "com.apple.webClip.managed",
                "PayloadVersion": 1,
                "PayloadIdentifier": clip_id,
                "PayloadUUID": str(uuid.uuid4()).upper(),
                "PayloadDisplayName": name,
                "PayloadDescription": f"Web clip for {url}",
                "PayloadOrganization": org,
                "Label": name,
                "URL": url,
                "Icon": icon_b64,          # raw PNG bytes, base64 — not a URL
                "IsRemovable": True,
                "Precomposed": True,       # do not let iOS gloss over our icon
                "FullScreen": bool(full_screen),
            }
        ],
    }

    target = out / "webclip.mobileconfig"
    target.write_bytes(plistlib.dumps(payload, fmt=plistlib.FMT_XML))
    return target


# --------------------------------------------------------------------------
# web bits
# --------------------------------------------------------------------------

def build_manifest(url: str, name: str, short_name: str, bg_hex: str,
                   theme_hex: str, out: Path, hosted: bool = False) -> Path:
    parts = urlsplit(url)
    origin = f"{parts.scheme}://{parts.netloc}"
    # Hosted mode: the kit lives on OUR origin and the target usually does not.
    # Chrome rejects a cross-origin start_url, so launch from a same-origin page
    # that forwards. Same-origin mode points straight at the target.
    manifest = {
        "name": name,
        "short_name": short_name,
        "description": f"{name} — added to your Home Screen.",
        "start_url": "./launch" if hosted else url,
        # Chrome requires start_url to sit inside scope, and both to share the
        # origin the manifest is served from.
        "scope": "./" if hosted else f"{origin}/",
        "id": "./" if hosted else url,
        "display": "standalone",
        "orientation": "portrait",
        "background_color": bg_hex,
        "theme_color": theme_hex,
        "icons": [
            {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
            {"src": "icons/icon-maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable"},
            {"src": "icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
        ],
    }
    target = out / "manifest.webmanifest"
    target.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return target


def build_pages(url: str, name: str, short_name: str, org: str, bg_hex: str,
                theme_hex: str, out: Path, hosted: bool = False) -> list:
    css = (TEMPLATES / "_style.css").read_text(encoding="utf-8")
    common = {
        "APP_NAME": name,
        "SHORT_NAME": short_name,
        "TARGET_URL": url,
        "ORG": org,
        "BG": bg_hex,
        "THEME": theme_hex,
        "CSS": css,
        "HOST": re.sub(r"^https?://", "", url).split("/")[0],
    }

    written = []
    for tpl in ("index.html", "ios.html", "android.html"):
        html = (TEMPLATES / tpl).read_text(encoding="utf-8")
        for key, val in common.items():
            html = html.replace("{{%s}}" % key, str(val))
        dest = out / tpl
        dest.write_text(html, encoding="utf-8")
        written.append(dest)

    if hosted:
        launch = (TEMPLATES / "launch.html").read_text(encoding="utf-8")
        for key, val in common.items():
            launch = launch.replace("{{%s}}" % key, str(val))
        (out / "launch.html").write_text(launch, encoding="utf-8")
        written.append(out / "launch.html")

    shutil.copyfile(TEMPLATES / "sw.js", out / "sw.js")
    written.append(out / "sw.js")
    return written



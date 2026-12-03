"""Local account store for the Agentic OS dashboard.

Replaces the department CRM identity model with a plain email/password store
suitable for a personal box (owner, family, clients). Accounts live in a JSON
file under the container's data volume; passwords are PBKDF2 hashes in the
same `pbkdf2:<algo>:<iters>:<salt>:<hex>` format the dashboard already uses.

No CRM contact file, no EZ ID, no directory lookups.
"""
from __future__ import annotations

import hashlib
import json
import os
import secrets
from pathlib import Path
from typing import Optional

STORE_PATH = Path(os.environ.get("LOCAL_USERS_PATH", "/app/data/local_users.json"))
ALGORITHM = "sha256"
ITERATIONS = 260_000


# ─── hashing ────────────────────────────────────────────────────────────────

def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(ALGORITHM, password.encode(), salt.encode(), ITERATIONS)
    return f"pbkdf2:{ALGORITHM}:{ITERATIONS}:{salt}:{digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    """Constant-time check against a pbkdf2 hash string."""
    try:
        scheme, algo, iters, salt, expected = stored.split(":")
    except ValueError:
        return False
    if scheme != "pbkdf2":
        return False
    try:
        computed = hashlib.pbkdf2_hmac(algo, password.encode(), salt.encode(), int(iters))
    except (ValueError, TypeError):
        return False
    return secrets.compare_digest(computed.hex(), expected)


# ─── store ──────────────────────────────────────────────────────────────────

def _load() -> dict:
    try:
        data = json.loads(STORE_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def _save(users: dict) -> None:
    STORE_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp = STORE_PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(users, indent=2), encoding="utf-8")
    os.replace(tmp, STORE_PATH)
    try:
        os.chmod(STORE_PATH, 0o600)
    except OSError:
        pass


def create_user(email: str, password: str, role: str = "owner") -> dict:
    email = email.strip().lower()
    if not email or "@" not in email:
        raise ValueError("a valid email is required")
    if len(password) < 8:
        raise ValueError("password must be at least 8 characters")

    users = _load()
    users[email] = {
        "user_id": users.get(email, {}).get("user_id") or f"local-{secrets.token_hex(6)}",
        "role": role,
        "status": "active",
        "password_hash": hash_password(password),
    }
    _save(users)
    return {"email": email, **{k: v for k, v in users[email].items() if k != "password_hash"}}


def verify(email: str, password: str) -> Optional[dict]:
    """Return the account record on success, None otherwise."""
    email = (email or "").strip().lower()
    users = _load()
    record = users.get(email)
    if not record or record.get("status") != "active":
        return None
    if not verify_password(password, record.get("password_hash", "")):
        return None
    return {"email": email, **{k: v for k, v in record.items() if k != "password_hash"}}


def list_users() -> list[dict]:
    return [
        {"email": e, "role": r.get("role"), "status": r.get("status")}
        for e, r in sorted(_load().items())
    ]


def bootstrap_from_env() -> Optional[str]:
    """Create the owner account from env on first start. Idempotent."""
    if _load():
        return None
    email = os.environ.get("AGENTIC_ADMIN_EMAIL", "").strip().lower()
    password = os.environ.get("AGENTIC_ADMIN_PASSWORD", "")
    if not email or not password:
        return None
    create_user(email, password, role="owner")
    return email


# ─── first-run seeding ──────────────────────────────────────────────────────
# Creates the owner account from AGENTIC_ADMIN_EMAIL / AGENTIC_ADMIN_PASSWORD
# when the store is empty. Failure here must never stop the app from booting.
try:
    _seeded = bootstrap_from_env()
    if _seeded:
        print(f"local_users: seeded owner account {_seeded}", flush=True)
except Exception as _exc:  # noqa: BLE001
    print(f"local_users: seeding skipped ({_exc})", flush=True)

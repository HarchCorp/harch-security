"""The platform key — the HMAC seal holder (ADR-C4).

Integrity, not identity: the key seals scope versions and attestations so
tampering is detectable. It is a per-installation random file (var/platform.key,
0600) overridable by HARCH_PLATFORM_KEY for tests and deployments. Honestly
not a legal signature — customer-held keys are cohort 01.
"""

from __future__ import annotations

import os
import secrets
from pathlib import Path

_DEFAULT_KEY_FILE = Path(__file__).resolve().parent.parent.parent / "var" / "platform.key"


def platform_key() -> bytes:
    env = os.environ.get("HARCH_PLATFORM_KEY")
    if env:
        return env.encode("utf-8")
    _DEFAULT_KEY_FILE.parent.mkdir(parents=True, exist_ok=True)
    if _DEFAULT_KEY_FILE.exists():
        return _DEFAULT_KEY_FILE.read_bytes().strip()
    key = secrets.token_hex(32)
    _DEFAULT_KEY_FILE.write_text(key)
    os.chmod(_DEFAULT_KEY_FILE, 0o600)
    return key.encode("utf-8")


KEY_ID = "harch-platform-key-1"  # stated in attestations so seals are traceable

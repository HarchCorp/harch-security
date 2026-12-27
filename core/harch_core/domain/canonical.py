"""Canonical serialization — the hash foundation of the whole core.

Every hash in the platform (scope_hash, evidence blob sha, journal hash,
chain entry hash, attestation integrity) is sha256 over a canonical JSON
encoding: sorted keys, no whitespace, UTF-8. One rule, everywhere — so
"the same bytes always hash the same" is a property of the platform, not
a convention each module re-invents.
"""

from __future__ import annotations

import hashlib
import hmac
import json
from typing import Any


def canonical_json(obj: Any) -> str:
    """Deterministic JSON: sorted keys, no spaces, preserved unicode."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha256_hex(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def canonical_sha256(obj: Any) -> str:
    return sha256_hex(canonical_json(obj))


def hmac_hex(key: bytes, text: str) -> str:
    return hmac.new(key, text.encode("utf-8"), hashlib.sha256).hexdigest()


GENESIS_HASH = "0" * 64  # the chain's first prev_hash — a fixed, public constant

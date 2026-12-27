"""Canonical serialization — the hash foundation: determinism, one rule."""

from __future__ import annotations

from harch_core.domain.canonical import (
    GENESIS_HASH, canonical_json, canonical_sha256, hmac_hex, sha256_hex,
)


def test_canonical_json_is_deterministic_regardless_of_key_order():
    a = canonical_json({"z": 1, "a": {"y": [3, 2], "x": 2}})
    b = canonical_json({"a": {"x": 2, "y": [3, 2]}, "z": 1})
    assert a == b


def test_canonical_json_compact_separators():
    # string VALUES keep their spaces; the separators are compact
    assert canonical_json({"a": 1}) == '{"a":1}'
    assert canonical_json({"b": "two words"}) == '{"b":"two words"}'
    assert canonical_json([1, 2]) == '[1,2]' 


def test_sha256_of_same_object_is_stable():
    obj = {"scope": ["target"], "rate": 60}
    assert canonical_sha256(obj) == canonical_sha256(obj)
    assert canonical_sha256(obj) == sha256_hex(canonical_json(obj))


def test_distinct_objects_hash_distinctly():
    assert canonical_sha256({"v": 1}) != canonical_sha256({"v": 2})


def test_hmac_is_keyed_and_reproducible():
    text = "the scope contract"
    a = hmac_hex(b"key-one", text)
    b = hmac_hex(b"key-one", text)
    c = hmac_hex(b"key-two", text)
    assert a == b and a != c


def test_genesis_is_sixty_four_zeros():
    assert GENESIS_HASH == "0" * 64

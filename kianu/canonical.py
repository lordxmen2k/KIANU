"""Canonical encoding.

Every signed and hashed object in the record is serialised one way: UTF-8 JSON
with sorted keys and no insignificant whitespace.  Two implementations that
disagree here disagree about signatures, so the rule is stated once, here.
"""
import hashlib
import json


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False).encode("utf-8")


def digest(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()

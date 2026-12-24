"""Entries: construction, sealing, and the rules a chain must satisfy.

An entry has eight fields.  Six are the record: the version, the chain it
belongs to, its position, the hash of the entry before it, its type, and the
agent it is about.  A seventh is the body.  The eighth is the seal.

    v     1
    chain the named record, "kianu-reference" for the demonstration
    seq   its position in the chain, from 0
    prev  the hash of the entry at seq - 1, sixty-four zeros at seq 0
    type  register | claim | rotate
    agent the identity the entry is about
    body  what the entry states
    sig   {key, alg, value}
    hash  sha256 of the entry without the hash field

A claim body is a full statement of the agent's claims, never a difference:
the view at a moment is then a reading of one entry, and a reader who wants a
difference can compute it from two.
"""
from .canonical import canonical, digest
from .keys import ALG, key_id, sign, verify

GENESIS = "0" * 64
VERSION = 1
TYPES = ("register", "claim", "rotate")


class RecordError(ValueError):
    pass


def unsigned(entry):
    return {k: v for k, v in entry.items() if k not in ("sig", "hash")}


def seal(entry, priv, pub_hex):
    entry = dict(entry)
    entry["sig"] = {"key": pub_hex, "alg": ALG,
                    "value": sign(priv, canonical(unsigned(entry)))}
    entry["hash"] = digest({**unsigned(entry), "sig": entry["sig"]})
    return entry


def entry_hash(entry):
    return digest({**unsigned(entry), "sig": entry["sig"]})


def body_register(pub_hex, commit_next):
    return {"key": pub_hex, "commit_next": commit_next}


def body_claim(skills, assignments, scope):
    return {"claims": {"skills": list(skills), "assignments": list(assignments),
                       "scope": list(scope)}}


def body_rotate(new_pub_hex, statement, statement_sig, commit_next):
    return {"key": new_pub_hex, "statement": statement,
            "statement_sig": statement_sig, "commit_next": commit_next}


def rotation_statement(agent_id, new_pub_hex):
    return {"agent": agent_id, "kind": "rotate", "key": new_pub_hex}


def statement_commit(statement, statement_sig):
    return digest({**statement, "sig": statement_sig})


def check_shape(entry):
    if set(entry) != {"v", "chain", "seq", "prev", "type", "agent", "body",
                      "sig", "hash"}:
        raise RecordError("entry has the wrong fields: %s" % sorted(entry))
    if entry["v"] != VERSION:
        raise RecordError("unknown version %r" % entry["v"])
    if entry["type"] not in TYPES:
        raise RecordError("unknown type %r" % entry["type"])
    if len(entry["prev"]) != 64:
        raise RecordError("prev is not a sha256 digest")
    if entry["sig"].get("alg") != ALG:
        raise RecordError("signature algorithm %r" % entry["sig"].get("alg"))
    if entry_hash(entry) != entry["hash"]:
        raise RecordError("entry hash does not match its contents")
    if not verify(entry["sig"]["key"], canonical(unsigned(entry)),
                  entry["sig"]["value"]):
        raise RecordError("signature does not verify")
    return True

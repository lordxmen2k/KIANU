"""The live check at the moment of an operation.

Four questions, asked of the record at the position the caller names, about
the operation in front of the verifier:

    key_current    is the signing key the current key of the agent?
    claim_current  does the agent's claim at that moment carry the action?
    grant_current  if the operation is delegated, does the delegator's claim
                   assign that action over that resource to this agent?
    in_scope       does the resource fall inside the scope the agent claims?

The check returns a verdict with one reason code for the first failure.  It
writes nothing: no receipt, no session, no state between calls.  Whether to
act on the verdict is the caller's decision, and the protocol has no
enforcement engine to make it for them.
"""
import fnmatch

from .canonical import canonical
from .keys import verify
from .record import RecordError
from .view import fold


class Operation(object):
    def __init__(self, actor, action, resource, key, signature, seq,
                 delegator=None):
        self.actor = actor
        self.action = action
        self.resource = resource
        self.key = key
        self.signature = signature
        self.seq = seq
        self.delegator = delegator

    def statement(self):
        return {"actor": self.actor, "action": self.action,
                "resource": self.resource, "delegator": self.delegator,
                "seq": self.seq}

    def signed_bytes(self):
        return canonical(self.statement())


def covers(pattern, value):
    return fnmatch.fnmatchcase(value, pattern)


def check(entries, operation):
    """Return {ok, checks, reason, detail} for one operation."""
    checks = {"key_current": False, "claim_current": False,
              "grant_current": False, "in_scope": False}
    try:
        actor = fold(entries, operation.actor, upto=operation.seq)
    except RecordError as exc:
        return {"ok": False, "checks": checks, "reason": "no_record",
                "detail": str(exc)}

    if operation.key != actor.key:
        return {"ok": False, "checks": checks, "reason": "key_superseded",
                "detail": "the signing key is not the key current at seq %d"
                          % operation.seq}
    if not verify(operation.key, operation.signed_bytes(), operation.signature):
        return {"ok": False, "checks": checks, "reason": "bad_signature",
                "detail": "the signature does not verify"}
    checks["key_current"] = True

    if operation.action not in actor.skills:
        return {"ok": False, "checks": checks, "reason": "claim_missing",
                "detail": "%s is not in the claim at seq %d"
                          % (operation.action, operation.seq)}
    checks["claim_current"] = True

    grant = None
    if operation.delegator is None:
        checks["grant_current"] = True
    else:
        try:
            delegator = fold(entries, operation.delegator, upto=operation.seq)
        except RecordError as exc:
            return {"ok": False, "checks": checks, "reason": "no_record",
                    "detail": str(exc)}
        for a in delegator.assignments:
            if (a.get("action") == operation.action
                    and a.get("to") == operation.actor
                    and covers(a.get("resource", ""), operation.resource)):
                grant = a
                break
        if grant is None:
            return {"ok": False, "checks": checks, "reason": "grant_missing",
                    "detail": "no current assignment of %s over %s to %s"
                              % (operation.action, operation.resource,
                                 operation.actor)}
        if not covers(grant.get("scope", "*"), operation.resource):
            return {"ok": False, "checks": checks,
                    "reason": "outside_grant_scope",
                    "detail": "the assignment is current but its scope does not cover %s"
                              % operation.resource}
        checks["grant_current"] = True

    if not any(covers(p, operation.resource) for p in actor.scope):
        return {"ok": False, "checks": checks, "reason": "outside_scope",
                "detail": "%s is outside the scope claimed at seq %d"
                          % (operation.resource, operation.seq)}
    checks["in_scope"] = True
    return {"ok": True, "checks": checks, "reason": None, "detail": None}

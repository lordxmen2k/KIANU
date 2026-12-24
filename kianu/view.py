"""The view at a moment, and the chain rule that makes it trustworthy.

A view is folded from the entries of one agent, in order, up to a position
named by the caller.  Nothing in a view is stored: every field is recomputed
from the entries, so the view at any past position is a deterministic reading
of the history that was there.

The chain rule is checked in the same walk.  At each entry the walk knows the
current key, so a claim signed by a superseded key, or a rotation that does
not match the commitment made by the key before it, fails here and not later.
"""
from .canonical import canonical
from .keys import key_id, verify
from .record import (GENESIS, RecordError, check_shape, entry_hash,
                     statement_commit)


class View(object):
    def __init__(self, agent, seq, key, skills, assignments, scope, commit_next,
                 live, entries):
        self.agent = agent
        self.seq = seq
        self.key = key
        self.skills = skills
        self.assignments = assignments
        self.scope = scope
        self.commit_next = commit_next
        self.live = live
        self.entries = entries

    def __repr__(self):
        return "<View %s seq=%d key=%s live=%s>" % (
            self.agent, self.seq, self.key[:12] + "...", self.live)


def _require(cond, message):
    if not cond:
        raise RecordError(message)


def fold(entries, agent, upto=None):
    """Read one agent's record up to and including position upto."""
    if upto is None:
        upto = len(entries) - 1
    _require(0 <= upto < len(entries), "position %r is outside the record" % upto)
    mine = []
    current = None          # the key that may sign next
    commit = None           # the commitment the current key made
    claims = {"skills": [], "assignments": [], "scope": []}
    for entry in entries[:upto + 1]:
        check_shape(entry)
        if entry["agent"] != agent:
            continue
        mine.append(entry)
        if entry["type"] == "register":
            _require(len(mine) == 1,
                     "register must be the agent's first entry")
            _require(entry["body"]["key"] == entry["sig"]["key"],
                     "register names the key that signed it")
            _require(key_id(entry["sig"]["key"]) == agent,
                     "the identity is not the hash of the key")
            current = entry["sig"]["key"]
            commit = entry["body"]["commit_next"]
        else:
            _require(current is not None, "an entry before the register")
            _require(entry["sig"]["key"] == current,
                     "seq %d is signed by a key that is not current" % entry["seq"])
            if entry["type"] == "claim":
                claims = entry["body"]["claims"]
            elif entry["type"] == "rotate":
                body = entry["body"]
                statement = body["statement"]
                _require(statement["agent"] == agent and statement["kind"] == "rotate",
                         "seq %d carries a statement for something else" % entry["seq"])
                _require(statement["key"] == body["key"],
                         "seq %d does not rotate to the committed key" % entry["seq"])
                _require(statement_commit(statement, body["statement_sig"]) == commit,
                         "seq %d does not match the commitment of the key before it"
                         % entry["seq"])
                _require(verify(current, canonical(statement), body["statement_sig"]),
                         "seq %d carries a statement that is not signed" % entry["seq"])
                current = body["key"]
                commit = body["commit_next"]
    _require(current is not None, "no register entry for %s" % agent)
    return View(agent, mine[-1]["seq"], current, claims["skills"],
                claims["assignments"], claims["scope"], commit, True, mine)


def verify_chain(entries):
    """Check the whole chain: hashes, positions, and every agent's own rules."""
    prev = GENESIS
    agents = []
    for i, entry in enumerate(entries):
        check_shape(entry)
        _require(entry["seq"] == i, "seq %d is at position %d" % (entry["seq"], i))
        _require(entry["prev"] == prev, "seq %d does not follow the entry before it" % i)
        prev = entry_hash(entry)
        if entry["agent"] not in agents:
            agents.append(entry["agent"])
    for agent in agents:
        fold(entries, agent)
    return True


def describe(view):
    return {
        "agent": view.agent,
        "seq": view.seq,
        "key": view.key,
        "key_id": key_id(view.key),
        "skills": sorted(view.skills),
        "assignments": view.assignments,
        "scope": sorted(view.scope),
        "commit_next": view.commit_next,
    }


def diff(before, after):
    """What changed between two views of the same agent."""
    out = {}
    for field in ("key", "skills", "assignments", "scope"):
        a = getattr(before, field)
        b = getattr(after, field)
        if isinstance(a, list):
            a = sorted(a)
            b = sorted(b)
        if a != b:
            out[field] = {"before": a, "after": b}
    return out

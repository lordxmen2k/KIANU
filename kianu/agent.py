"""An agent: its keys, its claims, and its pre-signed rotation.

At registration the agent creates the key it will rotate to next and signs a
statement naming it.  The hash of that signed statement is committed in the
entry.  When the agent rotates it publishes the statement, and the record
checks that what was published is exactly what was committed to, by the key
that was current when the commitment was made.  A thief holding the current
key cannot name a different successor: the commitment is already in the log.

What the scheme deliberately does not have is a recovery path.  If the key is
lost the pending successor is lost with it, and there is no entry that puts
the identity back.  That is the rule, not an omission.
"""
from .canonical import canonical
from .keys import key_id, new_keypair, private_hex, private_from_hex, \
    public_hex, sign
from .record import (GENESIS, VERSION, body_claim, body_register,
                     body_rotate, rotation_statement, seal, statement_commit)


class Agent(object):
    def __init__(self, label, chain="kianu-reference"):
        self.label = label
        self.chain = chain
        self.priv = new_keypair()
        self.pub = public_hex(self.priv)
        self.id = key_id(self.pub)
        self.claims = {"skills": [], "assignments": [], "scope": []}
        self._pending = None
        self._prepare_successor()

    def _prepare_successor(self, priv=None):
        priv = priv or self.priv
        nxt = new_keypair()
        st = rotation_statement(self.id, public_hex(nxt))
        sig = sign(priv, canonical(st))
        self._pending = {"next_priv": nxt, "statement": st, "sig": sig,
                         "commit": statement_commit(st, sig)}

    @property
    def commit_next(self):
        return self._pending["commit"]

    def _entry(self, entries, kind, body):
        return {"v": VERSION, "chain": self.chain, "seq": len(entries),
                "prev": entries[-1]["hash"] if entries else GENESIS,
                "type": kind, "agent": self.id, "body": body}

    def register(self, entries):
        entry = seal(self._entry(entries, "register",
                                 body_register(self.pub, self.commit_next)),
                     self.priv, self.pub)
        entries.append(entry)
        return entry

    def claim(self, entries, skills=None, assignments=None, scope=None):
        """File the agent's claims as a full statement, replacing the last."""
        if skills is not None:
            self.claims["skills"] = list(skills)
        if assignments is not None:
            self.claims["assignments"] = list(assignments)
        if scope is not None:
            self.claims["scope"] = list(scope)
        body = body_claim(self.claims["skills"], self.claims["assignments"],
                          self.claims["scope"])
        entry = seal(self._entry(entries, "claim", body), self.priv, self.pub)
        entries.append(entry)
        return entry

    def rotate(self, entries):
        pending = self._pending
        new_pub = public_hex(pending["next_priv"])
        nxt = new_keypair()
        st = rotation_statement(self.id, public_hex(nxt))
        sig = sign(pending["next_priv"], canonical(st))
        commit = statement_commit(st, sig)
        body = body_rotate(new_pub, pending["statement"], pending["sig"], commit)
        entry = seal(self._entry(entries, "rotate", body), self.priv, self.pub)
        entries.append(entry)
        self.priv = pending["next_priv"]
        self.pub = new_pub
        self._pending = {"next_priv": nxt, "statement": st, "sig": sig,
                         "commit": commit}
        return entry

    def to_dict(self):
        return {"label": self.label, "chain": self.chain, "id": self.id,
                "priv": private_hex(self.priv), "pub": self.pub,
                "claims": self.claims,
                "pending": {"next_priv": private_hex(self._pending["next_priv"]),
                            "statement": self._pending["statement"],
                            "sig": self._pending["sig"],
                            "commit": self._pending["commit"]}}

    @classmethod
    def from_dict(cls, data):
        agent = cls.__new__(cls)
        agent.label = data["label"]
        agent.chain = data.get("chain", "kianu-reference")
        agent.id = data["id"]
        agent.priv = private_from_hex(data["priv"])
        agent.pub = data["pub"]
        agent.claims = data["claims"]
        agent._pending = {"next_priv": private_from_hex(data["pending"]["next_priv"]),
                          "statement": data["pending"]["statement"],
                          "sig": data["pending"]["sig"],
                          "commit": data["pending"]["commit"]}
        return agent


def sign_operation(agent_id, priv, pub, action, resource, seq,
                   delegator=None):
    """Build and sign one operation.  The key passed in is the one that signs,
    so an old key can be made to try."""
    from .check import Operation
    op = Operation(agent_id, action, resource, pub, "", seq, delegator)
    op.signature = sign(priv, op.signed_bytes())
    return op

# ASAIOVP: Agent Securely Accessible Identity and Operational Verification Protocol

**Specification, version 1.0, 24 December 2026.**  KIANU is the project tag; ASAIOVP is the protocol.
This document is one of the two things the repository holds; the other is the book *KIANU: Agent
Identity Without a Central Authority*.

## 1. The five rules

1. **The key is the root.**  An agent generates its own key pair.  The identity is a hash of the
   public key.  There is no registrar who issues it and no sponsor who stands behind it.
   Delegation is optional and is a claim, not a precondition.
2. **The record is in clear on one named chain.**  The agent's record is written to one named
   append-only chain, in readable form.  Anyone may read it.  There are no private fields and no
   off-chain document the record depends on.
3. **Every change is an entry.**  A change to the key, the skills, the assignments or the scope is
   a new entry.  A claim is a full statement of the claims at that moment, never a difference, so
   the view of an agent at any position in the chain is a deterministic reading of its history.
4. **Rotation is pre-committed and there is no recovery.**  The agent signs a statement naming its
   successor key before it needs it, and commits the hash of that statement in its current entry.
   Rotation publishes the committed statement.  If the key is lost, the identity ends: no entry
   restores it, and no custodian can.
5. **Verification is a live check at the moment of an operation.**  A verifier asks four questions
   of the record at the position the operation is made under: is the key current, does the claim
   carry the action, does the grant assign it, does the resource fall inside the scope.  The check
   writes nothing.  There are no receipts of work done and no enforcement engine.

## 2. The entry

| field | meaning |
| --- | --- |
| `v` | version, 1 |
| `chain` | the named record, e.g. `kianu-reference` |
| `seq` | the position in the chain, from 0 |
| `prev` | the hash of the entry at `seq-1`, sixty-four zeros at position 0 |
| `type` | `register`, `claim` or `rotate` |
| `agent` | the identity the entry is about |
| `body` | what the entry states |
| `sig` | `{key, alg, value}`: the compressed public key, `secp256k1-sha256`, the signature |
| `hash` | sha256 of the entry without the `hash` field |

The canonical form is UTF-8 JSON with sorted keys and no insignificant whitespace.  A signature is
over the canonical bytes of the entry without `sig` and `hash`.

```
{ "v": 1, "chain": "kianu-reference", "seq": 0, "prev": "00..00",
  "type": "register", "agent": "ki1:...", "body": {...},
  "sig": {"key": "02..", "alg": "secp256k1-sha256", "value": "30.."},
  "hash": "3c.." }
```

### Bodies

- `register`: `{key, commit_next}`.  The first entry of the agent.  The signing key is the key named.
- `claim`: `{claims: {skills: [...], assignments: [...], scope: [...]}}`.  A full statement.
  An assignment reads `{action, to, resource, scope}`.
- `rotate`: `{key, statement, statement_sig, commit_next}`.  `statement` is
  `{agent, kind: "rotate", key}`, signed by the previous key with `statement_sig`.
  The hash of the signed statement must equal the `commit_next` of the key-bearing entry before it.

There is no other entry type.  In particular there is no type that restores a lost key.

## 3. The chain rule

An implementation verifies, walking from position 0: the hash of each entry; that `seq` is the
position and `prev` is the hash before it; and, per agent, that each entry is signed by the key
current at that point; that a `rotate` matches the commitment made by the key before it; and that
the agent identity is the hash of the key it registered.

## 4. The view

`view(agent, seq)` reads the agent's entries up to `seq` and returns the current key, the
skills, the assignments and the scope.  Nothing is stored: the view is recomputed from the
entries.  Two views at different positions can be compared, which is how a verifier sees that a
claim changed after an operation was made.

## 5. The live check

An operation is `{actor, action, resource, delegator?, seq}` with a signature by the actor's key.

| leg | question | reason code on failure |
| --- | --- | --- |
| key_current | is the signing key the key current at `seq`? | `key_superseded`, `bad_signature` |
| claim_current | does the actor's claim at `seq` carry the action? | `claim_missing` |
| grant_current | if delegated, does the delegator's claim at `seq` assign that action over that resource, inside the grant's scope, to this actor? | `grant_missing`, `outside_grant_scope` |
| in_scope | is the resource covered by the actor's own claimed scope? | `outside_scope` |

Both the grant's scope and the actor's own scope bind: the delegator may not widen what the actor
claims for itself, and the actor may not act outside what it says it does.

## 6. What this specification does not do

- It does not enforce anything.  It defines what a verifier computes, not what a party must do.
- It does not record that an operation happened.  A receipt, a nonce and a session are separate
  systems, and this protocol has none of them.
- It gives no recovery.  Loss of the key ends the identity by rule 4.  This is a choice with a
  cost stated in the book, not a gap waiting for a design.
- It says nothing about how a chain is chosen, paid for, or kept alive.  Rule 2 names one chain and
  the book discusses what naming a chain concedes.
- It does not decide which fields may lawfully be written in clear.  That is a legal question per
  jurisdiction and the book states it as one.

## 7. Conformance

An implementation conformance-tests against `kianu/canonical.py` (the canonical form),
`kianu/record.py` (the entry), `kianu/view.py` (the fold and the chain rule) and
`kianu/check.py` (the live check).  The test vectors are in `tests/test_kianu.py`, which
asserts what the record refuses as well as what it accepts.

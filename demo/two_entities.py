#!/usr/bin/env python3
"""The two-entity demonstration.

Two organisations, each with one agent.  The record is one append-only chain
of entries.  The demonstration walks seven steps and prints every verdict:

    1  two agents register, each with its own key and a pre-signed successor
    2  each agent files its first claim: a skill and a scope
    3  the first organisation assigns an action over one consignment to the
       second organisation's agent
    4  the second agent performs the delegated operation; the live check passes
    5  the second agent files a claim that adds a skill; a verifier reading
       the record at two positions sees the gain, and the operation at the
       earlier position is still read at the position it was made under
    6  the first organisation narrows its scope and the assignment, and the
       second narrows its own scope; the same operation now fails the check,
       once for the grant and once for the scope
    7  the first agent rotates; the superseded key fails, the new key passes

Then the record itself is attacked: an entry is altered in place, and a
claim is appended with the superseded key.
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kianu.agent import Agent, sign_operation          # noqa: E402
from kianu.check import check                          # noqa: E402
from kianu.record import (VERSION, RecordError, body_claim, seal)  # noqa: E402
from kianu.view import diff, fold, verify_chain         # noqa: E402

LINES = []


def emit(line=""):
    LINES.append(line)
    print(line)


def short(value, n=12):
    return value[:n] + "..." if len(value) > n else value


def check_line(tag, result):
    boxes = " ".join("%s=%s" % (k, "yes" if v else "no")
                     for k, v in result["checks"].items())
    verdict = "OK" if result["ok"] else result["reason"]
    emit("  %-4s %-13s %s" % (tag, verdict, boxes))
    if not result["ok"] and result.get("detail"):
        emit("       %s" % result["detail"])


def run(write=True):
    entries = []

    emit("KIANU reference implementation of ASAIOVP")
    emit("record: kianu-reference, one append-only chain, two agents")
    emit("")

    # ---- 1. two agents register -------------------------------------
    emit("1. two entities register an agent each")
    kestrel = Agent("kestrel-114")
    orinoco = Agent("orinoco-9")
    for agent in (kestrel, orinoco):
        e = agent.register(entries)
        emit("  seq %d  register  %-12s %s  key %s  commit %s"
             % (e["seq"], agent.label, short(agent.id), short(agent.pub, 16),
                short(agent.commit_next)))
        emit("          %s is %s" % (agent.label, agent.id))
    emit("")

    # ---- 2. first claims --------------------------------------------
    emit("2. each agent files its first claim")
    e = kestrel.claim(entries, skills=["freight.book"], assignments=[],
                      scope=["consignment/*"])
    emit("  seq %d  claim     kestrel-114  skills [freight.book]  scope [consignment/*]"
         % e["seq"])
    e = orinoco.claim(entries, skills=["customs.file"], assignments=[],
                      scope=["consignment/*"])
    emit("  seq %d  claim     orinoco-9    skills [customs.file]  scope [consignment/*]"
         % e["seq"])
    emit("")

    # ---- 3. delegation ----------------------------------------------
    emit("3. kestrel-114 assigns one action over one consignment to orinoco-9")
    assignment = {"action": "customs.file", "to": orinoco.id,
                  "resource": "consignment/C-4417", "scope": "consignment/*"}
    e = kestrel.claim(entries, assignments=[assignment])
    emit("  seq %d  claim     kestrel-114  assignments +customs.file -> %s over consignment/C-4417"
         % (e["seq"], short(orinoco.id)))
    at_operation = len(entries) - 1
    emit("  the record stands at seq %d; the operation will be read at that position"
         % at_operation)
    emit("")

    # ---- 4. the delegated operation ----------------------------------
    emit("4. orinoco-9 performs the delegated operation")
    op1 = sign_operation(orinoco.id, orinoco.priv, orinoco.pub, "customs.file",
                         "consignment/C-4417", at_operation,
                         delegator=kestrel.id)
    r1 = check(entries, op1)
    check_line("op1", r1)
    emit("       actor orinoco-9, delegator kestrel-114, seq %d" % at_operation)
    emit("")

    # ---- 5. an agent gains a skill -----------------------------------
    emit("5. orinoco-9 files a claim adding a skill")
    before = fold(entries, orinoco.id)
    e = orinoco.claim(entries, skills=["customs.file", "customs.brokerage"])
    after = fold(entries, orinoco.id)
    change = diff(before, after)
    emit("  seq %d  claim     orinoco-9    skills [customs.file, customs.brokerage]"
         % e["seq"])
    emit("  a verifier reading the record at seq %d and at seq %d sees: %s"
         % (before.seq, after.seq, json.dumps(change, sort_keys=True)))
    r1_again = check(entries, op1)
    emit("  op1 is unchanged: read at seq %d it still %s"
         % (at_operation, "passes" if r1_again["ok"] else "fails"))
    emit("")

    # ---- 6a. the delegator narrows -----------------------------------
    emit("6. two narrowings")
    emit("   a. kestrel-114 narrows its scope and the assignment")
    e = kestrel.claim(entries, scope=["consignment/bookings/*"],
                      assignments=[{"action": "customs.file", "to": orinoco.id,
                                    "resource": "consignment/bookings/C-4417",
                                    "scope": "consignment/*"}])
    emit("  seq %d  claim     kestrel-114  scope [consignment/bookings/*]" % e["seq"])
    emit("          assignment narrowed to consignment/bookings/C-4417")
    now = len(entries) - 1
    op2 = sign_operation(orinoco.id, orinoco.priv, orinoco.pub, "customs.file",
                         "consignment/C-4417", now, delegator=kestrel.id)
    r2 = check(entries, op2)
    check_line("op2", r2)
    emit("")

    # ---- 6b. the actor narrows its own claim -------------------------
    emit("   b. orinoco-9 narrows the scope in its own claim")
    e = orinoco.claim(entries, scope=["entry/*"])
    emit("  seq %d  claim     orinoco-9    scope [entry/*]" % e["seq"])
    now = len(entries) - 1
    op3 = sign_operation(orinoco.id, orinoco.priv, orinoco.pub, "customs.file",
                         "consignment/bookings/C-4417", now, delegator=kestrel.id)
    r3 = check(entries, op3)
    check_line("op3", r3)
    emit("       the grant is in the record and current; the agent's own claim no")
    emit("       longer covers the resource, so the operation is refused at that leg")
    emit("")

    # ---- 7. rotation --------------------------------------------------
    emit("7. kestrel-114 rotates to its pre-committed key")
    old_priv, old_pub = kestrel.priv, kestrel.pub
    e = kestrel.rotate(entries)
    emit("  seq %d  rotate    kestrel-114  new key %s" % (e["seq"], short(kestrel.pub, 16)))
    emit("          the successor statement was signed before it was needed and its")
    emit("          commitment was carried in seq 0; the hash matches the entry")
    now = len(entries) - 1
    op4 = sign_operation(kestrel.id, old_priv, old_pub, "freight.book",
                         "consignment/bookings/B-77", now)
    r4 = check(entries, op4)
    emit("  the key before the rotation tries to act at seq %d:" % now)
    check_line("old", r4)
    op5 = sign_operation(kestrel.id, kestrel.priv, kestrel.pub, "freight.book",
                         "consignment/bookings/B-77", now)
    r5 = check(entries, op5)
    emit("  the key current after the rotation acts at seq %d:" % now)
    check_line("new", r5)
    emit("")

    # ---- the record is attacked --------------------------------------
    emit("8. the record is attacked")
    emit("  verify the chain as it stands: %s" % verify_chain(entries))
    altered = json.loads(json.dumps(entries))
    altered[5]["body"]["claims"]["skills"].append("customs.seal")
    try:
        verify_chain(altered)
        emit("  an altered entry was accepted (this would be a defect)")
    except RecordError as exc:
        emit("  an entry altered in place is refused: %s" % exc)

    claim = {"v": VERSION, "chain": "kianu-reference", "seq": len(entries),
             "prev": entries[-1]["hash"], "type": "claim", "agent": kestrel.id,
             "body": body_claim(["freight.book", "customs.file"],
                                kestrel.claims["assignments"],
                                kestrel.claims["scope"])}
    forged = seal(claim, old_priv, old_pub)
    appended = entries + [forged]
    try:
        verify_chain(appended)
        emit("  a claim signed by the superseded key was accepted (this would be a defect)")
    except RecordError as exc:
        emit("  a claim appended with the key the rotation superseded is refused: %s"
             % exc)
    emit("")

    emit("summary")
    emit("  op1  delegated operation, at its own position       %s"
         % ("pass" if r1["ok"] else r1["reason"]))
    emit("  op2  the same operation, grant withdrawn            %s" % r2["reason"])
    emit("  op3  an operation inside the grant, outside scope   %s" % r3["reason"])
    emit("  op4  an operation signed by the superseded key      %s" % r4["reason"])
    emit("  op5  an operation signed by the current key         %s"
         % ("pass" if r5["ok"] else r5["reason"]))
    emit("  entries in the record: %d" % len(entries))
    emit("  chain verifies: %s" % verify_chain(entries))

    if write:
        out = pathlib.Path(__file__).resolve().parent / "transcript.txt"
        out.write_text("\n".join(LINES) + "\n", encoding="utf-8")
        entries_path = pathlib.Path(__file__).resolve().parent / "log.jsonl"
        entries_path.write_text("\n".join(json.dumps(e) for e in entries) + "\n",
                                encoding="utf-8")
    return entries


if __name__ == "__main__":
    run()

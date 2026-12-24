"""Tests for the KIANU reference implementation.

The tests are written in two directions.  Half assert what the record accepts.
The other half assert what it refuses: a rotation to a key that was never
committed, a claim signed by a key the rotation superseded, an entry altered in
place, an operation outside the grant, an operation outside the claim.  A test
suite that only shows the happy path cannot tell a rule from an accident.
"""
import copy
import json
import sys
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kianu.agent import Agent, sign_operation               # noqa: E402
from kianu.canonical import canonical, digest               # noqa: E402
from kianu.check import Operation, check, covers             # noqa: E402
from kianu.keys import (key_id, new_keypair, private_hex, private_from_hex,  # noqa: E402
                        public_hex, sign, verify)
from kianu.record import (GENESIS, VERSION, RecordError, body_claim,  # noqa: E402
                          body_rotate, check_shape, entry_hash,
                          rotation_statement, seal, statement_commit)
from kianu.view import diff, fold, verify_chain              # noqa: E402


# ---- keys and the canonical form ---------------------------------------

def test_key_id_is_the_hash_of_the_key():
    priv = new_keypair()
    pub = public_hex(priv)
    assert key_id(pub) == "ki1:" + __import__("hashlib").sha256(
        bytes.fromhex(pub)).hexdigest()[:40]


def test_signature_verifies_and_a_changed_message_does_not():
    priv = new_keypair()
    pub = public_hex(priv)
    sig = sign(priv, b"the record")
    assert verify(pub, b"the record", sig)
    assert not verify(pub, b"the record ", sig)


def test_canonical_form_does_not_depend_on_key_order():
    a = {"b": 1, "a": {"z": 2, "y": 3}}
    b = {"a": {"y": 3, "z": 2}, "b": 1}
    assert canonical(a) == canonical(b)
    assert digest(a) == digest(b)


def test_private_key_round_trips():
    priv = new_keypair()
    assert private_hex(private_from_hex(private_hex(priv))) == private_hex(priv)


# ---- the entry ---------------------------------------------------------

def chain_with_one_agent():
    entries = []
    agent = Agent("kestrel-114")
    agent.register(entries)
    return entries, agent


def test_a_sealed_entry_has_the_eight_fields_and_a_hash_that_matches():
    entries, agent = chain_with_one_agent()
    e = entries[0]
    assert set(e) == {"v", "chain", "seq", "prev", "type", "agent", "body",
                      "sig", "hash"}
    assert e["seq"] == 0 and e["prev"] == GENESIS
    assert entry_hash(e) == e["hash"]
    assert check_shape(e)


def test_an_entry_altered_in_place_is_refused():
    entries, _ = chain_with_one_agent()
    altered = copy.deepcopy(entries)
    altered[0]["body"]["key"] = public_hex(new_keypair())
    with pytest.raises(RecordError) as exc:
        verify_chain(altered)
    assert "does not match its contents" in str(exc.value)


def test_a_second_entry_that_does_not_point_at_the_first_is_refused():
    entries, agent = chain_with_one_agent()
    agent.claim(entries, skills=["freight.book"])
    tampered = copy.deepcopy(entries)
    tampered[1]["prev"] = GENESIS
    with pytest.raises(RecordError):
        verify_chain(tampered)


def test_a_seq_that_does_not_match_its_position_is_refused():
    entries, agent = chain_with_one_agent()
    agent.claim(entries, skills=["freight.book"])
    tampered = copy.deepcopy(entries)
    tampered[1]["seq"] = 5
    with pytest.raises(RecordError):
        verify_chain(tampered)


# ---- registration and claims -------------------------------------------

def test_an_agent_is_the_hash_of_its_own_key():
    entries, agent = chain_with_one_agent()
    view = fold(entries, agent.id)
    assert view.key == agent.pub
    assert key_id(view.key) == agent.id


def test_a_claim_is_a_full_statement_not_a_difference():
    entries, agent = chain_with_one_agent()
    agent.claim(entries, skills=["freight.book"], scope=["consignment/*"])
    agent.claim(entries, skills=["customs.file"])
    view = fold(entries, agent.id)
    assert view.skills == ["customs.file"]
    assert view.scope == ["consignment/*"]


def test_the_view_at_a_past_position_is_the_view_that_was_there():
    entries, agent = chain_with_one_agent()
    agent.claim(entries, skills=["freight.book"])
    at_first = len(entries) - 1
    agent.claim(entries, skills=["customs.file"])
    assert fold(entries, agent.id, upto=at_first).skills == ["freight.book"]
    assert fold(entries, agent.id).skills == ["customs.file"]


def test_a_claim_signed_by_a_plain_unknown_key_is_refused():
    entries, agent = chain_with_one_agent()
    rogue = new_keypair()
    e = {"v": VERSION, "chain": "kianu-reference", "seq": len(entries),
         "prev": entries[-1]["hash"], "type": "claim", "agent": agent.id,
         "body": body_claim(["customs.file"], [], [])}
    entries.append(seal(e, rogue, public_hex(rogue)))
    with pytest.raises(RecordError) as exc:
        verify_chain(entries)
    assert "not current" in str(exc.value)


# ---- rotation and the commitment ---------------------------------------

def test_rotation_to_the_committed_key_is_accepted():
    entries, agent = chain_with_one_agent()
    first = agent.pub
    agent.rotate(entries)
    view = fold(entries, agent.id)
    assert view.key != first and view.key == agent.pub


def test_rotation_to_a_key_that_was_never_committed_is_refused():
    entries, agent = chain_with_one_agent()
    other = new_keypair()
    st = rotation_statement(agent.id, public_hex(other))
    sig = sign(agent.priv, canonical(st))
    e = {"v": VERSION, "chain": "kianu-reference", "seq": len(entries),
         "prev": entries[-1]["hash"], "type": "rotate", "agent": agent.id,
         "body": body_rotate(public_hex(other), st, sig, "0" * 64)}
    entries.append(seal(e, agent.priv, agent.pub))
    with pytest.raises(RecordError) as exc:
        verify_chain(entries)
    assert "commitment" in str(exc.value)


def test_a_rotation_statement_that_is_not_signed_is_refused():
    entries, agent = chain_with_one_agent()
    nxt = new_keypair()
    st = rotation_statement(agent.id, public_hex(nxt))
    e = {"v": VERSION, "chain": "kianu-reference", "seq": len(entries),
         "prev": entries[-1]["hash"], "type": "rotate", "agent": agent.id,
         "body": body_rotate(public_hex(nxt), st, sign(new_keypair(), canonical(st)),
                             "0" * 64)}
    entries.append(seal(e, agent.priv, agent.pub))
    with pytest.raises(RecordError):
        verify_chain(entries)


def test_a_claim_signed_by_the_superseded_key_is_refused():
    entries, agent = chain_with_one_agent()
    old_priv, old_pub = agent.priv, agent.pub
    agent.rotate(entries)
    e = {"v": VERSION, "chain": "kianu-reference", "seq": len(entries),
         "prev": entries[-1]["hash"], "type": "claim", "agent": agent.id,
         "body": body_claim(["freight.book"], [], [])}
    entries.append(seal(e, old_priv, old_pub))
    with pytest.raises(RecordError) as exc:
        verify_chain(entries)
    assert "not current" in str(exc.value)


def test_there_is_no_entry_type_that_restores_a_lost_key():
    entries, agent = chain_with_one_agent()
    e = {"v": VERSION, "chain": "kianu-reference", "seq": len(entries),
         "prev": entries[-1]["hash"], "type": "recover", "agent": agent.id,
         "body": {"key": public_hex(new_keypair())}}
    entries.append(seal(e, agent.priv, agent.pub))
    with pytest.raises(RecordError, match="unknown type"):
        verify_chain(entries)
    assert check_shape(entries[0])  # the register the entry was added to is intact


# ---- the live check ----------------------------------------------------

def two_agents():
    entries = []
    a = Agent("kestrel-114")
    b = Agent("orinoco-9")
    a.register(entries)
    b.register(entries)
    a.claim(entries, skills=["freight.book"], scope=["consignment/*"])
    b.claim(entries, skills=["customs.file"], scope=["consignment/*"])
    a.claim(entries, assignments=[{"action": "customs.file", "to": b.id,
                                   "resource": "consignment/C-4417",
                                   "scope": "consignment/*"}])
    return entries, a, b


def test_the_delegated_operation_passes_all_four_legs():
    entries, a, b = two_agents()
    at = len(entries) - 1
    op = sign_operation(b.id, b.priv, b.pub, "customs.file",
                        "consignment/C-4417", at, delegator=a.id)
    r = check(entries, op)
    assert r["ok"] and all(r["checks"].values())


def test_an_action_outside_the_claim_is_refused():
    entries, a, b = two_agents()
    at = len(entries) - 1
    op = sign_operation(b.id, b.priv, b.pub, "customs.seal",
                        "consignment/C-4417", at, delegator=a.id)
    assert check(entries, op)["reason"] == "claim_missing"


def test_an_operation_outside_the_grant_is_refused():
    entries, a, b = two_agents()
    a.claim(entries, assignments=[])
    at = len(entries) - 1
    op = sign_operation(b.id, b.priv, b.pub, "customs.file",
                        "consignment/C-4417", at, delegator=a.id)
    assert check(entries, op)["reason"] == "grant_missing"


def test_an_operation_inside_the_grant_and_outside_the_scope_is_refused():
    entries, a, b = two_agents()
    b.claim(entries, scope=["entry/*"])
    at = len(entries) - 1
    op = sign_operation(b.id, b.priv, b.pub, "customs.file",
                        "consignment/C-4417", at, delegator=a.id)
    r = check(entries, op)
    assert r["reason"] == "outside_scope" and r["checks"]["grant_current"]


def test_the_superseded_key_is_refused_by_the_check():
    entries, a, b = two_agents()
    old_priv, old_pub = a.priv, a.pub
    a.rotate(entries)
    at = len(entries) - 1
    op = sign_operation(a.id, old_priv, old_pub, "freight.book",
                        "consignment/B-1", at)
    assert check(entries, op)["reason"] == "key_superseded"


def test_the_current_key_passes_after_a_rotation():
    entries, a, b = two_agents()
    a.rotate(entries)
    at = len(entries) - 1
    op = sign_operation(a.id, a.priv, a.pub, "freight.book",
                        "consignment/B-1", at)
    assert check(entries, op)["ok"]


def test_the_check_reads_the_record_at_the_position_it_is_given():
    entries, a, b = two_agents()
    at = len(entries) - 1
    op = sign_operation(b.id, b.priv, b.pub, "customs.file",
                        "consignment/C-4417", at, delegator=a.id)
    a.claim(entries, assignments=[])
    assert check(entries, op)["ok"]
    later = len(entries) - 1
    op_later = sign_operation(b.id, b.priv, b.pub, "customs.file",
                              "consignment/C-4417", later, delegator=a.id)
    assert check(entries, op_later)["reason"] == "grant_missing"


def test_an_operation_signed_by_a_key_the_agent_never_had_is_refused():
    entries, a, b = two_agents()
    at = len(entries) - 1
    rogue = new_keypair()
    op = sign_operation(b.id, rogue, public_hex(rogue), "customs.file",
                        "consignment/C-4417", at, delegator=a.id)
    assert check(entries, op)["reason"] == "key_superseded"


def test_a_tampered_signature_is_refused():
    entries, a, b = two_agents()
    at = len(entries) - 1
    op = sign_operation(b.id, b.priv, b.pub, "customs.file",
                        "consignment/C-4417", at, delegator=a.id)
    op.signature = "00" * 64
    assert check(entries, op)["reason"] == "bad_signature"


def test_covers_matches_only_what_the_pattern_names():
    assert covers("consignment/*", "consignment/C-4417")
    assert not covers("consignment/bookings/*", "consignment/C-4417")
    assert covers("consignment/C-4417", "consignment/C-4417")


# ---- the fold and the difference ---------------------------------------

def test_the_difference_between_two_views_names_what_changed():
    entries, a, b = two_agents()
    before = fold(entries, b.id)
    b.claim(entries, skills=["customs.file", "customs.brokerage"])
    after = fold(entries, b.id)
    d = diff(before, after)
    assert list(d) == ["skills"]
    assert d["skills"]["after"] == ["customs.brokerage", "customs.file"]


def test_a_position_outside_the_record_is_refused():
    entries, a, b = two_agents()
    with pytest.raises(RecordError):
        fold(entries, a.id, upto=len(entries))


def test_the_whole_demonstration_verifies_and_reports_five_verdicts():
    sys.path.insert(0, str(ROOT / "demo"))
    import two_entities
    entries = two_entities.run(write=False)
    assert verify_chain(entries)
    text = "\n".join(two_entities.LINES)
    assert "op1  OK" in text
    assert "op2  grant_missing" in text
    assert "op3  outside_scope" in text
    assert "old  key_superseded" in text
    assert "new  OK" in text
    assert len(entries) == 9

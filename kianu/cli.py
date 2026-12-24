"""The command line.

A state directory holds the record (log.jsonl) and the agents' key files
(agents/<label>.json).  The command line is a thin shell over the library:
every command is one of the operations the specification names, and nothing
here can write an entry the library would refuse.
"""
import argparse
import json
import os
import pathlib
import sys

from .agent import Agent, sign_operation
from .check import check as check_operation
from .view import describe, fold, verify_chain
from .record import RecordError

DEFAULT_DIR = ".kianu"


def _dir(args):
    return pathlib.Path(args.dir)


def _log_path(args):
    return _dir(args) / "log.jsonl"


def read_log(path):
    path = pathlib.Path(path)
    if not path.exists():
        return []
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            entries.append(json.loads(line))
    return entries


def write_log(path, entries):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(json.dumps(e) for e in entries) + "\n",
                    encoding="utf-8")


def _agent_path(args, label):
    return _dir(args) / "agents" / ("%s.json" % label)


def load_agent(args, label):
    path = _agent_path(args, label)
    if not path.exists():
        raise SystemExit("no agent %r in %s" % (label, args.dir))
    return Agent.from_dict(json.loads(path.read_text(encoding="utf-8")))


def save_agent(args, agent):
    path = _agent_path(args, agent.label)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(agent.to_dict(), indent=1, sort_keys=True),
                    encoding="utf-8")
    os.chmod(path, 0o600)


def cmd_init(args):
    _dir(args).mkdir(parents=True, exist_ok=True)
    (_dir(args) / "agents").mkdir(exist_ok=True)
    if not _log_path(args).exists():
        write_log(_log_path(args), [])
    print("record at %s" % _log_path(args))
    return 0


def cmd_register(args):
    entries = read_log(_log_path(args))
    agent = Agent(args.label, chain=args.chain)
    if any(a["agent"] == agent.id for a in entries):
        raise SystemExit("an agent with this key is already registered")
    e = agent.register(entries)
    write_log(_log_path(args), entries)
    save_agent(args, agent)
    print("seq %d  registered  %s  %s" % (e["seq"], agent.label, agent.id))
    return 0


def _parse_assignments(values):
    out = []
    for v in values or []:
        parts = v.split(":")
        if len(parts) < 3:
            raise SystemExit("an assignment reads ACTION:TO:RESOURCE[:SCOPE]")
        out.append({"action": parts[0], "to": parts[1], "resource": parts[2],
                    "scope": parts[3] if len(parts) > 3 else parts[2]})
    return out


def cmd_claim(args):
    entries = read_log(_log_path(args))
    agent = load_agent(args, args.label)
    if agent.id not in {e["agent"] for e in entries}:
        raise SystemExit("agent %r is not in the record" % args.label)
    e = agent.claim(entries,
                    skills=args.skill if args.skill is not None else None,
                    assignments=_parse_assignments(args.assign)
                    if args.assign is not None else None,
                    scope=args.scope if args.scope is not None else None)
    write_log(_log_path(args), entries)
    save_agent(args, agent)
    print("seq %d  claim  %s  %s" % (e["seq"], agent.label,
                                     json.dumps(agent.claims, sort_keys=True)))
    return 0


def cmd_rotate(args):
    entries = read_log(_log_path(args))
    agent = load_agent(args, args.label)
    e = agent.rotate(entries)
    write_log(_log_path(args), entries)
    save_agent(args, agent)
    print("seq %d  rotate  %s  new key %s" % (e["seq"], agent.label, agent.pub))
    return 0


def cmd_view(args):
    entries = read_log(_log_path(args))
    if not entries:
        raise SystemExit("the record is empty")
    if args.label:
        agent = load_agent(args, args.label)
        agent_id = agent.id
    elif args.id:
        agent_id = args.id
    else:
        raise SystemExit("name an agent with --label or --id")
    view = fold(entries, agent_id, upto=args.at)
    print(json.dumps(describe(view), indent=1, sort_keys=True))
    return 0


def cmd_log(args):
    entries = read_log(_log_path(args))
    for e in entries if args.all else entries[-args.limit:]:
        print("seq %-3d %-8s %s  %s" % (e["seq"], e["type"],
                                        e["agent"][:16] + "...", e["hash"][:16]))
    return 0


def cmd_verify(args):
    entries = read_log(_log_path(args))
    try:
        verify_chain(entries)
    except RecordError as exc:
        print("verify: refused: %s" % exc)
        return 1
    print("verify: ok, %d entries" % len(entries))
    return 0


def cmd_check(args):
    entries = read_log(_log_path(args))
    agent = load_agent(args, args.label)
    at = len(entries) - 1 if args.at is None else args.at
    op = sign_operation(agent.id, agent.priv, agent.pub, args.action,
                        args.resource, at, delegator=args.delegator)
    result = check_operation(entries, op)
    print(json.dumps(result, indent=1, sort_keys=True))
    return 0 if result["ok"] else 1


def cmd_demo(args):
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "demo"))
    import two_entities
    two_entities.run()
    return 0


def build_parser():
    p = argparse.ArgumentParser(prog="kianu",
                                description="KIANU: agent identity without a "
                                            "central authority (ASAIOVP)")
    p.add_argument("--dir", default=DEFAULT_DIR, help="state directory")
    sub = p.add_subparsers(dest="command")

    sub.add_parser("init", help="create the state directory").set_defaults(
        func=cmd_init)

    r = sub.add_parser("register", help="create an agent and register its key")
    r.add_argument("--label", required=True)
    r.add_argument("--chain", default="kianu-reference")
    r.set_defaults(func=cmd_register)

    c = sub.add_parser("claim", help="file the agent's claims as a full statement")
    c.add_argument("--label", required=True)
    c.add_argument("--skill", action="append")
    c.add_argument("--scope", action="append")
    c.add_argument("--assign", action="append")
    c.set_defaults(func=cmd_claim)

    t = sub.add_parser("rotate", help="publish the pre-signed rotation")
    t.add_argument("--label", required=True)
    t.set_defaults(func=cmd_rotate)

    v = sub.add_parser("view", help="print an agent's view at a position")
    v.add_argument("--label")
    v.add_argument("--id")
    v.add_argument("--at", type=int)
    v.set_defaults(func=cmd_view)

    l = sub.add_parser("log", help="list the entries")
    l.add_argument("--limit", type=int, default=20)
    l.add_argument("--all", action="store_true")
    l.set_defaults(func=cmd_log)

    sub.add_parser("verify", help="check the chain").set_defaults(func=cmd_verify)

    k = sub.add_parser("check", help="sign and check one operation")
    k.add_argument("--label", required=True, help="the acting agent")
    k.add_argument("--action", required=True)
    k.add_argument("--resource", required=True)
    k.add_argument("--delegator", help="agent id of the delegator, if any")
    k.add_argument("--at", type=int)
    k.set_defaults(func=cmd_check)

    sub.add_parser("demo", help="run the two-entity demonstration").set_defaults(
        func=cmd_demo)
    return p


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 2
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())

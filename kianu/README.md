# kianu: the reference implementation

`kianu` is a small, readable implementation of the five rules in `../SPEC.md`.  It needs
Python 3.9 or later and the `cryptography` package; it does not need a chain client, because the
reference record is the same append-only chain written to a file.

```sh
pip install cryptography
python3 -m kianu demo                    # the two-entity demonstration
python3 -m pytest tests/ -q              # 30 checks
```

## A session

```sh
kianu --dir st init
kianu --dir st register --label orinoco-9
kianu --dir st claim    --label orinoco-9 --skill customs.file --scope 'consignment/*'
kianu --dir st view     --label orinoco-9
kianu --dir st check    --label orinoco-9 --action customs.file --resource consignment/C-4417
kianu --dir st rotate   --label orinoco-9
kianu --dir st verify
```

## What is where

| file | what it does |
| --- | --- |
| `canonical.py` | the canonical form and the digest |
| `keys.py` | secp256k1 keys, the identity as a hash of the key, sign and verify |
| `record.py` | the entry, its seal, and the shape rules |
| `agent.py` | an agent: its keys, its claims, its pre-signed rotation |
| `view.py` | the fold at a position, the chain rule, the difference of two views |
| `check.py` | the live check at the moment of an operation |
| `cli.py` | the command line |
| `../demo/two_entities.py` | the two-entity demonstration and its transcript |

## Deliberate omissions

There is no recovery function, no key escrow, no receipt, and no enforcement.  Those are the
protocol's rules, not unfinished work.  A deployment on a public chain replaces the reference chain
and its digest with that chain's own; the rules and the fields do not change.

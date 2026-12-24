# KIANU

**Agent Identity Without a Central Authority**

Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC · 2026 First Edition ·
Apache License 2.0 · DOI [10.5281/zenodo.25606283](https://doi.org/10.5281/zenodo.25606283)

One repository, three things: the **specification** of ASAIOVP (`SPEC.md`), a **reference
implementation** of the record (`kianu/`, `demo/`, `tests/`), and the **book** (`source/`,
`output/KIANU.pdf`).

## The protocol

ASAIOVP --- the Agent Securely Accessible Identity and Operational Verification Protocol ---
states five rules together:

1. the agent generates its own key; the key is the root of its identity, with no registrar and
   no mandatory sponsor;
2. the agent's record is in clear on one named public chain;
3. every change is an entry, so the view at any past moment is a deterministic reading of the
   history;
4. rotation is pre-committed, and losing the key ends the identity --- there is no recovery;
5. verification is a live check at the moment of an operation: key current, claim current,
   grant current, inside scope --- no receipts and no enforcement engine.

## The claim, and its date

No earlier specification was found to combine these five rules, in a survey of
**24 December 2026** over the sources in [`research/source_ledger.md`](research/source_ledger.md).
A first agent identity protocol is **not** claimed, nor a first on-chain agent registry, nor a
first use of pre-rotation: every part has named lineage, and the book says so in every place
it says anything else. The novelty is the combination and two departures from the 2026
consensus, no human sponsor and nothing hidden.

## The two-entity demonstration

`python3 demo/two_entities.py` (or `python3 -m kianu demo`) runs two organisations, each with
one agent, through nine entries of one append-only chain:

| step | what happens | verdict |
| --- | --- | --- |
| 1 | kestrel-114 and orinoco-9 register, each committing to a successor key | |
| 2--3 | each claims a skill and a scope; kestrel-114 assigns one action over one consignment to orinoco-9 | |
| 4 | orinoco-9 performs the delegated operation | `OK`, all four legs |
| 5 | orinoco-9 adds a skill; a verifier reading two positions sees the gain | the earlier operation still `OK` at its own position |
| 6a | kestrel-114 narrows its scope and the assignment | `grant_missing` |
| 6b | orinoco-9 narrows its own scope | `outside_scope` |
| 7 | kestrel-114 rotates to its pre-committed key | the old key: `key_superseded`; the new key: `OK` |
| 8 | the record is attacked | an altered entry and a claim appended by the superseded key are both refused |

The recorded run is in [`demo/transcript.txt`](demo/transcript.txt) and is quoted in
Chapter 14 and Appendix C of the book. Identifiers are generated fresh on every run, so the
ones in the transcript belong to the recorded run.

## Quick start

```sh
pip install cryptography
python3 -m pytest tests/ -q        # 30 checks, half of them asserting refusals
python3 -m kianu demo              # the two-entity demonstration
```

```sh
kianu --dir st init
kianu --dir st register --label orinoco-9
kianu --dir st claim    --label orinoco-9 --skill customs.file --scope 'consignment/*'
kianu --dir st view     --label orinoco-9
kianu --dir st check    --label orinoco-9 --action customs.file --resource consignment/C-4417
kianu --dir st rotate   --label orinoco-9
kianu --dir st verify
```

## What is in the repository

| path | what it holds |
| --- | --- |
| `SPEC.md` | the protocol: the five rules, the nine-field entry, the canonical form, the fold, the four legs, and the limits it states about itself |
| `kianu/` | the reference implementation: `canonical.py`, `keys.py`, `record.py`, `agent.py`, `view.py`, `check.py`, `cli.py` |
| `demo/` | `two_entities.py` and the recorded `transcript.txt` |
| `tests/` | `test_kianu.py`: 30 checks, 15 asserting what the record accepts and 15 what it refuses |
| `source/` | the book: `main.tex`, `preamble.tex`, `identity.tex`, `frontmatter.tex`, `body.tex`, `backmatter.tex`, `appendix_a..c.tex`, `chapters/ch01..ch20.tex`, the two cover documents |
| `research/` | `source_ledger.md` (48 rows, the book's only source of truth), `corrections.md`, `research_log.md`, `cover_draw.json` |
| `build/` | `build.sh`, `make_covers.sh`, `make_art.py`, `make_appendix_a.py`, `check_manuscript.py`, `verify.py` |
| `figures/` | the two cover plates and the two built covers |
| `output/` | `KIANU.pdf` |

## The book

Twenty chapters in six parts --- the position, what it inherits, the two departures, the
record (including the demonstration read line by line), the case against, and the verdict ---
with three appendices: the source ledger, the record in nine fields, and the recorded run.
Seventeen figures carry the argument: the survey data drawn from the studies' own counts, the
five rules as one rule, the record's nine fields, the live check, and the two-entity run read
down its chain. Facts date 24 December 2026.

The book is honest about what it does not establish: the wager, that a public agent-authored
record can carry the accountability a sponsor now supplies, is untested; the implementation
runs on a file of lines rather than a chain; the position is an integer and a reorganisation
can move one; and the record has no deletion by design.

## Building

```sh
sh build/make_covers.sh     # the two watercolour plates and the type over them
python3 build/make_figures.py   # the seventeen figures, drawn at final size
sh build/build.sh           # gates, index, page-count fixed point, verify
```

Requires XeLaTeX with `fvextra` and `fontspec`, `makeindex`, `pdfinfo`, and the fonts in
`fonts/`.

## Licence

Apache License 2.0 for the specification, the code and the book. The fonts are used under the
SIL Open Font License 1.1.

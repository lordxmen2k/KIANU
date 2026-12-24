# Research log

Chronological record of the decisions behind this edition. Not part of the book.

## 24 December 2026 — the survey

One survey, one day, forty-four sources, in the run directory `/workspace/mavis-deep-research/20261224_102020_certus-novelty/`. The question: is ASAIOVP new, or the field's work with a different name? The answer: every rule has named lineage, three of those lineages run at scale, and no earlier specification was found to combine the five rules. The claim is the combination and the two departures, made on a date.

## 24 December 2026 — decisions recorded after the survey

- Tag: KIANU, after CERTUS was found in use in the same neighbourhood.
- Subtitle: Agent Identity Without a Central Authority.
- Open source: Apache License 2.0, one repository holding the specification, the reference implementation and the book.
- Cover: Babylonian, not Egyptian; papyrus ground, cuneiform geometry; the house draw rule still applies to the manner.
- A two-entity demonstration is a first-edition deliverable, not a later addition.

## 24 December 2026 — the draw

Seed material: the DOI, the title, the subtitle, the author, the imprint and the edition. sha256 of that string, first twelve hex digits: `1d36a5f19ae8`, an integer of 32,120,549,513,960. Pool of fourteen styles shuffled with Python's `random.Random(n)`; index n mod 14: **watercolour**, a style not previously printed in the series. Recorded in `cover_draw.json`. The owner's direction fixed the idiom (Babylonian) before the draw; the draw fixed the manner.

## 24 December 2026 — the protocol, in its final form

Five rules; a nine-field entry; three types; a canonical form; a fold that is also the verification; a four-leg check with six reason codes; a pre-committed rotation signed as a statement and committed by digest. The specification is `SPEC.md` at the repository root.

## 24 December 2026 — the implementation

`kianu/` (canonical, keys, record, agent, view, check, cli), `demo/two_entities.py`, `tests/test_kianu.py`. Thirty checks pass. The demonstration runs nine entries and five verdicts, and ends with two refusals from the record itself.

## 24 December 2026 — the book

Twenty chapters in six parts, three appendices, a glossary, notes and references of forty-eight rows. Facts date 24 December 2026. The ledger is `research/source_ledger.md`.

## Build gates used for this edition

- `build/check_manuscript.py`: per chapter, structure, boxes, the four fixed decision-box parts, four index entries, a ledger citation, and a prose word floor of 1,150 words with the listing environments stripped before counting.
- `build/verify.py`: LaTeX errors, undefined references, overfull boxes above 25 pt, missing characters, warnings, trim, embedded fonts, stray tokens, the outline against the contents, at least twenty decision boxes in the text, and the safe area of every word on every page.
- `build/make_appendix_a.py`: Appendix A generated from the ledger so the citation numbers cannot drift from the source of truth.
- The cover plates are drawn by `build/make_art.py` and the type is set by `source/cover_front.tex` and `source/cover_back.tex`; the book build fails if either cover PDF is missing.

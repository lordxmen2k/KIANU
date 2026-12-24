# Zenodo metadata

**Title**  
KIANU: Agent Identity Without a Central Authority

**Author**  
Gerald Enrique Nelson Mc Kenzie

**Affiliation / imprint**  
Tico Internet LLC

**Publication date**  
2026-12-24

**Edition**  
2026 First Edition

**Resource type**  
Publication / Book; the repository also holds software and a specification

**DOI**  
10.5281/zenodo.25606283

**Licence**  
Apache License 2.0

**Language**  
English (British spelling)

**Keywords**  
agent identity; decentralised identifiers; public registries; verifiable claims; capability
authorisation; key rotation; pre-commitment; protocol design; open source

**Description**  

ASAIOVP --- the Agent Securely Accessible Identity and Operational Verification Protocol ---
states five rules together: the agent's own key is the root of its identity, with no registrar
and no mandatory sponsor; the record is written in clear on one named public chain; every
change is an entry, so the view of an agent at any past moment is a deterministic reading of
its history; rotation is pre-committed and loss of the key ends the identity; and verification
is a live four-leg check at the moment of an operation, with no receipt and no enforcement
engine.

The book sets those rules against the agent-identity landscape of 24 December 2026 --- the
self-sovereign identifier, the public agent registries, KERI's pre-rotation, the capability
token --- and states the two choices that run against the consensus of the field: no human
sponsor, and nothing hidden. It gives the case against fairly, from the enterprise, the
regulator and the engineer, and it carries a working reference implementation, in the same
repository, of two organisations whose agents complete a delegated operation, gain a skill,
narrow a scope, rotate a key, and are refused when they step outside any of it.

No earlier specification was found to combine the five rules, in a survey of 24 December 2026.
A first agent identity protocol is not claimed: the registries, the key log and the capability
token all have named lineage.

**Related identifiers**  
- Is supplement to / is part of: https://github.com/lordxmen2k/KIANU (specification, reference implementation, book sources)
- References: the 48 rows of `research/source_ledger.md`

**Files**  
- `KIANU.pdf` --- the book, 6 x 9 in
- repository archive --- specification, code, tests, demo and sources

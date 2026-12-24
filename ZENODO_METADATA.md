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

**Keywords (generic, 10)**  
digital identity; open source; blockchain; cryptography; computer security; protocol design;
interoperability; governance; standards; distributed systems

**Keywords (specific, 10)**  
ASAIOVP; KIANU; agent identity; self-sovereign identity; public registry; key rotation;
pre-rotation commitment; verifiable claims; capability authorisation; live verification

**Description**  

ASAIOVP --- the Agent Securely Accessible Identity and Operational Verification Protocol ---
states five rules together: the agent generates its own key and the key is the root of its
identity, with no registrar and no mandatory sponsor; the **record** is written in clear on
one named public chain; every change is an entry, so the view of an agent at any past moment
is a deterministic reading of its history; rotation is pre-committed and the loss of the key
ends the identity; and verification is a live four-leg check at the moment of an operation,
with no receipt and no enforcement engine.

The book sets those rules against the agent-identity landscape of 24 December 2026 --- the
self-sovereign identifier, the public agent registries, KERI's pre-rotation, the capability
token --- and states the two choices that run against the consensus of the field: no human
sponsor, and nothing hidden. It gives the case against fairly, from the sponsor, the regulator
and the engineer, and it carries, in the same repository under Apache-2.0, a specification and
a working reference implementation: two organisations whose agents complete a delegated
operation, gain a skill, narrow a scope, rotate a key, and are refused when they step outside
any of it. Seventeen figures draw the survey data, the nine fields of an entry, the four-leg
check and the two-entity run.

No earlier specification was found to combine the five rules, in a survey of 24 December 2026;
a first agent identity protocol is not claimed, since the registry, the key log and the
capability token all have named lineage. **A public, agent-authored record can carry the
accountability that a sponsor now supplies --- a wager the book states plainly and leaves
untested.**

**Related identifiers**  
- Is supplement to / is part of: https://github.com/lordxmen2k/KIANU (specification, reference implementation, book sources)
- References: the 48 rows of `research/source_ledger.md`

**Files**  
- `KIANU.pdf` --- the book, 6 x 9 in
- repository archive --- specification, code, tests, demo and sources

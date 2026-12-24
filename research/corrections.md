# Corrections and assumptions

Opened 24 December 2026. What had to be corrected while this edition was made, including assumptions that turned out to be wrong. Nothing here is smoothed over in the text; each entry says where the book states the corrected position.

## 1. The title tag

The book was first planned under the name CERTUS. The naming check of 24 December 2026 found a browser runtime for agents called Certus, created 19 December 2026, and an unrelated repository of the same name. The tag was changed to KIANU, which the same check found no use of in the agent-identity field. Recorded in the ledger at row 48 and in the book at Chapter 1.

## 2. The grade of the novelty claim

The first draft of the survey sentence implied priority. The survey supports the second of the three grades only: a new combination of known mechanisms under rules stated together for the first time. Every statement of the claim in the book carries the grade and the survey date; the claims the record contradicts are listed in a table (Chapter 2) rather than omitted.

## 3. Pre-signed rotation is a statement, not an entry

The first design of the pre-committed rotation signed a whole rotation entry in advance. That cannot work: a whole entry names its position and its predecessor's digest, and neither is known when the commitment is made, because claims may be filed in between. The design was corrected to sign a statement that names only the agent, the kind and the new key, with the entry supplying the position and the commitment binding the statement. The book states this in Chapter 6 and the tests assert the failure it rules out.

## 4. Both scopes bind

The first implementation of the live check treated the grant's scope and the actor's own scope as alternatives: an operation passed the scope leg if either pattern covered the resource. That let a delegator widen what an agent claimed for itself. The check was corrected so that both bind, and the reason codes were separated into `outside_grant_scope` and `outside_scope`. Chapter 13 states it.

## 5. A register entry need not be at seq 0 of the chain

The first fold required a registration to sit at position 0 of the chain. With two agents in one chain the second agent's registration is at position 1, and the rule failed on the demonstration. Corrected to: a registration must be the agent's first entry. Chapter 12 states the rule in its corrected form.

## 6. The position is an integer, and that is not enough

The reference operation binds a check to a position, `seq`, and to nothing else. On a chain that reorganises, a position can come to mean another entry. The book names this as the first thing a deployment must change (a block digest beside the position) rather than leaving it to a reviewer. Chapter 18.

## 7. The transcript's identifiers

Every run of the demonstration generates new keys, so the identifiers quoted in Chapter 14 and Appendix C belong to the recorded run and not to the next reader's. The transcript is written only when the demonstration is run as a program; the test suite runs the same code with the transcript not written, so the recorded run cannot be overwritten by a test. Chapter 14 states that the identifiers are of one run.

The test counts stated in Appendix C were counted from the file: thirty checks, fifteen asserting what the record accepts or computes and fifteen asserting what it refuses. An earlier draft described the split as fourteen and sixteen; it was corrected after counting.

## 8. Two studies are not one study

The two empirical studies of the largest registry measure different chains over different periods: ten thousand mainnet identities in June 2026, and three chains up to 13 May 2026. The book never adds their percentages and says so in Chapters 2, 5 and 19.

## 9. Fee figures are conditions and are dated

The gas figures quoted are of three dates: 0.080 gwei on 24 December 2026, a 2026 average of 0.29 gwei reported in October, and near 0.15 gwei in May. Every one is printed with its date and treated as a condition rather than a property.

## 10. Production detail kept out of the book

The manuscript carries no account of how this edition was typeset or of the tools used to produce it: the CJK glyph handling, the cover generation and the build gates are recorded here and in BUILD_NOTES.md, and not in the text. The one production note a reader can see is the colophon's account of the cover plate, which the house method requires.

## 11. Names and terms used in the demonstration

The demonstration's two organisations, Kestrel Freight and Orinoco Clearing, and its agent labels kestrel-114 and orinoco-9, are invented for this edition. The consignment identifier C-4417 is a string the demonstration chose; no real consignment is named anywhere in this book.

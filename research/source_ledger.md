# Source ledger

Opened 24 December 2026. One row per source: `# | Source | Identifier / locator | What it supports in the book`. Rows 1 to 44 are the sources of the novelty survey of 24 December 2026, kept in the order in which the survey listed them and read at the URL given. Rows 45 to 47 are the KIANU repository itself, read at the commit recorded in the colophon of this edition. Every number printed as a citation in the text is the number of a row here.

## The survey of 24 December 2026

| # | Source | Identifier / locator | What it supports |
| --- | --- | --- | --- |
| 1 | W3C, Decentralized Identifiers (DIDs) v1.0 | W3C Recommendation, 19 July 2022, https://www.w3.org/TR/did/ | the self-certifying identifier and its method-based resolution; the recommendation is five years older than the agent wave |
| 2 | decentralized-identity, ETHR DID Method Specification | https://github.com/decentralized-identity/ethr-did-resolver/blob/master/doc/did-method-spec.md | an identifier anchored on Ethereum through ERC-1056; owner change as a chain event; no claim record in the method |
| 3 | Ethereum Improvement Proposals, ERC-8004: Trustless Agents | created 13 August 2025, https://eips.ethereum.org/EIPS/eip-8004 | the transferable ERC-721 agent identity, the off-chain registration file, the separate reputation and validation registries |
| 4 | Mafrur and Khusumanegara, From Agent Identity to Agent Economy: Measuring the Operational Readiness of ERC-8004 AI Agents | arXiv:2606.12128, 10 June 2026 | of the first ten thousand mainnet identities: 67 service records, 628 feedback, 19 complete, 51.4 per cent of identities in ten wallets |
| 5 | 全国标准信息公共服务平台, 区块链和分布式记账技术 智能体身份管理要求 | project 20264657-Z-339, registered 8 September 2026, https://std.samr.gov.cn/gb/search/gbDetailed?id=5AF172C4B91695D1E06397BE0A0AA353 | a national standard for agent identity management on blockchains in drafting under TC590 |
| 6 | CAICT, 智能体标识与身份网络面向社会开放接入 | 16 October 2026, https://www.aii-alliance.org/index/c185/n6813.html | an operated identity network registering identity and capability including skills, issuing verifiable-credential identity marks |
| 7 | Trust over IP Foundation, Key Event Receipt Infrastructure (KERI) Specification | v1.1, https://trustoverip.github.io/kswg-keri-specification/ | the key event log, pre-committed next keys described as a novel key pre-rotation scheme, and the recovery paths the architecture keeps |
| 8 | Trust over IP Foundation, KERI specification | v1.1 PDF, 21 January 2026 | the same text as a dated document |
| 9 | UCAN Working Group, User Controlled Authorization Network Specification | https://ucan.xyz/specification/ | delegated capability chains with attenuation, signed by the issuer |
| 10 | IETF, Identity Assertion JWT Authorization Grant | draft-ietf-oauth-identity-assertion-authz-grant-05, October 2026 | brokered assertion of one party's authority to act for another |
| 11 | EIP.tools, ERC-8181: Self-Sovereign Agent NFTs | https://eip.tools/eip/8181 | an agent that owns itself through token-bound accounts, an executor permission set, a liveness switch, a recovery mechanism, trust anchor in a trusted execution environment |
| 12 | Infrastructure for the Agentic Web: Gap Analysis and Architecture from the Agentverse Platform | arXiv:2606.20570 | the Almanac: more than 36,000 agents registered in the first quarter of 2026, address-to-endpoint mapping |
| 13 | Raskar et al., Beyond DNS: Unlocking the Internet of AI Agents via the NANDA Index and Verified AgentFacts | arXiv:2507.14263 | schema-validated capability assertions, sub-second revocation and key rotation, privacy-preserving discovery |
| 14 | ENS, ENSIP-26: Agent Text Records | draft, 17 May 2025, https://docs.ens.domains/ensip/26/ | agent records carried in a name's text fields |
| 15 | ENS Support, What is the AI Agents section on an ENS profile? | https://support.ens.domains/en/articles/16594914-what-is-the-ai-agents-section-on-an-ens-profile | the same records as offered to a user |
| 16 | IETF, RFC 6962: Certificate Transparency | June 2013, obsoleted by RFC 9162 | the append-only public log and its inclusion and consistency proofs, in use since 2013 |
| 17 | W3C, Bitstring Status List v1.0 | W3C Recommendation, 15 May 2025 | revocation and status carried in a compressed list that is explicitly privacy-preserving |
| 18 | UCAN Working Group, UCAN Revocation Specification | https://ucan.xyz/revocation/ | revocation of a delegated capability by its issuer |
| 19 | Model Context Protocol, Authorization | specification version 2026-07-28 | OAuth 2.1 through MCP, the resource server and the authorization server in the tool path |
| 20 | OpenID Foundation, Getting Cozy with COAZ: Securing APIs and AI Agents with Standardized Authorization | https://openid.net/getting-cozy-with-coaz-securing-apis-and-ai-agents-with-standardized-authorization/ | the AuthZEN runtime decision point and its policy exchange |
| 21 | Ethereum Improvement Proposals, ERC-7715: Request Permissions from Wallets | https://ercs.ethereum.org/ERCS/erc-7715 | a wallet granting an executor a scoped permission |
| 22 | AIP: Agent Identity Protocol for Verifiable Delegation Across MCP and A2A | arXiv:2603.24775 | invocation-bound capability tokens; the authors' own survey finding of no prior implemented protocol combining five named properties |
| 23 | KYA Glossary, Agent passport | https://knowyouragent.ch/en/knowledge/glossary/agent-passport | the passport-and-mandate vocabulary of the enterprise stack |
| 24 | Can Trustless Agents Be Trusted? An Empirical Study of the ERC-8004 Decentralized AI Agent Ecosystem | arXiv:2606.26028v3, 18 October 2026 | 3, 4 and 15 per cent valid registration files across Ethereum, BNB Smart Chain and Base; 73.5, 59.2 and 90.6 per cent of reviewers classified as coordinated |
| 25 | GLEIF, verifiable LEI (vLEI) Ecosystem Governance Framework v4.0, Technical Requirements Part 1: KERI Infrastructure | 25 March 2026 | KERI carrying legal-entity credentials in production governance |
| 26 | AgentDID: Trustless Identity Authentication for AI Agents | arXiv:2604.25189 | self-managed short-lived agent identities verified at interaction time |
| 27 | From Specification to Deployment: Empirical Evidence from a W3C VC + DID Trust Infrastructure for Autonomous Agents | arXiv:2605.06738 | a deployed DID and credential trust infrastructure with a boundary check a third party can recompute |
| 28 | Singh et al., Evolution of AI Agent Registry Solutions: Centralized, Enterprise, and Distributed Approaches | arXiv:2508.03095v2 | the registry landscape, including MCP registry, A2A, AGNTCY, Entra Agent ID and NANDA; Zooko's triangle as the naming problem |
| 29 | Agent Name Service (ANS): A Universal Directory for Secure Agent Discovery and Interoperability | arXiv:2505.10609 | a DNS-style agent directory built on PKI certificates |
| 30 | AI Agents with Decentralized Identifiers and Verifiable Credentials | arXiv:2511.02841v2, ICAART 2026 | agent DID and credential designs published and prototyped in 2025 and 2026 |
| 31 | IDSync, The State of AI Agent Identity 2026 | 8 August 2026, https://idsync.com/reports/state-of-ai-agent-identity-2026 | the converged enterprise stack and its five primitives, including the human sponsor bound to each agent and short-lived scoped credentials |
| 32 | GasNow, Crypto Transaction Cost Calculator | updated 24 December 2026, https://gasnow.tools/cost.html | at 0.080 gwei: 300,000 gas at $0.038 and 1,200,000 gas at $0.150 |
| 33 | GrowYourEthereum, Ethereum Gas Price History (2015-2026) | updated 18 October 2026 | a 2026 average of 0.29 gwei |
| 34 | ethereum.org, Building on Ethereum in 2026: what has changed | https://ethereum.org/latest/building-on-ethereum-in-2026/ | standard gas near 0.15 gwei in May 2026 |
| 35 | OpenID Foundation, Announcing the Agent Auth (AAuth) Working Group | 24 November 2026 | the working group whose scope is that an agent proves who it acts for and which legal person is the principal |
| 36 | Microsoft Learn, What is Microsoft Entra Agent ID? | https://learn.microsoft.com/en-us/entra/agent-id/what-is-microsoft-entra-agent-id | the enterprise directory's agent identity, issued and governed by the tenant |
| 37 | SPIFFE, Workload identity with SPIFFE | https://spiffe.io/ | the attested workload identity that anchors most enterprise agent deployments |
| 38 | Who is the I in AI? Establishing Decentralized Identity and Accountability for Autonomous Agents | arXiv:2610.17126 | the 2026 literature on accountability for autonomous agents |
| 39 | AI Identity: Standards, Gaps, and Research Directions for AI Agents | arXiv:2604.23280 | the standards gap analysis for agent identity |
| 40 | Minghui Xu, The Agent Economy: A Blockchain-Based Foundation for Autonomous AI Agents | arXiv:2602.14219 | an agent holding its own keys and wallet and building standing from its history |
| 41 | W3C Community and Business Groups, Agent Identity Registry Protocol Community Group | https://www.w3.org/community/agent-identity/ | the community group's scope: a DID method, a credential format, trust negotiation, profiles for MCP, A2A, OAuth and SPIFFE, revocation, post-quantum requirements; credentials binding an agent to a controlling organisation |
| 42 | IETF, Agent Identity Protocol: Agentic Authentication and Authorized Policy Enforcement | draft-aip-agent-identity-protocol-00, https://datatracker.ietf.org/doc/html/draft-aip-agent-identity-protocol-00 | an Internet-Draft in the same neighbourhood as the community group |
| 43 | Agent Identity Protocol (AIP), open-source documentation site | https://agentidentityprotocol.io/ | an open-source implementation with identity attestation and enforcement layers |
| 44 | Cravath, The Right to be Forgotten Meets the Immutable: A Practical Guide to GDPR-Compliant Blockchain Solutions | https://www.cravath.com/a/web/636/3898415_1.pdf | the advice to keep personal data off chains altogether, and what may lawfully be written |
| 45 | KIANU repository, SPEC.md | github.com/lordxmen2k/KIANU, at the commit named in the colophon | the five rules, the entry types, the canonical form, the fold, the live check, and the limits the specification states about itself |
| 46 | KIANU repository, kianu/ package and demo/two_entities.py | same repository | the reference implementation: keys, entries, hash chain, replay, the live check, and the two-entity demonstration |
| 47 | KIANU repository, demo/transcript.txt and tests/test_kianu.py | same repository | the recorded run of the demonstration and the checks that pass on it |

| 48 | Naming check of 24 December 2026 | search for ASAIOVP, for KIANU and for an abandoned tag, CERTUS | no prior protocol use of ASAIOVP; no agent-identity use of KIANU (a personal name, KIANU Solutions Limited, kianu.ai, repository usernames); a browser runtime for agents named CERTUS created 19 December 2026, and an unrelated repository under the same name |

## Standing notes on this ledger

Two rows carry a figure that moves and was read on the day: the fee rows 32, 33 and 34 are dated 24 December 2026, 18 October 2026 and on the ethereum.org page as published in 2026, and the book treats every one of them as a condition rather than a property. Row 24 is the source of the percentages quoted for valid registration files and for coordinated reviewers; row 4 is the source of the ten-thousand-identity counts; the two studies measure different chains and different periods and the book never adds them together.

Rows 1 to 44 were read during one survey on 24 December 2026. Absence claims in this field age quickly, and the book states the survey date beside every claim of the form "no earlier specification was found".

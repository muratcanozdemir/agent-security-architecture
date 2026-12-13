# Roadmap

Status: draft. Months count from approval. A phase starts when the previous exit criteria are met, not on a date. Risk IDs refer to the [risk assessment](../risk-assessment/).

| Phase | Months | Delivers | Exit criteria | Risks addressed |
|---|---|---|---|---|
| 0. Foundations | 0 to 3 | [Accounts and organisation policies](../01-agent-reference-architecture/adr/007-accounts-and-guardrails.md), enforced guardrail, log archive, release pipeline with its review rules and deploy role, AWS Config and Prowler baseline, risk register, named owners, retention table, AI Act classification, data protection impact assessment for the pilot, works council agreement on logging where a site has a works council, pilot use case with a measured baseline, SOX and KRITIS scoping, cost and staffing estimate | Owners accept the register; CISO accepts the estimate; data protection officer signs off the impact assessment; works council agreement signed; a denied Region, a Bedrock API key and a `bedrock-mantle` call all fail in a test; a person cannot deploy | T10, R10, R11, R15 |
| 1. Read-only pilot | 3 to 6 | One non-GxP agent: runtime, identity, gateway, result screening, policy in log-only mode then enforced, inventory, evaluations, session limits, data classification per agent role, AI-use notice, output marking and safe rendering, tool review process, invocation log replication, German guardrail tests, incident playbook, AI literacy training for users | Release gate thresholds met; credential theft, rendering and penetration tests pass; users trained; every tool registered, reviewed and version-pinned; one action reconstructed from the archive, including its model calls; kill switch drill done | T1, T2, T3, T4, T5, T7, T8, R12, R13, R14 |
| 2. Controlled writes | 6 to 12 | Write actions with human approval (non-GxP), approval page, approver training, outage exercise | Approvers trained; approval page penetration tested; a write against a changed record is refused; playbook exercised; a kill switch drill cancels a pending approval; manual process tested; three months of reviewed approvals | T6, T9 |
| 3. GxP read and draft | 12 to 18 | One validated use case: read and draft only, with the R8 controls, Object Lock in compliance mode | Validation accepted by the quality owner; R8 formally accepted | R8 |

## The pilot

Proposed use case: answering questions about purchase orders and supplier contracts, read-only, from the procurement system. It is useful daily, holds no GxP records and can be checked against the source. Supplier contracts are written outside the company, so the injection controls get a real test. Phase 0 confirms that the procurement system accepts delegated tokens. The business owner confirms the use case or picks another with the same properties.

Starting targets after three months of use, agreed with the business owner before the pilot:

| Measure | Continue if |
|---|---|
| Sampled answers that are correct and useful | At least 80% |
| Median time for the task, against the phase 0 baseline | At least 30% lower |
| Invited users active each week | At least half |
| Cost per task | Within the estimate |
| Unauthorised data access or tool call | None |

Any unauthorised access suspends the agent at once. If the other targets are missed, phase 2 does not start.

## Decision gates

- **End of phase 0:** fund phase 1 against the estimate.
- **End of phase 1:** continue only if the pilot targets are met.
- **Each phase:** adopt a preview only once it is generally available (R9).
- **Before phase 3:** fix the Annex 11 and Annex 22 versions we validate against.

## Not on this roadmap
Direct agent writes to GxP records, unattended agents, multi-agent systems, long-term memory, operational technology, instrument networks.

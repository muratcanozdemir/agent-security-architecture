# Roadmap

Status: draft. Months count from approval. A phase starts when the previous exit criteria are met, not on a date. Risk IDs refer to the [risk assessment](../risk-assessment/).

| Phase | Months | Delivers | Exit criteria | Risks addressed |
|---|---|---|---|---|
| 0. Foundations | 0 to 3 | [Accounts and organisation policies](../01-agent-reference-architecture/adr/007-accounts-and-guardrails.md), enforced guardrail, log archive, release pipeline, AWS Config and Prowler baseline, risk register, named owners, retention table, AI Act classification, data protection impact assessment for the pilot, SOX and KRITIS scoping, cost and staffing estimate | Owners accept the register; CISO accepts the estimate; data protection officer signs off the impact assessment; a denied Region and a Bedrock API key both fail in a test | R10, R11 |
| 1. Read-only pilot | 3 to 6 | One non-GxP agent: runtime, identity, gateway, result screening, policy in log-only mode then enforced, inventory, evaluations, session limits, data classification per agent role, AI-use notice, output marking and safe rendering, incident playbook, AI literacy training for users | Release gate thresholds met; credential theft, rendering and penetration tests pass; users trained; one action reconstructed from the archive; kill switch drill done | T1, T2, T3, T5, T7, T8, R12, R13 |
| 2. Controlled writes | 6 to 12 | Write actions with human approval (non-GxP), approver training, outage exercise, tool review process | Approvers trained; playbook exercised; a kill switch drill cancels a pending approval; manual process tested; three months of reviewed approvals | T4, T6 |
| 3. GxP read and draft | 12 to 18 | One validated use case: read and draft only, with the R8 controls, Object Lock in compliance mode | Validation accepted by the quality owner; R8 formally accepted | R8 |

## Decision gates

- **End of phase 0:** fund phase 1 against the estimate.
- **Each phase:** adopt a preview only once it is generally available (R9).
- **Before phase 3:** fix the Annex 11 and Annex 22 versions we validate against.

## Not on this roadmap
Direct agent writes to GxP records, unattended agents, multi-agent systems, long-term memory, operational technology, instrument networks.

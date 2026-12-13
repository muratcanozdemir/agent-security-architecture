# Roadmap

Status: draft. Months count from approval. A phase starts when the previous exit criteria are met, not on a date. Risk IDs refer to the [risk assessment](../risk-assessment/).

| Phase | Months | Delivers | Exit criteria | Risks addressed |
|---|---|---|---|---|
| 0. Foundations | 0 to 3 | Accounts and log archive, AWS Config and Prowler baseline, risk register, named owners, retention periods, AI Act classification of each use, SOX and KRITIS scoping | Owners accept the register; model access decision confirmed ([ADR-001](../01-agent-reference-architecture/adr/001-model-gateway.md)) | R10, R11 |
| 1. Read-only pilot | 3 to 6 | One non-GxP agent: runtime, identity, gateway, policy in log-only mode then enforced, inventory, data classification per agent role, guardrails on model calls, announcement of the tool review, AI-use notice and output marking | Injection, credential theft and data leakage tests pass; one action reconstructed from logs | T1, T2, T3, T5, T7 |
| 2. Controlled writes | 6 to 12 | Write actions with human approval (non-GxP), incident playbook, outage exercise, proposed tool review process | Playbook exercised; manual fallback tested; three months of reviewed approvals | T4, T6 |
| 3. GxP read and draft | 12 to 18 | One validated use case: read and draft only, with the R8 controls | Validation accepted by the quality owner; R8 formally accepted | R8 |

## Decision gates
I would like to check these with you as we go:

- **End of phase 0:** should we stay with direct Bedrock access, or send model calls through AgentCore Gateway?
- **Each phase:** can we look at whether Greenlight and IAM agent identity are generally available yet (R9)?
- **Before phase 3:** can we agree which Annex 11 and Annex 22 versions apply?

## Not on this roadmap
Direct agent writes to GxP records, operational technology, instrument networks.

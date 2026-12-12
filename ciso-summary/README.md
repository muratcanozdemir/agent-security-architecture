# CISO summary: AI agents at Helix Labs

Status: draft. Fictional company.

## Decisions needed
1. Approve phases 0 and 1: foundations and one read-only, non-GxP pilot.
2. Adopt the rule that agents do not write directly to GxP records.
3. Name risk owners and agree the risk appetite.

## Why now
Teams want agents that act in internal systems. Without a shared design, each team chooses its own access, logging and limits, and we cannot show who did what.

## Proposal
One controlled route: agents run isolated, act with no more than the user's rights, reach tools only through a gateway that enforces policy, and leave a tamper-resistant record. AWS managed services first; open source where there is a clear gap.

## Top risks

| Risk | Inherent | Target | What it means |
|---|---|---|---|
| Wrong agent draft approved into a GxP record | 20 | **12** | Above appetite; GxP use waits for extra controls |
| Prompt injection steers an agent | 20 | 9 | Cannot be removed, only contained |
| Theft of runtime credentials | 20 | 8 | A published attack exists; strict roles required |

Target scores assume controls that are not yet built.

## Trade-offs

| We choose | We give up |
|---|---|
| Managed AWS services | Easy portability |
| Human approval for changes | Speed and full automation |
| No direct GxP writes | The largest efficiency gain, for now |
| One enforcement point | Team freedom to wire tools directly |

## Plan
Foundations (0 to 3 months), read-only pilot (3 to 6), controlled writes (6 to 12), GxP read and draft (12 to 18). Details in the [roadmap](../roadmap/) and [risk assessment](../risk-assessment/).

## Not yet known
Cost and staffing are not estimated. NIS2 entity status and EU AI Act risk class are open.

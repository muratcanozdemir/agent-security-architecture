# CISO summary: AI agents at Helix Labs

Status: draft. Fictional company.

## What I need from you
1. Approve phases 0 and 1: the foundations and one read-only, non-GxP pilot.
2. Make it a rule that agents do not write directly to GxP records.
3. Name the risk owners and agree the risk appetite.

## Why now
Teams are asking for agents that act in our internal systems. Without a shared design, each team chooses its own access, logging and limits, and we cannot show who did what.

## What I propose
One controlled route. Each agent does one job, runs isolated, remembers nothing between tasks and acts with no more than the user's rights. It reaches tools only through a gateway that enforces policy. A person approves every change. Every action leaves a tamper-resistant record, and we can stop any agent in one step. No change ships without passing its tests.

The design follows the AWS Well-Architected Agentic AI Lens. It is a design, not a built system.

## Options considered

| Option | Why or why not |
|---|---|
| Let each team build its own | Controls differ and nobody can show who did what |
| Buy a vendor's agent product | Enforcement, logs and data handling are the vendor's. Worth revisiting for generic office tasks |
| Do not allow agents | Teams are already asking; unmanaged use is the likely result |
| One controlled route (proposed) | Costs a platform to build and run |

## How we will know it works
The first pilot, on purchase order and contract questions, has targets for answer quality, time saved, use and cost, and stops at any unauthorised access. See the [roadmap](../roadmap/).

## Top risks

| Risk | Inherent | Target | What it means |
|---|---|---|---|
| Wrong agent draft approved into a GxP record | 20 | **12** | Above appetite; no GxP use until the extra controls work |
| Prompt injection steers an agent | 20 | 9 | Cannot be removed, only contained |
| Theft of runtime credentials | 20 | 8 | A published attack exists; strict roles required |
| A change degrades behaviour unnoticed | 16 | 6 | Tests gate every release |
| Data leaves through a link or image on screen | 16 | 8 | The screen must not load or link untrusted addresses |
| A forged or altered approval | 15 | 8 | The approval page is a control and is tested as one |
| A harmful release through the pipeline | 15 | 8 | Two-person review; no person can deploy |
| Sensitive data leaves through a model call | 12 | 8 | Guardrail enforced for the whole organisation |

Target scores assume controls that are not yet built. Some rest on [assumptions still to be tested](../01-agent-reference-architecture/#not-yet-proven).

## Trade-offs

| We choose | We give up |
|---|---|
| Managed AWS services | Easy portability |
| Human approval for changes | Speed and full automation |
| No direct GxP writes | The largest efficiency gain, for now |
| One enforcement point | Team freedom to wire tools directly |
| No agent memory | Convenience for users |
| One Region | Agents during a Region outage; people do the work by hand |

## Plan
Foundations (0 to 3 months), read-only pilot (3 to 6), controlled writes (6 to 12), GxP read and draft (12 to 18). Details are in the [roadmap](../roadmap/) and [risk assessment](../risk-assessment/).

## What phase 0 settles
- Cost and staffing: model use, platform and security engineering, test sets, the approval page and validation. Phase 1 does not start without an estimate you accept.
- Works council agreement on logging, where a site has one.
- The data protection impact assessment for the pilot.
- Our NIS2 entity status, whether SOX applies to us and whether we reach a KRITIS threshold.
- Legal's sign-off on the EU AI Act: none of the planned uses is high-risk. Transparency duties apply already, and the design marks AI output to meet them.

Details are in the [control mapping](../02-control-mapping/).

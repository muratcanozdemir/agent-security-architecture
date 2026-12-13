# CISO summary: AI agents at Helix Labs

Status: draft. Fictional company.

## What I need from you
1. Can we go ahead with phases 0 and 1: the foundations and one read-only, non-GxP pilot?
2. Are you happy to make it a rule that agents do not write directly to GxP records?
3. Could you help me name risk owners, and agree with me how much risk we accept?

## Why now
Teams are asking for agents that act in our internal systems. Without a shared design, each team chooses its own access, logging and limits, and we cannot show who did what.

## What I propose
One controlled route: agents run isolated, act with no more than the user's rights, reach tools only through a gateway that enforces policy, and leave a tamper-resistant record. I would use AWS managed services first, and open source where there is a clear gap.

## Top risks

| Risk | Inherent | Target | What it means |
|---|---|---|---|
| Wrong agent draft approved into a GxP record | 20 | **12** | Above appetite; GxP use waits for extra controls |
| Prompt injection steers an agent | 20 | 9 | Cannot be removed, only contained |
| Theft of runtime credentials | 20 | 8 | A published attack exists; strict roles required |
| Sensitive data leaves through a model call | 12 | 8 | Handled from the pilot: data classes per agent role and guardrails |

Target scores assume controls that are not yet built.

## Trade-offs

| I suggest we choose | We would give up |
|---|---|
| Managed AWS services | Easy portability |
| Human approval for changes | Speed and full automation |
| No direct GxP writes | The largest efficiency gain, for now |
| One enforcement point | Team freedom to wire tools directly |

## Plan
I would start with foundations (0 to 3 months), then a read-only pilot (3 to 6), controlled writes (6 to 12), and GxP read and draft (12 to 18). The details are in the [roadmap](../roadmap/) and [risk assessment](../risk-assessment/).

## What I don't know yet
I have not estimated cost or staffing. I also still need to find out our NIS2 entity status, whether SOX applies to us and whether we reach a KRITIS threshold.

On the EU AI Act, my first reading is that none of the planned uses is high-risk, and I would like Legal to confirm it. The transparency duties already apply, and our design does not yet mark AI-generated output. Details are in the [control mapping](../02-control-mapping/).

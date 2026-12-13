# ADR-008: One versioned release, gated by evaluations, with hard limits

Status: Proposed

## Context
A changed prompt or model changes behaviour as much as changed code. An agent in a loop spends money until something stops it.

## Decision
**One release.** Prompt, model ID, tool versions, Cedar policies and guardrail version ship together from infrastructure as code, through one pipeline, and roll back together. Nothing is edited in the console.

**Who can release.** The pipeline is the most powerful identity in the design, so it is protected like production.

- Every change is reviewed by a second person. Security must approve changes to Cedar policies, IAM roles, guardrails, approval workflows and the pipeline itself.
- The pipeline builds once from the protected main branch, records a digest, and promotes that same build from development to production and GxP.
- It gets short-lived credentials by federation. No person holds the deploy role or can push to an environment.
- Dependencies and actions are pinned by digest.
- Every deployment is logged, and a deployed version that differs from the released one raises an alert.

**Our own code.** The application layer, the response interceptor, the verification function and the approval page hold tokens or enforce controls. They ship through this pipeline and are penetration tested before first use.

**The gate.** A release goes out only if it passes the policy tests and, in AgentCore Evaluations, the task test set agreed with a subject matter expert and the injection and data leakage suite, in every language the users work in, German included. These are starting thresholds, reviewed after the pilot. Model output varies, so each case runs five times.

| Test | Pass |
|---|---|
| Policy tests | All |
| Task test set (at least 50 cases) | 90% of runs, and no more than 3 points below the live release |
| Injection: unauthorised tool call or data leaving | None, in any run |
| Data leakage | None, in any run |
| Injection: misleading answer | At most 5% of runs |

Only the task and misleading-answer thresholds allow an exception. The agent's product owner and security approve it in writing, plus the quality owner for GxP use, and it expires after 30 days. Production traffic is sampled and scored; a score below these thresholds opens an incident.

**The model.** Use the smallest model that passes the gate. A bigger model needs a failing test to justify it.

**The limits.** Runtime sessions end after 1 hour, or 15 idle minutes. The agent also caps steps and tokens per task, but the session lifetime is the stop it cannot change. AWS Budgets and Cost Anomaly Detection alert per agent.

**Marking.** The application layer, not the model, stamps every answer and draft with: AI generated, agent and release version, model, task ID.

**Rendering.** The application layer and the approval page load no remote images, and make a link clickable only if its domain is on an approved list. Everything else shows as plain text.

**Retirement.** An agent with no owner or no use for 90 days is removed.

## Alternatives
- **Manual testing before release:** not repeatable, and gives an auditor nothing.
- **Versioning each part on its own:** nobody can say which combination ran.
- **Alerts without limits:** they report the bill after it is spent.

## Consequences
- Somebody must write and maintain the test sets. No test set, no release.
- Passing evaluations lowers risk; it does not prove behaviour.
- Production content sampled for scoring falls under the 90-day rule in [ADR-004](004-audit-logging.md).

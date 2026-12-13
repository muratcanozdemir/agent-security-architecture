# ADR-003: Tool calls are denied by default and checked outside the agent

Status: Proposed

## Context
Instructions in a system prompt are not an access control. Injected text can override them.

## Decision
Agents call internal systems only through AgentCore Gateway. Policy in AgentCore evaluates Cedar rules on each call against agent, user, action, data class and environment. Only registered, version-pinned tools exist. There is one gateway per environment, because a gateway has one execution role.

**Policies are code.** Cedar lives in version control. The agent's product owner writes it, security approves it, the pipeline tests it and deploys it: log-only first, then enforce.

**Tool results are untrusted.** A response interceptor runs the Bedrock `ApplyGuardrail` prompt-attack and sensitive-data checks on everything a tool returns. If the check cannot run, the result is blocked.

**Oversight has three tiers.**

| Tier | Actions | Control |
|---|---|---|
| Autonomous | Reads and drafts | Policy only |
| Approve | Anything that changes data or sends something outside | A person sees the exact parameters and approves |
| Forbidden | Writes to GxP records, deletes, permission changes | No tool exists |

The write tool is a Step Functions workflow that waits for the approver, so the agent cannot skip the step. The approver is never the requester. Every write carries an idempotency key, so a retry cannot act twice.

**An approval can outlive the session.** The tool call returns a request ID at once, and the agent does not wait. An unanswered request expires after 24 hours as a refusal. The workflow keeps the exact parameters and performs the write itself, with a role limited to that one operation, not with the user's delegated token. Before writing it checks that:

- the parameters are the ones the approver saw;
- the requester is still active and still holds the right to make the change;
- the approver is still in the approver group;
- the agent is not quarantined;
- the decision is recorded in the archive ([ADR-004](004-audit-logging.md)).

If any check fails, or cannot run, nothing is written. The application layer shows the requester the outcome under the request ID.

## Alternatives
- **AWS Greenlight (preview) and Dogwood:** automated checking of policies, including call order. Worth trying on the non-GxP pilot as a second check. It stays out of the enforcement path until it is generally available. Order that matters today is enforced in the Step Functions workflow.
- **Guardrails in the prompt or model:** a useful extra layer, not enforceable.
- **Checks inside each tool:** required anyway, and not enough on their own.

## Consequences
- Bedrock Guardrails checks inside Policy are not available in Frankfurt, which is why the interceptor screens tool results.
- The interceptor adds latency to every tool call and is ours to maintain.
- Step Functions has no approval screen; we build a small approval page.
- The write step holds rights that no user token narrows, so each operation gets its own role and the checks above are tested.
- New tools need registration, an owner and a risk rating.
- Too many approvals cause rubber-stamping, so reads and drafts are exempt.

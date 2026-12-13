# ADR-003: Tool calls are denied by default and checked outside the agent

Status: Proposed

## Context
Instructions in a system prompt are not an access control. Injected text can override them.

## Decision
Agents call internal systems only through AgentCore Gateway. Only registered, version-pinned tools exist. There is one gateway per environment, because a gateway has one execution role.

The gateway authorises each call with the delegated token from [ADR-002](002-agent-identity.md). Policy in AgentCore evaluates Cedar rules on [what that request carries](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-authorization-flow.html): the user from the token subject, the agent from a token claim, the tool and its arguments. Environment is fixed by which gateway it is. Data class is assigned to each tool when it is registered and written into the policies; nothing classifies content at call time. Every rule checks that a claim exists before reading it, because a rule that errors is skipped, including a `forbid`.

**No shortcut around the user.** A system holding business data is called with the user's delegated token, through the gateway's on-behalf-of exchange, not with the gateway's execution role, which would give every user the same access. Systems and adapters accept calls only from the gateway or the approval workflow.

**Policies are code.** Cedar lives in version control. The agent's product owner writes it, security approves it, the pipeline tests it and deploys it: log-only first, then enforce.

**Tool results are untrusted.** A response interceptor runs the Bedrock `ApplyGuardrail` prompt-attack and sensitive-data checks on everything a tool returns. If the check cannot run, or cannot read the whole result, as with oversized or non-text content, the result is blocked.

**Oversight has three tiers.**

| Tier | Actions | Control |
|---|---|---|
| Autonomous | Reads and drafts | Policy only |
| Approve | Anything that changes data or sends something outside | A second person who may make that change sees the exact parameters and approves |
| Forbidden | Writes to GxP records, deletes, permission changes | No tool exists |

The write tool is a Step Functions workflow that waits for the approver, so the agent cannot skip the step. The approver is never the requester. Every write carries an idempotency key, so a retry cannot act twice.

**An approval can outlive the session.** The tool call returns a request ID at once, and the agent does not wait. An unanswered request expires after 24 hours as a refusal. The workflow keeps the exact parameters and performs the write itself, with a role limited to that one operation, not with the user's delegated token. Before writing it checks that:

- the parameters are the ones the approver saw;
- the target record is still the version the approver saw, and the write is conditional on that version;
- the requester is still active and still holds the right to make the change;
- the approver is still in the approver group and holds the right to approve it;
- the kill switch has not stopped the agent ([ADR-005](005-isolation-and-gxp.md));
- the decision is recorded in the archive ([ADR-004](004-audit-logging.md)).

Each write operation names how the target system answers the two rights questions without a user token. If it cannot, there is no write tool.

If any check fails, or cannot run, nothing is written. A system that offers no record version or conditional write gets no write tool. The application layer shows the requester the outcome under the request ID.

**The approval page is part of the control.** It is our code, and whoever controls it can try to approve anything.

- The approver signs in through the identity provider. The page takes their identity from that session, never from the request.
- The page's backend passes each decision, with the approver's short-lived identity token, to a small verification function. The function checks the token and answers the workflow with the verified claims only, so no token ends up in the execution history.
- Only that function's role may answer the write workflow (`states:SendTaskSuccess` and `states:SendTaskFailure`). An organisation policy denies it to everyone else. The task token never reaches the browser.
- It shows the parameters stored by the workflow, not text written by the agent, and sends back their hash.
- It cannot be framed, rejects cross-site requests and follows the rendering rules in [ADR-008](008-release-and-limits.md).
- It ships through the same pipeline and is penetration tested before the first write.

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

# ADR-003: Tool calls are denied by default and checked outside the agent

Status: Proposed

## Context
Instructions in a system prompt are not an access control. Injected text can override them.

## Decision
Agents call internal systems only through AgentCore Gateway, with Policy in AgentCore evaluating Cedar rules. Only registered, version-pinned tools are available. A policy engine checks each call against agent, user, action, data class and environment. Actions that change data or send anything outside need human approval showing the exact parameters. The write tool itself is a Step Functions workflow that waits for the approver, so the agent cannot skip the step.

Policies are drafted and checked with AWS Greenlight (preview) from written procedures and recorded tool calls. A named owner reviews each policy set, runs it in log-only mode, then enforces it. Enforcement stays in the gateway, so agents keep working if Greenlight is unavailable. Greenlight writes Dogwood, which extends Cedar with rules that depend on earlier calls in a session.

## Alternatives
- **Hand-written Cedar only:** the fallback if the preview is unsuitable; no automated check of call sequences.
- **Guardrails in the prompt or model:** useful as an extra layer, not enforceable.
- **Checks inside each tool:** needed anyway, but inconsistent as the only control.

## Consequences
- Bedrock Guardrails checks inside Policy are not available in Frankfurt; third-party providers are. Guardrails are therefore enforced on model calls ([ADR-001](001-model-gateway.md)), not on tool calls.
- Greenlight is a preview and subject to change. Do not rely on it for a GxP validation case until that is acceptable to the quality owner.
- Its checks cover what the policies allow, not what tools return or what IAM permits; "Inconclusive" is not a pass.
- The agent must send a new policy session ID for each task.
- Step Functions has no approval screen; a small approval page or chat integration must be built.
- If policies are written in natural language, review the generated Cedar and check where that inference runs.
- New tools need registration, an owner and a risk rating.
- Approvals slow work down. Too many cause rubber-stamping, so reads and drafts are exempt.

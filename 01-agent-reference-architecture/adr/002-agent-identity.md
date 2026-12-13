# ADR-002: Agents have their own identity and act on behalf of a user

Status: Proposed

## Context
A shared service account hides who asked for an action and usually has more rights than any user.

## Decision
Each agent has its own workload identity. For each task it receives a short-lived, narrowly scoped token naming both agent and user (OAuth 2.0 token exchange, RFC 8693, through AgentCore Identity). Effective rights are the overlap of the agent's and the user's rights. An agent never assumes a human's role.

Every agent role has a permissions boundary and is reviewed quarterly with IAM Access Analyzer. Human review cycles are too slow for permissions that change with every new tool.

The IAM agent and workload identity preview (SPIFFE based) is turned on where offered, so CloudTrail names the agent. No control depends on it.

## Alternatives
- **Service account per agent:** loses the user and over-grants. Rejected.
- **Pass the user's own token:** the agent gets everything the user can do. Rejected.

## Consequences
- Agents run on AgentCore Runtime platform V2 and callers authenticate with their own token, so the runtime [pins each session to its user](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-sessions.html). Platform V1 does not, and is not used.
- Approved writes are the exception to delegation: they run after the token may have expired, under the rules in [ADR-003](003-tool-access.md).
- Actions are attributable and access follows joiner, mover and leaver processes.
- A system that cannot accept delegated tokens gets an adapter at the tool gateway, or no agent.
- There are no unattended agents in this roadmap.

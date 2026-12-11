# ADR-002: Agents have their own identity and act on behalf of a user

Status: Proposed

## Context
A shared service account hides who asked for an action and usually has more rights than any user.

## Decision
Each agent has a workload identity. For each task it receives a short-lived, narrowly scoped token naming both agent and user (OAuth 2.0 token exchange, RFC 8693, through AgentCore Identity). Effective rights are the overlap of the agent's and the user's rights.

For calls to AWS services, each runtime and gateway also gets an IAM agent and workload identity (preview, SPIFFE based). Resource policies and Cedar rules can then name one agent even when roles are shared, and CloudTrail records it. This identifies the agent; the on-behalf-of token still carries the user.

## Alternatives
- **Service account per agent:** simple, but loses the user and over-grants.
- **Pass the user's own token:** keeps the user, but the agent gets everything the user can do.

## Consequences
- IAM agent identity is a preview: roles stay least-privilege and separate per agent, so nothing depends on it alone.
- The runtime must bind each session to its user.
- Actions are attributable and access follows joiner, mover and leaver processes.
- Target systems must accept delegated tokens; older ones need an adapter at the tool gateway.
- Unattended agents need a named human owner in place of a requesting user.

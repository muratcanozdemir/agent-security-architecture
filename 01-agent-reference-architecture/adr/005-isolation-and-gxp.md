# ADR-005: Isolated, forgetful runtime, and no direct agent writes to GxP records

Status: Proposed

## Context
Agents process untrusted content and may run generated code. GxP records need validated processes and accountable people.

## Decision
Each task runs in its own AgentCore Runtime session (a dedicated microVM) in VPC mode, with egress only to Bedrock and the tool gateway. Nothing survives the session: no AgentCore Memory, no shared state.

Agents may read GxP records and prepare drafts. A person reviews and commits the change in the validated system, under their own identity and with that system's signature.

Each agent gets its own execution role, never a default one. Instance metadata requires IMDSv2. Every agent is recorded in AWS Agent Registry.

**Kill switch.** The security operations on-call may quarantine an agent in Agent Registry without asking anyone. Quarantine [stops sessions and blocks new ones](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-quarantining-records.html), but does not revoke the execution role, so the runbook removes the role's permissions in the same step.

## Alternatives
- **Long-running shared runtime:** state and compromise carry between tasks. Rejected.
- **Strands Box inside the runtime (preview):** checks each file, command and request against policy. Revisit when generally available.
- **Validated agent writing directly:** validating non-deterministic behaviour is not defensible now.

## Consequences
- Code in the microVM can read the execution role credentials, so that role gets model and gateway access only.
- Users repeat context that a memory would have kept.
- Less automation in GxP processes.
- Sandbox start-up adds latency.

# ADR-005: Isolated, forgetful runtime, and no direct agent writes to GxP records

Status: Proposed

## Context
Agents process untrusted content and may run generated code. GxP records need validated processes and accountable people.

## Decision
Each task runs in its own AgentCore Runtime session (a dedicated microVM) in VPC mode with no internet route. It reaches only the VPC endpoints it needs: Bedrock, the tool gateway, identity, logging and traces, and image pull. Nothing survives the session: no AgentCore Memory, no shared state.

Agents may read GxP records and prepare drafts. A person reviews and commits the change in the validated system, under their own identity and with that system's signature.

Each agent gets its own execution role, never a default one. Stolen credentials and foreign credentials are both contained:

- The role's model and gateway permissions work only from the agent VPC (`aws:SourceVpc`), so credentials taken out of it are refused.
- Endpoint policies, where the endpoint supports them, admit only principals and resources of our organisation, so keys planted by an attacker cannot carry data out.

Instance metadata requires IMDSv2. Every agent is recorded in AWS Agent Registry, with [auto-detection](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-quarantining-records.html) on, without which it cannot be quarantined.

**Kill switch.** The security operations on-call may stop an agent without asking anyone, by running one automation that:

1. attaches an explicit deny to its execution role, which also applies to credentials already issued;
2. stops the identity provider issuing tokens for the agent and adds a gateway rule refusing it, because the role deny does not touch tokens it already holds;
3. stops its pending approvals, so nothing it asked for can still be written;
4. quarantines it in Agent Registry, which [stops sessions and blocks new ones](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-quarantining-records.html).

Steps 1 to 3 do not depend on the registry. Quarantine is asynchronous and can take more than 5 minutes, so it comes last. The drill measures the time until the agent can do nothing.

## Alternatives
- **Long-running shared runtime:** state and compromise carry between tasks. Rejected.
- **Strands Box inside the runtime (preview):** checks each file, command and request against policy. Revisit when generally available.
- **Validated agent writing directly:** validating non-deterministic behaviour is not defensible now.

## Consequences
- Code in the microVM can read the execution role credentials, so that role gets model and gateway access only.
- Users repeat context that a memory would have kept.
- Less automation in GxP processes.
- Sandbox start-up adds latency.

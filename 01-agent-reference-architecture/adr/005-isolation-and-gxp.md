# ADR-005: Isolated runtime, and no direct agent writes to GxP records

Status: Proposed

## Context
Agents process untrusted content and may run generated code. GxP records need validated processes and accountable people.

## Decision
Each task runs in its own AgentCore Runtime session (a dedicated microVM) in VPC mode, with egress only to Bedrock and the tool gateway. Agents may read GxP records and prepare drafts. A person reviews and commits the change in the validated system under their own identity.

Each agent gets its own custom execution role, never a default one. Instance metadata must require IMDSv2. Every agent is recorded in AWS Agent Registry, which can quarantine a misbehaving one by stopping its sessions and denying new ones.

## Alternatives
- **Strands Box inside the runtime (preview):** checks each file, command and request against policy; revisit when generally available.
- **Long-running shared runtime:** cheaper; state and compromise carry between tasks.
- **Validated agent writing directly:** possible later for narrow cases, but validating non-deterministic behaviour is hard to justify now.

## Consequences
- Code in the microVM can read the execution role credentials, so that role gets only model and gateway access.
- Less automation in GxP processes.
- Sandbox start-up adds latency and platform work.
- Revisit when there is evidence for a specific, bounded use case.

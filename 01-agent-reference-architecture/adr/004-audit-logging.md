# ADR-004: Append-only audit log of decisions and actions

Status: Proposed

## Context
Investigations and GxP review need to show who did what, when and why it was allowed.

## Decision
CloudTrail, Bedrock invocation logs, AgentCore logs in CloudWatch and the approval workflow are delivered to S3 with Object Lock in a separate log archive account, queried with Athena. The records cover: time, agent and version, user, model and version, tool and parameters, policy version, decision, approver. Prompts and responses are stored separately with tighter access and shorter retention, linked by task ID. Agents cannot write to or read the log directly.

## Alternatives
- **CloudTrail Lake:** closed to new customers.
- **Application logs per agent:** incomplete and editable by the system being audited.
- **Keep full content forever:** easier investigation, higher privacy and breach exposure.

## Consequences
- Correlating records from several services needs a task ID passed through every call.
- Verify during build that policy decisions appear in the logs in enough detail.
- Object Lock in compliance mode cannot be shortened, so settle retention before enabling it.
- Retention must be set per record type with quality and privacy owners.
- If the log is unavailable, changing actions stop.
- The log explains decisions; it cannot make model output reproducible.

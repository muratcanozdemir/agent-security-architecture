# ADR-004: Append-only audit log of decisions and actions

Status: Proposed

## Context
Investigations and GxP review need to show who did what, when and why it was allowed.

## Decision
CloudTrail, Bedrock invocation logs, AgentCore Observability traces and the approval workflow are delivered to S3 with Object Lock in a separate log archive account, replicated to a second EU Region, and queried with Athena. One task ID runs through every call. Agents cannot write to or read the archive directly.

Bedrock [writes invocation logs only to its own account and Region](https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html). Each agent account therefore has a local, versioned bucket that replicates to the archive, where Object Lock applies. In the local bucket, organisation policies leave removal to a 7 day lifecycle rule. They also stop anyone but security operations from changing the logging configuration, the bucket or its replication. Replication failures raise an alert.

CloudTrail and log delivery are asynchronous, so they cannot show in time that logging works. Before a write, the approval workflow therefore puts its own decision record in the archive and waits for success. If that fails, nothing is written. It records the outcome afterwards. Its role may add these records, and cannot read or delete any.

Each record holds: time, agent and release version, user, model and version, tool and parameters, policy version, decision, approver.

| Record | Retention |
|---|---|
| Decision and action records | 7 years |
| Full prompts and responses, including copies in traces and local logs, stored apart with tighter access | 90 days |
| Anything linked to a GxP record | As long as that record |

Object Lock runs in governance mode during the pilot. It moves to compliance mode when the quality and privacy owners sign the retention table, before any GxP use.

## Alternatives
- **CloudTrail Lake:** closed to new customers.
- **Application logs per agent:** incomplete and editable by the system being audited.
- **Keep full content forever:** more privacy and breach exposure than it is worth.

## Consequences
- Every service and tool must pass the task ID on.
- The pilot's exit test reconstructs one action from the archive alone, including the policy decision.
- Compliance mode cannot be shortened.
- If the archive cannot take the decision record, changing actions stop.
- Prompts exist in two places for up to 7 days, and the local copy is protected by policy, not by Object Lock.
- The pilot tests delivery and replication end to end.
- The log explains decisions; it cannot make model output reproducible.

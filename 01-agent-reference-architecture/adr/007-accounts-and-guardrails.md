# ADR-007: Separate accounts, with guardrails set above the workload

Status: Proposed

## Context
Controls that a workload team can edit are not a boundary. The Well-Architected Framework places account structure and permission guardrails above the workload ([FND02-BP06](https://docs.aws.amazon.com/wellarchitected/latest/framework/fnd02-bp06.html)).

## Decision
AWS Organizations with these accounts: log archive, security tooling, deployment (the release pipeline), and three separate agent accounts for development, production and GxP. No workload runs in the management account. The one resource it holds is the organisation-enforced guardrail, which AWS requires to be [created there](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-enforcements.html). People sign in through IAM Identity Center, federated with the company identity provider.

Organisation policies deny:

- Regions outside the EU, allowing for the EU inference profile destinations and global services.
- Bedrock API keys.
- Every `bedrock-mantle` action.
- Changing model invocation logging, its local bucket or its replication, except by security operations.
- Answering the write workflow, except by the approval page's verification function.
- Changing agents, tools, policies or approval workflows, except by the pipeline's deploy role and, to stop an agent, security operations.
- Turning off CloudTrail, AWS Config or GuardDuty, or changing the log archive.
- Lifting a quarantine, except by security operations.

One break-glass role covers a failed pipeline or identity provider, so it depends on neither. It needs two people, alerts security operations on use and is tested twice a year.

GuardDuty, Security Hub and AWS Config run in every account and report to security tooling. KMS customer managed keys are separate per data class.

## Alternatives
- **One account with tags and IAM:** one policy mistake crosses every environment. Rejected.
- **GxP and non-GxP together:** every non-GxP change would fall under validation. Rejected.

## Consequences
- More accounts to set up, all from code.
- A policy mistake at organisation level affects everyone, so changes are tested on the development account first.
- This is phase 0, before the first agent.

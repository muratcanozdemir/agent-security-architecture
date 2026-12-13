# ADR-001: Amazon Bedrock is the only model access point

Status: Proposed

## Context
Teams could call model providers directly. That spreads provider keys and leaves no single place to filter data, log calls or set limits.

## Decision
Agents call Amazon Bedrock through a VPC endpoint. We run no model gateway.

- **Floor:** one guardrail, enforced on every model call through an [AWS Organizations Bedrock policy](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-enforcements.html). No team can switch it off.
- **Per data class:** separate IAM roles, limited to approved models and to the required guardrail with the `bedrock:GuardrailIdentifier` condition key.
- **No keys:** a service control policy denies Bedrock API keys. Agents use role credentials only.
- **Residency:** EU inference profiles only.
- **Cost:** one application inference profile per agent, tagged with its owner.
- **Logging:** model invocation logging on. It is off by default. [ADR-004](004-audit-logging.md) covers where it goes.
- **One endpoint:** [invocation logging covers only `bedrock-runtime`](https://docs.aws.amazon.com/bedrock/latest/userguide/model-invocation-logging.html), so a service control policy denies every `bedrock-mantle` action.
- **Language:** every guardrail uses the Standard tier with the EU guardrail profile. The [Classic tier screens prompt attacks only in English, French and Spanish](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-supported-languages.html).

## Alternatives
- **AgentCore Gateway inference targets:** one front door for models and tools. It adds a hop and a dependency to every model call, and IAM and Organizations already give us the controls. We adopt it on the day a non-Bedrock provider is approved, not before.
- **Self-hosted gateway (for example LiteLLM):** another critical service to patch, scale and defend. Rejected.
- **Direct provider SDKs:** every agent holds a key and repeats the controls. Rejected.
- **Shared library:** the agent can bypass it and still holds the key. Rejected.

## Consequences
- No gateway to operate. Model choice is limited to Bedrock.
- Data-class separation follows roles, not the content of each request.
- The enforced guardrail cannot include automated reasoning checks.
- Invocation logs hold full prompts and get the same protection as the data.
- Guardrail checks may run in any of the [EU profile's Regions](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-cross-region-support.html), all inside the EU.
- A model offered only through `bedrock-mantle` cannot be used.

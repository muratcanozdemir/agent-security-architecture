# ADR-001: All model traffic goes through one gateway

Status: Proposed

## Context
Teams could call model providers directly. That spreads provider keys and leaves no single place to filter data, log calls or set limits.

## Decision
Amazon Bedrock is the single model access point; no separate gateway is run. Agents reach it through a VPC endpoint. IAM limits each role to approved models and, with the `bedrock:GuardrailIdentifier` condition key, denies calls that skip the required guardrail. Data classes are separated by giving them different roles. Model invocation logging is turned on (it is off by default). EU inference profiles keep inference in Europe. No provider API keys exist.

## Alternatives
- **AgentCore Gateway inference targets:** puts model calls behind the same gateway and policy engine as tools, with fallback routing. The strongest alternative; compare before building.
- **Self-hosted gateway (for example LiteLLM):** needed if non-Bedrock providers are required; another critical service to run.
- **Direct provider SDKs:** fastest to start; controls must be repeated in every agent.
- **Shared library:** consistent, but the agent can bypass it and still holds the key.

## Consequences
- No gateway to operate; model choice is limited to Bedrock.
- Data-class separation is coarse: it follows roles, not the content of each request.
- Invocation logs hold full prompts and need the same protection as the data.

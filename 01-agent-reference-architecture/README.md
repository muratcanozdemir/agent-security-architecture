# AI agents in a regulated lab company

Status: draft. Company, systems and data are fictional.

## Scenario
Helix Labs is a fictional, mid-sized life sciences company. Teams want AI agents that read lab and business data and take actions in internal systems. Some of those systems hold GxP records.

## Goals
- Every agent action can be traced to an agent, a user and a decision.
- An agent never has more access than the user it acts for.
- A compromised prompt, document or tool cannot reach data or actions outside the task.
- Models can be replaced without redesigning the controls.

## Out of scope
Model training, model quality evaluation, physical security, instrument networks.

## Architecture

AWS managed services first, in `eu-central-1`; see [ADR-006](adr/006-managed-first.md).

```mermaid
flowchart LR
  U[User] --> IdP[Identity provider]
  U --> R
  subgraph Z1[Agent zone: untrusted]
    R[C1 AgentCore Runtime]
  end
  subgraph Z2[Control zone]
    MG[C3 Bedrock and Guardrails]
    TG[C4 AgentCore Gateway]
    PE[C5 AgentCore Policy]
    AP[C6 Step Functions approval]
    AR[C8 Agent Registry]
    GL[AWS Greenlight preview: drafts and verifies policy]
  end
  subgraph Z3[Data zone]
    S[Business and lab systems]
    G[GxP record systems]
  end
  IdP -. C2 AgentCore Identity .-> R
  R -- VPC endpoint --> MG
  R --> TG
  AR -. inventory, quarantine .-> R
  TG --> PE
  GL -. approved policies .-> PE
  TG -- reads --> S
  TG -- writes --> AP --> S
  TG -- read, draft only --> G
  MG --> L[(C7 S3 Object Lock log archive)]
  TG --> L
  AP --> L
```

| ID | Component | AWS service | Decision |
|----|-----------|-------------|----------|
| C1 | Agent runtime sandbox | Bedrock AgentCore Runtime (one microVM per session), VPC mode | [ADR-005](adr/005-isolation-and-gxp.md) |
| C2 | Identity | AgentCore Identity with on-behalf-of token exchange; IAM agent and workload identity (preview) | [ADR-002](adr/002-agent-identity.md) |
| C3 | Model access | Amazon Bedrock, Bedrock Guardrails, IAM, VPC endpoint | [ADR-001](adr/001-model-gateway.md) |
| C4 | Tool gateway | AgentCore Gateway | [ADR-003](adr/003-tool-access.md) |
| C5 | Policy engine | Policy in AgentCore; AWS Greenlight (preview) to draft and verify policies | [ADR-003](adr/003-tool-access.md) |
| C6 | Human approval | AWS Step Functions task token, behind a gateway target | [ADR-003](adr/003-tool-access.md) |
| C7 | Audit log | CloudTrail, Bedrock invocation logs, CloudWatch, S3 Object Lock in a separate account | [ADR-004](adr/004-audit-logging.md) |
| C8 | Inventory and quarantine | AWS Agent Registry | [ADR-005](adr/005-isolation-and-gxp.md) |

## Trust assumptions
The agent runtime is untrusted. Model output and retrieved content are untrusted input. Controls sit outside the agent, where a prompt cannot change them.

## Threats

| ID | Threat | Controls | What remains |
|----|--------|----------|--------------|
| T1 | Prompt injection in a retrieved document | C1, C4, C5, C6 | Misleading text can still mislead the user |
| T2 | Agent exceeds the user's rights | C2, C5 | Over-broad user rights carry over |
| T3 | Data leaves through a model call | C3 | Classification errors |
| T4 | Malicious or changed tool | C4 | A trusted tool compromised upstream |
| T5 | Action cannot be reconstructed | C7 | Model behaviour is not reproducible |
| T6 | Gateway outage stops all agents | Regional managed services, manual fallback | Reduced service during failover |
| T7 | A prompt makes a tool fetch the runtime's role credentials ([AgentCorruption](https://labs.zenity.io/post/agentcorruption-how-a-single-prompt-collapsed-the-entire-cloud-security-model), October 2026) | Custom least-privilege role per agent, IMDSv2, C1 egress limits | Whatever that one role can reach |

## Further reading
- [OWASP Securing Agentic Applications v2](https://genai.owasp.org/resource/securing-agentic-applications-v2/) (November 2026)
- [CISA: defending against agentic offensive frameworks](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks) (November 2026)

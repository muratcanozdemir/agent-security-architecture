# AI agents in a regulated lab company

Status: draft. Company, systems and data are fictional.

## Scenario
Helix Labs is a fictional, mid-sized life sciences company. Teams want AI agents that read lab and business data and take actions in internal systems. Some of those systems hold GxP records.

## Goals
- Every agent action can be traced to an agent, a user and a decision.
- An agent never has more access than the user it acts for.
- A compromised prompt, document or tool cannot reach data or actions outside the task.
- No agent, prompt, model or policy change reaches users without passing its evaluations.
- Every agent can be stopped in one action.

## Out of scope
Model training, physical security, instrument networks, multi-agent systems.

## Position

One agent does one job. A person approves every change. Controls sit outside the agent. Agents keep no memory between tasks. In the terms of the [Agentic AI Security Scoping Matrix](https://aws.amazon.com/blogs/security/the-agentic-ai-security-scoping-matrix-a-framework-for-securing-autonomous-ai-systems/), this is Scope 2, prescribed agency, and it stays there for this roadmap.

## Architecture

AWS managed services first, in `eu-central-1`; see [ADR-006](adr/006-managed-first.md). Accounts and organisation guardrails are in [ADR-007](adr/007-accounts-and-guardrails.md).

```mermaid
flowchart TB
  U[User] --> IdP[Identity provider]
  U --> M[C10 application layer: marks and filters output]
  M <--> R
  V[Approver] --> IdP
  V --> UI
  subgraph Z1["Agent zone: untrusted#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;#160;"]
    R[C1 AgentCore Runtime]
  end
  subgraph Z2[Control zone]
    MG[C3 Bedrock and Guardrails]
    TG[C4 AgentCore Gateway and response interceptor]
    PE[C5 AgentCore Policy]
    UI[C11 Approval page]
    AP[C6 Step Functions approval]
    AR[C8 Agent Registry]
    CI[C9 Release pipeline and AgentCore Evaluations]
  end
  subgraph Z3[Data zone]
    S[Business and lab systems]
    G[GxP record systems]
  end
  IdP -. C2 AgentCore Identity .-> R
  R -- VPC endpoint --> MG
  R --> TG
  AR -. inventory, quarantine .-> R
  CI -. deploys .-> R
  CI -. deploys reviewed Cedar .-> PE
  TG --> PE
  TG -- reads --> S
  TG -- writes --> AP --> S
  UI -- decision --> AP
  TG -- read, draft only --> G
  MG -- local bucket, replicated --> L[(C7 S3 Object Lock log archive)]
  TG --> L
  AP --> L
```

| ID | Component | AWS service | Decision |
|----|-----------|-------------|----------|
| C1 | Agent runtime sandbox | Bedrock AgentCore Runtime (one microVM per session), VPC mode, no internet egress | [ADR-005](adr/005-isolation-and-gxp.md) |
| C2 | Identity | AgentCore Identity with on-behalf-of token exchange | [ADR-002](adr/002-agent-identity.md) |
| C3 | Model access | Amazon Bedrock, organisation-enforced Bedrock Guardrails, IAM, VPC endpoint | [ADR-001](adr/001-model-gateway.md) |
| C4 | Tool gateway | AgentCore Gateway, with a response interceptor that screens tool results | [ADR-003](adr/003-tool-access.md) |
| C5 | Policy engine | Policy in AgentCore, Cedar in version control | [ADR-003](adr/003-tool-access.md) |
| C6 | Human approval | AWS Step Functions task token, behind a gateway target | [ADR-003](adr/003-tool-access.md) |
| C7 | Audit log and traces | CloudTrail, Bedrock invocation logs, AgentCore Observability, S3 Object Lock in a separate account | [ADR-004](adr/004-audit-logging.md) |
| C8 | Inventory and quarantine | AWS Agent Registry | [ADR-005](adr/005-isolation-and-gxp.md) |
| C9 | Release pipeline and evaluations | Infrastructure as code, AgentCore Evaluations | [ADR-008](adr/008-release-and-limits.md) |
| C10 | AI output marking and safe rendering | Outside the agent: provenance fields on every answer and draft; no remote images or unapproved links | [ADR-008](adr/008-release-and-limits.md) |
| C11 | Approval page | Our own web application; signs in through the identity provider | [ADR-003](adr/003-tool-access.md) |

## Trust assumptions
The agent runtime is untrusted. Model output and retrieved content are untrusted input. Controls sit outside the agent, where a prompt cannot change them.

## Threats

| ID | Threat | Controls | What remains |
|----|--------|----------|--------------|
| T1 | Prompt injection in a retrieved document | C1, C4, C5, C6 | Misleading text can still mislead the user |
| T2 | Agent exceeds the user's rights | C2, C5 | Over-broad user rights carry over |
| T3 | Data leaves through a model call | C3 | Classification errors |
| T4 | Malicious or changed tool | C4, C9 | A trusted tool compromised upstream |
| T5 | Action cannot be reconstructed | C7 | Model behaviour is not reproducible |
| T6 | Gateway or Region outage stops agents | Multi-AZ managed services, manual process | Agents are unavailable until the Region recovers |
| T7 | A prompt makes a tool fetch the runtime's role credentials ([AgentCorruption](https://labs.zenity.io/post/agentcorruption-how-a-single-prompt-collapsed-the-entire-cloud-security-model), October 2026) | Custom least-privilege role per agent with a permissions boundary, usable only from the agent VPC; IMDSv2; endpoint policies; no internet egress | Whatever that one role can reach from inside the VPC |
| T8 | Injected text makes the model emit a link or image address that carries data out when the screen renders it | C10 | A user copies an address and opens it |
| T9 | A forged or altered approval through a compromised approval page | C6, C11 | A compromised page can show one thing and submit another for a signed-in approver |
| T10 | A compromised pipeline or insider releases a harmful prompt, tool or policy | C9, organisation policies | Two colluding people, or a compromised CI platform |

## Not yet proven

The design relies on these. Each is tested before anything depends on it, and a failed test changes the design.

| Assumption | Test | Phase |
|---|---|---|
| The identity provider and each target system support on-behalf-of token exchange | Exchange a token and call the system as a user with limited rights | 0 |
| Registry auto-detection and quarantine are generally available in `eu-central-1` | Check, then quarantine a test agent. If not, the kill switch runs without step 4 | 0 |
| Invocation logs replicate completely into the locked archive | Compare calls made with records archived | 1 |
| The response interceptor screens large results fast enough | Load test with the pilot's largest documents | 1 |
| Guardrails catch prompt attacks in German well enough | German injection suite in the release gate | 1 |
| A kill switch stops token use as well as role use | Drill with a token issued just before the stop | 1 |

## Well-Architected position

Mapped to selected best practices of the [Agentic AI Lens](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentic-ai-lens.html). This is design intent, not a full lens review: nothing is built.

| Pillar | What the design does | Best practices |
|---|---|---|
| Operational excellence | One pipeline, one versioned release, evaluations as the gate, end-to-end traces | AGENTOPS02-BP03, AGENTOPS03-BP02, AGENTOPS05-BP01, AGENTOPS06-BP01 |
| Security | Separate agent identities, deny-by-default tool calls, screened inputs, containment | AGENTSEC02-BP01, AGENTSEC03-BP02, AGENTSEC07-BP04, AGENTSEC08-BP01 |
| Reliability | Narrow agents, tiered oversight, idempotent writes, manual fallback | AGENTREL02-BP01, AGENTREL02-BP05, AGENTREL06-BP02, AGENTREL06-BP04 |
| Performance efficiency | Smallest model that passes the evaluations | AGENTPERF02-BP02 |
| Cost optimisation | Hard session limits, cost attributed per agent, anomaly alerts | AGENTCOST05-BP01, AGENTCOST07-BP01, AGENTCOST07-BP02 |
| Sustainability | Unused agents are retired | AGENTSUS03-BP04 |

### What this design refuses

| Refused | Reason |
|---|---|
| Long-term agent memory | It is a write path from untrusted content into future tasks |
| Multi-agent orchestration | Each hop adds a trust boundary that nobody here needs yet |
| A second Region for agents | Agents assist a process that already works by hand |
| A preview service in the enforcement path | A control that can be withdrawn is not a control |
| Direct agent writes to GxP records | Non-deterministic behaviour is not something we can validate |

## Further reading
- [OWASP Securing Agentic Applications v2](https://genai.owasp.org/resource/securing-agentic-applications-v2/) (November 2026)
- [CISA: defending against agentic offensive frameworks](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks) (November 2026)

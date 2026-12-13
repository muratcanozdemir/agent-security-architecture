# Control mapping

Status: draft study exercise on the [reference architecture](../01-agent-reference-architecture/). It is not an audit, a certification statement or legal advice. A mapping shows that a design element *supports* a requirement, not that the requirement is met.

AWS and open source tooling is chosen in [ADR-006](../01-agent-reference-architecture/adr/006-managed-first.md).

Sources: ISO/IEC 27001:2022 Annex A; Directive (EU) 2022/2555 (NIS2) Article 21(2); EU GMP Annex 11 (2011 version; a revision has been in consultation, so check which applies); Regulation (EU) 2024/1689 (AI Act) as amended by [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) (Digital Omnibus on AI); ISO/IEC 42001:2023; Sarbanes-Oxley Act sections 302 and 404; BSI-Gesetz and BSI-KritisV (KRITIS).

## How evidence is collected

| Need | Tool | Limit |
|---|---|---|
| Continuous ISO 27001 Annex A checks | AWS Config conformance pack "ISO/IEC 27001:2022 - Annex A" | Checks resource configuration only |
| Agent policy verification, role and network checks | AWS Greenlight (preview) | Preview; verifies policies, not compliance; role check misses broad Bedrock model access |
| EU AI Act technical checks | AWS Config managed pack [EU AI Act](https://docs.aws.amazon.com/config/latest/developerguide/managed-cpack-eu-ai-act.html) | Maps Articles 9, 10, 12 and parts of 15, which are duties for high-risk systems |
| ISO/IEC 42001 technical checks | AWS Config managed pack [ISO/IEC 42001:2023](https://docs.aws.amazon.com/config/latest/developerguide/managed-cpack-iso-42001-2023.html) | Annex A groups A.4 to A.7 and A.9 only; checks resource configuration |
| AI resource posture | Security Hub CSPM, AI Security Best Practices standard | Not a mapping to the three sources |
| NIS2 and Annex 11 checks | Prowler (`nis2_aws`, `iso27001_2022_aws`, `gxp_eu_annex_11_aws`) | Mapping content not yet reviewed |
| AWS as a supplier | AWS Artifact audit reports; AgentCore is in AWS's ISO 27001 scope | Covers AWS's side of shared responsibility only |
| Risk register, process evidence, gaps | CISO Assistant Community | Entries are manual; no Annex 11 framework listed |

## Design to requirements

| Design element | ISO 27001 Annex A | NIS2 21(2) | Annex 11 | Evidence source | Gap |
|---|---|---|---|---|---|
| C1 AgentCore Runtime, VPC mode | 8.20, 8.22, 8.27 | (e) | 12 | Config rules, VPC settings, Greenlight network check, test results | Escape testing not defined |
| C2 AgentCore Identity | 5.15, 5.16, 5.18, 8.2, 8.5 | (i), (j) | 12 | Identity provider reports, IAM Access Analyzer | Access review cycle not defined |
| C3 Bedrock, Guardrails, IAM | 5.14, 5.23, 8.12 | (d), (e) | 3 | IAM policies, guardrail versions, Artifact reports | Model provider terms not assessed |
| C4 AgentCore Gateway | 5.9, 8.9, 8.32 | (e), (i) | 4, 10 | Infrastructure code, change records | Validation approach missing |
| C5 Policy in AgentCore | 5.15, 8.3 | (i) | 12 | Versioned policies, Greenlight check results, approvals | Policy owner not named |
| C6 Step Functions approval | 5.3 | (i) | 2 | Execution history, training records | Electronic signature (Annex 11 §14) not designed |
| C7 CloudTrail, S3 Object Lock | 5.28, 5.33, 8.15, 8.16 | (b), (f) | 9 | Object Lock settings, log samples, alarms | Retention periods and log review not set |
| C8 Agent Registry | 5.9, 5.26 | (b), (i) | 11, 13 | Registry records, quarantine events | Quarantine authority not assigned |

Services help with evidence. They do not validate a GxP system or make an organisation compliant.

## Not covered by the design

| Topic | ISO 27001 | NIS2 | Annex 11 | Next step |
|---|---|---|---|---|
| Risk assessment | Clause 6.1 | 21(2)(a) | 1 | Done in draft: [risk assessment](../risk-assessment/); owners must accept it |
| Incident response and reporting | 5.24, 5.26 | 21(2)(b), 23 | 13 | Agent playbook covering fast, agent-driven attacks, GuardDuty and Security Hub alerts; NIS2 24 h early warning, 72 h notification, final report in one month |
| Continuity and backup | 5.30, 8.13, 8.14 | 21(2)(c) | 16 | AWS Backup, recovery targets, test a regional failure |
| Supplier security | 5.19 to 5.22 | 21(2)(d) | 3 | AWS Artifact for AWS; assess other tool and model providers |
| Vulnerability handling | 8.8 | 21(2)(e) | none specific | Amazon Inspector for images and dependencies; set fix deadlines |
| Cryptography | 8.24 | 21(2)(h) | none specific | AWS KMS keys per data class; write the encryption standard |
| Training | 6.3 | 21(2)(g) | 2 | Training for users and approvers |
| Privacy | 5.34 | outside 21(2); see GDPR | none specific | Data protection impact assessment |
| Periodic review | Clause 9 | 21(2)(f) | 11 | Annual review of architecture and ADRs |

## EU AI Act

### Risk class by agent use

This is a first reading for Legal to confirm. It assumes Helix Labs builds the agents and puts them into service itself, which makes it their provider.

| Agent use (roadmap phase) | Risk class | Why | Duties |
|---|---|---|---|
| Read-only non-GxP pilot (1) | Not high-risk; transparency duties | Matches no Annex III area and no Annex I product | Article 4 AI literacy; Article 50 |
| Writes with approval, non-GxP (2) | Not high-risk; transparency duties | Same; human approval does not change the class | Article 4; Article 50 |
| GxP read and draft (3) | Not high-risk; transparency duties | GxP use is not by itself a high-risk category | Article 4; Article 50; GxP rules apply separately |

The class follows the intended purpose, so a new use needs a new check. These would change the answer:

- Recruiting, allocating tasks to staff, or monitoring or evaluating their performance: high-risk under Annex III point 4.
- Acting as, or as a safety component of, a medical device or in vitro diagnostic that needs third-party assessment: high-risk under Annex I.
- Any practice prohibited by Article 5: not allowed.

The research exemption (Article 2(6)) covers systems built and used only for scientific research. General business agents do not fit it.

### Dates after the Digital Omnibus

The Omnibus was published on 24 July 2026 and is in force.

| Obligation | Applies from | Relevance |
|---|---|---|
| Prohibited practices and AI literacy (Articles 5 and 4) | 2 February 2025 | Now. The Omnibus softened Article 4 to taking measures that support literacy |
| General-purpose AI model duties | 2 August 2025 | Falls on the model providers |
| Transparency (Article 50) | 2 August 2026 | Now, including for the pilot |
| New prohibitions on intimate imagery and child abuse material | 2 December 2026 | Now; outside the intended uses |
| High-risk, Annex III | 2 December 2027 (was 2 August 2026) | Only if a use becomes high-risk |
| High-risk, Annex I | 2 August 2028 (was 2 August 2027) | Only if a use becomes high-risk |

The Omnibus gave generative systems already on the market until 2 December 2026 to mark their output. That does not help agents built now.

### What the design still needs

- Tell users they are interacting with AI (Article 50(1)), in the chat interface and on the approval page.
- Mark generated text as artificially generated in a machine-readable way (Article 50(2)). **The architecture has no control for this.** Legal should also say whether the exception for assistive editing applies to any use.
- Record the classification of each use in AWS Agent Registry.

## ISO/IEC 42001

It is a voluntary management system standard. Certification does not show compliance with the AI Act.

| Annex A group | Design support | Gap |
|---|---|---|
| A.2 Policies, A.3 Internal organisation | Named risk owners in the [risk assessment](../risk-assessment/) | No AI policy; roles not assigned |
| A.4 Resources | C8 Agent Registry, infrastructure code | Data and staff resources not documented |
| A.5 Impact assessment | Threat list and risk register | No assessment of impact on individuals and society |
| A.6 Life cycle | C7 event logs, C4 version pinning, roadmap exit criteria | Model evaluation is out of scope of the architecture |
| A.7 Data | Data classes per agent role (C3) | Data quality and provenance not covered |
| A.8 Information for interested parties | None | User notice, documentation and incident communication |
| A.9 Use of AI systems | C5 policies, C6 human approval | Intended use not written per agent |
| A.10 Third parties and customers | AWS Artifact | Model provider responsibilities not assessed |

## SOX

SOX applies if Helix Labs, or its parent, reports to the US SEC. That is not decided in this scenario. If it applies, an agent is in scope when it can affect financial reporting, for example by writing to ERP, billing or procurement systems.

| IT general control area | Design support | Gap |
|---|---|---|
| Access to programs and data | C2, C5, per-agent roles | Periodic access review not defined |
| Program changes | C4 version-pinned tools, versioned policies | Model, prompt and agent changes need the same change control |
| Operations | C7 logs, approval history | Log review and evidence retention for the audit period not set |
| Segregation of duties (process control) | C6 approval | Must enforce that the approver is not the requester |

Until this is scoped, keep agents out of systems that feed the financial statements. COSO published guidance on internal control over generative AI in February 2026; use it with the external auditor.

## KRITIS (Germany)

This applies only to sites in Germany. An operator of a critical facility is one that reaches a threshold in the [BSI-KritisV](https://www.gesetze-im-internet.de/bsi-kritisv/BJNR095800016.html). Thresholds that could be relevant:

| Facility type (Anhang 5 Teil 3) | Threshold per year |
|---|---|
| Production or distribution of prescription medicines | 4,650,000 packs |
| Laboratory diagnostics | 1,500,000 orders |

A mid-sized company is likely to be below both; check actual volumes. A [draft successor ordinance](https://www.openkritis.de/it-sicherheitsgesetz/kritis-verordnung-2-0.html) under the KRITIS-Dachgesetz would add research on active substances and medicines, with a threshold of EUR 61.36 million in revenue. It was not in force when checked in December 2026, and it could bring Helix Labs into scope.

If Helix Labs operates a critical facility and agents run on IT that matters to it:

| BSIG duty | Design support | Gap |
|---|---|---|
| Risk management measures (§30) | The NIS2 column above | Same gaps |
| Stricter measures and attack detection (§31) | C7 logs; GuardDuty and Security Hub alerts in the incident plan | No continuous attack detection designed for the whole facility |
| Reporting (§32): 24 hours, 72 hours, one month | Incident playbook (roadmap phase 2) | Reporting must also name the facility and service |
| Proof to the BSI every three years (§39) | Evidence sources above | Audit not planned |

The KRITIS-Dachgesetz adds physical resilience duties, which this architecture does not cover. Being below the thresholds does not remove NIS2 duties under the BSIG.

## Open questions
- Is Helix Labs an essential or important entity under NIS2, and under which national law?
- Which agent uses touch GxP data, and what validation does each need?
- Does Helix Labs, or a parent, report to the US SEC?
- Does Helix Labs operate in Germany, and what are its pack and laboratory order volumes and research revenue?
- Does Helix Labs want ISO/IEC 42001 certification, or only to align with it?
- Revised Annex 11 and a new Annex 22 on AI are not yet on the EudraLex Volume 4 page (checked December 2026). Remap when published.

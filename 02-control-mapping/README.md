# Control mapping

Status: draft study exercise on the [reference architecture](../01-agent-reference-architecture/). It is not an audit, a certification statement or legal advice. A mapping shows that a design element *supports* a requirement, not that the requirement is met.

AWS and open source tooling is chosen in [ADR-006](../01-agent-reference-architecture/adr/006-managed-first.md).

Sources: ISO/IEC 27001:2022 Annex A; Directive (EU) 2022/2555 (NIS2) Article 21(2); EU GMP Annex 11 (2011 version; a revision has been in consultation, so check which applies).

## How evidence is collected

| Need | Tool | Limit |
|---|---|---|
| Continuous ISO 27001 Annex A checks | AWS Config conformance pack "ISO/IEC 27001:2022 - Annex A" | Checks resource configuration only |
| Agent policy verification, role and network checks | AWS Greenlight (preview) | Preview; verifies policies, not compliance; role check misses broad Bedrock model access |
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

## Open questions
- Is Helix Labs an essential or important entity under NIS2, and under which national law?
- Which agent uses touch GxP data, and what validation does each need?
- SOX and KRITIS are not mapped.
- The EU AI Act and ISO/IEC 42001 are not mapped (AWS Config has conformance packs for both). Which risk class would each agent use fall in, and which dates apply after the 2026 Digital Omnibus?
- Revised Annex 11 and a new Annex 22 on AI are not yet on the EudraLex Volume 4 page (checked December 2026). Remap when published.

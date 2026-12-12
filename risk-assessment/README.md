# Risk assessment: AI agents at Helix Labs

Status: draft. Fictional company; scores are judgement, not measurement.

## Method
- Score = likelihood (1 to 5) x impact (1 to 5).
- **Inherent:** with no designed controls. **Target:** with the [reference architecture](../01-agent-reference-architecture/) built and tested. Nothing is built yet, so no target is achieved.
- Supports ISO/IEC 27001 clause 6.1, NIS2 Article 21(2)(a) and Annex 11 section 1.

## Risk appetite

| Target score | Rule |
|---|---|
| 1 to 6 | Owner accepts; review yearly |
| 7 to 11 | Owner accepts; review quarterly |
| 12 or more | CISO accepts in writing, with a dated action plan |

For risks to GxP data integrity, anything above 8 also needs the quality owner's acceptance.

## Register
T1 to T7 are the threats in the architecture; R8 to R11 are programme risks.

| ID | Risk | Owner | Inherent L x I | Target L x I | Treatment | Next action |
|---|---|---|---|---|---|---|
| T1 | Prompt injection steers an agent | Agent product owner | 5 x 4 = 20 | 3 x 3 = 9 | Reduce | Injection tests in the release gate |
| T2 | Agent exceeds the user's rights | IAM lead | 3 x 4 = 12 | 2 x 3 = 6 | Reduce | Review user rights before onboarding |
| T3 | Sensitive data leaves through a model call | Data protection officer | 3 x 4 = 12 | 2 x 4 = 8 | Reduce | Data classification per agent role |
| T4 | Malicious or changed tool | Platform lead | 3 x 4 = 12 | 2 x 4 = 8 | Reduce | Version pinning and tool review |
| T5 | Action cannot be reconstructed | Security operations lead | 3 x 4 = 12 | 2 x 3 = 6 | Reduce | Reconstruction drill from logs |
| T6 | Gateway outage stops all agents | Platform lead | 3 x 3 = 9 | 3 x 2 = 6 | Reduce | Manual fallback per process |
| T7 | Theft of runtime role credentials | Platform lead | 4 x 5 = 20 | 2 x 4 = 8 | Reduce | Check every role and IMDSv2 before release |
| R8 | Approver accepts a wrong agent draft into a GxP record | Quality owner | 4 x 5 = 20 | 3 x 4 = 12 | Reduce | See below |
| R9 | A preview service changes or is withdrawn | Platform lead | 4 x 2 = 8 | 4 x 1 = 4 | Accept | Keep fallbacks working |
| R10 | Dependence on one cloud provider | CISO | 2 x 4 = 8 | 2 x 4 = 8 | Accept | Document an exit outline |
| R11 | Regulatory change invalidates the design | Quality owner | 4 x 3 = 12 | 3 x 3 = 9 | Monitor | Remap when Annex 11 and 22 are published |

## Above appetite: R8
Human approval is the main GxP control, and people tend to approve what looks plausible. Approval alone is not enough.

- Show the source values beside the draft, with differences highlighted.
- Require the approver to enter or confirm critical values.
- Train approvers, and sample approved records every month.
- Keep GxP use out of scope until these are tested (roadmap phase 3).

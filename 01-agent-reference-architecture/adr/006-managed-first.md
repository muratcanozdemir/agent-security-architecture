# ADR-006: AWS managed services first, open source for significant gaps

Status: Proposed

## Context
A small security team cannot operate many platforms.

## Decision
Use AWS managed services wherever they cover the need. Run one open source tool:

- **Prowler** (Apache 2.0): NIS2 and EU GMP Annex 11 checks, for which AWS Config has no managed conformance pack.

The risk register and manual evidence live in version control, where changes are already reviewed and dated. No GRC platform until a certification audit needs one.

## Alternatives
- **All open source:** much more to run, patch and validate.
- **CISO Assistant Community (AGPL v3):** a capable register, and one more system to host and protect. Revisit for certification. AWS Audit Manager is closed to new customers.
- **Commercial GRC platform:** licence cost and another supplier to assess.

## Consequences
- Dependence on AWS: replacing models is easy within Bedrock, replacing the platform is not.
- Prowler needs an owner, updates and its own risk assessment.
- Manual evidence stays manual.

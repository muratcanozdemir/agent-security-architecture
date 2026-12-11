# ADR-006: AWS managed services first, open source for significant gaps

Status: Proposed

## Context
A small security team cannot operate many platforms, and evidence for several frameworks is costly to collect by hand.

## Decision
Use AWS managed services wherever they cover the need. Add open source only where the gap is significant:
- **Prowler** (Apache 2.0): NIS2 and EU GMP Annex 11 checks, for which AWS Config has no managed conformance pack.
- **CISO Assistant Community** (AGPL v3): risk register and manual evidence. AWS Audit Manager is closed to new customers.

AWS Greenlight is used for policy authoring while in preview, with hand-written Cedar as the fallback ([ADR-003](003-tool-access.md)).

## Alternatives
- **All open source:** portable, but much more to run, patch and validate.
- **Commercial GRC platform:** less to run; licence cost and another supplier to assess.

## Consequences
- Dependence on AWS: replacing models is easy within Bedrock, replacing the platform is not.
- Open source tools need an owner, updates and their own risk assessment.
- Check service availability and compliance scope again before building.

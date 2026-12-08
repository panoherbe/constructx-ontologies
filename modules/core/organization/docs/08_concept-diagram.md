# Concept Diagram of the Organization Module

**Status:** Implemented Documentation View  
**Version:** 0.2.1\
**As of:** 8 December 2026\
**Scope:** `core/organization`

## 1. Core Model

```mermaid
flowchart TB
    Agent[Agent] --> Organization[Organization]
    Organization --> LegalEntity[LegalEntity]
    Organization --> Unit[OrganizationalUnit]
    Membership[Membership] -->|identifiesMember| Agent
    Membership -->|isMembershipIn| Organization
    Representation[LegalRepresentation] -->|hasRepresentedOrganization| LegalEntity
    Representation -->|hasRepresentative| Person[Person]
```

## 2. Illustrative Example

> A Person may be a member of an Organization and simultaneously legally represent a Legal Entity. These are two distinct relationships and therefore two separate resources.

## 3. Further Details

Additional views are provided in the [Detailed Organization Diagram](diagrams/organization-concept-model.md).

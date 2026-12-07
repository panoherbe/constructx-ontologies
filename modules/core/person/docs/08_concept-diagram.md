# Conceptual Diagram of the Person Module

**Status:** Implemented documentation view  
**Version:** 0.2.0\
**As of:** 7 December 2026\
**Scope:** `core/person`

## 1. Core Model

```mermaid
flowchart TB
    Person[Person] -->|is a| Agent[Agent]
    Person -->|identifier| Identifier[Identifier]
    Person -->|hasContactPoint| Contact[ContactPoint]
    Person -->|isCitizenOf| Country[Country]
    Person -->|identityEvidence| Evidence["External evidence"]
```

## 2. Illustrative Example

> Names and birth details describe the Person directly. Contact point, citizenship, identifier, and evidence are linked resources with their own areas of responsibility.

## 3. Further Details

Additional views are provided in the [Detailed Person Diagram](diagrams/person-concept-model.md).

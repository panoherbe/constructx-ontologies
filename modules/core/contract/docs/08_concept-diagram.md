# Contract concept diagram

**Status:** Implemented, draft release\
**Version:** 0.2.0\
**As of:** 24 November 2026\
**Scope:** `core/contract`

## 1. Read the design agreement

```mermaid
flowchart LR
    C["Design contract"] -->|hasProjectContext| P["School construction project"]
    C -->|hasContractParticipation| A["Commissioning party assignment"]
    C -->|hasContractParticipation| B["Contractor assignment"]
    C -->|hasParticipation| E["Engineer's advisory assignment"]
    A -->|hasContext| C
    B -->|hasContext| C
    A -->|hasParticipant| City["City of Bochum"]
    B -->|hasParticipant| Office["West Engineering"]
    A -->|hasRole| Client["CommissioningPartyRole"]
    B -->|hasRole| Contractor["ContractorRole"]
```

## 2. Follow the links

Start at West Engineering's assignment. Its agent is the office and its context is the design contract. Follow the contract's own project reference to find the school. The [worked example](../examples/school-project.ttl) repeats this pattern for supervision using two new assignments.

## 3. Contract schema and the subcontract example

```mermaid
flowchart LR
    Parent["Contract"] -->|hasSubcontract| Child["Contract"]
    Child -->|isSubcontractOf| Parent
    Parent -->|hasContractType| Type["ContractType"]
    Type -.->|subclass of| Concept["skos:Concept"]
```

Both contract boxes represent the same class. In the [second school example](../examples/school-subcontracts.ttl)
the first box represents the construction agreement and the second the electrical design
agreement. Each has its own two party assignments and can carry its own contract types.

Open the [OntoLens graph](contract.html#visualization) for all five local object properties
or the [Participation reference](../../participation/docs/participation.html#object-properties)
for the shared assignment relationships.

# Contract term catalog

**Status:** Implemented, draft release\
**Version:** 0.2.0\
**As of:** 24 November 2026\
**Scope:** `core/contract`

## 1. Local terms

The prefix `conx-contract:` expands to `https://w3id.org/constructx/contract#`.

| Term | English / German label | Use |
| --- | --- | --- |
| `Contract` | Contract / Vertrag | Agreement between one commissioning party and one distinct contractor. |
| `ContractParticipation` | Contract participation / Vertragsbeteiligung | Subclass of `conx-part:Participation`. One party's role in a particular agreement. |
| `hasContractParticipation` | has contract participation / hat Vertragsbeteiligung | Optional link from a `Contract` to one of its `ContractParticipation` assignments. Subproperty of `conx-part:hasParticipation`. |
| `hasProjectContext` | has project context / hat Projektkontext | Object property from a contract to a project IRI. Optional, with no upper bound in Core. Project typing belongs to the project data provider. |
| `ContractType` | Contract type / Vertragsart | A SKOS concept such as design or rental. |
| `hasContractType` | has contract type / hat Vertragsart | Classifies an agreement with zero or more values from the [contract type scheme](../../../../datasets/reference/vocabularies/contract-type/README.md). |
| `hasSubcontract` | has subcontract / hat Untervertrag | Points to a direct agreement concluded to fulfil part of this agreement. |
| `isSubcontractOf` | is subcontract of / ist Untervertrag von | Inverse link from a subcontract to its immediate parent. |

## 2. Reused terms

| Source | Term | Reading in the design agreement |
| --- | --- | --- |
| Participation | `hasParticipant` | The commissioning party assignment identifies the city. |
| Participation | `hasRole` | The assignment's role value is `CommissioningPartyRole`. |
| Participation | `hasContext` | The assignment explicitly identifies the design contract. |
| Participation | `hasParticipation` | General link to a participation, such as the engineer's assignment. Superproperty of `hasContractParticipation`. |
| Participation roles | `CommissioningPartyRole`, `ContractorRole` | The two permitted roles on a contract participation. |
| Agent | `Agent` | The common type of each party, including known subclasses. |

The [ontology](../ontology/conx-contract.ttl) defines the local terms. The [example](../examples/school-project.ttl) uses both the local and the shared terms.

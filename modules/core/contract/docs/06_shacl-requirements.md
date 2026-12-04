# Contract validation requirements

**Status:** Implemented, draft release\
**Version:** 0.2.0\
**As of:** 24 November 2026\
**Scope:** `core/contract`

## 1. Checks on the supplied data

| Rule | Example |
| --- | --- |
| Exactly two contract participations per agreement. | A third contractor recorded only through a back-reference is still detected. |
| Exactly one commissioning party and one contractor per agreement. | Two commissioning party assignments cannot fill the two slots. Both party roles must use the specialized participation type. |
| The agent IRIs for the two parties differ. | Listing the city on both sides fails, even if each assignment has its own IRI. |
| Each contract participation has a contract as its context and one of the two party roles. | The design assignment points to the design agreement. |
| Each project reference originates from a typed contract and uses an IRI as its value. | A text value such as “School project” needs to be replaced by the project's IRI. Omitting the project link is valid. |
| Direct subcontract links have contracts at both ends. | A project or a role cannot be a subcontract. |
| Each chain is acyclic across both directions. | A → B → C is valid. Adding C → A or A → A fails. |
| Contract types are optional and repeatable. | An agreement may use both construction and design. Each value must be a ContractType IRI in the contract type scheme. |

## 2. Reused requirements

A contract may explicitly link its parties through `hasContractParticipation`. Each target must be a ContractParticipation IRI with a matching `hasContext` back-reference. The manual validator checks the specialized link directly. Party counts use the explicit contexts, so recording both the specialized link and its superproperty for the same assignment still counts one party.

Participation Core checks the assignment's IRI, single agent, role and context, dates when supplied, and consistency of an explicit `hasParticipation` link. A known Agent subclass is sufficient when its schema is loaded. Other roles can participate under the same contract with ordinary participations.

The number of parties is evaluated across the supplied agreement, including assignments with end dates. Modeling a replacement party as a third historical assignment fails the bilateral rule in this version.

## 3. Try a failing example

The [third-party fixture](../tests/invalid/third-party.ttl) adds a second engineering office as contractor. It does not add an outgoing link from the contract. The validator still reports three parties and two contractors. The [same-agent fixture](../tests/invalid/same-agent.ttl) demonstrates the distinct-agent check.

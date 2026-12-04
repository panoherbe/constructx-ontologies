# Scope and competency questions

**Status:** Implemented, draft release\
**Version:** 0.2.0\
**As of:** 24 November 2026\
**Scope:** `core/contract`

## 1. Scope

Contract covers bilateral agreements with one commissioning party, one contractor and an optional direct project reference. The parties may be people or organizations. Agreements with multiple commissioning parties or contractors, and the detailed content of contractual obligations, fall outside this version.

## 2. Competency questions

| Question | Answer for the school example | How to retrieve it |
| --- | --- | --- |
| Which agreements refer to the school? | Design and supervision | Find contracts whose `hasProjectContext` points to the school. |
| Who commissioned the design? | City of Bochum | Find the assignment with the design agreement as `hasContext` and `CommissioningPartyRole`, then read `hasParticipant`. |
| Who is the contract partner responsible for supervision? | West Engineering | Follow the same path using `ContractorRole` on the supervision agreement. |
| Does the design engineer count as a third party? | The two parties are still the city and the office. | Count instances of `ContractParticipation`. Alex holds an ordinary engineer participation. |
| Can a contract be recorded before its project IRI is known? | Yes. Both parties can already be recorded. | See the [minimal example](../tests/valid/minimal.ttl). |

Run the [SPARQL query](../tests/queries/project-contract-parties.rq) against the [school example](../examples/school-project.ttl). It returns two rows, one per agreement with its project, commissioning party and contractor.

## 3. Which agreements are direct subcontracts?

In the [construction example](../examples/school-subcontracts.ttl), the city commissions
Nordbau to build the school. Nordbau commissions Lichtplan to design the electrical systems.
The [direct-subcontracts query](../tests/queries/direct-subcontracts.rq) returns the
construction agreement, the electrical design agreement, its type (design), Nordbau as
commissioning party and Lichtplan as contractor. It also returns agreements whose type
has yet to be supplied. Two types produce two rows.

# Contract concept model

**Status:** Implemented, draft release\
**Version:** 0.2.0\
**As of:** 24 November 2026\
**Scope:** `core/contract`

## 1. The agreement and its parties

A city commissions West Engineering to design a school. The contract is the agreement. The city and the office each keep their own agent identity. Two assignments record their roles in this particular agreement.

| Assignment | Agent | Role | Context |
| --- | --- | --- | --- |
| Design commissioning party | City of Bochum | Commissioning party | Design contract |
| Design contractor | West Engineering | Contractor | Design contract |
| Supervision commissioning party | City of Bochum | Commissioning party | Supervision contract |
| Supervision contractor | West Engineering | Contractor | Supervision contract |

## 2. Two different questions

“Where does the agreement belong?” Follow `hasProjectContext` from the contract to the school project.

“Under which agreement does the office hold this role?” Follow `hasContext` from its contract participation to the design agreement. The agreement can point back to its two party assignments with `hasContractParticipation`. A second appointment of the same office under the supervision agreement has its own assignment.

## 3. Other people involved

Alex advises on design as an engineer. The agreement links to Alex's regular `Participation` through `hasParticipation`. The specialized `hasContractParticipation` links identify the assignments of the city and the office. Every specialized link also implies the general relationship through RDFS subproperty reasoning. See the [complete example](../examples/school-project.ttl).

## 4. Following a subcontract chain

In the [electrical design example](../examples/school-subcontracts.ttl), Nordbau is
the contractor on the construction agreement and the commissioning party on the design
agreement. The same agent IRI occurs in two separate assignments.

    ex:construction     ── hasSubcontract ──► ex:electricalDesign
    ex:construction     ── hasContractType ─► ct:construction
    ex:electricalDesign ── hasContractType ─► ct:design

Either direction can be recorded. The inverse is `isSubcontractOf`. Each link is
one step. If Lichtplan in turn commissions a specialist, that agreement is two steps
from the construction agreement. To traverse all levels in SPARQL, use
`(c:hasSubcontract|^c:isSubcontractOf)+`. Sharing a project or an agent alone
does not establish a subcontract relationship.

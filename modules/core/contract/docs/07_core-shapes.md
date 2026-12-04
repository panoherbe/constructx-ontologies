# Executable Core shapes

**Status:** Implemented, draft release\
**Version:** 0.2.0\
**As of:** 24 November 2026\
**Scope:** `core/contract`

## 1. Run the validation

From the repository root, validate a Turtle graph using the local [Contract validator](../../../../scripts/validate_contract.py).

```shell
python -m scripts.validate_contract modules/core/contract/examples/school-project.ttl
```

The validator combines the Contract and Participation Core shapes, their local ontologies, the Agent ontology and the role and contract type vocabularies. The command returns exit code 0 when the data conforms and 1 for shape violations. Pass additional Turtle data files as further positional arguments to validate one combined graph. For parties typed only as organizations, add `--ontology modules/core/organization/ontology/conx-org.ttl`.

## 2. Shape reference

| Shape and code | Check |
| --- | --- |
| `ContractShape` · CONTRACT-001 / 002 | The subject of a contract link or classification is a Contract. Each project value is an IRI. |
| `ContractShape` · CONTRACT-003 | Exactly two contract participations explicitly identify this contract as context. |
| `ContractShape` · CONTRACT-004 / 005 | Exactly one assignment per commissioning party and contractor role, including assignments discovered by inverse path. |
| `ContractShape` · CONTRACT-006 | The agent on the commissioning party side differs from the agent on the contractor side. |
| `ContractParticipationShape` · CONTRACT-007 / 008 | The assignment identifies a contract as context and uses an allowed party role. |
| `ContractShape` · CONTRACT-009 / 010 | Each `hasContractParticipation` value is a ContractParticipation IRI whose explicit `hasContext` identifies the originating agreement. |
| `ContractShape` · CONTRACT-011 | Both ends of a direct subcontract relationship must identify contracts. |
| `ContractShape` · CONTRACT-012 | The subcontract path in the supplied graph cannot return to its starting agreement, including through mixed forward and inverse assertions. |
| `ContractShape` · CONTRACT-013 | Each contract type is an IRI typed as ContractType and belongs to the contract type scheme. |

The [shape graph](../shapes/conx-contract-core.shacl.ttl) imports Participation Core 0.3.0. The validator loads the [0.3.0 shape snapshot](../../participation/versions/0.3.0/shapes/core.ttl) locally. For example, Participation's PART-061 reports an outgoing link to an assignment whose stated context is a different contract.

## 3. Inspect a report

```shell
python -m scripts.validate_contract modules/core/contract/tests/invalid/same-agent.ttl
```

Both roles in this fixture identify the city. The report includes CONTRACT-006 with English and German messages.

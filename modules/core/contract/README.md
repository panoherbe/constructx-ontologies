# Construct-X Contract Ontology

**Status:** Implemented, draft release\
**Version:** 0.2.0\
**As of:** 4 December 2026\
**Scope:** `core/contract`

A contract records who commissioned work from whom. In the [school project example](examples/school-project.ttl) the same city and engineering office have two agreements. Each agreement links to its commissioning party and contractor assignments through `hasContractParticipation` and to the shared project through `hasProjectContext`.

Start with the [documentation index](docs/00_index.md), the [concept diagram](docs/08_concept-diagram.md) or the [English ontology reference](docs/contract.html). The [German Confluence overview](docs/09_confluence-overview.md) explains the model for project teams.

Contract imports [Participation 0.3.0](../participation/versions/0.3.0/ontology.ttl) through `owl:imports`. For each party assignment, use `conx-part:hasParticipant` for the agent and `conx-part:hasRole` for its role.

The [subcontract example](examples/school-subcontracts.ttl) follows a second school.
The city commissions Nordbau to build it, and Nordbau commissions Lichtplan for
electrical design. The construction agreement points to its direct subcontract
through `hasSubcontract`. Either agreement can carry one or more
[contract types](../../../datasets/reference/vocabularies/contract-type/README.md).
The [subcontract query](tests/queries/direct-subcontracts.rq) returns direct children,
their types and their two parties from either asserted link direction.

## 1. Validate the example

With the repository's Python dependencies installed, run these commands from the repository root.

```shell
python -m scripts.validate_contract modules/core/contract/examples/school-project.ttl
python -m scripts.validate_contract modules/core/contract/examples/school-subcontracts.ttl
python -m pytest -q tests/test_contract.py
```

The two validation commands check the examples offline. For your own data, replace the example path with your Turtle file. See the [shape reference](docs/07_core-shapes.md) for error codes and optional actor schemas.

## 2. Module artifacts

[Ontology](ontology/conx-contract.ttl) · [SHACL shapes](shapes/conx-contract-core.shacl.ttl) · [Versioned dependencies](module.yaml) · [Changelog](CHANGELOG.md)

## 3. Updating contracts from 0.1.0

For each `ContractParticipation` that identifies the commissioning party, replace the
object of `part:hasRole` from `part-role:ClientRole` to `part-role:CommissioningPartyRole`.
The contractor role and agent IRIs stay the same. Project links, contract types and
subcontracts are optional. See the [role vocabulary migration note](../../../datasets/reference/vocabularies/participation-role/README.md).

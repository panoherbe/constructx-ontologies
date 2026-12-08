# Contract changelog

## Ontology 0.2.1 and Core shapes 0.3.0 - 2026-12-08

The publisher uses a revision-specific w3id identifier. Validation uses the w3id reference vocabulary IRIs.

## Namespace migration · 4 December 2026

- Publish [ontology 0.2.0](versions/0.2.0/ontology.ttl) and [Core shapes 0.2.0](versions/0.2.0/shapes/core.ttl) under `https://w3id.org/constructx/contract`.

## 0.2.0 · 24 November 2026

- Added direct subcontract links in both directions with cycle detection.
- Added optional, repeatable contract types and seven bilingual vocabulary values.
- Adopted CommissioningPartyRole for the commissioning party. See the [migration instructions](README.md#3-updating-contracts-from-010).
- Added a [worked example](examples/school-subcontracts.ttl) and [direct subcontract query](tests/queries/direct-subcontracts.rq).

## 0.1.0 · 19 November 2026

- Introduced bilateral agreements, specialized client and contractor participations, and an explicit project IRI through `hasProjectContext`.
- Added `hasContractParticipation` as a subproperty of `hasParticipation`. The specialized link identifies a party assignment whose context is the originating agreement.
- Added offline validation with Participation 0.3.0, examples, competency query and tests for valid and conflicting party assignments.
- Pinned the Contract ontology's OWL import to Participation 0.3.0. The Contract shapes import the corresponding Participation Core shape graph separately.
- Published the [module documentation](docs/00_index.md) and [German Confluence source](docs/09_confluence-overview.md) in the repository.

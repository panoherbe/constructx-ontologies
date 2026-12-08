# Changelog

## Ontology 0.2.1 and Core shapes 0.5.0 - 2026-12-08

The publisher uses a revision-specific w3id identifier. Validation uses the w3id reference vocabulary IRIs.

## Ontology 0.2.0 and Core shapes 0.4.0 - 2026-12-07

[Ontology 0.2.0](versions/0.2.0/ontology.ttl) and [Core shapes 0.4.0](versions/0.4.0/shapes/core.ttl).

Use the new predicate IRIs in Turtle data, SPARQL queries and SHACL paths. Each relationship keeps its direction and meaning.

| Previous name | New name |
| --- | --- |
| `conx-org:activity` | `conx-org:hasActivityClassification` |
| `conx-org:legalForm` | `conx-org:hasLegalForm` |
| `conx-org:member` | `conx-org:identifiesMember` |
| `conx-org:membershipOrganization` | `conx-org:isMembershipIn` |
| `conx-org:representedOrganization` | `conx-org:hasRepresentedOrganization` |
| `conx-org:representative` | `conx-org:hasRepresentative` |


## Core shapes 0.3.1 - 2026-12-03

- Import the shared [Identifier shapes 0.1.0](../identifier/versions/0.1.0/shapes/core.ttl) under their w3id IRI.

## Unreleased

- Adopt `https://w3id.org/constructx/organization#` for Organization terms and
  `https://w3id.org/constructx/shapes/organization/core#` for the Core shapes.
  The ontology retains draft version `0.1.0` and the shapes retain `0.3.0`.

## Core Shapes 0.3.0 - 2026-11-26

- Legal addresses validate `hasAssignedAddress` and `hasLocationRole` on the referenced assignment. The organization T-Box remains at 0.1.0.

## Core shapes 0.2.0 - 2026-11-19

- A legal address requires a `LocationAssignment` with `LegalAddressRole` and one typed `assignedAddress`.

## Unreleased - 2026-09-03

- Added `docs/09_confluence-overview.md` as the sole publication source for the concise Confluence module page.
- Standardized the documentation package and added accessible examples.

## 0.1.0 - 2026-08-27

- Implemented the initial Organization T-Box with `Organization`, `LegalEntity`, `OrganizationalUnit`, `Membership`, and `LegalRepresentation`.
- Modeled names, legal form, registration date, activity, hierarchy, membership, and legal representation.
- Reused the existing Agent, Person, Address, Contact, and Identifier Core contracts.
- Implemented Organization Core Shapes with 36 stable bilingual validation codes.
- Added valid and invalid integration graphs and automated OWL and PySHACL tests.

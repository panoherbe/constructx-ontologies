# Changelog

## Ontology 0.2.1 and Core shapes 0.3.0 - 2026-12-08

The publisher uses a revision-specific w3id identifier. Validation uses the w3id reference vocabulary IRIs.

## Ontology 0.2.0 and Core shapes 0.2.0 - 2026-12-07

[Ontology 0.2.0](versions/0.2.0/ontology.ttl) and [Core shapes 0.2.0](versions/0.2.0/shapes/core.ttl).

Use the new predicate IRIs in Turtle data, SPARQL queries and SHACL paths. Each relationship keeps its direction and meaning.

| Previous name | New name |
| --- | --- |
| `conx-person:sex` | `conx-person:hasSexClassification` |
| `conx-person:gender` | `conx-person:hasGenderClassification` |
| `conx-person:citizenship` | `conx-person:isCitizenOf` |


## Core shapes 0.1.1 - 2026-12-03

- Import the shared [Identifier shapes 0.1.0](../identifier/versions/0.1.0/shapes/core.ttl) under their w3id IRI.

## Unreleased

- Adopt `https://w3id.org/constructx/person#` for Person terms and
  `https://w3id.org/constructx/shapes/person/core#` for the Core shapes.
  The ontology retains draft version `0.1.0` and the shapes retain `0.1.0`.

## Unreleased - 2026-09-03

- Added `docs/09_confluence-overview.md` as the sole publication source for the concise Confluence module page.
- Standardized the documentation package and added accessible examples.

## 0.1.0 - 2026-08-25

- Implemented the initial Person T-Box with `Person`, name, and birth data.
- Added separate object properties for human sex and gender.
- Aligned citizenship with the existing country reference model.
- Added a generic link to external identity evidence.
- Documented module boundaries, source analysis, term catalog, and SHACL requirements.
- Implemented Person Core Shapes with controlled value sets and reuse of the shared Identifier Core contract.
- Added valid and invalid test graphs and automated PySHACL tests.

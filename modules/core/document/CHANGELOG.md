# Changelog

## Ontology 0.2.1 and Core shapes 0.3.0 - 2026-12-08

The publisher uses a revision-specific w3id identifier. Validation uses the w3id reference vocabulary IRIs.

## Ontology 0.2.0 and Core shapes 0.2.0 - 2026-12-07

[Ontology 0.2.0](versions/0.2.0/ontology.ttl) and [Core shapes 0.2.0](versions/0.2.0/shapes/core.ttl).

Use the new predicate IRIs in Turtle data, SPARQL queries and SHACL paths. Each relationship keeps its direction and meaning.

| Previous name | New name |
| --- | --- |
| `conx-doc:documentType` | `conx-doc:hasDocumentType` |
| `conx-doc:documentStatus` | `conx-doc:hasDocumentStatus` |


## Namespace migration - 2026-12-03

- Publish the [Document ontology 0.1.0](versions/0.1.0/ontology.ttl) and [Core shapes 0.1.1](versions/0.1.1/shapes/core.ttl) under `https://w3id.org/constructx/`. The Document classes and validation rules keep their existing meanings.
- Use version 0.1.1 of the document type and status vocabularies. Their concepts now reference the Document classes under w3id.

## Core shapes 0.1.1 - 2026-12-03

- Import the shared [Identifier shapes 0.1.0](../identifier/versions/0.1.0/shapes/core.ttl) under their w3id IRI.

## Unreleased - 2026-09-03

- Added `docs/09_confluence-overview.md` as the sole publication source for the concise Confluence module page.
- Standardized the documentation package and added accessible examples.

## 0.1.0 - 2026-09-01

- Added the initial Document T-Box for documents, references, and distributions.
- Added separate SKOS reference vocabularies for document type and document status.
- Implemented Core SHACL for typing, metadata, reference targets,
  distributions, controlled values, and validity.
- Integrated the shared Identifier Core Shape for Document and DocumentReference.
- Added positive and negative PySHACL cases and Participation integration.

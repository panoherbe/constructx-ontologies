# Construct-X Document Core Module

**Status:** Draft, domain-reviewed, and implemented  
**Version:** 0.1.0  
**As of:** 3 December 2026

## 1. Summary

The module separates a domain document, its contextual reference, and its
technical provision as a file.

## 2. Accessible Example

> A contract references an inspection report. The report is the document; its
> PDF and XML files are two distributions of the same document.

```text
Contract -> DocumentReference -> Document -> PDF
                                        +-> XML
```

## 3. Model Scope

The Core contains `Document`, `DocumentReference`, `DocumentDistribution`,
metadata, status, type, validity, and identifiers. Agent roles are modeled
through Participation.

## 4. Documentation

The central entry point is the [documentation index](docs/00_index.md). The
[documentation standard](../DOCUMENTATION.md) defines the common structure for
all Core modules.

## 5. Technical Artifacts

- [Document class in the HTML reference](docs/document.html#Document)
- [Ontology 0.1.0 in Turtle](versions/0.1.0/ontology.ttl) and [Core shapes 0.1.1](versions/0.1.1/shapes/core.ttl)
- [Valid examples](tests/valid/) and [invalid examples](tests/invalid/)
- Reference vocabularies for [document type](../../../datasets/reference/vocabularies/document-type/README.md) and [document status](../../../datasets/reference/vocabularies/document-status/README.md)

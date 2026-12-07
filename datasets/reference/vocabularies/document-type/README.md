# Construct-X Document Types

Controlled reference vocabulary for values of `conx-doc:hasDocumentType`.

## Version 0.1.1

This edition classifies the values using [the Document ontology](../../../../modules/core/document/docs/document.html#DocumentType). The [previous edition](versions/0.1.0.ttl) preserves the earlier class IRI.

Included document types:

- `document-type:contract`
- `document-type:invoice`
- `document-type:deliveryNote`
- `document-type:certificate`
- `document-type:report`
- `document-type:plan`
- `document-type:evidenceDocument`
- `document-type:other`

The values are SKOS concepts and instances of `conx-doc:DocumentType`.
They are not subclasses of `conx-doc:Document`.

# Sources and modeling decisions

**Status:** Implemented, draft release\
**Version:** 0.2.0\
**As of:** 24 November 2026\
**Scope:** `core/contract`

## 1. Basis for the model

The November 2026 model decision defines one commissioning party and one distinct contractor per agreement. A project can contain several agreements. Each party's assignment identifies the agreement in which that agent holds its role.

| Project source | Decision supported |
| --- | --- |
| [Participation ontology 0.3.0](../../participation/ontology/conx-part.ttl) | Specialize the existing assignment and reuse its agent, role and context properties. |
| [Participation Core shapes](../../participation/shapes/conx-part-core.shacl.ttl) | Each assignment explicitly identifies its context. Outgoing navigation must match that context. |
| [Participation roles 0.2.1](../../../../datasets/reference/vocabularies/participation-role/participation-role.ttl) | Use the existing commissioning party and contractor role IRIs. |
| [Document types](../../../../datasets/reference/vocabularies/document-type/document-type.ttl) | The existing contract document type describes an information object recording an agreement. |
| [Construct-X contract design discussion](https://construct-x.atlassian.net/wiki/spaces/ConstructX/pages/1114210316) | Record the direct subcontract link and classify agreements using SKOS concepts. |

## 2. Why give the agreement its own identity?

The design agreement and the supervision agreement can mention the same project and the same firms. Giving each agreement its own identity lets each assignment say which agreement it belongs to. A new PDF of the design agreement can still describe the same agreement. The project link can resolve to an IRI supplied by the project's owner.

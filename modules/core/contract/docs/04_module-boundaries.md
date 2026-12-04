# Module boundaries

**Status:** Implemented, draft release\
**Version:** 0.2.0\
**As of:** 24 November 2026\
**Scope:** `core/contract`

## 1. Responsibilities

| Owner | Responsibility in the school example |
| --- | --- |
| Contract | The agreement, specialization of its parties' assignments, project link, direct subcontracts, type assignment and bilateral rules. |
| [Participation](../../participation/docs/00_index.md) | Each assignment's agent, role, context, optional dates and reverse navigation. |
| [Agent](../../agent/docs/00_index.md) | The common agent type. Person and Organization supply specific types when needed. |
| [Role vocabulary](../../../../datasets/reference/vocabularies/participation-role/README.md) | The shared commissioning party and contractor role values. |
| [Contract types](../../../../datasets/reference/vocabularies/contract-type/README.md) | Shared bilingual categories such as construction and design contracts. |
| Project data provider | The school project's identity, project type, structure and metadata. The contract references its IRI. |

## 2. Related information

A signed PDF can be a distribution of a [Document](../../document/docs/00_index.md) that records the agreement. A contract number can use [Identifier](../../identifier/docs/00_index.md), and a reported state can use [Status](../../status/docs/00_index.md). Recording a contract requires only the two parties. These other modules can validate their own data when used.

## 3. Validation boundary

Contract validates the two parties in the supplied graph. It compares the agent IRIs. Resolving whether two different IRIs identify the same organization is a data integration task.

The Contract ontology imports `https://w3id.org/constructx/participation/0.3.0` for the meaning of party assignments and their shared properties. The Contract shape graph separately imports `https://w3id.org/constructx/shapes/participation/core/0.3.0` for validation. The offline validator loads the [Participation ontology](../../participation/ontology/conx-part.ttl), its [Core shapes](../../participation/shapes/conx-part-core.shacl.ttl) and both reference vocabularies from the repository. Both import versions are recorded in the [module metadata](../module.yaml).

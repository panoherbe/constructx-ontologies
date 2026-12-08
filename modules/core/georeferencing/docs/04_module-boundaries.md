# Module Boundaries

**Status:** Implemented  
**Version:** 0.1.0  
**As of:** 8 December 2026  
**Scope:** `core/georeferencing`

## 1. Responsibilities

| Concern | Responsible vocabulary |
| --- | --- |
| Link the purpose of a site location to the surveyed point | [Address](../../address/docs/00_index.md), using `hasGeoReference` |
| Store a point and its axis-ordered coordinates | [OGC GeoSPARQL](https://docs.ogc.org/is/22-047r1/22-047r1.html), used in the example |
| Identify the model origin, coordinate system and datums | Construct-X Georeferencing, using `hasGeoReferencing` |

## 2. Integration

At the North Gate, the address assignment points to the threshold. The model revision points to its georeferencing. A named site CRS connects both representations. Importing Address or GeoSPARQL is unnecessary for using the Georeferencing vocabulary. For a joint Address validation, load the [address roles](../../../../datasets/reference/vocabularies/address-roles/address-roles.ttl) alongside the data.

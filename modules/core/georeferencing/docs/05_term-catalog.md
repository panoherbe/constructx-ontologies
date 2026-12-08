# Term Catalog

**Status:** Implemented  
**Version:** 0.1.0  
**As of:** 8 December 2026  
**Scope:** `core/georeferencing`

## 1. Classes

| Class | Meaning |
| --- | --- |
| `GeoReferencing` | Groups the reference system and the local model coordinate systems used by a resource. |
| `CoordinateReferenceSystem` | Describes the type of coordinate reference system, its datum and an optional vertical datum. |
| `ModelCoordinateSystem` | Locates the model origin in the reference system and describes how the horizontal axes and scales relate to it. |
| `Datum` | Identifies the basis for horizontal coordinates or heights, including a locally defined zero level. |
| `DatumRegistryReference` | Identifies and describes a register or register entry used to document a datum. |
| `ReferenceType` | Identifies the kind of reference used by a datum registry reference. |

## 2. Properties

Counts apply per subject. The entry property has no domain or upper bound. In the North Gate example, `hasType` links the height datum to its register entry.

| Property | Subject | Value | Count |
| --- | --- | --- | --- |
| `hasGeoReferencing` | Any resource | `GeoReferencing` | 0..* |
| `hasCoordinateReferenceSystem` | GeoReferencing | `CoordinateReferenceSystem` | 0..1 |
| `hasModelCoordinateSystem` | GeoReferencing | `ModelCoordinateSystem` | 0..* |
| `hasDatum` | CoordinateReferenceSystem | `Datum` | 1 |
| `hasVerticalDatum` | CoordinateReferenceSystem | `Datum` | 0..1 |
| `hasType` | Datum | `DatumRegistryReference` | 0..* |
| `hasReferenceType` | DatumRegistryReference | `ReferenceType` | 0..1 |
| `coordinateReferenceSystem` | CoordinateReferenceSystem | CRS type string | 1 |
| `nameInLanguage` | Datum or DatumRegistryReference | `rdf:langString` | 1 |
| `descriptionInLanguage` | DatumRegistryReference | `rdf:langString` | 1..* |
| `firstCoordinate` | ModelCoordinateSystem | `xsd:decimal` | 1 |
| `secondCoordinate` | ModelCoordinateSystem | `xsd:decimal` | 1 |
| `height` | ModelCoordinateSystem | `xsd:decimal` | 1 |
| `isProjected` | ModelCoordinateSystem | `xsd:boolean` | 1 |
| `horizontalScale` | ModelCoordinateSystem | `xsd:decimal` | 0..1 |
| `unitScale` | ModelCoordinateSystem | `xsd:decimal` | 0..1 |
| `xAxisAbscissa` | ModelCoordinateSystem | `xsd:decimal` | 0..1 |
| `xAxisOrdinate` | ModelCoordinateSystem | `xsd:decimal` | 0..1 |

The four case-sensitive CRS type strings are `NotRequired`, `ProjectedCRS`, `EngineeringCRS` and `GeographicCRS`. The data property `isProjected` retains the agreed LOIN spelling. It records whether projection distortion is included in the model system.

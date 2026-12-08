# Concept Diagram

**Status:** Implemented  
**Version:** 0.1.0  
**As of:** 8 December 2026  
**Scope:** `core/georeferencing`

## 1. Structure

```mermaid
flowchart TD
    Source["Any resource"] -->|hasGeoReferencing| G["GeoReferencing"]
    G -->|"hasCoordinateReferenceSystem (0..1)"| C["CoordinateReferenceSystem<br/>coordinateReferenceSystem: 1"]
    G -->|"hasModelCoordinateSystem (0..*)"| M["ModelCoordinateSystem<br/>firstCoordinate, secondCoordinate, height: 1 each<br/>isProjected: 1<br/>xAxisAbscissa, xAxisOrdinate: 0..1 each<br/>horizontalScale, unitScale: 0..1 each"]
    C -->|"hasDatum (1)"| D["Datum<br/>nameInLanguage: 1"]
    C -->|"hasVerticalDatum (0..1)"| D
    D -->|"hasType (0..*)"| R["DatumRegistryReference<br/>nameInLanguage: 1<br/>descriptionInLanguage: 1..*"]
    R -->|"hasReferenceType (0..1)"| T["ReferenceType"]
```

## 2. Reading the Diagram

From the model revision, follow the left branch to find the height datum and the right branch to find the model origin's height of 0.50 m. The [Address assignment](../examples/north-gate.ttl) leads separately to the surveyed threshold.

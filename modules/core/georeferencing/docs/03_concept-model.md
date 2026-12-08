# Concept Model

**Status:** Implemented  
**Version:** 0.1.0  
**As of:** 8 December 2026  
**Scope:** `core/georeferencing`

## 1. The Site Benchmark

The survey team assigns height 0.00 m to the marked top of bolt N1. The coordinate reference system links to this datum through `hasVerticalDatum`. The North Gate threshold is a measured point. The model origin is the point from which the model's coordinates are counted. Both use N1 in the [example data](../examples/north-gate.ttl).

## 2. Reading the Coordinates

| Point | East (m) | North (m) | Height above N1 (m) |
| --- | ---: | ---: | ---: |
| Threshold | 350020 | 5700010 | 1.25 |
| Model origin | 350000 | 5700000 | 0.50 |

Here the x/y axes point east and north, z points up, and both scale factors are 1. Subtracting the origin gives local coordinates **(20, 10, 0.75) m**. The WKT geometry explicitly names the same site CRS used by the model. EPSG:25832 describes only its horizontal component. Other axes, units, scales or height datums require their own conversion. Missing orientation, scale or vertical datum provides no implicit default.

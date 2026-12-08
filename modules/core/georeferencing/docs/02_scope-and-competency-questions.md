# Scope and Competency Questions

**Status:** Implemented  
**Version:** 0.1.0  
**As of:** 8 December 2026  
**Scope:** `core/georeferencing`

## 1. Questions Answered

| Question | Where to look in the North Gate example |
| --- | --- |
| Where is the surveyed threshold? | Follow the Address assignment's `hasGeoReference` to the point. |
| What locates the model's zero point? | Follow `hasGeoReferencing`, then `hasModelCoordinateSystem` to its three coordinates. |
| What establishes height zero? | Follow `hasCoordinateReferenceSystem` and `hasVerticalDatum` to the datum recording benchmark N1. |
| Which record documents that datum? | Follow `hasType` to survey register entry H-01. |

## 2. Scope

The module describes reference information. Choosing a coordinate transformation between different datums requires additional surveying information. A spatial breakdown into site, building and floor belongs to its own model.

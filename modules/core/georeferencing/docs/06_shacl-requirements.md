# SHACL Requirements

**Status:** Implemented  
**Version:** 0.1.0  
**As of:** 8 December 2026  
**Scope:** `core/georeferencing`

## 1. Required Information

A georeferencing may be shared or empty. When a CRS is supplied it has exactly one type string and datum and at most one vertical datum. Each model system supplies two horizontal coordinates, a height and the projection-distortion flag. Each optional numeric field has at most one decimal value. Link targets have the indicated class. Core validation works with explicit types and local data.

The four CRS type strings share the same structural rules, including `NotRequired`. A supplied model system always has a numeric `height`. When the vertical datum is omitted, comparing this height with another survey requires independent knowledge of their common height reference.

## 2. Datum Records

A datum has exactly one language-tagged name and can cite any number of registry references. Each registry reference has exactly one language-tagged name, at least one language-tagged description and at most one reference type. Two references for bolt N1 are valid. Assigning two different vertical datums to a single CRS is a violation. See [the fixtures](../tests/).

# Core Shapes

**Status:** Implemented  
**Version:** 0.1.0  
**As of:** 8 December 2026  
**Scope:** `core/georeferencing`

## 1. Running Validation

From the repository root, run:

```sh
uv run python -m pytest -q tests/test_georeferencing.py
```

To validate a standalone graph manually:

```sh
uv run pyshacl -s modules/core/georeferencing/shapes/core.ttl -df turtle modules/core/georeferencing/examples/north-gate.ttl
```

## 2. Reading a Result

The [shape graph](../shapes/core.ttl) contains one node shape per class and an open source shape for `hasGeoReferencing`. Named property shapes report the failing path. For example, [two vertical datums](../tests/invalid/two-vertical-datums.ttl) fails on `hasVerticalDatum` with a maximum-count violation. Compare [a local datum](../tests/valid/local-datum.ttl) and [a datum with two registry references](../tests/valid/two-registers.ttl).

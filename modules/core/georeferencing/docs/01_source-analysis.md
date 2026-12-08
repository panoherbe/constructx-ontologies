# Source Analysis

**Status:** Implemented  
**Version:** 0.1.0  
**As of:** 8 December 2026  
**Scope:** `core/georeferencing`

## 1. Source and Attribution

This module adapts the georeferencing section of the [Level of Information Need (LOIN) Ontology](https://w3id.org/loin), version 4.0 in the supplied Turtle source. The file credits Liu Liu and Philipp Hagedorn as creators and the Chair of Computing in Engineering, Ruhr University Bochum as rights holder. LOIN is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## 2. Construct-X Decisions

The class structure and the four CRS type strings follow the supplied model. Construct-X defines its own terms, including the optional reference-type relationship corresponding to the TempO relationship in the source. It uses no LOIN or TempO import. Directly reusing LOIN's entry property would give the subject the domain `loin:Specification`. Here a survey sheet and a model revision can both carry a georeferencing link without acquiring that type. A datum can have any number of register entries. A site team can therefore use its benchmark before assigning a register number.

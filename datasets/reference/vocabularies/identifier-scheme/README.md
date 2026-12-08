# Construct-X Identifier Scheme Datatypes

Current graph: `https://w3id.org/constructx/vocab/identifier-scheme`. [Turtle 0.4.0](versions/w3id/0.4.0.ttl) · [Previous editions 0.3.0](versions/w3id/0.3.0.ttl) and [0.2.0](versions/0.2.0.ttl).

This reference vocabulary defines the stable RDF datatype IRIs used to
identify the identifier scheme of a `skos:notation` value. The underlying
identifier model continues to come from ADMS and SKOS.

<a id="kennung-und-version"></a>

## Identification and Version

```text
Vocabulary IRI: https://w3id.org/constructx/vocab/identifier-scheme
Version IRI:    https://w3id.org/constructx/vocab/identifier-scheme/0.4.0
Namespace:      https://w3id.org/constructx/vocab/identifier-scheme#
Prefix:         id-scheme
Version:        0.4.0
Status:         draft
```

<a id="enthaltene-datentypen"></a>

## Included Datatypes

| Datatype | Identifier scheme |
| --- | --- |
| `id-scheme:iso-3166-1-alpha-2` | ISO 3166-1 Alpha-2 |
| `id-scheme:iso-3166-1-alpha-3` | ISO 3166-1 Alpha-3 |
| `id-scheme:iso-3166-1-numeric` | ISO 3166-1 numeric |
| `id-scheme:iso-3166-2` | ISO 3166-2 |
| `id-scheme:nuts-2` | NUTS level 2 |
| `id-scheme:gtin` | GS1 Global Trade Item Number (GTIN-8, -12, -13, -14) |

The terms are described as `rdfs:Datatype` because ADMS uses `skos:notation`
for an identifier's value, and its datatype identifies the identifier scheme.
They are not an additional identifier class and replace neither
`adms:Identifier` nor the issuing agency.

<a id="verwendung"></a>

## Usage

```turtle
@prefix adms: <http://www.w3.org/ns/adms#> .
@prefix id-scheme: <https://w3id.org/constructx/vocab/identifier-scheme#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

[] a adms:Identifier ;
   skos:notation "DE"^^id-scheme:iso-3166-1-alpha-2 ;
   adms:schemaAgency "International Organization for Standardization (ISO)" .
```

A construction product identified by its GTIN (example number from the GS1 documentation):

```turtle
[] a adms:Identifier ;
   skos:notation "09506000134352"^^id-scheme:gtin ;
   adms:schemaAgency "GS1" .
```

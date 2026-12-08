<a id="benennungsregeln"></a>

# Naming Conventions

<a id="dateien-und-ordner"></a>

## Files and Folders

- Folder names use lowercase letters and hyphens.
- Ontology files use Turtle as their primary format.
- Module metadata is stored in `module.yaml`.
- Documentation is maintained in Markdown.

<a id="oeffentliche-construct-x-iris"></a>

## Public Construct-X IRIs

All Construct-X Core ontologies and their SHACL graphs use the project namespace `https://w3id.org/constructx/`. The [namespace and IRI concept](../architecture/construct-x-namespace-konzept.md) defines the patterns for new publications.

Public ontology IRIs follow this pattern:

```text
https://w3id.org/constructx/{module}
```

Term namespace:

```text
https://w3id.org/constructx/{module}#
```

Version IRI:

```text
https://w3id.org/constructx/{module}/{semver}
```

SHACL graphs and their shapes use a named shape set:

```text
https://w3id.org/constructx/shapes/{module}/{shape-set}
https://w3id.org/constructx/shapes/{module}/{shape-set}/{semver}
https://w3id.org/constructx/shapes/{module}/{shape-set}#{localName}
```

For example, the VSO module publishes the `core` and `isoprops` shape sets. A term such as `https://w3id.org/constructx/vso#AssignedProperty` keeps the same IRI across releases.

The Core reference datasets and the publisher use the following w3id patterns. Each published vocabulary version and each object revision identifies a fixed edition.

Reference vocabularies use:

```text
https://w3id.org/constructx/vocab/{vocabulary}
```

Vocabulary terms use:

```text
https://w3id.org/constructx/vocab/{vocabulary}#{localName}
```

Persistent reference objects use:

```text
https://w3id.org/constructx/id/{type}/{guid}
```

Exact revisions use:

```text
https://w3id.org/constructx/id/{type}/{guid}/revision/{revision}
```

Repository categories such as `core`, `domain`, and `alignments` must not be part of public ontology IRIs.

<a id="prefixe"></a>

## Prefixes

Construct-X prefixes use the pattern `conx-{module-abbreviation}`. The module abbreviation is short, unique, stable, and lowercase.

Example:

```turtle
@prefix conx-vso: <https://w3id.org/constructx/vso#> .
```

<a id="ontologiebegriffe"></a>

## Ontology Terms

New Construct-X terms follow these local naming rules:

- Classes: `UpperCamelCase`
- ObjectProperties: `lowerCamelCase`, phrased as a relationship, for example `hasPropertyReference`
- DataProperties: `lowerCamelCase`, without a relationship prefix such as `has` or `is`
- SHACL shapes: class name followed by `Shape`

Namespaces, IRIs, classes, and properties are derived only from supplied ontologies or approved domain decisions.

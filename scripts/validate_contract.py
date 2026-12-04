"""Validate bilateral contracts with the repository's local Core graphs."""

import argparse
from collections.abc import Iterable
from pathlib import Path

from pyshacl import validate
from rdflib import Graph

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "modules/core"
CONTRACT = CORE / "contract"
PARTICIPATION = CORE / "participation"
PARTICIPATION_ONTOLOGY = PARTICIPATION / "versions/0.3.0/ontology.ttl"
PARTICIPATION_SHAPES = PARTICIPATION / "versions/0.3.0/shapes/core.ttl"
VOCABULARIES = ROOT / "datasets/reference/vocabularies"


def validate_contracts(data: Graph, *, ontologies: Iterable[Path] = ()):
    data_graph = Graph()
    for name in ("participation-role", "contract-type"):
        data_graph.parse(VOCABULARIES / name / f"{name}.ttl", format="turtle")
    data_graph += data
    schema = Graph()
    for path in (
        CONTRACT / "ontology/conx-contract.ttl",
        PARTICIPATION_ONTOLOGY,
        CORE / "agent/ontology/conx-agent.ttl",
        *ontologies,
    ):
        schema.parse(path, format="turtle")

    shapes = Graph()
    shapes.parse(CONTRACT / "shapes/conx-contract-core.shacl.ttl", format="turtle")
    shapes.parse(PARTICIPATION_SHAPES, format="turtle")
    return validate(data_graph, shacl_graph=shapes, ont_graph=schema, inference="none")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path, nargs="+", help="Turtle files forming one data graph")
    parser.add_argument("--ontology", type=Path, action="append", default=[],
                        help="Additional local Turtle schema, e.g. the Organization ontology")
    args = parser.parse_args()
    data = Graph()
    for path in args.data:
        data.parse(path, format="turtle")
    conforms, _, report = validate_contracts(data, ontologies=args.ontology)
    print(report)
    return 0 if conforms else 1


if __name__ == "__main__":
    raise SystemExit(main())

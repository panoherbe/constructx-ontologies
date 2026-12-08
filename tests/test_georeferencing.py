import re
from decimal import Decimal
from pathlib import Path

import pytest
from pyshacl import validate
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import OWL, RDF, RDFS, SH, XSD


ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "modules/core/georeferencing"
GEOREF = Namespace("https://w3id.org/constructx/georeferencing#")
ADDRESS = Namespace("https://w3id.org/constructx/address#")
EX = Namespace("https://example.org/north-gate/")
GEO = Namespace("http://www.opengis.net/ont/geosparql#")
SHAPES = Graph().parse(MODULE / "shapes/conx-georef-core.shacl.ttl")
ONTOLOGY = Graph().parse(MODULE / "ontology/conx-georef.ttl")


def north_gate():
    return Graph().parse(MODULE / "examples/north-gate.ttl")


def test_entry_is_open_and_project_terms_are_independent():
    entry = GEOREF.hasGeoReferencing
    assert set(ONTOLOGY.objects(entry, RDFS.range)) == {GEOREF.GeoReferencing}
    for predicate in (RDFS.domain, RDFS.subPropertyOf, OWL.equivalentProperty):
        assert not list(ONTOLOGY.objects(entry, predicate))
    assert not list(ONTOLOGY.triples((None, OWL.imports, None)))
    for kind in (OWL.Class, OWL.DatatypeProperty, OWL.ObjectProperty):
        terms = {t for t in ONTOLOGY.subjects(RDF.type, kind) if isinstance(t, URIRef)}
        assert terms and all(str(t).startswith(str(GEOREF)) for t in terms)

    data = Graph()
    for resource in (EX.modelRevisionA, EX.surveySheet):
        for reference in (EX.refA, EX.refB):
            data.add((resource, entry, reference))
            data.add((reference, RDF.type, GEOREF.GeoReferencing))
    conforms, _, report = validate(data, shacl_graph=SHAPES)
    assert conforms, report


@pytest.mark.parametrize("fixture", sorted((MODULE / "tests").glob("*/*.ttl")), ids=lambda p: p.stem)
def test_datum_fixtures(fixture):
    conforms, results, message = validate(Graph().parse(fixture), shacl_graph=SHAPES)
    assert conforms == (fixture.parent.name == "valid"), message
    if not conforms:
        assert set(results.objects(None, SH.resultPath)) == {GEOREF.hasVerticalDatum}
        assert set(results.objects(None, SH.sourceConstraintComponent)) == {SH.MaxCountConstraintComponent}


def test_north_gate_with_address_and_common_coordinate_system():
    data = north_gate()
    data += Graph().parse(ROOT / "datasets/reference/vocabularies/address-roles/address-roles.ttl")
    shapes = SHAPES + Graph().parse(ROOT / "modules/core/address/shapes/core.ttl")
    conforms, _, message = validate(data, shacl_graph=shapes)
    assert conforms, message

    point = data.value(data.value(EX.site, ADDRESS.hasLocationAssignment), ADDRESS.hasGeoReference)
    reference = data.value(EX.modelRevisionA, GEOREF.hasGeoReferencing)
    assert reference == data.value(EX.surveySheet, GEOREF.hasGeoReferencing)
    crs = data.value(reference, GEOREF.hasCoordinateReferenceSystem)
    assert data.value(crs, GEOREF.hasVerticalDatum) == EX.siteHeightDatum
    wkt = data.value(point, GEO.asWKT)
    assert wkt.datatype == GEO.wktLiteral
    match = re.fullmatch(r"<([^>]+)> POINT Z \(([^()]+)\)", str(wkt))
    assert match and URIRef(match[1]) == crs
    axes = data.value(reference, GEOREF.hasModelCoordinateSystem)

    def number(prop):
        return data.value(axes, prop).toPython()

    assert (number(GEOREF.xAxisAbscissa), number(GEOREF.xAxisOrdinate)) == (1, 0)
    assert number(GEOREF.horizontalScale) == number(GEOREF.unitScale) == 1
    easting, northing, height = map(Decimal, match[2].split())
    local_coordinates = (
        easting - number(GEOREF.firstCoordinate),
        northing - number(GEOREF.secondCoordinate),
        height - number(GEOREF.height),
    )
    assert local_coordinates == (20, 10, Decimal("0.75"))


@pytest.mark.parametrize(("subject", "path", "replacement", "expected"), [
    (EX.siteCRS, GEOREF.hasVerticalDatum, None, True),
    (EX.siteCRS, GEOREF.hasDatum, None, False),
    (EX.siteCRS, GEOREF.coordinateReferenceSystem, Literal("NotRequired"), True),
    (EX.siteCRS, GEOREF.coordinateReferenceSystem, Literal("ProjectedCRS", datatype=XSD.string), True),
    (EX.siteCRS, GEOREF.coordinateReferenceSystem, Literal("unknown"), False),
    (EX.modelAxes, GEOREF.xAxisOrdinate, None, True),
    (EX.modelAxes, GEOREF.height, None, False),
    (EX.modelAxes, GEOREF.firstCoordinate, Literal("350000 m"), False),
    (EX.modelAxes, GEOREF.isProjected, Literal("false"), False),
    (EX.registerH01, GEOREF.descriptionInLanguage, None, False),
    (EX.horizontalDatum, GEOREF.nameInLanguage, Literal("ETRS89"), False),
    (EX.surveySheet, GEOREF.hasGeoReferencing, Literal("N1"), False),
])
def test_value_contract(subject, path, replacement, expected):
    data = north_gate()
    data.remove((subject, path, None))
    if replacement is not None:
        data.add((subject, path, replacement))
    conforms, results, message = validate(data, shacl_graph=SHAPES)
    assert conforms == expected, message
    if not expected:
        assert path in set(results.objects(None, SH.resultPath))

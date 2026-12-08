# Georeferenzierung im Bauprojekt

**Status:** Implementiert  
**Version:** 0.1.0  
**Stand:** 8. Dezember 2026  
**Geltungsbereich:** `core/georeferencing`

## 1. Zweck

Das Modul beschreibt, wie die Koordinaten eines Modells räumlich eingeordnet werden. Ein Modellstand oder ein Vermessungsblatt kann dieselbe Georeferenzierung verwenden.

## 2. Alltagsbeispiel

Die markierte Oberkante von Bolzen N1 liegt vereinbarungsgemäß auf 0,00 m. Der Modellursprung liegt bei +0,50 m, die Schwelle des Nordtors bei +1,25 m. Bei aufrechter Modellachse und gleicher Einheit liegt die Schwelle im Modell auf +0,75 m.

## 3. Umfang und Abgrenzung

Address verknüpft die Baustellenzufahrt mit ihrem vermessenen Punkt. Georeferencing verknüpft den Modellstand mit Modellursprung und Bezugssystem.

## 4. Modellübersicht

`hasGeoReferencing` führt zur Georeferenzierung. Von dort führen zwei Beziehungen zum Bezugssystem und zu den Modellkoordinatensystemen. [Strukturdiagramm](08_concept-diagram.md)

## 5. Zentrale Klassen und Beziehungen

Ein `CoordinateReferenceSystem` hat genau ein Datum und optional ein Höhendatum. Beide sind Instanzen von `Datum`. `ModelCoordinateSystem` enthält die Koordinaten des Ursprungs. Über `hasType` lässt sich ein Datum mit Registerverweisen verbinden.

## 6. Validierung in Alltagssprache

Ein lokaler Höhenbezug gilt auch ohne Registereintrag. Zwei Registerbelege sind ebenfalls zulässig. Zwei verschiedene Höhendatumsangaben für dasselbe Bezugssystem lösen eine Fehlermeldung aus.

## 7. Abhängigkeiten

Die Struktur folgt der LOIN-Ontologie. Die Begriffe haben eigene Construct-X-Kennungen. Address und GeoSPARQL kommen im gemeinsamen Beispiel zum Einsatz.

## 8. Version, Status und Artefakte

Entwurfsstand 0.1.0. [Ontologie](../ontology/ontology.ttl) und [Prüfregeln](../shapes/core.ttl) liegen als Turtle-Dateien vor.

## 9. Weiterführende Dokumentation

[Modulübersicht](00_index.md) · [Nordtor-Beispiel](../examples/north-gate.ttl) · [HTML-Referenz](georeferencing.html)

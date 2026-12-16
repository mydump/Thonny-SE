# Thonny SE

[English](README.md) · Deutsch

Plane deine Software direkt in Thonny. Mit Struktogrammen, UML und einer interaktiven Objektbank. Einfach zugänglich, damit du dich auf deine Ideen konzentrieren kannst.

## Inhalt

[Features](#das-kannst-du-damit-machen) · [Voraussetzungen](#das-brauchst-du) · [Einstieg](#so-legst-du-los) · [Manual](MANUAL.de.md) · [Schulischer Bezug](#schulischer-bezug) · [Technische Featureliste](#technische-features)

## Das kannst du damit machen

`Abläufe mit Struktogrammen planen` – Modelliere Algorithmen als Nassi-Shneiderman-Diagramme mit Anweisungen, Verzweigungen und Schleifen. Verschiebe und bearbeite die Bausteine so, wie du sie brauchst.

| Hell | Dunkel |
| --- | --- |
| <a href="images/readme/01-structogram.png?raw=true"><img src="images/readme/01-structogram.png" alt="Struktogramm mit verschachtelter Schleife, Verzweigung und getrennten Reglern für Gestaltung und Zoom" width="500"></a> | <a href="images/readme/01-structogram-dark.png?raw=true"><img src="images/readme/01-structogram-dark.png" alt="Struktogramm mit verschachtelter Schleife, Verzweigung und getrennten Reglern für Gestaltung und Zoom (dunkle Darstellung)" width="500"></a> |

`Klassen entwerfen` – Entwirf UML-Klassendiagramme mit Attributen, Methoden und Sichtbarkeiten. Modelliere Beziehungen wie Vererbung oder Komposition und ergänze Rollen sowie Kardinalitäten/Multiplizitäten.

| Hell | Dunkel |
| --- | --- |
| <a href="images/readme/02-uml.png?raw=true"><img src="images/readme/02-uml.png" alt="Bankmodell mit Vererbung, Aggregation, Hinzufügen-Zeilen und Lineal" width="500"></a> | <a href="images/readme/02-uml-dark.png?raw=true"><img src="images/readme/02-uml-dark.png" alt="Bankmodell mit Vererbung, Aggregation, Hinzufügen-Zeilen und Lineal (dunkle Darstellung)" width="500"></a> |

`Zwischen Modell und Code wechseln` – Erzeuge Python-Code aus deinen Diagrammen oder Diagramme aus deinem Code. Bei verknüpften Klassen entscheidest du, welche Änderungen du übernimmst.

| Hell | Dunkel |
| --- | --- |
| <a href="images/readme/03-code-model.png?raw=true"><img src="images/readme/03-code-model.png" alt="Änderungsvorschau mit Dateiname, Übertragungsrichtung und auswählbaren Änderungen (helle Darstellung)" width="500"></a> | <a href="images/readme/03-code-model-dark.png?raw=true"><img src="images/readme/03-code-model-dark.png" alt="Änderungsvorschau mit Dateiname, Übertragungsrichtung und auswählbaren Änderungen (dunkle Darstellung)" width="500"></a> |

`Diagramme passend darstellen` – Stelle deine Diagramme kompakter dar und gib ihnen kräftigere Linien. Bei höherer Gestaltungsstufe wird die Schrift fett. Die Änderungen erscheinen auch im Grafikexport. Der Zoom verändert nur deine Ansicht auf dem Bildschirm.

| Gestaltung: 100 % | Gestaltung: 175 % |
| --- | --- |
| <a href="images/readme/09-design-before.png?raw=true"><img src="images/readme/09-design-before.png" alt="Struktogramm mit 100 Prozent Gestaltung" width="500"></a> | <a href="images/readme/09-design-after.png?raw=true"><img src="images/readme/09-design-after.png" alt="Dasselbe Struktogramm mit 175 Prozent Gestaltung, kräftigeren Linien und kompakteren Abständen" width="500"></a> |

`Diagramme mitnehmen` – Speichere deine Entwürfe als PNG, SVG oder WebP. Für dein Arbeitsblatt, deine Präsentation oder deine Dokumentation.

<img src="images/readme/04-export.png" alt="PNG-Export mit Bildgröße, Transparenz, monochromer Ausgabe und heller oder dunkler Darstellung" width="267">

<br>


`Objekte ausprobieren` – Erzeuge mehrere Objekte aus deinen UML-Klassen. Schau dir ihre Werte an, rufe Methoden auf und klappe Listen und Unterobjekte auf. Verschiebe die Karten, klappe sie ein oder entferne Objekte aus der Objektbank. Geänderte Werte leuchten kurz auf. Wähle ein Unterobjekt oder eine Liste, um zusammengehörige Objekte hervorzuheben.

| Hell | Dunkel |
| --- | --- |
| <a href="images/readme/05-objects.png?raw=true"><img src="images/readme/05-objects.png" alt="Objektbank mit gemeinsam hervorgehobenen Konten, geändertem Kontostand und eingeklappten Karten" width="500"></a> | <a href="images/readme/05-objects-dark.png?raw=true"><img src="images/readme/05-objects-dark.png" alt="Objektbank mit gemeinsam hervorgehobenen Konten, geändertem Kontostand und eingeklappten Karten (dunkle Darstellung)" width="500"></a> |


Rufe eine Methode auf. Lies ihre Beschreibung aus dem Code, gib passende Werte ein und sieh dir die Rückgabe an. Gibt die Methode ein Objekt zurück, kannst du es unter einem eigenen Namen in die Objektbank übernehmen und weiter untersuchen.

| Hell | Dunkel |
| --- | --- |
| <a href="images/readme/08-method-call.png?raw=true"><img src="images/readme/08-method-call.png" alt="Methodenaufruf mit Dokumentation aus dem Code und einem Objekt zum Übernehmen" width="500"></a> | <a href="images/readme/08-method-call-dark.png?raw=true"><img src="images/readme/08-method-call-dark.png" alt="Methodenaufruf mit Dokumentation aus dem Code und einem Objekt zum Übernehmen (dunkle Darstellung)" width="500"></a> |

`Angenehm lernen und präsentieren` – Vertraute Steuerung, eine übersichtliche Oberfläche und eine klare Darstellung helfen dir, dich auf deine Inhalte zu konzentrieren. Auch auf mehreren Displays mit unterschiedlichen Skalierungen soll alles scharf und gut bedienbar bleiben – beim Lernen, Erklären und Präsentieren. Für Thonny SE kannst du eine helle oder dunkle Darstellung wählen, auch für Diagramme, Bearbeitungsbereiche und die Objektbank.

| Hell | Dunkel |
| --- | --- |
| <a href="images/readme/06-thonny.png?raw=true"><img src="images/readme/06-thonny.png" alt="UML-Methodeneditor in heller Darstellung" width="500"></a> | <a href="images/readme/06-thonny-dark.png?raw=true"><img src="images/readme/06-thonny-dark.png" alt="UML-Methodeneditor in dunkler Darstellung" width="500"></a> |

`Katzen` sind auch da.

<img src="images/readme/07-cat.png" alt="Winkender Katzenkopf" width="250">


## Das brauchst du

Thonny 5.0.x und Python ab 3.10.

Getestet auf macOS und Windows. Auch unter Linux lauffähig. Rückmeldungen zur Nutzung unter Linux sind willkommen.

## So legst du los

Installiere Thonny SE über den Pluginmanager oder lade eine Wheel-Datei von GitHub herunter.

[Neueste Version herunterladen](https://github.com/mydump/Thonny-SE/releases/latest) · [Alle Releases](https://github.com/mydump/Thonny-SE/releases)

### Über Thonnys Pluginmanager

1. Öffne in Thonny `Werkzeuge → Verwalte Plug-ins ...`.
2. Suche nach `thonny-se`.
3. Wähle das Plugin und klicke auf `Installieren`.

### Mit einer Wheel-Datei von GitHub

1. Lade die Datei mit der Endung `.whl` aus den [GitHub-Releases](https://github.com/mydump/Thonny-SE/releases) herunter.
2. Öffne in Thonny `Werkzeuge → Verwalte Plug-ins ...`.
3. Wähle `Installieren mit lokalen Dateien` und öffne die heruntergeladene Wheel-Datei.

Starte Thonny nach der Installation neu.

Unter `Datei` legst du ein `neues Struktogramm` oder ein `neues UML-Diagramm` an. Unter `Ansicht → Objektinspektor SE` öffnest du die Objektbank.

### Installation im Schulnetz

Viele Schulen nutzen einen Proxy-Server für den Internetzugang. Thonny 5.0 bietet dafür kein eigenes Eingabefeld in den Einstellungen. Ohne passenden Proxy kann die Installation scheitern. Das betrifft auch eine lokale Wheel-Datei, wenn noch Abhängigkeiten heruntergeladen werden müssen.

<details>
<summary>Proxy für die Installation einstellen</summary>

Öffne in Thonny `Werkzeuge → System Terminal öffnen ...` und gib dort diesen Befehl ein:

```sh
pip config --user set global.proxy http://proxy.schule.de:8080
```

Ersetze die Beispieladresse und den Port durch die Angaben deiner Schule. Die Einstellung wird dauerhaft für den aktuellen Benutzer gespeichert und gilt auch für spätere pip-Aufrufe.

Installiere das Plugin danach über den Pluginmanager oder die Wheel-Datei.

</details>

## Erwecke deine Klassen zum Leben

Führe deinen UML-Entwurf aus und probiere seine Objekte aus. Eine eigene Python-Datei brauchst du dafür noch nicht. Das [Manual](MANUAL.de.md) zeigt dir den Einstieg und erklärt das Zusammenspiel von Diagramm, Code und Objektbank.

## Deine Rückmeldung hilft

Du hast einen Fehler gefunden oder eine Idee? Erstelle ein [GitHub-Issue](https://github.com/mydump/Thonny-SE/issues). Nenne bei Fehlern deine Thonny-Version, dein Betriebssystem und die Schritte zum Nachstellen des Fehlers.

## Schulischer Bezug

Die schulischen Anforderungen an Thonny SE orientieren sich an den Rahmenplänen Mecklenburg-Vorpommerns und den Tafelwerkergänzungen.

- [Rahmenpläne für Informatik und Medienbildung in Mecklenburg-Vorpommern](https://www.bildung-mv.de/unterricht/rahmenplaene/rahmenplaene-fuer-die-allgemein-bildenden-faecher/informatik-und-medienbildung/)
- [Tafelwerkergänzungen auf „Informatik in der Schule MV“](https://schule.informatik.uni-rostock.de/course/view.php?id=87)

Stand 9. November 2026.

## Technische Features

### Struktogrammeditor

- Nassi-Shneiderman-Diagramme mit verschachtelten Bausteinen.
- Anweisungen, Funktionsaufrufe, ein-, zwei- und mehrseitige Auswahl.
- SOLANGE-Schleifen, feste Wiederholungsanzahl, Zählschleifen und Für-jedes-Schleifen.
- Umschaltbare einfache und vollständige Bausteinpalette.
- Bausteine und Teilbäume aktivieren oder deaktivieren; deaktivierte Bereiche beim Python- und Grafikexport auslassen.
- Drag-and-drop, Gesamt- und zusammenhängende Mehrfachauswahl sowie Zwischenablage, auch zwischen Diagramm-Tabs.
- Rückgängig/Wiederholen sowie Tastaturnavigation und Tastaturbearbeitung.
- Zoom, monochrome Ansicht und einstellbare Diagrammgestaltung mit Linienstärke, Innenabständen und Schriftstärke.
- Python-Import aus dem gesamten Editorinhalt oder einer Textauswahl; nicht strukturell unterstützte Konstrukte als Codeblöcke übernehmen.
- Python-Export des gesamten Diagramms oder einer Bausteinauswahl.
- Speichern und Laden im textbasierten JSON-Format.
- PNG-, SVG- und WebP-Export mit einstellbarer Rasterauflösung, Transparenz, Darstellung und Diagrammgestaltung.

### UML-Klasseneditor

- Klassen, abstrakte Klassen und Interfaces.
- Attribute mit Sichtbarkeit, Typ und optionalem Startwert.
- Methoden mit Sichtbarkeit, Parametern, Parametertypen, Standardwerten und Rückgabetyp.
- Konstruktorparameter und einstellbare Konstruktoranzeige.
- Getter-/Setter-Erzeugung für Attribute.
- Optionale automatische Anfangswerte beim Auswählen eines Attributtyps.
- Getrennt einstellbare Prüfung bekannter Typnamen und passender Anfangs- beziehungsweise Parameter-Standardwerte.
- Assoziation, gerichtete Assoziation, Aggregation, Komposition, Vererbung und Interface-Realisierung.
- Rollen, Kardinalitäten/Multiplizitäten und Beziehungsnamen.
- Selbstbeziehungen für Assoziation, Aggregation und Komposition mit eigenen Rollen und Kardinalitäten/Multiplizitäten.
- Frei positionierbare Klassenkarten und manuell verformbare Beziehungslinien.
- Attribute und Methoden innerhalb ihres Bereichs umordnen.
- Gemeinsames Auswählen und Verschieben mehrerer Klassen sowie Kopieren zwischen Diagrammen, einschließlich interner Beziehungen und angehefteter Kommentare.
- Optionales Lineal sowie sichtbares oder magnetisches Raster zum Ausrichten der Klassenkarten.
- Verschiebbare und skalierbare Kommentare mit optionaler Klassenzuordnung.
- Python-Import aus dem aktuellen Editor, einzelnen Dateien oder allen Python-Dateien eines Ordners ohne Unterordner.
- Beziehungserkennung aus Basisklassen und Attributtypen.
- Python-Codegenerierung für einzelne Klassen oder das gesamte Diagramm.
- Persistente Quellenzuordnung und expliziter Abgleich in beide Richtungen, einzeln oder klassenübergreifend.
- Änderungsvorschau mit Einzel- und Gruppenauswahl sowie Konfliktbehandlung.
- Erhalt vorhandener Methodenimplementierungen beim Codeabgleich.
- Navigation zur verknüpften Klassen-, Methoden- oder Attributdefinition im Python-Code.
- Direkte Ausführung des UML-Diagramms ohne eigene Python-Datei.
- Rückgängig/Wiederholen, Zoom, monochrome Ansicht und einstellbare Diagrammgestaltung.
- Speichern und Laden im textbasierten JSON-Format.
- PNG-, SVG- und WebP-Export mit einstellbarer Rasterauflösung, Transparenz, Darstellung und Diagrammgestaltung.

### Objektbank

- Instanziierung von UML-Klassen direkt aus dem ausgeführten Diagramm.
- Mehrere Instanzen nacheinander erzeugen, mit Vorschlägen für freie Objektnamen.
- Konstruktor- und Methodenparameter eingeben und vorhandene Objekte als Argumente auswählen.
- Optionale Live-Typprüfung für Literale und bekannte Variablen.
- Dokumentation aus Python-Docstrings in Aufrufdialogen.
- Darstellung benannter Instanzen mit Klasse, Attributwerten und Methoden.
- Objektkarten umsortieren und einklappen; Objekte aus der Objektbank entfernen.
- Gemeinsame Hervorhebung referenzierter Objekte und der Objekte einer Liste.
- Visuelle Hervorhebung geänderter Werte und Aktualisierung der Objektzustände.
- Zurückgegebene Objekte unter einem eigenen Namen in die Objektbank übernehmen.
- Interaktive Methodenaufrufe mit Anzeige der Rückgabe.
- Laufende Methoden- und Konstruktoraufrufe unterbrechen; bei Bedarf die Python-Sitzung beenden.
- Listen, Tupel, Dictionaries, Sets und Frozensets aufklappen und größere Sammlungen schrittweise nachladen.
- Referenzierte Unterobjekte untersuchen und ihre Methoden aufrufen.
- Gemeinsame Objektidentitäten und zyklische Referenzen sichtbar machen.
- Abweichungen zwischen geladenem Programmstand und UML-Entwurf anzeigen.

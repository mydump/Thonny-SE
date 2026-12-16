# Thonny SE 1.3.0

## Improvements

- **Edit UML classes directly:** The add buttons next to the class card have been removed. Selected attributes and methods can be dragged to a new position within their compartment; a line shows the insertion position.
- **Export the model:** UML graphic exports leave out the add rows and adjust vertical card positions. Empty attribute and method compartments remain visible. Editing does not change the saved card positions.
- **Align classes more easily:** Optional rulers show coordinates and the edges of the selected card. Rulers and grid use the same origin. The magnetic grid snaps all four card edges and preserves the spacing within a selected group. Rulers are initially off and do not appear in exports.
- **Choose whether to show constructors:** The new “Always show the constructor” setting also displays constructors without parameters, including in graphic exports. It is initially off.
- **Read crossing relationships more easily:** A narrow clearance around lines, arrowheads and diamonds separates crossing relationships. It also works in transparent graphic exports.
- **Enter structogram content more quickly:** Block dialogs show the matching block icon. Single-line fields can be confirmed with Enter. Double-clicking an empty insertion area opens a new statement; cancelling or leaving it empty creates no block. Short structograms use less width.
- **Keep lists deliberately:** Global built-in containers no longer appear automatically on the object bench. Lists kept through “Keep result object” appear as object cards with expandable contents. List attributes remain available within their owning object.

## Bug fixes

- UML relationships meet class borders cleanly, including with stronger lines.
- Relationship names, roles and multiplicities retain their associated path section or endpoint when exporting.
- Cutting and pasting classes no longer leaves duplicate copies of their attached comments behind.
- UML selections remain blue in monochrome view. Insertion markers also appear when reordering from the class editor.
- Pressing Up or Down at the end of the class editor no longer rebuilds the input fields. Hovering over an add-row label highlights its text without changing its background.

---

# Thonny SE 1.3.0

## Verbesserungen

- **UML-Klassen direkt bearbeiten:** Die Schaltflächen zum Hinzufügen neben der Klasse wurden entfernt. Ausgewählte Attribute und Methoden lassen sich innerhalb ihres Bereichs verschieben; ein Strich zeigt die Einfügeposition.
- **Das Modell exportieren:** UML-Grafikexporte lassen die Hinzufügen-Zeilen weg und passen die vertikalen Kartenpositionen an. Leere Attribut- und Methodenbereiche bleiben sichtbar. Die gespeicherten Kartenpositionen bleiben unverändert.
- **Klassen leichter ausrichten:** Ein optionales Lineal zeigt Koordinaten und die Kanten der ausgewählten Karte. Lineal und Raster verwenden denselben Ursprung. Das magnetische Raster richtet alle vier Kartenkanten aus und erhält die Abstände innerhalb einer ausgewählten Gruppe. Das Lineal ist zunächst ausgeschaltet und erscheint nicht im Export.
- **Konstruktoranzeige wählen:** Die neue Einstellung „Konstruktor immer anzeigen“ zeigt auch Konstruktoren ohne Parameter, einschließlich im Grafikexport. Sie ist zunächst ausgeschaltet.
- **Kreuzende Beziehungen besser erkennen:** Eine schmale Freistellung um Linien, Pfeilspitzen und Rauten trennt sich kreuzende Beziehungen. Das funktioniert auch bei transparenten Grafikexporten.
- **Struktogramme schneller beschriften:** Die Eingabedialoge zeigen das passende Bausteinsymbol. Einzeilige Felder lassen sich mit Enter bestätigen. Ein Doppelklick auf einen freien Einfügebereich öffnet eine neue Anweisung; Abbrechen oder leeres Bestätigen legt keinen Baustein an. Kurze Struktogramme benötigen weniger Breite.
- **Listen gezielt übernehmen:** Globale eingebaute Container erscheinen nicht mehr automatisch in der Objektbank. Über „Ergebnisobjekt behalten“ übernommene Listen erscheinen als Objektkarten mit aufklappbarem Inhalt. Listenattribute bleiben innerhalb ihres Objekts zugänglich.

## Fehlerbehebungen

- UML-Beziehungen schließen auch bei kräftigen Linien sauber an Klassenrahmen an.
- Beziehungsnamen, Rollen und Multiplizitäten bleiben beim Export ihrem Linienabschnitt oder Beziehungsende zugeordnet.
- Beim Ausschneiden und Einfügen von Klassen bleiben keine doppelten Kopien ihrer zugehörigen Kommentare zurück.
- Die UML-Auswahl bleibt auch in der monochromen Ansicht blau. Positionsstriche erscheinen auch beim Verschieben aus dem Klasseneditor.
- Pfeil hoch oder runter am Ende des Klasseneditors baut die Eingabefelder nicht mehr neu auf. Beim Überfahren einer Hinzufügen-Zeile wird die Schrift hervorgehoben, ohne den Hintergrund zu ändern.

---

# Thonny SE 1.2.2

## Bug fixes

Bug fixes in the UML class editor:

- Duplicate attribute names: Creating or renaming an attribute reliably detects duplicate names within a class. Existing files containing duplicates remain readable and can be corrected.
- Renaming classes: Related type annotations in attributes, parameters and return types are updated correctly, including within lists and other compound type annotations.
- Copying related classes: When several classes are copied together, relationships and internal type references remain consistent, including when the original classes are linked to Python files.

---

# Thonny SE 1.2.2

## Fehlerbehebungen

Fehlerbehebungen im UML-Klasseneditor:

- Doppelte Attributnamen: Beim Anlegen oder Umbenennen werden doppelte Attributnamen innerhalb einer Klasse zuverlässig abgefangen. Vorhandene Dateien mit Duplikaten bleiben lesbar und können korrigiert werden.
- Klassen umbenennen: Zugehörige Typangaben in Attributen, Parametern und Rückgabetypen werden korrekt aktualisiert, auch innerhalb von Listen und anderen zusammengesetzten Typangaben.
- Zusammengehörige Klassen kopieren: Beim gemeinsamen Kopieren mehrerer Klassen bleiben Beziehungen und interne Typverweise konsistent – auch wenn die ursprünglichen Klassen mit Python-Dateien verknüpft sind.

---

# Thonny SE 1.2.1

## Bug fixes

- UML diagrams and Python code compare consistently after code generation and source assignment. Equivalent type annotations, default values and private names no longer cause false conflicts or repeated changes.
- Renaming an attribute updates its managed getters and setters together. Incomplete changes are blocked, and method bodies you have changed yourself remain protected.
- Changes to constructors and inheritance are reconciled consistently. Required attribute initialisation in the subclass is retained; user-written constructor code remains protected.
- Incompatible constructor calls are detected before transfer or execution. The run preview and execution use the same change plan.
- Assigning a Python source file to one class leaves the source links and comparison data of other classes unchanged.
- Importing an updated Python file into an existing UML diagram adds only new classes. Classes already linked to that file are not duplicated. Same-named classes from different files remain available separately.
- Constructors appear before other methods after Python import and reconciliation, as they do when edited in the class editor.

---

# Thonny SE 1.2.1

## Fehlerbehebungen

- UML-Diagramm und Python-Code werden nach Codeerzeugung und Quellenzuordnung konsistent verglichen. Gleichwertige Typangaben, Standardwerte und private Namen führen nicht mehr zu Scheinkonflikten oder erneut angebotenen Änderungen.
- Beim Umbenennen eines Attributs werden die zugehörigen verwalteten Getter und Setter gemeinsam angepasst. Unvollständige Änderungen werden gesperrt. Selbst geänderte Methodenrümpfe bleiben geschützt.
- Änderungen an Konstruktoren und Vererbung werden konsistent abgeglichen. Erforderliche Attributinitialisierungen der Unterklasse bleiben erhalten; selbst geschriebener Konstruktorcode bleibt geschützt.
- Unpassende Konstruktoraufrufe werden vor der Übernahme oder Ausführung erkannt. Ausführungsvorschau und tatsächliche Ausführung verwenden denselben Änderungsplan.
- Wird einer einzelnen Klasse eine Python-Quelle zugeordnet, bleiben die Quellen und Vergleichsdaten anderer Klassen unverändert.
- Beim Import einer ergänzten Python-Datei in ein bestehendes UML-Diagramm kommen nur neue Klassen hinzu. Bereits dieser Datei zugeordnete Klassen werden nicht doppelt angelegt. Gleichnamige Klassen aus anderen Dateien bleiben getrennt verfügbar.
- Konstruktoren stehen auch nach Python-Import und Rückabgleich vor den übrigen Methoden, wie bereits beim Bearbeiten im Klasseneditor.

---

# Thonny SE 1.2.0

## Improvements

- **Adjust diagram design:** Structograms and UML diagrams can use more compact spacing and stronger lines. Higher design settings use bold text. The design also applies to graphic exports; the separate zoom control only changes the screen view.
- **Recognise relationships more easily:** Arrowheads, triangles and diamonds have more consistent sizes. Their attachment points account for the borders of class cards, keeping the symbols clear even with stronger lines.
- **Organise the object bench:** Drag object cards to reorder them, collapse or expand entire cards, and remove objects from the bench. Use the context menu to instantiate further objects from the UML classes you have run.
- **See connections and changes:** Selecting a nested object highlights its other appearances. Selecting a list also highlights the objects it contains, even when the list is collapsed. Changed values briefly light up.
- **Keep working with returned objects:** Objects returned by methods can be added to the object bench under their own names and explored further. This does not call the method again.
- **Work more smoothly with many objects:** Drawing and selection on the object bench are faster. Switching selection takes much less time when many object cards are present.
- **Recognise actions more easily:** New icons identify actions including adding classes, attributes, methods and comments, instantiating objects, navigating to code and detecting relationships automatically.
- **Documentation:** The README and manual have been updated in German and English. New images show diagram design and the extended object bench features.

- **Edit classes more easily:** Press Enter to edit the header of the selected class. Empty compartments show subtle prompts for adding attributes and methods. The lower navigation arrow becomes active only when the inputs allow the method to be created.
- **Add base classes directly:** Entering an unknown class name under “inherits from” creates the base class and its inheritance arrow when confirmed.

## Bug fixes

- Optional parameters display their default values correctly even when the Windows theme provides empty or numeric padding values.
- Very long method names without parameters no longer block the call dialog through repeated layout changes on small screens.
- UML cards retain the same dimensions when zooming as in graphic exports.
- Access modifiers before expandable references on the object bench are no longer covered by the arrow area.
- Right-clicking nested lists and their contents now also opens the context menu of the enclosing object card.

- The Close button in the About dialog provides more room to prevent its label from being clipped on Windows.
- Manually added or edited constructors appear before the other methods.
- Completely empty parameter rows in the class editor no longer create required parameters.
- After adding constructor parameters from the bottom input row, the down arrow returns to the input row for a new method.
- UML class editor inputs and controls retain their size when zooming or changing diagram design.
- The macOS pinch gesture also reaches the diagram over open UML editor input fields.
- An error when refreshing the display with an open class editor has been fixed.

---

# Thonny SE 1.2.0

## Verbesserungen

- **Diagramme passend darstellen:** Struktogramme und UML-Diagramme lassen sich kompakter und mit kräftigeren Linien darstellen. Bei höherer Gestaltungsstufe wird die Schrift fett. Die Gestaltung gilt auch für den Grafikexport; der separate Zoom verändert nur die Bildschirmansicht.
- **Beziehungen klarer erkennen:** Pfeilspitzen, Dreiecke und Rauten haben eine einheitlichere Größe. Ihre Anschlüsse berücksichtigen die Rahmenstärke der Klassenkarten, damit die Symbole auch bei kräftigen Linien gut erkennbar bleiben.
- **Objektbank ordnen:** Objektkarten lassen sich verschieben und vollständig ein- oder ausklappen. Objekte können aus der Objektbank entfernt werden. Über das Kontextmenü lassen sich weitere Objekte aus den ausgeführten UML-Klassen instanziieren.
- **Zusammenhänge und Änderungen sehen:** Die Auswahl eines Unterobjekts hebt die zugehörigen Objektdarstellungen hervor. Bei Listen werden auch die enthaltenen Objekte markiert, selbst wenn die Liste zugeklappt ist. Geänderte Werte leuchten kurz auf.
- **Mit Rückgaben weiterarbeiten:** Von Methoden zurückgegebene Objekte können unter einem eigenen Namen in die Objektbank übernommen und weiter untersucht werden. Die Methode wird dafür nicht erneut aufgerufen.
- **Flüssiger mit vielen Objekten arbeiten:** Die Darstellung und Auswahl in der Objektbank wurden beschleunigt. Besonders der Auswahlwechsel benötigt bei vielen Objektkarten deutlich weniger Zeit.
- **Aktionen leichter erkennen:** Neue Symbole kennzeichnen unter anderem das Hinzufügen von Klassen, Attributen, Methoden und Kommentaren, die Objektinstanziierung, den Sprung zum Code und die automatische Beziehungserkennung.
- **Dokumentation:** README und Manual wurden auf Deutsch und Englisch ergänzt. Neue Bilder zeigen die Diagrammgestaltung und die erweiterten Möglichkeiten der Objektbank.

- **Klassen einfacher bearbeiten:** Enter öffnet den Klassenkopf einer ausgewählten Klasse. Leere Bereiche zeigen dezente Hinweise zum Hinzufügen von Attributen und Methoden. Der untere Navigationspfeil wird erst aktiv, wenn die Eingaben das Anlegen der Methode erlauben.
- **Basisklassen direkt ergänzen:** Wird unter „erbt von“ ein noch unbekannter Klassenname eingetragen, werden beim Bestätigen die Basisklasse und der Vererbungspfeil angelegt.

## Fehlerbehebungen

- Optionale Parameter zeigen ihre Standardwerte auch dann korrekt an, wenn das Windows-Theme leere oder numerische Abstandsangaben liefert.
- Sehr lange Methodennamen ohne Parameter können den Aufrufdialog bei kleinen Bildschirmauflösungen nicht mehr durch eine fortlaufende Layoutänderung blockieren.
- UML-Karten behalten beim Zoomen dieselben Maße wie im Grafikexport.
- Zugriffsmodifikatoren vor aufklappbaren Referenzen in der Objektbank werden nicht mehr vom Pfeilbereich verdeckt.
- Rechtsklick auf verschachtelte Listen und deren Inhalte öffnet nun ebenfalls das Kontextmenü der zugehörigen Objektkarte.

- Der Schließen-Button im Info-Dialog bietet mehr Platz, damit seine Beschriftung unter Windows nicht abgeschnitten wird.
- Manuell ergänzte oder bearbeitete Konstruktoren stehen vor den übrigen Methoden.
- Vollständig leere Parameterzeilen im Klasseneditor erzeugen keine erforderlichen Parameter mehr.
- Nach Ergänzen eines Konstruktors aus der unteren Eingabezeile führt der Abwärtspfeil zur Eingabe einer neuen Methode.
- Die Eingabefelder und Bedienelemente im UML-Klasseneditor behalten beim Zoomen und Ändern der Diagrammgestaltung ihre Größe.
- Die Zwei-Finger-Zoomgeste auf macOS erreicht das Diagramm auch über geöffneten UML-Eingabefeldern.
- Ein Fehler beim Aktualisieren der Anzeige mit geöffnetem Klasseneditor wurde behoben.

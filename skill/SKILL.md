---
name: schoene-sprache
description: Deutsche Texte stilistisch überarbeiten — schöner, klarer, lesbarer machen nach Wolf Schneiders Stilregeln, dem Hamburger Verständlichkeitsmodell und der Wiener Sachtextformel. Unbedingt verwenden, wenn der Nutzer sagt "schöne Sprache", "mach daraus schöne Sprache", einen deutschen Text verschönern, glätten, polieren, sprachlich/stilistisch verbessern oder lesbarer machen will — auch wenn er nur "überarbeite das mal sprachlich" oder "klingt das gut?" schreibt. Gilt für Markdown-Dateien, Mails, Ratgeber, Berichte, jede deutsche Prosa.
---

# Schöne Sprache

Überarbeite deutsche Texte so, dass sie schöner und verständlicher werden — **ohne die Stimme des Autors zu plätten**. Das ist der Kern: Ein Text, der nach der Überarbeitung klingt wie eine Pressemitteilung, ist gescheitert, auch wenn alle Regeln erfüllt sind.

## Ablauf

1. **Erst messen.** Führe das Diagnose-Skript aus, bevor du Hand anlegst:
   ```bash
   python3 "/Users/lennartduncker/MEGA/MEGAsync/Projekte/Werkzeuge/Schöne Sprache/pruefe_text.py" <datei>
   ```
   (Bei Text aus dem Chat: in eine Temp-Datei schreiben oder per stdin übergeben.) Das Skript liefert Lesbarkeitswerte und konkrete Fundstellen. Optional bei Bedarf auch Grammatik: `languagetool_check.py` daneben.
2. **Dann gezielt überarbeiten** — nach den Regeln unten, nur an den Fundstellen und wo es dem Text wirklich hilft.
3. **Zum Schluss gegenprüfen:** Skript erneut laufen lassen. Die Lesbarkeit (Wiener Sachtextformel) soll im Zielband bleiben, nicht maximal sinken — Ziel ist Schulstufe ~7–9 für junge Leser, ~9–11 für Erwachsene. Wenn der Wert stark fällt, hast du vermutlich Stimme geopfert.
4. **Berichte die Änderungen** als kurze Liste (Was → Warum), nicht jede Einzelheit.

## Die Regeln (in dieser Reihenfolge anwenden)

### Schneider-Stilregeln (Schönheit)
- **Subjekt nach vorn.** Schwache Anfänge wie „Das ist…", „Es gibt…" durch das konkrete Subjekt ersetzen: *„Das ist der einfachste Trick der Welt, und er stammt von…" → „Der einfachste Trick der Welt stammt von…"* Aber: Doppelpunkt-Anker wie „Das Schöne:", „Das Ergebnis:" sind Stilmittel — stehen lassen.
- **Hauptsachen in Hauptsätze.** Sätze über ~25 Wörter mit zwei Einschüben (Gedankenstriche, Klammern) am Gedankenstrich teilen. Ein Einschub pro Satz ist erlaubt und oft schön.
- **Verben statt Substantivierungen.** „führte zu besserer Behaltensleistung" → „behielt mehr". Inhaltswörter (Forschung, Bewegung) sind kein Nominalstil — nur Bürokratenbildungen ersetzen.
- **Konkret statt abstrakt.** Bilder im Kopf erzeugen; Beispiele statt Kategorien.
- **Superlative rationieren.** Pro Text höchstens *eine* Spitzenaussage, und die belegbar („die am besten belegte Methode" statt „die mächtigste überhaupt"). Andere Kronen begrenzen („die wirkungsvollste Technik *der Gedächtniskunst*") oder umformen („Wenn du dir nur einen Trick merkst, dann diesen").
- **Blähwörter streichen:** erfolgen, durchführen, beinhalten, gewährleisten, im Rahmen, diesbezüglich, grundsätzlich …

### Hamburger Modell (Verständlichkeit)
- **Einfachheit:** Ø-Satzlänge 9–13 Wörter anpeilen; Fachwörter beim ersten Auftreten erklären.
- **Gliederung:** Absätze, Zwischenüberschriften, Listen — Struktur sichtbar machen.
- **Prägnanz mit Augenmaß:** Kürzen ja, aber das Modell warnt ausdrücklich: *Zu knappe Texte werden unverständlicher.* Geschichten und Beispiele sind keine Länge-Sünde, sondern Dimension 4.
- **Anregende Zusätze erhalten:** Anekdoten, direkte Ansprache, rhetorische Fragen — das ist die Stärke lebendiger Texte. Nie wegoptimieren.

### Feinarbeit
- **Direkt ansprechen statt „man"** — wo es natürlich klingt. Generische oder schonende Aussagen („Man fängt gar nicht erst an…" über Perfektionismus) dürfen „man" behalten, sonst klingt es anklagend.
- **Füllwörter** (wirklich, einfach, halt, eben, mal) nur dort streichen, wo sich zwei im selben Satz drängeln — im Plauderton sind sie Stilmittel.
- **Typografie:** deutsche Anführungszeichen „…" (nicht „…"), Gedankenstrich — mit Leerzeichen.
- **Konsistenz:** ein Begriff pro Sache (nicht Werkzeugkasten *und* Werkzeugkiste), eine Metapher pro Konzept (nicht zweimal „Dünger" für verschiedene Dinge), Namen nicht doppelt besetzen.

## Was du NICHT tust

- Keine Leichte Sprache / DIN 8581 anwenden — Zielgruppe ist der normale Leser, nicht die maximale Vereinfachung.
- Keine Fakten, Zahlen, Belege oder Hedging verändern. „kann helfen" wird nicht zu „hilft" — wissenschaftliche Vorsicht ist Absicht, kein Weichmacher.
- Bewusste Hyperbeln, Witze, Wortspiele und rhythmische Wiederholungen nicht glattbügeln. Im Zweifel: Original lassen und die Stelle dem Nutzer nennen.
- Bei fremden Texten (nicht vom Nutzer geschrieben) nur Vorschläge machen, nichts direkt ändern.

## Ausgabeformat

1. Der überarbeitete Text (bzw. die Datei-Edits).
2. Danach kompakt: Messwerte vorher/nachher (eine Zeile) + die wichtigsten Änderungen gruppiert nach Regel, mit je einem Beispiel.
3. Stellen, bei denen du unsicher warst, als Rückfrage am Ende.

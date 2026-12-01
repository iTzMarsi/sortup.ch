---
title: Scannen
nav: Scannen
icon: tempo
mood: excited
mood2: wink
card: Karte drunter, Stapel ablesen. Dauerscan, Werkzeuge, Tempo und Tricks.
desc: So scannst du mit SortUp: Dauerscan ohne Antippen, Set-Code und Pokémon-Nummer, Licht, Zoom, Fokus, manuelle Eingabe, Rückgängig, Rückmeldung per Rahmen, Ton oder Vibration und Scan-Bereich.
lead: Der Scanner ist das Herz von SortUp. Du hältst das Handy über die Karte, ich lese den Code und zeige dir den Stapel. Kein Antippen, kein Auslöser.
moods: wink, happy, thinking, excited, wow, sleepy, thinking, excited
---

## Der Scanner auf einen Blick

Öffne den Scanner über den grossen Knopf **Scannen** auf der Startseite oder den runden Knopf in der Mitte der unteren Leiste.

:::screen scanner "Scanner mit Ergebnis «Einzeln»"
- .sc-top .pill.grow | **Aktive Sitzung** und Spiel. Tipp auf das Spiel, um zwischen Yu-Gi-Oh! und Pokémon zu wechseln.
- .sc-top .pill:last-child | **Tempo** in Karten pro Minute, live gemessen.
- .counts | **Zähler** der drei Stapel in dieser Sitzung: [[r]], [[y]], [[g]].
- .visier | **Zielbereich.** Hier muss der Code liegen. Ziehst du ihn mit dem Finger hoch oder runter, verschiebst du den Bereich.
- c:.tools | **Werkzeuge:** Licht, Zoom, Fokus fixieren, Bildschirm drehen, Code eintippen, Rückgängig.
- .loot .tier | **Ergebnis:** Stapel, Code, Name, Preis und Rarität. Der ganze Rand leuchtet in der Stapelfarbe.
:::

## So hältst du das Handy

- Halte das Handy **flach über die Karte**, so dass die Karte den Rahmen gut ausfüllt. Zu nah wird's unscharf.
- Der **Code muss im leuchtenden Feld** liegen. Bei Yu-Gi-Oh! steht er rechts unter dem Bild (`LOB-DE001`), bei Pokémon unten links (`SVI EN 081/198`).
- Sobald der Code erkannt ist, zeigt der Scanner das Ergebnis und zählt die Karte. Nimm die Karte weg, leg die nächste hin.

:::say tip "Mein Trick für grosse Kisten"
Leg das Handy auf ein Stativ, einen Bücherstapel oder über die Tischkante und schiebe die Karten nur noch darunter durch. Liegt das Handy dabei so, dass der Bildschirm für dich auf dem Kopf steht, tippst du einmal auf **Bildschirm drehen**. So brauchst du keine Halterung. Mit **Fokus fixieren** wird es noch schneller.
:::

## Was SortUp liest

### Yu-Gi-Oh!

SortUp liest den **Set-Code**. Die Sprache spielt keine Rolle: `LOB-DE001`, `LOB-EN001` und `LOB-G001` landen beim selben Eintrag. Alte Codes ohne Sprachkürzel wie `LOB001` funktionieren auch.

### Pokémon (Beta)

Bei Pokémon liest SortUp die **Nummer unten links**, zum Beispiel `SVI EN 081/198`, bei japanischen Karten `SV2a 201/165`. Bei älteren Karten ohne lesbaren Set-Code erkennt die App die Karte über Name, KP und Attacke. Dafür muss die **ganze Karte in den Rahmen**.

Gibt es mehrere passende Karten, liest SortUp noch kurz weiter (Nummer, Attacke). Gehören alle auf denselben Stapel, zählt die Karte ohne Nachfrage. Sonst erscheint unten eine **Auswahl** mit Nummer, Set, Jahr und Hinweis wie «Full Art» oder «Reverse». Die Fusszeile bleibt dabei sichtbar: Erkennt der Scanner die Nummer doch noch, beantwortet er die Auswahl selbst. Mit **Später prüfen** wird die Karte als «prüfen» markiert statt still die günstigste zu zählen.

:::say info
Für alte Pokémon-Karten gibt es in den Einstellungen **Pokémon in 4K scannen**. Das liest kleine Nummern schärfer, braucht aber mehr Akku, und auf manchen Handys ruckelt dann die Vorschau. Wird das Handy heiss oder ruckelt es, schalte es wieder aus.
:::

## Die Werkzeugleiste

| Werkzeug | Wofür |
|---|---|
| **Licht** | Schaltet die Taschenlampe ein. Hilft bei schummrigem Licht und matten Karten. |
| **Zoom** | Vergrössert das Bild. Praktisch, wenn das Handy weiter weg ist. |
| **Fokus fixieren** | Friert die Schärfe ein, ideal mit Stativ. Tippen stellt neu scharf. |
| **Bildschirm drehen** | Dreht die Anzeige um 180°. Für Handys, die umgekehrt über der Karte liegen. Siehe [Ausrichtung](#scan-bereich-und-ausrichtung). |
| **Eintippen** | Code von Hand eingeben, zum Beispiel bei zerkratzten Karten. |
| **Rückgängig** | Nimmt den letzten Scan zurück. |

## Dieselbe Karte mehrmals

Liegen mehrere gleiche Karten auf dem Stapel, zählt SortUp jede einzeln, sobald du die Karte **kurz wegnimmst** und die nächste hinlegst. Alternativ tippst du auf das Ergebnis: **Antippen = gleiche Karte nochmal (+1)**.

Ein falscher Scan? Tipp auf **Rückgängig**. In der Sitzung kannst du Mengen auch nachträglich ändern.

## Rückmeldung beim Zählen

Du musst nicht aufs Handy schauen, um zu merken, dass gezählt wurde:

- **Gezählt:** Der Rand leuchtet kurz breit in der Stapelfarbe auf ([[r]], [[y]] oder [[g]]), unten springt der Zähler («+1 · 108»). Das Ergebnis bleibt stehen, bis die nächste Karte kommt.
- **Auswahl nötig:** Der Rand pulsiert blau.
- **Nicht erkannt:** Der Kartenrahmen wird grau gestrichelt. Leg die Karte gerade hin oder geh etwas näher, sonst tipp den Code ein.
- **Prüfen:** Gelb heisst: genau hinschauen oder später prüfen.

Unter **Einstellungen › Scannen** kannst du zusätzlich einschalten (beides Standard: aus):

- **Ton beim Scannen:** kurzer Ton bei gezählt, Doppelton bei Auswahl, tiefer Ton bei nicht erkannt. Mit Kopfhörern auch an der Messe brauchbar.
- **Vibration pro Stapel:** 1× für [[r]], 2× für [[y]], 3× für [[g]]. Achtung: Die Vibration bewegt das Handy genau dann, wenn die nächste Karte gelesen wird.

## Scan-Bereich und Ausrichtung

Unter **Einstellungen › Scannen** stellst du den Scanner auf deinen Tisch ein:

- **Scan-Bereich:** Schmal, Normal oder Hoch. «Hoch» verzeiht ungenaues Hinlegen, ist aber etwas langsamer. Verschoben hast du ihn schnell im Scanner selbst, mit dem Finger.
- **Ganzes Bild scannen:** liest die ganze Karte statt nur den Zielbereich. Langsamer, aber nützlich bei ungewöhnlichen Karten.
- **Ausrichtung im Scanner:** Liegt das Handy flach und die Oberkante zeigt zu dir, stellst du den Scanner **auf den Kopf**, damit du ihn von deinem Platz aus lesen kannst. Am schnellsten geht das mit dem Knopf **Bildschirm drehen** in der Werkzeugleiste, dauerhaft in den Einstellungen. Mit **Automatisch** dreht er sich selbst, sobald die Kartenschrift aus Sicht des Handys auf dem Kopf steht.
- **Direkt im Scanner starten:** Die App öffnet sofort die Kamera statt der Startseite. Ideal für grosse Mengen.

## Tempo-Optionen

Für Profis gibt es zwei Schalter unter **Einstellungen › Scannen › Tempo** (Standard: aus):

- **Schnell-Bestätigung:** Eine saubere Lesung reicht statt zwei gleicher. Spart etwa ein Bild pro Karte. Risiko: Ein einzelner Lesefehler zählt die falsche Karte.
- **Schnelles Neuzählen:** Dieselbe Karte zählt wieder, sobald das Bild kurz leer ist. Hilft bei Stapeln gleicher Karten. Risiko: Doppelzählung, wenn die Karte liegen bleibt und kurz unscharf wird.

:::say warn "Wenn das Handy warm wird"
Dauerscannen fordert die Kamera. Wird das Handy heiss, spart der Scanner Energie und wird etwas langsamer. Schliess ihn dann für 2 bis 3 Minuten, danach geht's wieder mit vollem Tempo.
:::

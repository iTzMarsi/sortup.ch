---
title: Scannen
nav: Scannen
icon: tempo
mood: excited
mood2: wink
card: Karte drunter, Stapel ablesen. Dauerscan, Werkzeuge, Tempo und Tricks.
desc: So scannst du mit SortUp: Dauerscan ohne Antippen, Set-Code und Pokémon-Nummer, Licht, Zoom, Fokus, Code eintippen, Rückgängig, Rückmeldung per Rahmen, Ton oder Vibration und Scan-Bereich.
lead: Du hältst das Handy über die Karte, ich lese den Code und zeige dir den Stapel. Kein Antippen, kein Auslöser.
moods: wink, happy, thinking, excited, wow, sleepy, thinking, excited
---

**Auf einen Blick**

- Handy flach über die Karte, Code ins leuchtende Feld, fertig. Gezählt wird von selbst.
- Gleiche Karte nochmal: kurz wegnehmen und wieder hinlegen oder auf **+1** neben dem Ergebnis tippen.
- Falsch gezählt? **Rückgängig** in der Werkzeugleiste.

## Der Scanner auf einen Blick

Du öffnest den Scanner über **Scannen** auf der Startseite oder den runden Knopf unten in der Mitte.

:::screen scanner "Scanner mit Ergebnis «Einzeln»"
- .sc-top .pill.grow | **Aktive Sitzung** und Spiel. Tipp aufs Spiel, um zwischen Yu-Gi-Oh! und Pokémon zu wechseln.
- .sc-top .pill:last-child | **Tempo** in Karten pro Minute.
- .counts | **Zähler** der drei Stapel in dieser Sitzung.
- .visier | **Zielbereich.** Hier muss der Code liegen. Mit dem Finger schiebst du ihn hoch oder runter.
- c:.tools | **Werkzeuge:** Licht, Zoom, Fokus fixieren, Bildschirm drehen, Code eintippen, Rückgängig.
- .loot .tier | **Ergebnis:** Stapel, Code, Name, Preis und Rarität. Der Rand leuchtet in der Stapelfarbe.
:::

## So hältst du das Handy

- Halte das Handy **flach über die Karte**, so dass sie den Rahmen gut ausfüllt. Zu nah wird's unscharf.
- Yu-Gi-Oh!: Der **Code muss im leuchtenden Feld** liegen, rechts unter dem Bild.
- Pokémon: Leg die **ganze Karte in den Rahmen**. Was ein paar Millimeter übersteht, wird trotzdem gelesen. Text von Nachbarkarten, etwa im Ordner, liest der Scanner nicht mit.
- Ist die Karte erkannt, zeigt der Scanner das Ergebnis und zählt sie. Karte weg, nächste hin.

:::say tip "Mein Trick für grosse Kisten"
Leg das Handy auf ein Stativ oder einen Bücherstapel und schieb die Karten nur noch darunter durch. Steht der Bildschirm dabei für dich auf dem Kopf, tipp einmal auf **Bildschirm drehen**. Mit **Fokus fixieren** geht es noch schneller.
:::

## Was SortUp liest

### Yu-Gi-Oh!

SortUp liest den **Set-Code**. Die Sprache spielt keine Rolle: `LOB-DE001`, `LOB-EN001` und `LOB-G001` landen beim selben Eintrag. Das **G** ist das Sprachkürzel, das ganz frühe deutsche Drucke statt DE tragen. Codes ganz ohne Sprachkürzel wie `LOB001` funktionieren auch. In der CSV steht die gelesene Sprache trotzdem in einer eigenen Spalte.

Dunkle Karten (Xyz, Link, Fallen) liest SortUp ein zweites Mal mit mehr Kontrast und hell auf dunkel, wenn es nach einer halben Sekunde noch keinen Code gefunden hat. Das Ergebnis erscheint als schmale Leiste unten, damit die Karte sichtbar bleibt.

### Pokémon

SortUp liest die **Nummer unten links**, zum Beispiel `SVI EN 081/198`, bei japanischen Karten `SV2a 201/165` (experimenteller Modus, Einstellungen › Spiele). Ältere Karten ohne lesbaren Set-Code erkennt die App über Name, KP und Attacke. Dafür muss die **ganze Karte in den Rahmen**.

Passen mehrere Karten und liegen sie in verschiedenen Stapeln, erscheint unten eine **Auswahl** mit Nummer, Set und Hinweisen wie «Full Art» oder «Reverse». Liest der Scanner die Nummer doch noch, wählt er selbst. Tippst du auf **Später prüfen**, wird die Karte als «prüfen» markiert, mit der günstigsten Möglichkeit als vorläufigem Wert. Leg sie auf [[g]]. Liest der Scanner die Karte danach eindeutig, ersetzt er den Eintrag, bis du die Karte wegnimmst.

:::say info
**Pokémon in 4K scannen** (Einstellungen › Spiele, Standard: aus) liest kleine Nummern alter Karten schärfer. Es braucht mehr Akku. Wird das Handy heiss oder ruckelt die Vorschau, schalte es wieder aus.
:::

## Die Werkzeugleiste

| Werkzeug | Wofür |
|---|---|
| **Licht** | Taschenlampe, bei schummrigem Licht oder matten Karten |
| **Zoom** | Vergrössert das Bild, wenn das Handy weiter weg ist |
| **Fokus fixieren** | Friert die Schärfe ein, ideal mit Stativ. Tippen stellt neu scharf. |
| **Bildschirm drehen** | Dreht die Anzeige um 180°, wenn das Handy umgekehrt über der Karte liegt |
| **Eintippen** | Code von Hand eingeben, etwa bei zerkratzten Karten |
| **Rückgängig** | Nimmt den letzten Scan zurück |

## Dieselbe Karte mehrmals

Liegen mehrere gleiche Karten vor dir, nimm die Karte **kurz weg** und leg die nächste hin. Im Ordner, wo das Bild nie ganz leer wird, zählt dieselbe Karte wieder, sobald sie rund **3 Sekunden** nicht mehr im Bild war. Oder tipp auf **+1** neben dem Ergebnis. Mengen kannst du auch später in der Sitzung ändern.

Tippst du auf das **Ergebnis selbst**, öffnen sich die Karteninfos: wie der Preis zustande kommt, andere Raritäten zum Umstellen und **Auf Cardmarket ansehen**. Gezählt wird dabei nichts.

## Rückmeldung beim Zählen

- **Gezählt:** Der Rand leuchtet kurz in der Stapelfarbe auf, unten springt der Zähler.
- **Auswahl nötig:** Der Rand pulsiert blau.
- **Nicht erkannt:** Der Kartenrahmen wird grau gestrichelt. Leg die Karte gerade hin, geh etwas näher oder tipp den Code ein.
- **Prüfen:** Ein grauer Rahmen heisst: Auswahl offen oder Preis fehlt. Leg die Karte auf [[g]].
- **Genau hinschauen:** Ein goldener Rahmen heisst: Eine andere Fassung könnte mehr wert sein.

Zusätzlich gibt es unter **Einstellungen › Scannen** (Standard: aus):

- **Ton beim Scannen**, mit Kopfhörern auch an der Messe brauchbar.
- **Vibration pro Stapel:** 1× für [[r]], 2× für [[y]], 3× für [[g]]. Die Vibration bewegt das Handy aber genau dann, wenn die nächste Karte gelesen wird.

## Scan-Bereich und Ausrichtung

Unter **Einstellungen › Scannen**:

- **Scan-Bereich:** Schmal, Normal oder Hoch. «Hoch» verzeiht ungenaues Hinlegen, ist aber etwas langsamer. Im Scanner selbst verschiebst du den Bereich mit dem Finger.
- **Ganzes Bild scannen:** liest das ganze Kamerabild statt nur den Zielbereich (Yu-Gi-Oh!: das Band, Pokémon: den Rahmen). Langsamer, aber hilfreich bei ungewöhnlichen Karten.
- **Ausrichtung im Scanner:** Zeigt die Oberkante des Handys zu dir, stell den Scanner **auf den Kopf**. Schnell geht das mit **Bildschirm drehen**, dauerhaft hier. **Automatisch** dreht er sich selbst.
- **Direkt im Scanner starten:** Die App öffnet sofort die Kamera.

## Tempo-Optionen

Zwei Schalter für Profis unter **Einstellungen › Scannen › Tempo** (Standard: aus):

- **Schnell-Bestätigung:** Eine saubere Lesung reicht. Schneller, aber ein Lesefehler kann die falsche Karte zählen.
- **Schnelles Neuzählen:** Dieselbe Karte zählt wieder, sobald das Bild kurz leer ist. Praktisch bei vielen gleichen Karten, kann aber doppelt zählen.

:::say warn "Wenn das Handy warm wird"
Wird das Handy heiss, wird der Scanner etwas langsamer. Schliess ihn für 2 bis 3 Minuten, danach geht's mit vollem Tempo weiter.
:::

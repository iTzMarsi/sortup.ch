---
title: Sitzungen & Export
nav: Sitzungen & Export
icon: ordner
mood: happy
mood2: wink
card: Jede Kiste ihre eigene Sitzung. Zielmenge, Suche und CSV-Export.
desc: Sitzungen in SortUp: Kisten, Pack-Openings und Ankäufe getrennt erfassen, Zielmenge mit Hochrechnung, Einträge bearbeiten, verschieben, suchen und als CSV für Excel oder Google Sheets exportieren.
lead: Jede Kiste, jedes Pack und jeder Ankauf bekommt eine eigene Sitzung mit Zähler und Wert. So bleibt alles sauber getrennt.
moods: happy, excited, thinking, happy, thinking, excited
---

**Auf einen Blick**

- Eine Sitzung ist ein Ordner für eine Runde Scannen. Gescannt wird immer in die **aktive Sitzung**.
- Gratis hast du {{free_sessions}} Sitzungen, ab [[pro]] unbegrenzt viele.
- Export als CSV oder Text gibt es ab [[pro]].

## Was ist eine Sitzung?

Eine Sitzung ist ein Ordner, zum Beispiel «Kiste 3», «Binder alt» oder «Display #4». Jeder Scan landet in der **aktiven Sitzung**. Es gibt drei Arten:

| Art | Wofür | Extra |
|---|---|---|
| **Sortieren** | Kisten, Binder, Sammlungen | Anzahl und Wert pro Stapel |
| **Pack-Opening** | Packs, Displays, Tins | Bezahlt, Gewinn, Ø pro Pack ([mehr](../packs/)) |
| **Ankauf** | Sammlungen bewerten und kaufen | Angebot ([mehr](../buying/)) [[biz]] |

:::screen sessions "Sitzungsliste mit Filter nach Art"
- .segs | Nach Art filtern.
- .ses.active | Die **aktive Sitzung**. Hierhin zählt der Scanner gerade.
- l:.ses:nth-of-type(4) .v | Pack-Openings zeigen den Gewinn, Ankäufe das Angebot.
- c:.newbtn | **Neue Sitzung** anlegen.
:::

## Neue Sitzung anlegen

1. Unten auf **Sitzungen**, dann **Neue Sitzung**.
2. Name eingeben, zum Beispiel «Kiste 3».
3. Art wählen: Sortieren, Pack-Opening oder Ankauf.
4. Optional eine **Zielmenge** setzen, etwa die geschätzte Anzahl Karten in der Kiste.

Die neue Sitzung ist sofort aktiv. Zu einer älteren wechselst du mit **Hier weiterscannen**.

## Die Sitzung im Detail

:::screen session "Eine Sitzung mit Zielmenge und Einträgen"
- .piles3 | Anzahl und Wert pro Stapel.
- c:.ttl .chips | **Karten pro Minute**, dein aktuelles Tempo.
- .goalbar | **Zielmenge** mit Hochrechnung, wie lange es noch dauert.
- .tag-v | **Varianten:** Unter diesem Code gibt es mehrere Raritäten. Antippen und die echte wählen.
- .tag-w | **Genau hinschauen:** Ein anderer Druck ist deutlich mehr wert.
- .tag-g | **Preis fehlt:** liegt auf «prüfen» (physisch auf Einzeln), bitte von Hand nachschauen. «Prüfen» hat oben einen eigenen Filter mit Anzahl und Wert.
- .btns2 .p | **Hier weiterscannen** macht diese Sitzung aktiv und öffnet den Scanner.
:::

## Einträge bearbeiten

Gleiche Karten stehen in einer Zeile, mit Menge (×3).

- **Antippen:** Menge und Details, hier wählst du auch Rarität oder Variante. Menge 0 löscht die Zeile.
- **Lange drücken:** mehrere Karten auswählen, dann löschen oder **in eine andere Sitzung verschieben**.
- **Zweimal nach links wischen:** Die erste Wischgeste fragt nach, die zweite löscht. Bei mehreren gleichen Karten nimmt sie eine weg.

Sortieren kannst du nach **Neueste**, **Teuerste**, **Günstigste**, **Name** oder **Rarität**.

:::say tip
In die falsche Sitzung gescannt? Lange auf die erste Karte drücken, die anderen antippen, **Verschieben nach …** wählen.
:::

## Suche über alle Sitzungen

Die **Suche** in der unteren Leiste findet Karten nach Name oder Set-Code in allen Sitzungen und zeigt, wo sie liegen und was sie wert sind.

:::screen search "Suche über alle Sitzungen"
- .sfield | Name oder Set-Code eintippen.
- c:.hits | Treffer, Anzahl Sitzungen und Gesamtwert.
- .tag-s | In welcher Sitzung die Karte liegt.
:::

## Export für Excel und Google Sheets

[[pro]] In jeder Sitzung:

- **CSV exportieren:** eine Datei für Excel oder Google Sheets mit Set-Code, Name, Rarität, gelesener Sprache, Stapel, «prüfen», Menge und Preis.
- **Preis-Details exportieren (CSV)** im Menü: pro Karte die Cardmarket-Werte (günstigstes Angebot, Schnitt 1, 7 und 30 Tage, Trend) und den US-Preis. Praktisch, um Preise selbst nachzurechnen.
- **Zusammenfassung teilen:** ein kurzer Text mit Anzahl und Wert pro Stapel, etwa für WhatsApp oder Mail.

:::say pro
Ideal, um Karten [[g]] auf Cardmarket, Ricardo oder in deinem Shop einzustellen: In Excel nach der Spalte «Stapel» filtern.
:::

---
title: Sitzungen & Export
nav: Sitzungen & Export
icon: ordner
mood: happy
mood2: wink
card: Jede Kiste ihre eigene Sitzung. Verlauf, Zielmenge, Suche und CSV-Export.
desc: Sitzungen in SortUp: Kisten, Pack-Openings und Ankäufe getrennt erfassen, Zielmenge mit Hochrechnung, Karten pro Minute, Einträge bearbeiten, verschieben, suchen und als CSV exportieren.
lead: Jede Kiste, jedes Pack, jeder Ankauf bekommt eine eigene Sitzung mit Zähler, Wert und Verlauf. So bleibt alles sauber getrennt.
moods: happy, excited, thinking, happy, thinking, excited
---

## Was ist eine Sitzung?

Eine Sitzung ist ein Ordner für eine Runde Scannen: «Kiste 3», «Binder alt» oder «Booster-Display #4». Jeder Scan landet in der **aktiven Sitzung**. Es gibt drei Arten:

| Art | Wofür | Extra |
|---|---|---|
| **Sortieren** | Kisten, Binder, Sammlungen | Zähler und Wert pro Stapel |
| **Pack-Opening** | Booster, Displays, Tins | Bezahlt, Gewinn, Ø pro Pack ([mehr](../packs/)) |
| **Ankauf** | Sammlungen bewerten und kaufen | Angebot in Sekunden ([mehr](../buying/)) [[biz]] |

:::screen sessions "Sitzungsliste mit Filter nach Art"
- .segs | Nach Art filtern: alle, Sortieren, Pack-Opening oder Ankauf.
- .ses.active | Die **aktive Sitzung**. Hierhin zählt der Scanner gerade.
- l:.ses:nth-of-type(4) .v | Pack-Openings zeigen den Gewinn, Ankäufe das Angebot.
- c:.newbtn | **Neue Sitzung** anlegen: Name, Art und optional eine Zielmenge.
:::

## Neue Sitzung anlegen

1. Unten auf **Sitzungen**, dann **Neue Sitzung**.
2. Name eingeben, zum Beispiel «Kiste 3».
3. Art wählen: Sortieren, Pack-Opening oder Ankauf.
4. Optional eine **Zielmenge** setzen, etwa die geschätzte Anzahl Karten in der Kiste.

Die neue Sitzung wird sofort aktiv. Zu einer älteren wechselst du in der Sitzung mit **Hier weiterscannen**.

:::say info "Gratis: 2 Sitzungen"
Im Gratis-Plan hast du **2 Sitzungen** gleichzeitig, zum Beispiel eine Kiste und ein Pack-Opening. Unbegrenzt viele Sitzungen mit Verlauf gibt es ab Pro. Siehe [Stufen & Abos](../plans/).
:::

## Die Sitzung im Detail

:::screen session "Eine Sitzung mit Zielmenge und Einträgen"
- .piles3 | Anzahl und Wert pro Stapel.
- c:.ttl .chips | **Karten pro Minute**, der Median der letzten 20 Scans. Pausen über 10 Minuten zählen nicht.
- .goalbar | **Zielmenge** mit Hochrechnung, wie lange es noch dauert.
- .tag-v | **Varianten:** Unter diesem Code gibt es mehrere Raritäten. Antippen und die echte wählen.
- .tag-w | **Genau hinschauen:** Ein anderer Druck ist deutlich mehr wert.
- .tag-g | **Preis fehlt:** grau im Bulk, bitte von Hand prüfen.
- .btns2 .p | **Hier weiterscannen** macht diese Sitzung aktiv und öffnet den Scanner.
:::

## Einträge bearbeiten

Gleiche Karten werden in einer Zeile zusammengefasst, mit Menge (×3). Die Bedienung:

- **Antippen:** Menge und Details. Hier wählst du auch die Rarität oder Variante. Menge 0 löscht die Zeile.
- **Lange drücken:** Auswahl starten. Dann mehrere Karten auf einmal löschen oder **in eine andere Sitzung verschieben**.
- **Zweimal nach links wischen:** Eintrag löschen.

Sortieren kannst du nach **Neueste zuerst**, **Teuerste zuerst**, **Günstigste zuerst** oder **Name A–Z**.

:::say tip
Beim Sortieren aus Versehen in die falsche Sitzung gescannt? Lange auf die erste Karte drücken, die anderen antippen, **Verschieben nach …** wählen. Fertig.
:::

## Suche über alle Sitzungen

«Wo war nochmal der Drache?» Die **Suche** in der unteren Leiste durchsucht alle deine Sitzungen nach Name oder Set-Code. Du siehst, in welcher Sitzung die Karte liegt und wie viel sie wert ist.

:::screen search "Suche über alle Sitzungen"
- .sfield | Name oder Set-Code eintippen, mindestens zwei Zeichen.
- c:.hits | Treffer, Anzahl Sitzungen und Gesamtwert.
- .tag-s | In welcher Sitzung die Karte liegt.
:::

Es werden die ersten 200 Treffer angezeigt, die teuersten zuerst. Suche genauer, wenn du weniger willst.

## Export für Excel und Google Sheets

[[pro]] In jeder Sitzung findest du zwei Wege, die Daten weiterzugeben:

- **CSV exportieren:** eine Datei für Excel oder Google Sheets (Semikolon-getrennt, UTF-8). Spalten unter anderem: Set-Code, Name, Rarität, Stapel, Menge, Preis, Total und ob gescannt oder von Hand eingegeben.
- **Zusammenfassung teilen:** ein kurzer Text mit Anzahl und Wert pro Stapel, zum Beispiel für WhatsApp oder Mail.

:::say pro
Der Export ist ideal, um grüne Karten auf Cardmarket, Ricardo oder in deinem Shop einzustellen. Filtere in Excel einfach nach der Spalte «Stapel».
:::

---
title: Stapel & Preise
nav: Stapel & Preise
icon: kartenfaecher
mood: thinking
mood2: happy
card: Bulk, Lot, Einzeln – wie SortUp bewertet, Rarity-Tap, Währungen und Preis-Updates.
desc: Wie SortUp Sammelkarten bewertet: Stapel Bulk, Lot und Einzeln, Stapel-Grenzen, Preisformel aus Cardmarket-Daten, Rarity-Tap, «Genau hinschauen», CHF/EUR/USD und Preis-Updates.
lead: Drei Stapel, eine Regel: Es zählt nur der Marktpreis. Hier erkläre ich, woher die Preise kommen, wie du die Grenzen anpasst und was du bei seltenen Drucken beachten solltest.
moods: happy, thinking, idle, wow, thinking, sad, happy, sleepy, excited
---

## Die drei Stapel

| Stapel | Farbe | Standard-Grenze | Was du damit machst |
|---|---|---|---|
| [[r]] | Rot | unter CHF 0.30 | Ab in die Bulk-Kiste, nur als grosses Lot verkäuflich |
| [[y]] | Gelb | CHF 0.30 bis 0.99 | Im Lot oder als Playset verkaufen |
| [[g]] | Grün | ab CHF 1.00 | Einzeln listen oder in den Binder |
| [[u]] | Grau | kein Preis bekannt | Landet im Bulk, aber markiert: bitte von Hand nachschauen |

Der Stapel richtet sich **nur nach dem Marktpreis**, nicht nach der Rarität. Eine teure Secret Rare landet automatisch auf [[g]], weil ihr Preis es sagt. Eine alte Secret Rare mit tiefem Wiederverkaufswert landet auf [[r]] oder [[y]], und das ist ebenfalls korrekt.

## Grenzen anpassen

Unter **Einstellungen › Stapel-Grenzen** legst du fest, ab wann eine Karte rot und ab wann sie grün ist. Alles dazwischen ist gelb.

:::screen settings "Einstellungen: Stapel-Grenzen, Währung und Scan-Optionen"
- .srow.lim | **Rot (Bulk) unter** diesem Wert. Standard CHF 0.30.
- .srow.lim2 | **Grün (Einzeln) ab** diesem Wert. Standard CHF 1.00.
- .srow.cur | **Währung:** CHF, EUR oder USD. Beim Wechsel rechnet SortUp die Grenzen um.
- .srow.rar | **Rarität abfragen:** Rarity-Tap ein- oder ausschalten.
- .srow.vib | **Vibration pro Stapel:** 1×, 2× oder 3× brummen.
- .srow.area | **Scan-Bereich:** schmal, normal oder hoch.
:::

:::say tip
Händler setzen die grüne Grenze oft höher, zum Beispiel auf CHF 2.00, weil sich das Einzellisten erst dann lohnt. Für die eigene Sammlung passt der Standard meistens gut.
:::

## Woher die Preise kommen

SortUp bewertet **eher vorsichtig**. Für die Frage «Bulk, Lot oder Einzeln?» reicht das locker. Den genauen Verkaufspreis einer grünen Karte schaust du am besten nochmal nach.

- **Pokémon:** öffentliche Cardmarket-Preisliste, pro Druck. Preis = (Durchschnitt der Verkäufe der letzten 7 Tage + günstigstes Angebot) ÷ 2.
- **Yu-Gi-Oh!:** dieselbe Formel aus der Cardmarket-Preisliste, für die günstigste Fassung der Karte. Höhere Raritäten unter demselben Set-Code bekommen den Preis ihrer Rarität aus den Kartendaten von YGOPRODeck, falls dieser höher ist.
- **Ohne Preis:** Findet die App keinen Preis, landet die Karte grau markiert im Bulk.

Die genaue Quelle siehst du in der App unter **Einstellungen › Wie funktioniert die Bewertung?**.

## Rarity-Tap

Manche Set-Codes gibt es in mehreren Raritäten mit sehr unterschiedlichem Preis, zum Beispiel Common, Ultra Rare und Starlight Rare. Dann frage ich kurz nach, welche vor dir liegt.

:::screen rarity "Rarity-Tap: Mehrere Raritäten unter einem Code"
- .sheet .sh-t | SortUp fragt nur, wenn die Preise **mehr als CHF 2.00** auseinanderliegen.
- .sheet .opt.hot | Tipp auf die Rarität, die du in der Hand hältst. Gezählt wird ihr Preis.
- .sheet .opt.holo | Seltene Fassungen erkennst du an Prägung, Folie und dem Rarity-Symbol.
- c:.sheet .skip | **Ohne Auswahl weiter:** Dann zählt die günstigste. Du kannst das in der Sitzung später korrigieren.
:::

Bei **Pokémon** zählt ohne Auswahl nicht still die günstigste: Die Karte wird als **prüfen** markiert, damit du sie in der Sitzung nachschauen kannst. Mehr dazu unter [Scannen](../scanner/#pokemon-beta).

Ohne Rarity-Tap zählt immer die **günstigste** Rarität. So landen seltene Karten nie aus Versehen auf [[g]]. Willst du schneller sein und prüfst die seltenen Karten lieber am Schluss, schalte **Rarität abfragen** aus und korrigiere in der Sitzung: Eintrag antippen, echte Rarität wählen.

## «Genau hinschauen»

Manchmal ist ein anderer Druck derselben Karte viel mehr wert als der eingestufte Preis: ein altes Set, eine 1st Edition oder eine andere Rarität. Dann markiert SortUp die Karte mit **GENAU HINSCHAUEN** und zeigt, bis wie viel andere Drucke wert sind. Prüfe dann Set, Edition, Rarität und Zustand.

Ab welcher Preisspanne gewarnt wird, stellst du in den Einstellungen ein (Standard: CHF 10.00).

## Sonderfälle

- **Japanische Karten und Spezialdrucke** werden korrekt bewertet, sofern sie in der Datenbank stehen. Sonst grau, «Preis fehlt».
- **Reverse-Holo-Pokémon** erkennt SortUp nicht separat. Die App zeigt den Standardpreis, Reverse-Holo-Versionen haben oft einen anderen Marktwert. Bitte von Hand prüfen.
- **Zustand** (Near Mint, Played …) kann die App nicht sehen. Die Preise gelten für gut erhaltene Karten.

## Währung und Wechselkurse

SortUp rechnet in **CHF** (Standard), **EUR** oder **USD**. Die Kurse kommen von der Europäischen Zentralbank und werden etwa alle 6 Stunden aktualisiert. Offline gilt der letzte bekannte Kurs.

## Kartendaten und Aktualisierung

| Daten | Umfang | Quelle |
|---|---|---|
| Yu-Gi-Oh!-Karten, Set-Codes und Preise | ca. 20 MB | YGOPRODeck, Cardmarket-Preisliste |
| Pokémon-Katalog | liegt der App bei | TCGdex |
| Pokémon-Preise | wird geladen | Cardmarket-Preisliste |
| Wechselkurse | klein | Europäische Zentralbank |

Wie oft die App nachschaut, stellst du unter **Einstellungen › Kartendaten › Automatisch aktualisieren** ein:

- **Bei jedem Start** (Standard): Beim Öffnen prüft SortUp, höchstens alle 30 Minuten, ob es neue Preise gibt, und lädt nur dann.
- **Täglich** oder **Wöchentlich:** neu laden, sobald die Daten älter als 24 Stunden bzw. 7 Tage sind.
- **Nur manuell:** nur, wenn du selbst auf **Aktualisieren** tippst.

Ohne Internet gilt einfach der letzte Stand, und beim nächsten Öffnen mit Verbindung holt die App nach.

## Neu bewerten

Gespeichert wird der Preis **vom Zeitpunkt des Scans**. Willst du eine ältere Sitzung mit heutigen Preisen sehen, tippe in der Sitzung auf **Neu bewerten (heutige Preise)**. Karten, die heute in einen anderen Stapel gehören würden, bleiben, wo sie sind, und werden markiert. So kannst du sie gezielt umsortieren.

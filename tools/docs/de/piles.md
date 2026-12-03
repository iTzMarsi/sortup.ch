---
title: Stapel & Preise
nav: Stapel & Preise
icon: kartenfaecher
mood: thinking
mood2: happy
card: Bulk, Lot, Einzeln: wie SortUp bewertet, Rarity-Tap, Währungen und Preis-Updates.
desc: Wie SortUp Sammelkarten bewertet: Stapel Bulk, Lot und Einzeln, Stapel-Grenzen, Preise aus öffentlichen Cardmarket-Daten, Rarity-Tap, «Genau hinschauen», CHF, EUR, USD und Preis-Updates.
lead: Drei Stapel, eine Regel: Es zählt der Marktpreis. Hier steht, woher die Preise kommen, wie du die Grenzen anpasst und worauf du bei seltenen Drucken achtest.
moods: happy, thinking, idle, wow, thinking, sad, happy, sleepy, excited
---

**Auf einen Blick**

- Der Stapel richtet sich nur nach dem Marktpreis, nicht nach der Rarität.
- SortUp bewertet eher vorsichtig. Den genauen Verkaufspreis einer Karte [[g]] schaust du besser nochmal nach.
- **GENAU HINSCHAUEN** heisst: Eine andere Fassung der Karte könnte deutlich mehr wert sein.

## Die drei Stapel

| Stapel | Standard-Grenze | Was du damit machst |
|---|---|---|
| [[r]] | unter CHF {{red_below}} | Ab in die Bulk-Kiste, verkäuflich nur als grosses Lot |
| [[y]] | CHF {{red_below}} bis {{lot_to}} | Im Lot oder als Playset verkaufen |
| [[g]] | ab CHF {{green_from}} | Einzeln listen oder in den Binder |
| [[u]] | kein Preis bekannt | Liegt im Bulk, aber markiert: bitte von Hand nachschauen |

Eine teure Secret Rare landet auf [[g]], weil ihr Preis es sagt. Eine alte Secret Rare mit tiefem Wiederverkaufswert landet auf [[r]] oder [[y]], und auch das stimmt.

## Grenzen anpassen

Unter **Einstellungen › Stapel-Grenzen** legst du fest, ab wann eine Karte im [[r]] und ab wann sie auf [[g]] liegt. Alles dazwischen ist [[y]]. Wechselst du die Währung, rechnet SortUp die Grenzen um.

:::screen settings "Einstellungen: Stapel-Grenzen, Währung und Scan-Optionen"
- .srow.lim | **Bulk unter** diesem Wert.
- .srow.lim2 | **Einzeln ab** diesem Wert.
- .srow.cur | **Währung:** CHF, EUR oder USD.
- .srow.rar | **Rarität abfragen:** Rarity-Tap ein oder aus.
- .srow.vib | **Vibration pro Stapel.**
- .srow.area | **Scan-Bereich:** schmal, normal oder hoch.
:::

:::say tip
Händler setzen die Grenze für [[g]] oft höher, zum Beispiel auf CHF 2.00, weil sich das Einzellisten erst dann lohnt.
:::

## Woher die Preise kommen

SortUp nutzt ausschliesslich öffentliche Daten. Der Preis ist ein **Durchschnitt aus aktuellen Verkäufen und Angeboten** auf Cardmarket.

- **Pokémon:** Preis pro Druck.
- **Yu-Gi-Oh!:** Preis der günstigsten Fassung der Karte. Höhere Raritäten unter demselben Set-Code bekommen einen höheren Preis, wenn die Kartendaten von YGOPRODeck einen kennen.
- **Ohne Preis:** Die Karte liegt grau markiert im Bulk.

## Rarity-Tap

Manche Set-Codes gibt es in mehreren Raritäten mit sehr unterschiedlichem Preis. Liegen die Preise mehr als CHF {{rarity_diff}} auseinander, frage ich kurz nach, welche vor dir liegt.

:::screen rarity "Rarity-Tap: Mehrere Raritäten unter einem Code"
- .sheet .sh-t | SortUp fragt nur, wenn der Unterschied gross genug ist.
- .sheet .opt.hot | Tipp auf die Rarität, die du in der Hand hältst. Gezählt wird ihr Preis.
- .sheet .opt.holo | Seltene Fassungen erkennst du an Prägung, Folie und Rarity-Symbol.
- c:.sheet .skip | **Ohne Auswahl weiter:** siehe unten.
:::

Was ohne Auswahl passiert:

- **Yu-Gi-Oh!:** Es zählt die günstigste Rarität. So landet nie eine Karte aus Versehen zu teuer auf [[g]].
- **Pokémon:** Die Karte wird als **prüfen** markiert, vorläufig mit dem günstigsten Preis. In der Sitzung wählst du dann die richtige.

Lieber schneller? Schalte **Rarität abfragen** aus und korrigiere am Schluss in der Sitzung: Eintrag antippen, echte Rarität wählen.

## «Genau hinschauen»

Ist ein anderer Druck derselben Karte deutlich mehr wert, etwa ein altes Set, eine 1st Edition oder eine andere Rarität, markiert SortUp die Karte mit **GENAU HINSCHAUEN** und zeigt, bis wie viel sie wert sein könnte. Prüfe dann Set, Edition, Rarität und Zustand. Ab welcher Spanne gewarnt wird, stellst du in den Einstellungen ein (Standard: CHF {{warn_span}}).

## Sonderfälle

- **Japanische Karten und Spezialdrucke** werden bewertet, sofern sie in den Kartendaten stehen. Sonst grau, «Preis fehlt».
- **Reverse Holo, 1st Edition und ähnliche Varianten** sieht die Kamera nicht. Es zählt der Standardpreis. Wäre die Variante [[g]] wert, warnt der Scanner. In der Sitzung wählst du die Variante von Hand.
- **Zustand** (Near Mint, Played …) sieht die App nicht. Die Preise gelten für gut erhaltene Karten.

## Währung und Wechselkurse

SortUp rechnet in **CHF** (Standard), **EUR** oder **USD**, mit Kursen der Europäischen Zentralbank. Offline gilt der letzte bekannte Kurs.

## Kartendaten und Aktualisierung

| Daten | Quelle |
|---|---|
| Yu-Gi-Oh!-Karten und Set-Codes | YGOPRODeck |
| Pokémon-Karten | TCGdex |
| Preise | öffentliche Cardmarket-Daten |
| Wechselkurse | Europäische Zentralbank |

Unter **Einstellungen › Kartendaten › Automatisch aktualisieren** wählst du, wann SortUp neue Preise holt: **bei jedem Start** (Standard), **täglich**, **wöchentlich** oder **nur manuell**. Ohne Internet gilt der letzte Stand.

## Neu bewerten

Gespeichert wird der Preis **vom Zeitpunkt des Scans**. Mit **Neu bewerten (heutige Preise)** in der Sitzung siehst du eine ältere Sitzung zu heutigen Preisen. Karten, die heute in einen anderen Stapel gehören, bleiben liegen und werden markiert. So sortierst du gezielt um.

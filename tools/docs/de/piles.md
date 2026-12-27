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
- **Prüfen** heisst: Die Karte kommt auf [[g]], weil du den Stapel ohnehin Karte für Karte durchschaust. Sie zählt aber zu keinem Stapel.

## Die drei Stapel

| Stapel | Standard-Grenze | Was du damit machst |
|---|---|---|
| [[r]] | unter CHF {{red_below}} | Ab in die Bulk-Kiste, verkäuflich nur als grosses Lot |
| [[y]] | CHF {{red_below}} bis {{lot_to}} | Im Lot oder als Playset verkaufen |
| [[g]] | ab CHF {{green_from}} | Einzeln listen oder in den Binder |
| [[u]] | Auswahl offen oder kein Preis bekannt | Auf [[g]] legen und dort von Hand nachschauen. Eigene Anzahl, zählt zu keinem Stapel |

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

SortUp nutzt ausschliesslich öffentliche Daten. Der Preis ist der **Schnitt der Verkäufe der letzten 7 Tage** auf Cardmarket, für eine Karte in gutem Zustand. Ein kurzer Preissprung zählt nicht: Liegt die Woche mehr als dreimal über dem 30-Tage-Schnitt, gilt der 30-Tage-Schnitt. Gibt es gar keine Verkäufe, nimmt SortUp das günstigste Angebot und schreibt «Preis unsicher» dazu.

Im Scanner steht zum Beispiel **≈ CHF 0.45 · ab 0.03**: vorne der Preis, nach dem sortiert wird, dahinter das günstigste Angebot.

- **Pokémon:** Preis pro Druck. Reverse Holo und reine Holo-Drucke haben ihren eigenen Preis.
- **Yu-Gi-Oh!:** Die öffentlichen Daten kennen nur die Karte, nicht den Druck. Der Cardmarket-Preis der günstigsten Fassung gilt deshalb nur für den günstigsten Druck. Teurere Drucke wie Gold, Starlight oder Secret Rare bewertet SortUp über den US-Preis genau dieses Drucks, umgerechnet und vorsichtig abgeschlagen. Bei Starlight, Quarter Century, Grand Master und Extended Art fehlt dieser Preis oft. Dann rät SortUp nicht, sondern markiert die Karte als **prüfen**. Könnte unter demselben Code auch so eine Fassung liegen, steht zum Beispiel «Auch als Starlight möglich» dabei. Umstellen kannst du sie in den Karteninfos.
- **Ohne Preis:** Die Karte wird als **prüfen** markiert und kommt auf [[g]].

## Rarity-Tap

Manche Set-Codes gibt es in mehreren Raritäten mit sehr unterschiedlichem Preis. Liegen die Preise mehr als CHF {{rarity_diff}} auseinander, frage ich kurz nach, welche vor dir liegt.

:::screen rarity "Rarity-Tap: Mehrere Raritäten unter einem Code"
- .sheet .sh-t | SortUp fragt nur, wenn der Unterschied gross genug ist.
- .sheet .opt.hot | Tipp auf die Rarität, die du in der Hand hältst. Gezählt wird ihr Preis.
- .sheet .opt.holo | Seltene Fassungen erkennst du an Prägung, Folie und Rarity-Symbol.
- c:.sheet .skip | **Ohne Auswahl weiter:** siehe unten.
:::

Was ohne Auswahl passiert:

- **Yu-Gi-Oh!:** Es zählt die günstigste Rarität. So landet nie eine Karte aus Versehen zu teuer auf [[g]]. Gibt es unter einem Code 4 oder mehr Raritäten (etwa Rarity Collection), zeigt SortUp immer einen Hinweis.
- **Pokémon:** Die Karte wird als **prüfen** markiert, vorläufig mit dem günstigsten Preis, und kommt auf [[g]]. Liest der Scanner sie danach doch noch eindeutig, korrigiert er den Eintrag selbst. Sonst wählst du in der Sitzung die richtige.

Lieber schneller? Schalte **Rarität abfragen** aus und korrigiere am Schluss in der Sitzung: Eintrag antippen, echte Rarität wählen.

## «Genau hinschauen»

Ist ein anderer Druck derselben Karte deutlich mehr wert, etwa ein altes Set, eine 1st Edition oder eine andere Rarität, markiert SortUp die Karte mit **GENAU HINSCHAUEN** und zeigt, bis wie viel sie wert sein könnte. Prüfe dann Set, Edition, Rarität und Zustand. Ab welcher Spanne gewarnt wird, stellst du in den Einstellungen ein (Standard: CHF {{warn_span}}).

## Sonderfälle

- **Japanische Karten und Spezialdrucke** werden bewertet, sofern sie in den Kartendaten stehen. Sonst «Preis fehlt» und **prüfen**.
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

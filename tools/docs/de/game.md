---
title: Hortli & Spielmodus
nav: Hortli & Spielmodus
icon: pokal
mood: happy
mood2: excited
card: XP, Level, Ränge, Wochenziel, Flamme und {{badges}} Abzeichen. Oder schlicht im Tool-Modus.
desc: Der Spielmodus von SortUp: XP pro Karte, Combos, Level und Sammler-Ränge, Wochenziel mit Streak und Streak-Schutz, alle {{badges}} Abzeichen und der Tool-Modus ohne Maskottchen.
lead: Sortieren kann sich wie Leveln anfühlen. Jede Karte gibt XP, Combos belohnen Tempo, und dein Wochenziel hält die Flamme am Brennen. Und wenn dir das zu bunt ist: ein Schalter, und ich bin weg.
moods: happy, excited, wow, happy, sleepy, idle
---

**Auf einen Blick**

- Jede Karte gibt XP, je wertvoller, desto mehr.
- Schaffst du dein Wochenziel, wächst deine Flamme. Verpasst du eine Woche, springt ein Streak-Schutz ein.
- Kein Interesse? Im **Tool-Modus** ist alles Verspielte weg.

## Dein Hort auf der Startseite

:::screen home "Startseite im Spielmodus"
- c:.ttl .chips | **Flamme** (Wochen in Folge) und dein **Level**.
- .hortli-row | Ich melde mich mit Tipps und feuere dich an.
- .goal | **Wochenziel:** geschafft, offen und verbleibende Tage.
- .days | Deine Karten pro Tag in dieser Woche.
- .worth | **Wert deines Horts** über alle Sitzungen.
- .scanbtn | Direkt zum Scanner.
:::

## XP und Combos

Jede gescannte Karte bringt Erfahrungspunkte:

| Was | XP |
|---|---|
| Karte [[r]] | {{xp_bulk}} |
| Karte [[y]] | {{xp_lot}} |
| Karte [[g]] | {{xp_single}} |
| Karte ab CHF {{xp_bonus_chf}} Wert | +{{xp_bonus}} Bonus |
| Combo ab der {{combo_from}}. Karte | +{{xp_combo}} pro Karte |

Eine **Combo** entsteht, wenn du ohne Pause scannst, also höchstens {{combo_gap_s}} Sekunden zwischen zwei Karten. Die Anzeige «Combo ×3» im Scanner zählt mit.

## Level und Ränge

Mit XP steigst du im Level und bekommst neue Sammler-Ränge:

| Ab Level | Rang |
|---|---|
| 1 | Bulk-Wühler |
| 3 | Binder-Bastler |
| 6 | Playset-Profi |
| 10 | Holo-Jäger |
| 15 | Hort-Hüter |
| 20 | Drachen-Sammler |
| 30 | Legendärer Hortmeister |

## Wochenziel, Flamme und Streak-Schutz

Erreichst du dein **Wochenziel** (Montag bis Sonntag), wächst deine **Flamme** um eine Woche. Verpasst du eine Woche, rettet sie ein **Streak-Schutz**. Du kannst bis zu **2** davon haben, alle 4 Wochen in Folge gibt es einen neuen.

:::screen badges "Profil: Rang, Flamme und Abzeichen"
- .rank | **Rang und Level** mit XP bis zum nächsten Level.
- .streak | **Flamme** und deine Streak-Schutz-Vorräte.
- .badge.sec | Abzeichen haben Raritäten wie Karten, bis zur **Secret Rare**.
- .badge.lock | Noch gesperrt. Bei vielen siehst du den Fortschritt.
:::

## Alle {{badges}} Abzeichen

| Abzeichen | Rarität | So bekommst du es |
|---|---|---|
| Erster Fund | Common | Deine erste Karte gescannt |
| Glückstreffer | Common | Die erste Karte für den grünen Stapel |
| Wochenziel! | Common | Zum ersten Mal das Wochenziel geschafft |
| Hunderter-Hort | Common | 100 Karten sortiert |
| Zweite Welt | Common | Die erste Pokémon-Karte erkannt |
| Dranbleiben | Common | 2 Wochen in Folge das Wochenziel |
| Glitzer im Hort | Rare | Eine Secret, Starlight oder ähnliche Rarität gefunden |
| Tausendsassa | Rare | 1'000 Karten sortiert |
| Fliessband | Rare | 25 Karten am Stück ohne Pause |
| Monatswächter | Rare | 4 Wochen in Folge das Wochenziel |
| Nachteule | Rare | Zwischen Mitternacht und 4 Uhr gescannt |
| Sortiermaschine | Ultra Rare | 100 Karten am Stück ohne Pause |
| Blitzhände | Ultra Rare | 30 Karten pro Minute erreicht |
| Jackpot | Ultra Rare | Eine einzelne Karte über 50 EUR Wert |
| Quartalsdrache | Ultra Rare | 12 Wochen in Folge das Wochenziel |
| Schatzkammer | Secret Rare | Karten im Wert von über 1'000 EUR gescannt |
| Drachenschatz | Secret Rare | 10'000 Karten sortiert |

:::say think "Psst …"
Die Nachteule ist mein Lieblingsabzeichen. Aber schlaf trotzdem genug, die Karten laufen nicht weg.
:::

## Tool-Modus

Im **Tool-Modus** fallen Maskottchen, XP, Streaks und Effekte weg, alle Funktionen bleiben. Umschalten kannst du jederzeit unter **Einstellungen › Darstellung**, und schon beim ersten Start.

---
title: Piles & prix
nav: Piles & prix
icon: kartenfaecher
mood: thinking
mood2: happy
card: Bulk, Lot, Unité : comment SortUp évalue, Rarity tap, devises et mises à jour des prix.
desc: Comment SortUp évalue les cartes à collectionner : piles Bulk, Lot et Unité, seuils des piles, prix issus des données publiques de Cardmarket, Rarity tap, « Regarde de plus près », CHF, EUR, USD et mises à jour.
lead: Trois piles, une règle : c’est le prix du marché qui compte. Ici, tu vois d’où viennent les prix, comment ajuster les seuils et à quoi faire attention avec les impressions rares.
---

**En un coup d’œil**

- La pile dépend uniquement du prix du marché, pas de la rareté.
- SortUp évalue plutôt prudemment. Le prix de vente exact d’une carte [[g]], mieux vaut le vérifier.
- **REGARDE DE PLUS PRÈS** signifie : une autre version de la carte pourrait valoir nettement plus.
- **À vérifier** signifie : la carte va sur [[g]], parce que tu passes de toute façon cette pile en revue carte par carte. Elle ne compte toutefois dans aucune pile.

## Les trois piles

| Pile | Seuil par défaut | Ce que tu en fais |
|---|---|---|
| [[r]] | moins de CHF {{red_below}} | Dans la boîte de bulk, vendable seulement en gros lot |
| [[y]] | CHF {{red_below}} à {{lot_to}} | À vendre en lot ou en playset |
| [[g]] | dès CHF {{green_from}} | À vendre à l’unité ou dans le classeur |
| [[u]] | choix ouvert ou aucun prix connu | La poser sur [[g]] et la vérifier là à la main. Compte à part, dans aucune pile |

Une Secret Rare chère atterrit sur [[g]], parce que son prix le dit. Une vieille Secret Rare de faible valeur de revente atterrit sur [[r]] ou [[y]], et c’est juste aussi.

## Ajuster les seuils

Sous **Réglages › Seuils des piles**, tu fixes à partir de quelle valeur une carte va en [[r]] et à partir de laquelle en [[g]]. Tout ce qui est entre les deux est [[y]]. Si tu changes de devise, SortUp convertit les seuils.

:::screen settings "Réglages : seuils des piles, devise et options de scan"
- .srow.lim | **Bulk en dessous** de cette valeur.
- .srow.lim2 | **Unité dès** cette valeur.
- .srow.cur | **Devise :** CHF, EUR ou USD.
- .srow.rar | **Demander la rareté :** Rarity tap activé ou non.
- .srow.vib | **Vibration par pile.**
- .srow.area | **Zone de scan :** étroite, normale ou haute.
:::

:::say tip
Les marchands mettent souvent le seuil [[g]] plus haut, par exemple à CHF 2.00, parce que vendre à l’unité ne vaut la peine qu’à partir de là.
:::

## D’où viennent les prix

SortUp utilise uniquement des données publiques. Le prix est la **moyenne des ventes des 7 derniers jours** sur Cardmarket, pour une carte en bon état. Un pic de prix passager ne compte pas : si la semaine dépasse de plus de trois fois la moyenne sur 30 jours, c’est la moyenne sur 30 jours qui s’applique. S’il n’y a aucune vente, SortUp prend l’offre la moins chère et ajoute « Prix incertain ».

Le scanner affiche par exemple **≈ CHF 0.45 · dès 0.03** : d’abord le prix qui sert au tri, puis l’offre la moins chère.

- **Pokémon :** prix par impression. Reverse Holo et impressions uniquement holo ont leur propre prix.
- **Yu-Gi-Oh! :** les données publiques connaissent la carte, pas l’impression. Le prix Cardmarket de la version la moins chère ne vaut donc que pour l’impression la moins chère. Les impressions plus chères comme Gold, Starlight ou Secret Rare, SortUp les évalue d’après le prix US de cette impression précise, converti et prudemment réduit. Pour Starlight, Quarter Century, Grand Master et Extended Art, ce prix manque souvent. SortUp ne devine pas et marque alors la carte **à vérifier**. Si le même code peut aussi correspondre à une telle version, une note l’indique, par exemple « Peut aussi être Starlight ». Tu peux la changer dans les infos de la carte.
- **Sans prix :** la carte est marquée **à vérifier** et va sur [[g]].

## Rarity tap

Certains codes de set existent en plusieurs raretés aux prix très différents. Si les prix sont écartés de plus de CHF {{rarity_diff}}, je te demande vite laquelle est devant toi.

:::screen rarity "Rarity tap : plusieurs raretés sous un même code"
- .sheet .sh-t | SortUp ne demande que si l’écart est assez grand.
- .sheet .opt.hot | Touche la rareté que tu tiens en main. C’est son prix qui compte.
- .sheet .opt.holo | Tu reconnais les versions rares au relief, à la brillance et au symbole de rareté.
- c:.sheet .skip | **Continuer sans choisir :** voir ci-dessous.
:::

Ce qui se passe sans choix :

- **Yu-Gi-Oh! :** la rareté la moins chère compte. Ainsi aucune carte n’atterrit trop chère sur [[g]] par erreur. Avec 4 raretés ou plus sous un code (comme Rarity Collection), SortUp affiche toujours une indication.
- **Pokémon :** la carte est marquée **à vérifier**, provisoirement avec le prix le moins cher, et va sur [[g]]. Si le scanner la lit ensuite clairement, il corrige l’entrée lui-même. Sinon tu choisis la bonne dans la session.

Tu veux aller plus vite ? Désactive **Demander la rareté** et corrige à la fin dans la session : touche l’entrée, choisis la vraie rareté.

## « Regarde de plus près »

Si une autre impression de la même carte vaut nettement plus, par exemple un vieux set, une 1st Edition ou une autre rareté, SortUp marque la carte **REGARDE DE PLUS PRÈS** et montre combien elle pourrait valoir. Vérifie alors set, édition, rareté et état. Tu règles l’écart qui déclenche l’alerte dans les réglages (par défaut : CHF {{warn_span}}).

## Cas particuliers

- **Les cartes japonaises et impressions spéciales** sont évaluées si elles figurent dans les données de cartes. Sinon « Prix manquant » et **à vérifier**.
- **Reverse Holo, 1st Edition et variantes semblables**, la caméra ne les voit pas. C’est le prix standard qui compte. Si la variante valait [[g]], le scanner t’avertit. Dans la session, tu choisis la variante à la main.
- **L’état** (Near Mint, Played …), l’app ne le voit pas. Les prix valent pour des cartes en bon état.

## Devise et taux de change

SortUp calcule en **CHF** (par défaut), **EUR** ou **USD**, avec les taux de la Banque centrale européenne. Hors ligne, c’est le dernier taux connu qui s’applique.

## Données de cartes et mises à jour

| Données | Source |
|---|---|
| Cartes Yu-Gi-Oh! et codes de set | YGOPRODeck |
| Cartes Pokémon | TCGdex |
| Prix | données publiques de Cardmarket |
| Taux de change | Banque centrale européenne |

Sous **Réglages › Données de cartes › Mettre à jour automatiquement**, tu choisis quand SortUp va chercher de nouveaux prix : **à chaque démarrage** (par défaut), **chaque jour**, **chaque semaine** ou **manuellement seulement**. Sans internet, le dernier état s’applique.

## Réévaluer

Le prix enregistré est celui **du moment du scan**. Avec **Réévaluer** à côté de la valeur de marché de la session, tu vois une ancienne session aux prix d’aujourd’hui. Les cartes qui iraient aujourd’hui dans une autre pile restent où elles sont et sont marquées. Ainsi, tu re-tries de façon ciblée.

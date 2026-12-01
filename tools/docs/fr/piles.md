---
title: Piles & prix
nav: Piles & prix
icon: kartenfaecher
mood: thinking
mood2: happy
card: Bulk, Lot, Unité – comment SortUp estime, rarity tap, devises et mises à jour des prix.
desc: Comment SortUp estime les cartes à collectionner : les piles Bulk, Lot et Unité, les seuils, la formule de prix tirée de Cardmarket, le rarity tap, « regarde de plus près », CHF/EUR/USD et les mises à jour.
lead: Trois piles, une règle : seul le prix du marché compte. Je t’explique d’où viennent les prix, comment ajuster les seuils et à quoi faire attention avec les impressions rares.
---

## Les trois piles

| Pile | Couleur | Seuil par défaut | Ce que tu en fais |
|---|---|---|---|
| [[r]] | Rouge | sous CHF 0.30 | Direction la boîte de bulk, à vendre seulement en gros lot |
| [[y]] | Jaune | CHF 0.30 à 0.99 | À vendre en lot ou en playset |
| [[g]] | Vert | dès CHF 1.00 | À mettre en vente à l’unité ou dans le classeur |
| [[u]] | Gris | aucun prix connu | Va dans le bulk, mais marquée : à vérifier à la main |

La pile dépend **uniquement du prix du marché**, pas de la rareté. Une Secret Rare chère va automatiquement en [[g]], parce que son prix le dit. Une vieille Secret Rare à faible valeur de revente va en [[r]] ou en [[y]], et c’est correct aussi.

## Ajuster les seuils

Sous **Réglages › Seuils des piles**, tu fixes à partir de quand une carte est rouge et à partir de quand elle est verte. Tout ce qui est entre les deux est jaune.

:::screen settings "Réglages : seuils des piles, devise et options de scan"
- .srow.lim | **Rouge (bulk) sous** cette valeur. Par défaut CHF 0.30.
- .srow.lim2 | **Vert (unité) dès** cette valeur. Par défaut CHF 1.00.
- .srow.cur | **Devise :** CHF, EUR ou USD. Lors d’un changement, SortUp convertit les seuils.
- .srow.rar | **Demander la rareté :** activer ou désactiver le rarity tap.
- .srow.vib | **Vibration par pile :** 1×, 2× ou 3×.
- .srow.area | **Zone de scan :** étroite, normale ou haute.
:::

:::say tip
Les commerçants mettent souvent le seuil vert plus haut, par exemple à CHF 2.00, parce que la vente à l’unité ne vaut la peine qu’à partir de là. Pour ta propre collection, la valeur par défaut convient généralement bien.
:::

## D’où viennent les prix

SortUp estime **plutôt prudemment**. Pour la question « Bulk, Lot ou Unité ? », c’est largement suffisant. Le prix de vente exact d’une carte verte, mieux vaut le revérifier.

- **Pokémon :** liste de prix publique de Cardmarket, par impression. Prix = (moyenne des ventes des 7 derniers jours + offre la moins chère) ÷ 2.
- **Yu-Gi-Oh! :** la même formule tirée de la liste de prix Cardmarket, pour la version la moins chère de la carte. Les raretés supérieures sous le même code de set reçoivent le prix de leur rareté issu des données YGOPRODeck, s’il est plus élevé.
- **Sans prix :** si l’app ne trouve aucun prix, la carte va dans le bulk, marquée en gris.

La source exacte est indiquée dans l’app sous **Réglages › Comment fonctionne l’évaluation ?**.

## Rarity tap

Certains codes de set existent en plusieurs raretés aux prix très différents, par exemple Common, Ultra Rare et Starlight Rare. Dans ce cas, je te demande rapidement laquelle tu as devant toi.

:::screen rarity "Rarity tap : plusieurs raretés sous un même code"
- .sheet .sh-t | SortUp ne demande que si les prix sont **écartés de plus de CHF 2.00**.
- .sheet .opt.hot | Touche la rareté que tu as en main. C’est son prix qui compte.
- .sheet .opt.holo | Les versions rares se reconnaissent au relief, à l’effet holo et au symbole de rareté.
- c:.sheet .skip | **Continuer sans choisir :** la moins chère compte. Tu peux corriger plus tard dans la session.
:::

Pour les **Pokémon**, continuer sans choisir ne compte plus discrètement la moins chère : la carte est marquée **à vérifier** pour que tu la regardes dans la session. Plus d’infos sous [Scanner](../scanner/#pokemon-beta).

Sans rarity tap, c’est toujours la rareté **la moins chère** qui compte. Ainsi, les cartes rares ne finissent jamais en [[g]] par erreur. Si tu veux aller plus vite et vérifier les cartes rares à la fin, désactive **Demander la rareté** et corrige dans la session : touche l’entrée, choisis la vraie rareté.

## « Regarde de plus près »

Parfois, une autre impression de la même carte vaut bien plus que le prix retenu : un ancien set, une 1st Edition ou une autre rareté. SortUp marque alors la carte avec **REGARDE DE PLUS PRÈS** et indique jusqu’à combien valent les autres impressions. Vérifie alors le set, l’édition, la rareté et l’état.

L’écart de prix à partir duquel l’app avertit se règle dans les réglages (par défaut : CHF 10.00).

## Cas particuliers

- **Cartes japonaises et impressions spéciales :** estimées correctement si elles figurent dans la base. Sinon, grises, « prix manquant ».
- **Pokémon reverse holo :** SortUp ne les reconnaît pas séparément. L’app affiche le prix standard, alors que les versions reverse holo ont souvent une autre valeur. À vérifier à la main.
- **L’état** (near mint, joué …), l’app ne peut pas le voir. Les prix valent pour des cartes en bon état.

## Devise et taux de change

SortUp calcule en **CHF** (par défaut), **EUR** ou **USD**. Les taux viennent de la Banque centrale européenne et sont mis à jour environ toutes les 6 heures. Hors ligne, c’est le dernier taux connu qui s’applique.

## Données de cartes et mises à jour

| Données | Taille | Source |
|---|---|---|
| Cartes Yu-Gi-Oh!, codes de set et prix | env. 20 Mo | YGOPRODeck, liste de prix Cardmarket |
| Catalogue Pokémon | inclus dans l’app | TCGdex |
| Prix Pokémon | téléchargés | Liste de prix Cardmarket |
| Taux de change | petit | Banque centrale européenne |

La fréquence se règle sous **Réglages › Données de cartes › Mettre à jour automatiquement** :

- **À chaque démarrage** (par défaut) : à l’ouverture, SortUp vérifie, au plus toutes les 30 minutes, s’il y a de nouveaux prix, et ne télécharge que dans ce cas.
- **Chaque jour** ou **Chaque semaine :** nouveau téléchargement dès que les données ont plus de 24 heures ou 7 jours.
- **Manuellement seulement :** seulement quand tu touches **Mettre à jour**.

Sans internet, c’est simplement le dernier état qui s’applique, et l’app rattrape à la prochaine ouverture avec connexion.

## Réévaluer

Le prix enregistré est celui **du moment du scan**. Pour voir une ancienne session avec les prix du jour, touche **Réévaluer (prix du jour)** dans la session. Les cartes qui iraient aujourd’hui dans une autre pile restent où elles sont et sont marquées. Tu peux ainsi les retrier de façon ciblée.

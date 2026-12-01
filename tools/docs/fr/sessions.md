---
title: Sessions & export
nav: Sessions & export
icon: ordner
mood: happy
mood2: wink
card: Chaque boîte a sa session. Historique, quantité visée, recherche et export CSV.
desc: Les sessions dans SortUp : séparer boîtes, ouvertures de packs et rachats, quantité visée avec estimation, cartes par minute, modifier, déplacer et rechercher des entrées, export CSV.
lead: Chaque boîte, chaque pack, chaque rachat a sa propre session avec compteurs, valeur et historique. Tout reste bien séparé.
---

## C’est quoi, une session ?

Une session est un dossier pour une tournée de scan : « Boîte 3 », « Ancien classeur » ou « Display de boosters #4 ». Chaque scan atterrit dans la **session active**. Il en existe trois types :

| Type | Pour | En plus |
|---|---|---|
| **Tri** | Boîtes, classeurs, collections | Compteurs et valeur par pile |
| **Ouverture de pack** | Boosters, displays, tins | Payé, bénéfice, moy. par pack ([plus](../packs/)) |
| **Rachat** | Estimer et racheter des collections | Une offre en quelques secondes ([plus](../buying/)) [[biz]] |

:::screen sessions "Liste des sessions avec filtre par type"
- .segs | Filtrer par type : toutes, tri, ouverture de pack ou rachat.
- .ses.active | La **session active**. C’est là que le scanner compte en ce moment.
- l:.ses:nth-of-type(4) .v | Les ouvertures de packs affichent le bénéfice, les rachats l’offre.
- c:.newbtn | Créer une **nouvelle session** : nom, type et, en option, une quantité visée.
:::

## Créer une nouvelle session

1. En bas, **Sessions**, puis **Nouvelle session**.
2. Saisis un nom, par exemple « Boîte 3 ».
3. Choisis le type : tri, ouverture de pack ou rachat.
4. En option, fixe une **quantité visée**, par exemple le nombre estimé de cartes dans la boîte.

La nouvelle session devient aussitôt active. Pour revenir à une session plus ancienne, ouvre-la et touche **Continuer à scanner ici**.

:::say info "Gratuit : 2 sessions"
Avec la formule gratuite, tu as **2 sessions** en même temps, par exemple une boîte et une ouverture de pack. Des sessions illimitées avec historique, c’est avec Pro. Voir [Formules & abonnements](../plans/).
:::

## La session en détail

:::screen session "Une session avec quantité visée et entrées"
- .piles3 | Nombre et valeur par pile.
- c:.ttl .chips | **Cartes par minute**, la médiane des 20 derniers scans. Les pauses de plus de 10 minutes ne comptent pas.
- .goalbar | **Quantité visée** avec estimation du temps restant.
- .tag-v | **Variantes :** ce code existe en plusieurs raretés. Touche et choisis la bonne.
- .tag-w | **Regarde de plus près :** une autre impression vaut nettement plus.
- .tag-g | **Prix manquant :** gris dans le bulk, à vérifier à la main.
- .btns2 .p | **Continuer à scanner ici** rend cette session active et ouvre le scanner.
:::

## Modifier les entrées

Les cartes identiques sont regroupées sur une ligne, avec une quantité (×3). Mode d’emploi :

- **Toucher :** quantité et détails. C’est aussi là que tu choisis la rareté ou la variante. Une quantité de 0 supprime la ligne.
- **Appui long :** démarrer une sélection. Puis supprimer plusieurs cartes d’un coup ou **les déplacer vers une autre session**.
- **Glisser deux fois vers la gauche :** supprimer l’entrée.

Tu peux trier par **Plus récentes d’abord**, **Plus chères d’abord**, **Moins chères d’abord** ou **Nom A–Z**.

:::say tip
Scanné par erreur dans la mauvaise session ? Appui long sur la première carte, touche les autres, choisis **Déplacer vers …**. C’est fait.
:::

## Rechercher dans toutes les sessions

« Il était où, ce dragon ? » La **Recherche** dans la barre du bas fouille toutes tes sessions par nom ou code de set. Tu vois dans quelle session se trouve la carte et ce qu’elle vaut.

:::screen search "Recherche dans toutes les sessions"
- .sfield | Saisis un nom ou un code de set, au moins deux caractères.
- c:.hits | Résultats, nombre de sessions et valeur totale.
- .tag-s | Dans quelle session se trouve la carte.
:::

Les 200 premiers résultats s’affichent, les plus chers d’abord. Affine ta recherche si tu en veux moins.

## Export pour Excel et Google Sheets

[[pro]] Chaque session propose deux façons de transmettre les données :

- **Exporter en CSV :** un fichier pour Excel ou Google Sheets (séparé par des points-virgules, UTF-8). Colonnes notamment : code de set, nom, rareté, pile, quantité, prix, total et si la carte a été scannée ou saisie à la main.
- **Partager le résumé :** un court texte avec le nombre et la valeur par pile, par exemple pour WhatsApp ou un e-mail.

:::say pro
L’export est idéal pour mettre en vente les cartes vertes sur Cardmarket, Ricardo ou dans ta boutique. Dans Excel, filtre simplement la colonne « Pile ».
:::

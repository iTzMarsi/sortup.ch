---
title: Sessions & export
nav: Sessions & export
icon: ordner
mood: happy
mood2: wink
card: Chaque boîte sa propre session. Quantité visée, recherche et export CSV.
desc: Les sessions dans SortUp : saisir séparément boîtes, ouvertures de packs et rachats, quantité visée avec prévision, modifier les entrées, déplacer, rechercher et exporter en CSV pour Excel ou Google Sheets.
lead: Chaque boîte, chaque pack et chaque rachat a sa propre session avec compteur et valeur. Tout reste bien séparé.
---

**En un coup d’œil**

- Une session est un dossier pour un tour de scan. Tu scannes toujours dans la **session active**.
- En gratuit, tu as {{free_sessions}} sessions, dès [[pro]] autant que tu veux.
- L’export en CSV ou en texte est inclus dès [[pro]].

## C’est quoi, une session ?

Une session est un dossier, par exemple « Boîte 3 », « Vieux classeur » ou « Display #4 ». Chaque scan atterrit dans la **session active**. Il y a trois types :

| Type | Pour quoi | En plus |
|---|---|---|
| **Tri** | Boîtes, classeurs, collections | Nombre et valeur par pile |
| **Ouverture de pack** | Packs, displays, tins | Payé, bénéfice, Ø par pack ([plus](../packs/)) |
| **Rachat** | Évaluer et racheter des collections | Montant ([plus](../buying/)) [[biz]] |

:::screen sessions "Liste des sessions avec filtre par type"
- .segs | Filtrer par type.
- .ses.active | La **session active**. C’est ici que le scanner compte en ce moment.
- l:.ses:nth-of-type(4) .v | Les ouvertures de packs montrent le bénéfice, les rachats le montant.
- c:.newbtn | Créer une **nouvelle session**.
:::

## Créer une nouvelle session

1. En bas sur **Sessions**, puis **Nouvelle session**.
2. Saisis un nom, par exemple « Boîte 3 ».
3. Choisis le type : tri, ouverture de pack ou rachat.
4. Si tu veux, fixe une **quantité visée**, par exemple le nombre estimé de cartes dans la boîte.

La nouvelle session est tout de suite active. Pour revenir à une ancienne, utilise **Continuer à scanner ici**.

## La session en détail

:::screen session "Une session avec quantité visée et entrées"
- .piles3 | Nombre et valeur par pile.
- c:.ttl .chips | **Cartes par minute**, ta vitesse actuelle.
- .goalbar | **Quantité visée** avec une prévision du temps restant.
- .tag-v | **Variantes :** ce code existe en plusieurs raretés. Touche et choisis la vraie.
- .tag-w | **Regarde de plus près :** une autre impression vaut nettement plus.
- .tag-g | **Prix manquant :** marquée « à vérifier » (physiquement sur Unité), vérifie à la main. « À vérifier » a son propre filtre en haut, avec nombre et valeur.
- .btns2 .p | **Continuer à scanner ici** rend cette session active et ouvre le scanner.
:::

## Modifier les entrées

Les cartes identiques partagent une ligne, avec la quantité (×3).

- **Toucher :** quantité et détails, c’est aussi ici que tu choisis rareté ou variante. Quantité 0 supprime la ligne.
- **Appui long :** sélectionner plusieurs cartes, puis les supprimer ou les **déplacer vers une autre session**.
- **Glisser deux fois vers la gauche :** le premier glissement demande, le second supprime. Avec plusieurs cartes identiques, il en retire une.

Tu peux trier par **plus récentes**, **plus chères**, **moins chères**, **nom** ou **rareté**.

:::say tip
Scanné dans la mauvaise session ? Appui long sur la première carte, touche les autres, choisis **Déplacer vers …**.
:::

## Rechercher dans toutes les sessions

La **recherche** dans la barre du bas trouve les cartes par nom ou code de set dans toutes les sessions et montre où elles sont et ce qu’elles valent.

:::screen search "Recherche dans toutes les sessions"
- .sfield | Saisis un nom ou un code de set.
- c:.hits | Résultats, nombre de sessions et valeur totale.
- .tag-s | Dans quelle session se trouve la carte.
:::

## Export pour Excel et Google Sheets

[[pro]] Dans chaque session :

- **Exporter en CSV :** un fichier pour Excel ou Google Sheets avec code de set, nom, rareté, langue lue, pile, « à vérifier », quantité et prix.
- **Exporter le détail des prix (CSV)** dans le menu : pour chaque carte les valeurs Cardmarket (offre la moins chère, moyennes sur 1, 7 et 30 jours, tendance) et le prix US. Pratique pour recalculer les prix toi-même.
- **Partager le résumé :** un court texte avec nombre et valeur par pile, pour WhatsApp ou e-mail.

:::say pro
Idéal pour mettre en vente des cartes [[g]] sur Cardmarket, Ricardo ou dans ta boutique : dans Excel, filtre sur la colonne « Pile ».
:::

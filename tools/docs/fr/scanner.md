---
title: Scanner
nav: Scanner
icon: tempo
mood: excited
mood2: wink
card: La carte dessous, la pile s’affiche. Scan continu, outils, vitesse et astuces.
desc: Comment scanner avec SortUp : scan continu sans toucher l’écran, code de set et numéro Pokémon, lampe, zoom, mise au point, saisie manuelle, annulation, retour par cadre, son ou vibration, et zone de scan.
lead: Le scanner est le cœur de SortUp. Tu tiens ton téléphone au-dessus de la carte, je lis le code et je te montre la pile. Rien à toucher, pas de déclencheur.
---

## Le scanner en un coup d’œil

Ouvre le scanner avec le grand bouton **Scanner** de la page d’accueil ou le bouton rond au milieu de la barre du bas.

:::screen scanner "Scanner avec le résultat « Unité »"
- .sc-top .pill.grow | **Session active** et jeu. Touche le jeu pour passer de Yu-Gi-Oh! à Pokémon.
- .sc-top .pill:last-child | **Vitesse** en cartes par minute, mesurée en direct.
- .counts | **Compteurs** des trois piles de cette session : [[r]], [[y]], [[g]].
- .visier | **Zone cible.** Le code doit s’y trouver. Fais-la glisser vers le haut ou le bas avec le doigt pour la déplacer.
- c:.tools | **Outils :** lampe, zoom, bloquer la mise au point, tourner l’écran, saisir le code, annuler.
- .loot .tier | **Résultat :** pile, code, nom, prix et rareté. Tout le bord s’allume de la couleur de la pile.
:::

## Comment tenir ton téléphone

- Tiens le téléphone **à plat au-dessus de la carte**, de sorte que la carte remplisse bien le cadre. Trop près, c’est flou.
- Le **code doit être dans le cadre lumineux**. Sur Yu-Gi-Oh!, il est à droite sous l’illustration (`LOB-FR001`), sur Pokémon en bas à gauche (`SVI FR 081/198`).
- Dès que le code est reconnu, le scanner affiche le résultat et compte la carte. Retire la carte, pose la suivante.

:::say tip "Mon astuce pour les grosses boîtes"
Pose ton téléphone sur un trépied, une pile de livres ou au bord de la table et fais simplement glisser les cartes dessous. Si l’écran se retrouve à l’envers pour toi, touche une fois **Tourner l’écran**. Pas besoin de support. Avec **Bloquer la mise au point**, c’est encore plus rapide.
:::

## Ce que SortUp lit

### Yu-Gi-Oh!

SortUp lit le **code de set**. La langue ne compte pas : `LOB-DE001`, `LOB-EN001` et `LOB-FR001` mènent à la même entrée. Les anciens codes sans indication de langue comme `LOB001` fonctionnent aussi.

### Pokémon (bêta)

Pour Pokémon, SortUp lit le **numéro en bas à gauche**, par exemple `SVI FR 081/198`, ou `SV2a 201/165` sur les cartes japonaises. Sur les cartes plus anciennes sans code de set lisible, l’app reconnaît la carte grâce au nom, aux PV et à l’attaque. Pour cela, **toute la carte doit être dans le cadre**.

Si plusieurs cartes correspondent, SortUp continue de lire un instant (numéro, attaque). Si toutes vont sur la même pile, la carte est comptée sans question. Sinon, un **choix** apparaît en bas avec numéro, set, année et un indice comme «Full Art» ou «Reverse». Le bas de la carte reste visible : si le scanner lit encore le numéro, il répond lui-même au choix. **Vérifier plus tard** marque la carte «à vérifier» au lieu de compter discrètement la moins chère.

:::say info
Pour les vieilles cartes Pokémon, les réglages proposent **Scanner les Pokémon en 4K**. Les petits numéros sont lus plus nettement, mais la batterie s’use plus vite et sur certains téléphones l’aperçu saccade. S’il chauffe ou saccade, désactive-le.
:::

## La barre d’outils

| Outil | À quoi il sert |
|---|---|
| **Lampe** | Allume la lampe torche. Utile en faible lumière et avec les cartes mates. |
| **Zoom** | Agrandit l’image. Pratique quand le téléphone est plus loin. |
| **Bloquer la mise au point** | Fige la netteté, idéal avec un trépied. Toucher refait la mise au point. |
| **Tourner l’écran** | Tourne l’affichage de 180°. Pour les téléphones posés à l’envers au-dessus de la carte. Voir [orientation](#zone-de-scan-et-orientation). |
| **Saisir** | Entrer le code à la main, par exemple pour une carte rayée. |
| **Annuler** | Annule le dernier scan. |

## La même carte plusieurs fois

S’il y a plusieurs cartes identiques sur la pile, SortUp compte chacune dès que tu **retires brièvement la carte** et poses la suivante. Sinon, touche le résultat : **toucher = même carte encore (+1)**.

Un mauvais scan ? Touche **Annuler**. Dans la session, tu peux aussi corriger les quantités après coup.

## Retour quand une carte est comptée

Pas besoin de regarder le téléphone pour savoir qu’une carte est comptée :

- **Comptée :** le bord s’illumine largement dans la couleur de la pile ([[r]], [[y]] ou [[g]]) et le compteur en bas saute («+1 · 108»). Le résultat reste affiché jusqu’à la carte suivante.
- **Choix nécessaire :** le bord pulse en bleu.
- **Non reconnue :** le cadre de la carte devient gris et pointillé. Pose la carte droite ou rapproche-toi un peu, sinon saisis le code.
- **À vérifier :** le jaune veut dire : regarde de près ou vérifie plus tard.

Sous **Réglages › Scanner**, tu peux aussi activer (les deux désactivés par défaut) :

- **Son pendant le scan :** bip court si comptée, double bip pour un choix, son grave si non reconnue. Avec des écouteurs, ça marche aussi en salon.
- **Vibration par pile :** 1× pour [[r]], 2× pour [[y]], 3× pour [[g]]. Attention : la vibration fait bouger le téléphone pile pendant la lecture de la carte suivante.

## Zone de scan et orientation

Sous **Réglages › Scanner**, tu adaptes le scanner à ta table :

- **Zone de scan :** étroite, normale ou haute. « Haute » pardonne une carte mal posée, mais elle est un peu plus lente. Tu peux aussi la déplacer rapidement dans le scanner, avec le doigt.
- **Scanner toute l’image :** lit toute la carte au lieu de la seule zone cible. Plus lent, mais utile pour les cartes inhabituelles.
- **Orientation du scanner :** si le téléphone est à plat avec le bord supérieur tourné vers toi, mets le scanner **à l’envers** pour pouvoir le lire depuis ta place. Le plus rapide : le bouton **Tourner l’écran** dans la barre d’outils, ou durablement dans les réglages. En mode **Automatique**, il se retourne tout seul dès que le texte de la carte est à l’envers du point de vue du téléphone.
- **Démarrer directement dans le scanner :** l’app ouvre tout de suite la caméra au lieu de la page d’accueil. Idéal pour les grandes quantités.

## Options de vitesse

Pour les pros, il y a deux interrupteurs sous **Réglages › Scanner › Vitesse** (par défaut : désactivés) :

- **Confirmation rapide :** une seule lecture nette suffit au lieu de deux identiques. Économise environ une image par carte. Risque : une seule erreur de lecture compte la mauvaise carte.
- **Recomptage rapide :** la même carte compte de nouveau dès que l’image est brièvement vide. Utile pour les piles de cartes identiques. Risque : double comptage si la carte reste posée et devient brièvement floue.

:::say warn "Si le téléphone chauffe"
Le scan continu sollicite la caméra. Si le téléphone devient chaud, le scanner économise de l’énergie et ralentit un peu. Ferme-le 2 à 3 minutes, puis il repart à pleine vitesse.
:::

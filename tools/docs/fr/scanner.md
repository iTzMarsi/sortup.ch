---
title: Scanner
nav: Scanner
icon: tempo
mood: excited
mood2: wink
card: La carte dessous, la pile s’affiche. Scan continu, outils, vitesse et astuces.
desc: Comment scanner avec SortUp : scan continu sans toucher l’écran, code de set et numéro Pokémon, lampe, zoom, mise au point, saisie d’un code, annulation, retour par cadre, son ou vibration, et zone de scan.
lead: Tu tiens ton téléphone au-dessus de la carte, je lis le code et je te montre la pile. Rien à toucher, pas de déclencheur.
---

**En un coup d’œil**

- Téléphone à plat au-dessus de la carte, code dans le champ lumineux, c’est tout. Le comptage se fait tout seul.
- Même carte encore une fois : retire-la un instant et repose-la, ou touche **+1** à côté du résultat.
- Mal compté ? **Annuler** dans la barre d’outils.

## Le scanner en un coup d’œil

Tu ouvres le scanner avec **Scanner** sur la page d’accueil ou le bouton rond en bas au milieu.

:::screen scanner "Scanner avec le résultat « Unité »"
- .sc-top .pill.grow | **Session active** et jeu. Touche le jeu pour passer de Yu-Gi-Oh! à Pokémon.
- .sc-top .pill:last-child | **Vitesse** en cartes par minute.
- .counts | **Compteurs** des trois piles de cette session.
- .visier | **Zone cible.** Le code doit être ici. Déplace-la vers le haut ou le bas avec le doigt.
- c:.tools | **Outils :** lampe, zoom, bloquer la mise au point, tourner l’écran, saisir un code, annuler.
- .loot .tier | **Résultat :** pile, code, nom, prix et rareté. Le bord s’allume dans la couleur de la pile.
:::

## Comment tenir ton téléphone

- Tiens le téléphone **à plat au-dessus de la carte**, pour qu’elle remplisse bien le cadre. Trop près, c’est flou.
- Yu-Gi-Oh! : le **code doit être dans le champ lumineux**, à droite sous l’image.
- Pokémon : place **toute la carte dans le cadre**. Quelques millimètres qui dépassent sont quand même lus. Le texte des cartes voisines, par exemple dans un classeur, est ignoré.
- Une fois la carte reconnue, le scanner affiche le résultat et la compte. Carte retirée, la suivante.

:::say tip "Mon astuce pour les grosses boîtes"
Pose le téléphone sur un trépied ou une pile de livres et fais simplement glisser les cartes dessous. Si l’écran est à l’envers pour toi, touche une fois **tourner l’écran**. Avec **bloquer la mise au point**, c’est encore plus rapide.
:::

## Ce que SortUp lit

### Yu-Gi-Oh!

SortUp lit le **code de set**. La langue ne joue aucun rôle : `LOB-DE001`, `LOB-FR001` et `LOB-G001` mènent à la même entrée. Le **G** est le code de langue des toutes premières impressions allemandes, à la place de DE. Les codes sans code de langue comme `LOB001` fonctionnent aussi. Dans le CSV, la langue lue figure malgré tout dans sa propre colonne.

Les cartes sombres (Xyz, Link, pièges), SortUp les relit une deuxième fois avec plus de contraste et en clair sur foncé s’il n’a pas trouvé de code après une demi-seconde. Le résultat s’affiche dans une barre étroite en bas, pour que la carte reste visible.

### Pokémon

SortUp lit le **numéro en bas à gauche**, par exemple `SVI FR 081/198`, ou `SV2a 201/165` sur les cartes japonaises (mode expérimental, Réglages › Jeux). Les cartes plus anciennes sans code de set lisible sont reconnues par le nom, les PV et l’attaque. Pour cela, **toute la carte doit être dans le cadre**.

Si plusieurs cartes correspondent et qu’elles vont dans des piles différentes, un **choix** apparaît en bas avec numéro, set et indications comme « Full Art » ou « Reverse ». Si le scanner lit quand même le numéro, il choisit tout seul. Avec **Vérifier plus tard**, la carte est marquée « à vérifier », avec l’option la moins chère comme valeur provisoire. Pose-la sur [[g]]. Si le scanner lit ensuite la carte clairement, il remplace l’entrée jusqu’à ce que tu retires la carte.

:::say info
**Scanner les Pokémon en 4K** (Réglages › Jeux, par défaut : désactivé) lit plus nettement les petits numéros des vieilles cartes. Cela consomme plus de batterie. Si le téléphone chauffe ou si l’aperçu saccade, désactive-le à nouveau.
:::

## La barre d’outils

| Outil | À quoi ça sert |
|---|---|
| **Lampe** | Lampe de poche, pour une lumière faible ou des cartes mates |
| **Zoom** | Agrandit l’image quand le téléphone est plus loin |
| **Bloquer la mise au point** | Fige la netteté, idéal avec un trépied. Toucher refait la mise au point. |
| **Tourner l’écran** | Tourne l’affichage de 180° quand le téléphone est à l’envers au-dessus de la carte |
| **Saisir** | Entrer un code à la main, par exemple pour des cartes rayées |
| **Annuler** | Annule le dernier scan |

## La même carte plusieurs fois

Avec plusieurs cartes identiques devant toi, retire la carte **un instant** et pose la suivante. Dans un classeur, où l’image n’est jamais tout à fait vide, la même carte compte à nouveau dès qu’elle est restée hors de l’image pendant environ **3 secondes**. Ou touche **+1** à côté du résultat. Tu peux aussi changer les quantités plus tard dans la session.

Si tu touches le **résultat lui-même**, les infos de la carte s’ouvrent : comment le prix est calculé, d’autres raretés à choisir et **Voir sur Cardmarket**. Rien n’est compté à ce moment-là.

## Retour quand une carte est comptée

- **Comptée :** le bord s’allume brièvement dans la couleur de la pile, le compteur en bas saute.
- **Choix nécessaire :** le bord pulse en bleu.
- **Non reconnue :** le cadre de la carte devient gris et pointillé. Pose la carte droite, rapproche-toi un peu ou saisis le code.
- **À vérifier :** un cadre gris signifie choix ouvert ou prix manquant. Pose la carte sur [[g]].
- **Regarde de plus près :** un cadre doré signifie qu’une autre version pourrait valoir plus.

Sous **Réglages › Scanner**, tu peux aussi activer (par défaut : désactivé) :

- **Son pendant le scan**, pratique aussi au salon avec des écouteurs.
- **Vibration par pile :** 1× pour [[r]], 2× pour [[y]], 3× pour [[g]]. Mais la vibration fait bouger le téléphone juste au moment où la carte suivante est lue.

## Zone de scan et orientation

Sous **Réglages › Scanner** :

- **Zone de scan :** Étroit, Normal ou Haut. « Haut » pardonne une carte mal posée, mais est un peu plus lent. Dans le scanner, tu déplaces la zone avec le doigt.
- **Scanner toute l’image :** lit toute l’image de la caméra au lieu de la seule zone cible (Yu-Gi-Oh! : la bande, Pokémon : le cadre). Plus lent, mais utile pour des cartes inhabituelles.
- **Orientation du scanner :** si le haut du téléphone est tourné vers toi, mets le scanner **à l’envers**. Le plus rapide : **tourner l’écran**, durablement ici. **Automatique** le tourne tout seul.
- **Démarrer directement dans le scanner :** l’app ouvre tout de suite la caméra.

## Options de vitesse

Deux interrupteurs pour les pros sous **Réglages › Scanner › Vitesse** (par défaut : désactivé) :

- **Confirmation rapide :** une lecture propre suffit. Plus rapide, mais une erreur de lecture peut compter la mauvaise carte.
- **Recomptage rapide :** la même carte compte à nouveau dès que l’image est brièvement vide. Pratique avec beaucoup de cartes identiques, mais peut compter deux fois.

:::say warn "Quand le téléphone chauffe"
Si le téléphone chauffe, le scanner ralentit un peu. Ferme-le 2 à 3 minutes, ensuite il repart à pleine vitesse.
:::

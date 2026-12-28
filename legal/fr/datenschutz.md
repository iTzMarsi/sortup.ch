# Politique de confidentialité

S’applique à l’app SortUp et au site sortup.ch. État : 26 décembre 2026.

## 1. Qui est responsable ?

Le responsable du traitement de tes données personnelles est :

Sören Rechberger, entreprise individuelle<br>
Büelhofstrasse 44<br>
8405 Winterthour<br>
Suisse<br>
E-mail : <support@sortup.ch>

Nous traitons les données personnelles conformément à la loi fédérale suisse sur la protection des données (LPD).

## 2. L’essentiel en bref

- SortUp ne nécessite pas de compte utilisateur et ne contient ni suivi publicitaire ni outil d’analyse propre.
- SortUp n’affiche actuellement aucune publicité. Avant d’introduire de la publicité, nous adapterons la présente politique de confidentialité.
- L’app ne traite l’image de la caméra que temporairement sur ton appareil pendant le scan. Aucun fichier photo ou vidéo n’est créé, enregistré ou téléversé.
- L’app enregistre ta collection, tes sessions et tes réglages sur ton appareil. Ils peuvent se retrouver dans la sauvegarde de l’appareil de ton compte Google ou Apple, mais cela ne protège pas contre la perte dans tous les cas (voir chiffre 3). Nous n’exploitons pas de serveur propre sur lequel se trouverait ta collection.
- Des données sont transmises à des tiers principalement dans les cas suivants : lors du téléchargement de données de cartes, de prix et de taux de change, pour les données techniques de diagnostic de la reconnaissance de texte (Google ML Kit), lors d’achats via Google ou Apple, lors de la visite du site web et lorsque tu nous envoies un feedback ou nous écris. Les détails figurent au chiffre 3.

## 3. Quelles données nous traitons et pourquoi

### Caméra et scans

L’app demande l’autorisation d’accès à la caméra lors du premier scan. Pendant le scan, elle traite temporairement les images de la caméra dans la mémoire vive de ton appareil. Aucun fichier photo ou vidéo n’est créé, enregistré ou téléversé. L’app enregistre les résultats (cartes reconnues, prix estimés, piles, sessions, réglages) localement sur ton appareil. Elle enregistre également localement la date à laquelle tu as accepté les conditions d’utilisation et pris connaissance de la politique de confidentialité, et si tu as déjà utilisé une semaine gratuite via un code promotionnel sur cet appareil. Tu supprimes ces données dans l’app ou en désinstallant l’app. Ce qui se retrouve dans les sauvegardes est décrit plus bas sous [« Sauvegardes, fichier de sauvegarde et partage »](#backups-und-teilen).

### Compteur de scans gratuits

Dans la version gratuite, l’app compte combien de scans tu as effectués pendant la période de 7 jours en cours. Seuls la période et le nombre de scans sont enregistrés, sans identifiant, sans cartes ni autres informations te concernant. Après 7 jours, le compteur est remis à zéro. L’app enregistre cette valeur dans la mémoire protégée du système d’exploitation de ton appareil, dans le trousseau sous iOS et dans le Block Store des services Google Play sous Android. Elle peut subsister même après la suppression de l’app. Elle sert uniquement à faire respecter le quota gratuit et ne nous est pas transmise.

### Récupération des données de cartes, de prix et de taux de change

L’app télécharge ces données directement auprès des fournisseurs mentionnés ci-dessous. Pour des raisons techniques, les fournisseurs reçoivent nécessairement ton adresse IP, l’heure, le fichier demandé et éventuellement le type d’appareil et le système d’exploitation. Nous n’envoyons aucune donnée de scan ou de collection. Certains fournisseurs livrent leurs données via des réseaux de diffusion de contenu (CDN) comme Cloudflare ; ta requête peut donc passer par des serveurs situés dans différents pays. Les fournisseurs traitent ces informations sous leur propre responsabilité, conformément à leurs propres dispositions en matière de protection des données.

| Fournisseur | Usage | Exploitant / siège |
| --- | --- | --- |
| [YGOPRODeck](https://ygoprodeck.com/privacy-policy/) | Données de cartes Yu-Gi-Oh!, prix américains (TCGplayer) | Pays inconnu, voir chiffre 4 |
| Cardmarket | Price Guide public (Yu-Gi-Oh! et Pokémon) | Sammelkartenmarkt GmbH & Co. KG, Berlin, Allemagne |
| [Frankfurter](https://frankfurter.dev/) | Taux de change de la Banque centrale européenne | Projet open source, diffusé via Cloudflare. Ne collecte aucune donnée personnelle selon ses propres indications. |

Le catalogue de cartes Pokémon provient de [TCGdex](https://www.tcgdex.net/privacy-policy) (licence MIT) et est inclus dans l’app. L’app n’établit pour cela aucune connexion avec TCGdex.

Si tu touches un lien dans l’app, par exemple « Voir sur Cardmarket » pour une carte, la gestion de l’abonnement ou sortup.ch, la page s’ouvre dans ton navigateur ou dans l’app du store. Pour Cardmarket, l’app transmet alors le nom de la carte comme terme de recherche. À partir de là, les dispositions de protection des données du fournisseur concerné s’appliquent.

### Reconnaissance de texte avec Google ML Kit

Pour la reconnaissance de texte, l’app utilise ML Kit de Google. La reconnaissance s’effectue sur l’appareil ; les images de la caméra et le texte reconnu ne sont pas transmis à Google. ML Kit envoie toutefois des données techniques de diagnostic et d’utilisation à Google : fabricant de l’appareil, modèle, version et build du système d’exploitation, nom et version de l’app, valeurs de performance comme la durée de traitement, la configuration technique (p. ex. format et résolution de l’image), événements et codes d’erreur ainsi qu’un identifiant par installation. Cet identifiant n’est pas destiné à t’identifier de manière univoque, ni ton appareil. Google transmet les données de manière chiffrée, les utilise pour le diagnostic et l’analyse de ML Kit et, selon ses propres indications, ne les transmet pas à des tiers. Cette transmission ne peut pas être désactivée dans ML Kit.

### Achats et abonnements

Les achats passent par Google Play ou l’App Store. Google et Apple traitent tes données de compte et de paiement sous leur propre responsabilité. L’app interroge ton statut d’abonnement directement auprès du store et l’enregistre localement (valable jusqu’à 7 jours sans Internet). Via les consoles développeurs, nous recevons des informations sur les achats, comme le numéro de commande, le produit, la date, le pays, le montant et le statut, mais aucune donnée de paiement. Nous utilisons ces informations pour gérer les achats et les abonnements, répondre aux demandes à ce sujet et tenir notre comptabilité. Si tu utilises un code promotionnel dans l’app, l’app le vérifie sur ton appareil. Sur Android, lors de cet achat d’abonnement et des suivants, elle transmet aussi à Google Play le code et un numéro aléatoire propre à cette installation. Nous pouvons ainsi évaluer combien d’abonnements proviennent d’un code et combien de temps ils durent, par exemple pour rémunérer des partenaires. Ce numéro ne contient aucune information sur toi. Tu souscris ensuite la semaine gratuite dans le store ; la présente section s’applique également à cela.

### Feedback

Après une série de scans d’au moins 5 cartes, tu peux nous donner un feedback de manière facultative. L’app envoie uniquement ta note en étoiles (1–5) et ton texte (300 caractères au maximum) à une fonction cloud chez Google Cloud à Zurich (Suisse). La version de l’app, l’appareil, le système d’exploitation et le niveau d’abonnement ne sont pas transmis. La fonction transfère le feedback via notre service e-mail Hostpoint à support@sortup.ch et ne l’enregistre pas elle-même. Pour des raisons techniques, Google Cloud voit ton adresse IP et supprime les journaux d’accès après 30 jours au plus. L’exploitation et la maintenance des fonctions cloud sont assurées par un prestataire informatique en Suisse que nous avons mandaté en tant que sous-traitant. Il ne peut traiter les données que sur notre mandat.

Si l’envoi direct échoue, par exemple sans connexion Internet, ton app de messagerie s’ouvre avec un message préparé. Celui-ci contient en plus la version de l’app, le système d’exploitation (iOS ou Android) et le niveau d’abonnement. Tu vois ce qu’il contient avant de l’envoyer. Comme le message part de ta propre boîte mail, nous recevons alors aussi ton adresse e-mail. Nous utilisons le feedback pour améliorer l’app et, le cas échéant, pour te répondre.

Si tu donnes 4 ou 5 étoiles, l’app te propose d’évaluer SortUp dans l’App Store ou sur Google Play. Cette évaluation passe entièrement par Apple ou Google ; nous ne recevons aucune donnée de ta part.

### Contact par e-mail

Si tu nous écris, nous traitons ton adresse e-mail et le contenu de ton message afin de répondre à ta demande. Notre service e-mail est Hostpoint SA en Suisse.

### Sauvegardes, fichier de sauvegarde et partage

Selon les réglages de ton appareil, ta collection (les sessions avec les cartes scannées) et tes réglages sont intégrés à la sauvegarde de l’appareil de ton compte Google ou Apple. Les données de cartes et de prix téléchargées en sont exclues, car l’app peut les recharger à tout moment. Nous n’avons pas accès à ces sauvegardes. Une sauvegarde de l’appareil ne permet toutefois pas toujours de récupérer tes sessions :

- **iPhone :** si tu supprimes l’app et la réinstalles depuis l’App Store, tes sessions sont perdues, même avec une sauvegarde iCloud. La sauvegarde n’intervient que si tu restaures un iPhone entier, par exemple lors du passage à un nouvel appareil.
- **Android :** si tu réinstalles SortUp depuis le Play Store, tes sessions ne reviennent que si la sauvegarde Google est activée. Elle s’effectue environ une fois par jour ; les modifications des dernières heures peuvent donc manquer. Si tu installes l’app à partir d’un fichier téléchargé (APK), les sessions sont perdues.
- **Les deux :** si tu réinitialises ton téléphone ou passes à un nouveau sans sauvegarde, tes sessions sont perdues.

Seul un fichier de sauvegarde te protège contre tous ces cas. Avec Pro, tu peux le créer sous Réglages › Sauvegarde. Il contient tes sessions et tes modèles, n’est créé que si tu le déclenches toi-même et se trouve là où tu l’enregistres. Nous ne le recevons pas. L’endroit où tu enregistres le fichier et les personnes avec qui tu le partages relèvent de ton choix. Tu peux restaurer un fichier de sauvegarde même sans abonnement. Nous ne répondons pas des sessions perdues dans le cadre des conditions d’utilisation (chiffres 11 et 12 des [CG](agb.html#deine-verantwortung)).

Tu ne partages l’export en texte ou en CSV et le journal de scan que si tu le déclenches toi-même. La politique de confidentialité de l’app de destination choisie s’applique.

### Site web sortup.ch

Le site web est hébergé sur GitHub Pages (GitHub, Inc., États-Unis, une entreprise de Microsoft). Hostpoint SA (Suisse) fournit uniquement le domaine et l’e-mail. À chaque visite, GitHub enregistre ton adresse IP à des fins de sécurité, même si tu n’as pas de compte GitHub. La durée est fixée par GitHub, voir le [GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). Nous n’avons pas accès à ces journaux. Le site ne pose aucun cookie, n’utilise aucun outil d’analyse et ne charge rien depuis des tiers.

### Liste d’attente

Avant le lancement, tu pouvais t’inscrire sur une liste d’attente sur sortup.ch. Depuis que SortUp est disponible dans l’App Store et sur Google Play, le formulaire n’existe plus et nous n’acceptons plus de nouvelles inscriptions. Si tu t’es inscrit, ton adresse e-mail et, si tu l’as indiqué, ton type de téléphone (iPhone ou Android) se trouvent dans notre boîte support@sortup.ch chez Hostpoint. Les informations ont été transmises par une fonction cloud chez Google Cloud à Zurich, qui n’a rien enregistré elle-même. Ses journaux d’accès sont régis comme pour le feedback. Nous utilisons tes informations uniquement pour t’informer du lancement de SortUp et t’envoyer le bon lien vers le store. Chacun de ces e-mails indique comment te désinscrire. Tu peux te désinscrire à tout moment par e-mail à <support@sortup.ch>. Nous supprimons la liste d’attente au plus tard 3 mois après le lancement officiel de SortUp.

## 4. Communication à l’étranger

Certains des destinataires mentionnés se trouvent hors de Suisse :

- **Suisse :** la fonction cloud pour le feedback fonctionne dans la région Google Cloud de Zurich. L’e-mail et le domaine sont chez Hostpoint en Suisse.
- **UE/EEE (Allemagne pour Cardmarket) :** selon l’annexe 1 de l’ordonnance sur la protection des données (OPDo), ces États offrent un niveau de protection adéquat.
- **États-Unis :** Google (ML Kit, Google Cloud) et GitHub (site web) ont leur siège aux États-Unis. Les entreprises américaines certifiées selon le Swiss-U.S. Data Privacy Framework sont considérées comme offrant une protection adéquate. Google LLC est certifiée selon ce cadre, et GitHub s’y réfère également dans son Privacy Statement. Nous fondons la communication à Google et à GitHub sur ce cadre.
- **Autres États ou États inconnus :** YGOPRODeck n’indique pas clairement son exploitant ni l’emplacement de ses serveurs. En outre, les sources de données peuvent diffuser leurs données dans le monde entier via des réseaux de diffusion de contenu (p. ex. Cloudflare). Ta requête peut donc aussi être traitée dans des États n’offrant pas un niveau de protection adéquat. Nous fondons cette communication sur l’art. 17, al. 1, let. b, ch. 1 LPD : elle est en relation directe avec l’exécution du contrat d’utilisation conclu avec toi, car sans ces requêtes l’app ne peut charger aucune donnée de cartes, de prix ni de taux de change.

## 5. Durée de conservation des données

- Données dans l’app : jusqu’à ce que tu les supprimes ou désinstalles l’app. Tu supprimes les copies dans la sauvegarde de ton appareil dans les réglages de sauvegarde de celui-ci.
- Compteur de scans gratuits : remis à zéro tous les 7 jours, il peut subsister dans la mémoire du système d’exploitation même après la suppression de l’app.
- Fichiers de sauvegarde : restent chez toi jusqu’à ce que tu les supprimes toi-même.
- E-mails et feedback : jusqu’au traitement de ta demande, puis 24 mois au maximum.
- Liste d’attente (y compris les e-mails transférés) : jusqu’à ce que tu te désinscrives, au plus tard 3 mois après le lancement officiel de SortUp.
- Journaux des fonctions cloud (avec adresse IP) : 30 jours au maximum.
- Journaux serveur du site web : fixés par GitHub.
- Informations d’achat : ce qui est nécessaire à la comptabilité, 10 ans (obligation légale de conservation, art. 958f CO). Les autres informations, dès qu’elles ne sont plus nécessaires à la gestion de l’abonnement.
- Pour les autres fournisseurs tiers, leurs propres délais s’appliquent.

## 6. Sécurité des données

L’app, le site web et les fonctions cloud ne transmettent des données que sous forme chiffrée (HTTPS). Les données locales se trouvent dans la mémoire protégée de l’app sur ton appareil. Comme il n’y a pas de comptes, nous traitons aussi peu de données personnelles que possible. Pour les données que nous traitons, nous prenons des mesures de protection techniques et organisationnelles appropriées. Une sécurité absolue n’existe toutefois pas pour la transmission et le stockage de données.

## 7. Pas de décisions individuelles automatisées

SortUp ne prend aucune décision individuelle automatisée au sens de l’art. 21 LPD. L’estimation de prix est un outil et non une décision te concernant.

## 8. Tes droits

Tu disposes des droits prévus par la loi suisse sur la protection des données. Il s’agit notamment du droit d’accès à tes données (art. 25 LPD) et, dans la mesure prévue par la loi, de leur remise ou transmission (art. 28 LPD), de leur rectification et de leur effacement. Tu peux en outre t’opposer expressément à un traitement (art. 30, al. 2, let. b LPD). Pour ce faire, écris à <support@sortup.ch>. Nous pouvons demander une preuve d’identité. Nous ne connaissons pas les données sur ton appareil, dans tes sauvegardes et dans tes fichiers de sauvegarde. Tu les supprimes toi-même. Tu peux toujours faire valoir tes droits auprès de nous pour les traitements dont nous sommes responsables. Pour les traitements que Google, Apple, GitHub ou les sources de données effectuent sous leur propre responsabilité, tu peux en outre t’adresser directement à ces fournisseurs.

Tu peux également adresser une dénonciation au Préposé fédéral à la protection des données et à la transparence (PFPDT, Feldeggweg 1, 3003 Berne, [www.edoeb.admin.ch](https://www.edoeb.admin.ch)).

## 9. Âge

SortUp s’adresse aux personnes de 16 ans et plus et n’est pas destiné aux personnes plus jeunes.

## 10. Modifications

Nous adaptons la présente politique de confidentialité lorsque l’app ou le droit changent, et dans tous les cas avant d’introduire de la publicité ou de nouveaux services tiers. La version publiée sur sortup.ch fait foi.

# Pièges rencontrés (à relire avant chaque rendu)

- **Chromium de Playwright ne lit pas le H.264** : vidéos de fond et vitrines en WebM VP9 (`-g 10` pour des recherches rapides).
- **Le ffmpeg du Mac (Homebrew) n'a souvent ni `drawtext` ni `libass`** : textes en HTML (moteur) ou en PNG + ffconcat, jamais via ffmpeg.
- **zsh ne découpe pas les variables** : `node tools/stills.mjs 169 $TS` passe UN seul argument → écrire `${=TS}`.
- **Ne jamais écrire avec ffmpeg dans le fichier qu'on lit** (`-i audio/voice.wav … audio/voice.wav` l'a vidé) : sortie dans un autre fichier.
- **Python** : le python système de macOS a parfois numpy + Pillow et celui de Homebrew non ; mettre mlx-whisper dans un environnement dédié.
- **Noms de variables** dans le moteur : ne pas appeler une fonction `s1()` si une scène s'appelle `s1` (« already declared », page blanche).
- **BSD sed** (macOS) ne connaît pas `\b` : remplacements complexes en python ou perl.
- **Masques de titres** (`overflow: hidden`) : un texte trop large est coupé net → réduire la police par format.
- **Timings** : une scène qui finit juste quand la voix finit sa phrase ne laisse rien voir (un site qui se charge) → respiration (`inserts`).
- **Clones de voix** : certains récitent un autre texte → toujours transcrire la prise avant de l'utiliser.
- **Transitions** : la première bande d'un balayage a la couleur du fond suivant ; même couleur que la scène = on croit à un texte coupé.
- **`background-clip:text`** ne suit pas les lettres transformées : pour une photo dans des lettres animées, un fond par lettre.
- **Traînées et particules** : les recalculer depuis les positions passées à l'instant t (pas d'état accumulé) pour un rendu image par image exact.
- **Images IA reçues** : noms décalés d'un rang, personne qui ne correspond pas au public → vérifier avant le rendu.
- **Deux sessions / personnes sur le même projet** : l'une change la voix ou la timeline pendant que l'autre livre → une seule à la fois,
  et vérifier `timeline.js` et la durée des rendus avant de livrer.
- **Téléchargements depuis un studio en ligne** : certaines URL exigent la session du navigateur (curl échoue) → télécharger depuis le navigateur.
- **« Executable doesn't exist » au rendu** : le cache `~/Library/Caches/ms-playwright` a disparu (nettoyage disque) → repli sur le Chrome
  installé : `chromium.launch(fs.existsSync(cache) ? {} : { channel: 'chrome' })` ; en tâche automatique, ne rien télécharger sans accord
  (la vraie réparation est `npx playwright install chromium`).
- **Vidéo « floue » signalée par TikTok** : plans recadrés en vertical dans une source 1080p (bande de 608 px agrandie ×1,8). Prendre la source
  4K (yt-dlp : format le plus haut, `--download-sections` pour ne prendre que les passages utiles) ; le rendu reste en HD 1080×1920 (jamais de 4K, Roosevelt 29/10).
- **Fichiers temporaires** des outils (mix, planches) : dans `.tmp/` du projet, pas dans /tmp (vidé, partagé entre projets).
- **Livrables dérivés** (PDF du script, vidéo sans voix) calés sur une ancienne durée : les refaire à chaque nouvelle version.
- **Dossiers déplacés** (rangement) : les outils qui surveillent des chemins fixes (récolte, tâches planifiées) ratent les projets sans erreur visible ; mettre à jour leurs racines le jour même.
- **Plans vidéo dans le moteur** : extraits en séquences d'images (25 i/s) lues image par image, calage exact au rendu.
- **Contrôle de la voix par transcription** : les chiffres (transcrits en chiffres) et les noms de langues locales font croire à une mauvaise prise ;
  réécouter avant de refaire, et faire écouter au client les mots locaux douteux.
- Nom de marque mal transcrit par la vérification (orthographe anglaise à la place du nom) : réécouter et faire écouter, ne pas refaire la prise à l'aveugle.
- Tâche planifiée d'une série quotidienne disparue du planificateur : vérifier la veille qu'elle existe encore, sinon l'épisode du jour manque.
- **Verrou de montage oublié** : un rendu interrompu laisse le verrou et bloque les passages suivants pendant des heures. Dans chaque script de rendu,
  `trap 'rm -rf $VERROU' EXIT` au début : le verrou part même en cas d'échec.
  Avant de supprimer un verrou jugé abandonné (plus de 3 h), regarder si un ffmpeg de l'autre série tourne encore : sinon deux rendus se battent pour la machine et l'autre vidéo peut sortir coupée.
- **Tâche automatique dont l'heure est imposée par un autre outil** (passages à heures fixes) : avant midi = rattrapage de l'épisode du jour seulement
  (rien si déjà livré), après midi = épisode du lendemain ; un fichier de passage (moins de 4 h) empêche deux passages de travailler en même temps.
- **Résultat publié sans avoir été écouté en entier** : écouter (ou faire écouter) tout ce qui sort d'un modèle avant de le mettre en ligne ou en vidéo.
- **Texte en dégradé avec espacement négatif** : le dégradé est peint dans la boîte du texte, la première lettre peut être coupée. Ajouter une marge intérieure et vérifier en image fixe.
- **Bruitages générés** : imposer une durée fait échouer la génération ; générer sans durée puis couper au montage.
- **Plusieurs séries automatiques partagent un verrou de montage** : un rendu peut attendre plus de 90 min et l'épisode sort en retard ; étaler les heures de passage.
  Quand le verrou ne vient pas : finir tout ce qui ne demande pas de rendu (voix, mixage, planches regardées, contrôle sans MP4, miniature, textes de publication), puis écrire dans l'état la commande de rendu exacte qui reste : le rattrapage n'a plus qu'à rendre et contrôler, sans rien régénérer (pas de crédits de voix dépensés deux fois).
- **Disque presque plein** pendant une série quotidienne : garder les MP4 seulement dans le dossier de livraison, retirer les doublons.
- **Tâches de voix lancées en parallèle** : le service dépasse le délai ; les lancer et les vérifier une par une.
- **Plateforme de cours** : mention « contenu fait avec l'IA » exigée en PREMIÈRE ligne de la description, vidéo d'aperçu limitée en poids (recompresser sous 10 Mo) : sinon le cours revient en évaluation.
- **Voix choisie sans l'avis du public** : sur un cours entier, deux voix refusées après coup (« trop robot, trop lente ») ont coûté ≈ 70 000 crédits ; faire écouter UNE leçon pilote à quelques personnes du public avant de voixer le reste.
- **Chiffre dit par la voix différent du script** (« cent dollars » pour « cent dix ») : la transcription l'attrape si on compare les nombres, réécouter chaque chiffre avant l'envoi.
- **Plateforme de cours** : le sous-titre ne doit pas parler d'argent ni de moyens de paiement (alerte « références à l'argent ») ; anonymat contrôlé par OCR de toutes les images + transcriptions avant l'envoi.
- **Rendu coupé par une machine surchargée ou redémarrée** : les MP4 sont tronqués mais existent, et l'étape suivante (dossier de publication) peut les croire prêts ; toujours relancer le contrôle (durée, QR, LUFS) juste avant de marquer « prêt ».
- **Captures d'un site en ligne avec des données réelles** (comptes, numéros, prix) : rejouer la page en local avec une API simulée et des données fictives, puis le signaler au client.
- **Passage automatique qui ne laisse aucune trace** (ni dossier, ni ligne d'état) : on ne sait pas s'il a planté ou s'il n'a pas démarré, et l'épisode manque. Écrire une ligne d'état dès la première minute du passage ; si un épisode manque, le dire franchement dans le suivant.
- **Mot inventé ou nom de produit à prononcer** : la transcription ne tranche pas (elle le découpe en sigle ou en mot courant) ; l'écrire comme il se dit pour la voix, écouter chaque prise et garder la plus proche ; corriger l'affichage à part.
- **Passage de nuit tué par un redémarrage** : le passage suivant doit reprendre là où il s'est arrêté (prises déjà faites gardées) et finir avant l'heure de publication, puis refaire tous les contrôles.
- **Capture d'une section d'un site en ligne** : sa position change selon la page et la fenêtre ; la repérer par son texte (TreeWalker sur les nœuds texte + `getBoundingClientRect`) puis découper autour, plutôt qu'avec des coordonnées fixes.
- **Publication d'une série reportée par l'outil** (échec d'ouverture de YouTube Studio, épisodes repoussés au lendemain) : programmer chaque nouvel épisode APRÈS le dernier reporté, sinon la série sort dans le désordre.
- **Enregistrements d'écran d'un téléphone** : couper le bandeau du haut sur tous les plans (notifications avec des noms, pubs, autres alertes), retirer centre de contrôle et réglages du compte (nom, numéro, serveur) ; écarter tout enregistrement d'un autre compte ou d'une autre opération.
- **Moment non filmé dans une preuve** (entrée, 1er objectif) : le montrer par l'image juste après et la ligne de l'historique, jamais le reconstituer ; seuls les chiffres lus à l'écran sont affichés, compte démo dit tel quel.
- **Un chiffre retiré du discours** (« 5 ans » → « plusieurs années ») : le changer partout à la fois, prises de voix concernées, textes à l'écran ET captures du site (remplacement au moment de la capture) ; puis signaler au client la page en ligne qui dit encore l'ancien chiffre.
- **Prise de voix qui récite un tout autre texte (publicité, texte d'un autre client)** : la ranger dans `audio/prises-incident/` avec l'identifiant de la tâche, la refaire, et compter les cas dans le journal ; sans ces preuves, impossible de signaler le défaut au service de voix.
- **Moteur qui lit un seul fichier de données** (`conseil.js` réécrit avant chaque rendu) : poser un `flock` autour de l'écriture ET du rendu, sinon deux épisodes rendus en même temps (routine + passage à la main) mélangent leurs données.
- **Chiffre dérivé d'un taux** (probabilité d'une série de pertes) : le recalculer à partir du taux exact de la source (34 % de réussite, pas un 45 % arrondi). Avec 45 %, 5 pertes d'affilée paraissent arriver 1 fois sur 20 au lieu de 1 fois sur 8 : une vidéo publique affiche alors un chiffre faux que personne ne vérifie.
- **Exemple chiffré avec un gain non donné** (« petits gains » sans chiffre) : le spectateur ne peut pas refaire le calcul affiché. Écrire le gain moyen et la perte moyenne en R sur la carte, même pour un cas qui perd. Vérifié le 05/12 : 70 % avec -0,09 R suppose un gain de 0,3 R ; 60 % avec +0,20 R suppose 1 R gagné contre 1 R perdu.
- **Chiffre arrondi à l'écran** (1 728 variantes écrit « plus de 1 600») : arrondir vers le bas et dire « plus de » ; garder le chiffre exact dans la fiche source. Pourquoi : un arrondi vers le haut, ou sans « plus de », ne se vérifie pas et discrédite toute la série dès qu'un spectateur refait le compte.
- **Source citée qui n'existe plus** (fichier de backtest DAX absent de `TRADING/` au 07/12) : vérifier que le fichier source existe avant d'écrire le conseil ; sinon le chiffre publié n'a plus de preuve, et personne ne peut le recontrôler. Garder l'entrée de la banque, barrée avec sa raison, pour ne pas la refaire.
- **Période ou variante abrégée à l'écran** (« 2021-23 », « Or, 144 variantes ») : écrire la période en entier et dire quelle variante est montrée. Pourquoi : une étiquette courte laisse le spectateur deviner ce qui est mesuré, et un chiffre qu'on ne peut pas situer paraît suspect.
- **Mot flou à la place d'un chiffre connu** (« gain proche de zéro » alors que la source donne +1,5 R sur 246 trades) : écrire le chiffre à côté du mot, ou ne pas écrire le mot. Pourquoi : le spectateur ne peut pas juger « proche de zéro », et le chiffre exact est celui qu'il pourrait vérifier.
- **Comparaison écrite sans calcul** (« frais pas doublés » alors que le glissement passe de 0,10 $ à 0,20 $) : calculer le ratio de chaque valeur avant d'écrire « doublé », « moitié » ou « deux fois ». Sinon écrire les deux valeurs, ou ne rien dire. Pourquoi : la banque de sujets sert de source, et une phrase fausse dans la banque finit à l'écran ou dans une fiche client.
- **Pratique du client affirmée à partir d'un test** (« chez nous, le risque par trade reste petit » alors que la source est un test sur un robot) : n'écrire que ce qui est vérifié sur la pratique réelle, ou le dire comme le test (« dans ce test, 1,25 % »). Pourquoi : la phrase engage la marque sur un réglage que la source ne prouve pas.

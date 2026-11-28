# Livrer

- Dossier `renders/livraison/`, noms explicites : `CLIENT-sujet_<voix>_<format>.mp4` (ex. `MARQUE-formation_voix2_9x16.mp4`).
- **Par défaut : le 9:16 seul**, en deux versions : **voix + musique** et **musique seule** (texte à l'écran + whooshes) : sur mobile
  le son est coupé par défaut, et les campagnes publicitaires ont besoin des deux. Les autres formats seulement sur demande.
- Pubs qui tournent des mois : version **intemporelle** (sans date ni prix promo).
- Vérifier chaque fichier : durée identique entre versions et formats, taille, −14 LUFS, une image par scène regardée.
- **Toujours signaler au client ce qui est inventé** : chiffres d'exemple dans les interfaces, maquette d'un site, conversation fictive.
- Une version écartée (ancienne voix, v1 refusée) va dans `versions/`, jamais à côté de la livraison (risque d'envoi par erreur).
- Avant de montrer un client (vitrine, formation, portfolio) : son accord.
- Après la livraison : garder une copie pédagogique du projet (`GUIDE.md` + dossiers 01 à 10) et reporter les leçons dans ce skill
  (`APPRENTISSAGE.md`).
- **Vidéo d'une série déjà publiée par le client** : on n'y touche plus ; une correction de fond s'applique à l'épisode suivant (un épisode refait AVANT
  publication garde l'ancienne version dans `versions/`).
- **Miniature YouTube d'une série** : page HTML 1280×720 aux couleurs de la marque (sans image d'IA), 2-3 lignes courtes de l'idée du jour, un mot en couleur
  d'accent, sans le nom de la marque (le logo y est) : identique d'un jour à l'autre, donc la série se reconnaît.
- **Coût réel** : noter dans `cout.json` de chaque vidéo les crédits voix, musique, vidéo générée et le temps passé : c'est la base des prochains devis.
- **Vlog d'événement** (rushes du client + narration) : deux versions, même image, son remplacé : AVEC voix off et SANS voix off ; dans la version sans,
  la narration reste écrite à l'écran et les prises de parole en son direct sont gardées. Le client choisit sans nouveau rendu d'image.
- **Pub motion SANS voix off** (demandée en plus de la version parlée) : même image, un mixage de plus : musique pleine, sans la baisser sous la voix,
  et bruitages d'interface remontés d'environ 4 dB ; chaque idée doit déjà être écrite à l'écran, sinon la version muette ne raconte rien.
- **QR contrôlé sur le MP4 final** (jsQR sur une image extraite, aussi réduite à 360 px de large pour simuler un petit écran) avant tout envoi.
- **Rendus image seule à part** : les ranger dans `renders/_image-seule/`, poser ensuite chaque mixage par script, et contrôler chaque fichier livré (ffprobe + volumedetect) : aucun MP4 muet ne doit se retrouver à portée de main au moment d'envoyer.
- **Dépôt dans une file de publication automatique** (un script par épisode, `mettre-en-file.sh`, déposé tel quel dans la file de rendus) : rendre, refuser si la durée sort de la fenêtre prévue (30 à 60 s pour TikTok), copier la vidéo en `.part` puis la renommer, et écrire `publication.json` en tout dernier : le publieur ne voit l'épisode que quand tout est complet, jamais une vidéo à moitié copiée ni trop longue.

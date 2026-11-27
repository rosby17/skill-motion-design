
- **Vidéo d'explication (actualité, tuto)** : musique ≈ 20 dB sous la voix, bruitages discrets, ducking fort ; à 6 dB sous la voix elle a été
  rejetée (« elle empêche de se concentrer sur l'explication »). Le repère de 13-14 dB vaut pour les spots, pas pour une explication longue.

- **Spot ou vidéo institutionnelle** : ≈ 11 dB sous la voix, compression douce (3:1). À 20 dB sous la voix avec compression 10:1, le client dit « presque pas de musique ».
- **Présentation face caméra (le client parle lui-même)** : musique ≈ 25 dB sous la voix, remontée d'environ 16 dB sur le carton final. À 18 dB (v1), Roosevelt l'a fait baisser : c'est la parole du client qui vend.
- **Pub réseau** : musique dès la première image (sinon la pub paraît sèche), montée ou drop calé sur la révélation.
- Choix de musique : 2 morceaux × 2 versions, chacun mixé avec la vraie voix dans `audio/essais-musique/` ; le client choisit sur le mix, pas sur la piste seule.
- **Fin de musique propre** : garder le corps du morceau jusqu'au logo puis enchaîner la vraie fin du morceau en fondu croisé d'1 s, démarrée ≈ 0,5 s avant le logo : jamais un fondu coupé au milieu d'une phrase musicale.
- **Caler le drop sur le nom du produit** : mesurer l'énergie de la musique par tranches de 50 ms, repérer le drop, puis décaler le départ du morceau (`musicOffset`) pour qu'il tombe sur le titre ; plus fiable que de déplacer le montage.
- **Musique rejetée** : proposer 3 extraits de la bibliothèque du client coupés autour du drop (`audio/propositions/`), il choisit ; le mixage prend le morceau et la position du drop en paramètres (`MUSIQUE=… DROP=…`) pour ne rien recoder.
- **Musique d'une série automatique** : piste choisie par le numéro de l'épisode dans un petit dossier (rotation, pas deux fois la même de suite), prise à 20 s pour sauter l'intro, `sidechaincompress` (seuil 0,03, ratio 6) sous la voix puis `loudnorm` −14 LUFS : aucun réglage à la main d'un épisode à l'autre.

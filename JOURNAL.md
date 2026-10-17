# Journal d'apprentissage du skill

Une entrée par projet ou par jour de travail : ce qui a été appris, ce que Roosevelt a validé ou rejeté.
Les règles durables sont ensuite reportées dans `references/`.

## 2026-10-08 · Enairgie, spot formation PV (v2 → 4 formats) + vitrine Facebook
- **Retours client** : on garde ce qui est validé (voix, musique, ordre) et on applique les retours mot pour mot ; Roosevelt demande
  en plus d'aller « au-delà des standards » → refonte complète du design, même structure.
- **Ce qui a plu** : la v2 (plongée dans la tablette, interfaces vivantes, bento, calendrier, billet, 15 places, téléphone WhatsApp,
  navigateur). Remarque de Roosevelt : « on peut faire mieux en termes de voix off » → 6 essais, il choisit `clone_2680509`.
- **Le public cible** n'était qu'écrit : le client l'a voulu dit par la voix (v3). Leçon : toute info importante est dite ET montrée.
- **4 formats** : moteur paramétré par `?f=`, une mise en page par scène ; 4:5 = carré centré ; 30 i/s pour les réseaux.
- **Vitrine** : 4 formats synchronisés dans une vidéo 4:5 aux couleurs de Roosevelt, pour montrer le savoir-faire aux prospects.
- **Pièges** : zsh `${=VAR}`, ffmpeg qui écrase son entrée, `s1` déclaré deux fois, Chromium sans H.264, transcription qui écrit
  « énergie » au lieu d'« Énairgie », une autre session qui modifie la voix pendant qu'on livre.
- **À faire la prochaine fois** : proposer d'office la variante musique seule pour la campagne ; demander une capture du vrai site du client.

2026-10-10 : rien de nouveau (seul `spot-client-enairgie-4-formats/10-lecons/LECONS.md` listé : copie de ce journal, écrite à l'heure de la récolte du 08/10 ; aucune mémoire modifiée).

## 2026-10-10 · CPL MED, spot « Check-up Gynéco Premium » (flyer → campagne)
- **Rejeté** : images générées par iziVoice (`generate_images`) : « On n'utilise jamais iziVoice pour les images ». Toujours ChatGPT
  (prompt-chatgpt.txt + file). « Tu as GPT » = l'app ChatGPT.
- **Méthode** : flyer = brief complet ; tout ce qui est écrit sur le flyer est dit OU montré. Logo pris au flyer (cercle détouré, fond
  blanchi) faute de fichier HD → à demander.
- **Briques nouvelles** : tracé ECG (`ecgD`) comme fil rouge et transition ; écran d'échographie en canvas (speckle précalculé, 3 images
  en boucle, secteur qui balaie) ; compteur de prix à rouleaux ; visuels de secours (`photo()`) qui laissent le moteur tourner sans images.
- **Voix** : Roosevelt ne veut pas d'aller-retour → 5 essais transcrits, choix d'une voix africaine francophone (Fatou), les autres gardées.

## 2026-10-11 · Règle des formats + CPL MED fertilité v2 « Deux lumières »
- **Règle de Roosevelt** : par défaut, UN seul format, le vertical 9:16 (TikTok / Reels) ; 16:9, carré et 4:5 seulement sur demande.
- **Rejeté** : la v1 du spot fertilité reprenait le moteur et la structure du spot Check-up Gynéco (fond blanc, carte qui se retourne,
  compteur) : « ça ressemble trop au premier, pas innové ». Pour un 2e spot du même client : nouveau concept, nouvelle structure,
  nouvelles animations (ici : nuit violette, deux lumières, chemins 3D, alliances, carrousel 3D, QR en particules, volets, plan néon).

## 2026-10-11 · CPL MED, 2e spot (Bilan fertilité) : « ne copie pas le premier »
- **Rejeté** : reprendre le moteur du spot précédent du même client en changeant seulement couleurs et textes. Roosevelt : « ça ressemble
  trop au premier… tu n'as pas innové… le motion design devait être plus avancé ». Pour une série d'un même client : garder les
  paramètres validés (voix, prononciations, adresse, logo) mais inventer un NOUVEL univers, une nouvelle structure et de nouvelles transitions,
  chaque vidéo plus avancée que la précédente.
- **Briques nouvelles (v2)** : filtre SVG « goo » (deux cellules qui fusionnent), texte géant avec photo dans les lettres (fond par lettre
  car background-clip:text ne passe pas les lettres transformées), écran coupé en diagonale, champ de spermatozoïdes en canvas, transition
  narrative spermatozoïde → ovule → écran, prix en particules (pixels d'un texte rasterisé), carrousel 3D en arc, cadenas qui se ferme,
  QR construit carré par carré (matrice Python qrcode), plan isométrique 3D (box-shadow empilés), vagues liquides en transition.

## 2026-10-11 · Grande mise à jour du skill (toutes les vidéos depuis le début)
- Relu tous les cours (`_formations/*/GUIDE.md`, leçons, briefs, retours), l'analyse de la pub de référence et les mémoires de chaque projet.
- Nouvelles références : `narration-et-script.md`, `analyser-une-reference.md`, `concept-et-briques.md`, `videos-longues.md`,
  `clients-brief-et-retours.md` ; les autres enrichies et rendues neutres (aucun client ni chemin personnel).
- Réglages propres à Roosevelt (voix, charte, dossiers, règles) déplacés dans `prive/REGLAGES.md` ; version publique anonymisée publiée
  par `outils/publier-public.py` (dépôt public `rosby17/motion-design-skill`).


## 2026-10-15 · Récolte : rien de nouveau côté projets
- Les 7 dossiers listés (CPL MED Check-up Gynéco et Bilan fertilité, alternative « Deux qui deviennent un », présentation de la plateforme
  et leurs cours) n'ont aucun fichier modifié après la grande mise à jour du 11/10 au soir : déjà récoltés.
- **Piège nouveau (13/10, vidéos santé longues)** : cache Playwright effacé → tous les rendus HTML plantent ; repli `channel: 'chrome'`
  dans les `tools/*.mjs`, réparation définitive laissée à Roosevelt. Reporté dans `references/pieges.md`. Modèle inchangé.

2026-10-16 : rien de nouveau

## 2026-10-16 · Vidéo d'actu TikTok « Tesla Roadster » (compte Roosevelt)
- **Brief dicté** : « Tesla host » = Tesla Roadster (dictée) → toujours vérifier le sujet par une recherche avant d'écrire.
- **Chiffres** : deux sources se contredisaient (0,81 s chrono sur scène vs < 0,59 s annoncé) → prendre l'annonce officielle et l'écrire
  « selon Tesla · version Rocket » à l'écran.
- **B-rolls d'une marque tierce** : Roosevelt choisit « extraits courts + crédit ». Direct X de 31 min en 4K (16 Mb/s) trop lourd → 480p
  pour repérer (planches 1 image / 15 s puis 1-2 i/s), puis seulement les passages utiles en 1080p (`--download-sections`).
- **Pièges** : coup de fouet appliqué AVANT chaque coupe (tout flou) → ne compter que les coupes passées ; clips officiels avec sous-titres
  intégrés (« Road Mode ») → les masquer ; recadrage vertical d'une voiture entière = capot seul → plan 16:9 posé au centre sur fond flou.
- **Rappel** : répondre en français (Roosevelt l'a demandé).

## 2026-10-17 · Récolte : Tesla Roadster v1.1 et v2 (retours de Roosevelt, 16/10 après-midi)
- **Validé** : l'intro, l'animation, le design, les polices (« j'aime l'animation, j'aime le design »).
- **Rejeté (v1)** : le @ TikTok à l'écran (il finit par « 1 » sur TikTok, pas sur Facebook → confusion dans la recherche) → v1.1 avec le
  nom seul.
- **Rejeté (v1)** : aucune démo laissée visible : la voix parlait par-dessus chaque plan. « Ces deux démos devaient être bien visibles sans
  bavarder. Même si la vidéo va jusqu'à une heure. » → v2 : 2 scènes de démo SANS VOIX (envol + atterrissage 9,6 s ; saut par-dessus un
  camion, 2 angles, 12 s), insérées comme `inserts` de la timeline voix ; même voix, même musique ; v2 = 54,9 s, −14,3 LUFS.
- **Demandé** : sa photo + son nom présents toute la vidéo « comme marque » → signature permanente en haut à gauche (pilule floutée,
  avatar rond dont l'anneau rouge respire avec l'enveloppe de la voix).
- **Brique** : scène « LA DÉMO · SANS COUPE » : même plan flou et sombre en fond, cadre 4:5 net bordé de rouge qui s'ouvre en volet,
  pastille rouge qui clignote, compteur « ● REPLAY 00:SS:II », étiquette d'angle (« ANGLE 1 · PROFIL ») quand on change de prise de vue.
- **Piège (après livraison)** : TikTok a classé la vidéo « basse résolution » → recadrages verticaux pris dans du 1080p puis agrandis.
  Règle : source 4K + rendu 2160×3840 (déjà noté dans `pieges.md`).
- **Modèle** : `render.mjs` et `stills.mjs` reprennent le repli automatique sur le Chrome installé (le projet l'avait, pas le modèle).

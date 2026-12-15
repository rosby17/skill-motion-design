# Journal d'apprentissage du skill

Une entrée par projet ou par jour de travail : ce qui a été appris, ce que Roosevelt a validé ou rejeté.
Les règles durables sont ensuite reportées dans `references/`.

## 2026-11-18 · Vidéo de présentation d'un consultant SEO filmé face caméra (16:9, 2 min 31, v2 validée)
- **Face caméra seul = rejeté** (Roosevelt) : « ne reste pas statique sur sa photo ». Couper vers des plans PLEIN ÉCRAN de vraies captures
  (profil public Upwork, page de service ComeUp, captures fournies par le client, site d'un client cité, avis) avec la personne en
  bulle ronde en bas à droite et les sous-titres en bas : « ça vaut mieux que les paroles ». Captures prises avec Playwright + Chrome
  installé (`channel: 'chrome'`, retina 2x), sections repérées par leur texte (TreeWalker), puis Ken Burns par points clés [t, fx, fy, zoom].
- **Logos officiels** des marques citées (Google, ChatGPT, Perplexity, Grok) : SVG Wikimedia Commons sur pastilles blanches, jamais une pastille de couleur.
- **Pas de bandeau nom/fonction** sur la vidéo : jugé « pas bien fait ».
- **Musique** sous une voix face caméra : 18 dB sous la voix encore « trop fort » ; 25 dB validé.
- **Prix dit faux à l'oral** : couper juste après « ne coûte que », couvrir le temps muet par le prix en plein écran (sinon la personne paraît figée).
  Recadrer les captures pour qu'aucun autre prix (FCFA, $/h) ne contredise celui de la vidéo.
- **Prises avec longues pauses** : coupe automatique sur les silences (silencedetect -40 dB, 0,45 s, marge 0,11 s, plans < 0,4 s jetés)
  + zoom alterné à chaque coupe pour masquer les jump cuts ; Whisper place parfois un mot dans le silence : le décaler.
- **Piège** : un `z-index` posé sur les plans dans un conteneur sans contexte d'empilement les fait passer devant la bulle et les sous-titres
  → donner un `z-index` au conteneur. Enchaîner les plans sans fondu de sortie quand le suivant commence au même instant (sinon on revoit le fond).

## 2026-11-16 · IziVoice Henge, short 9:16 de 30 s
- **Roosevelt refuse le script bavard** : pour un outil visuel, juste un hook avant/après, le nom, une démo, quelques mots forts, musique énergique. Voix de la bibliothèque, pas son clone.
- **Rideau avant/après** : deux suites d'images (ffmpeg 30 i/s) dessinées sur une toile, la seconde découpée par un polygone qui suit une ligne lumineuse avec poignée. Ne marche bien qu'avec des paires au même décor (mode Échange) ; pour le transfert de mouvement, écran coupé en deux.
- **Drop calé sur le titre** : énergie de la musique mesurée par 50 ms, départ du morceau décalé pour que le drop tombe sur le nom du produit.
- **Captures mobiles nettes dans le navigateur intégré** : la fenêtre se réduit parfois et rend des captures en 1x ; vue 750×1624 + `zoom: 2` sur la page = mise en page mobile en 2x.
- **Mot inventé à prononcer** (« Henge ») : la transcription ne tranche pas ; écrire « Hènne-gué » et garder la prise la plus proche.
- **QR vérifié** sur le MP4 (jsQR, même réduit à 360 px de large).

## 2026-11-12 · Gokamo FX, présentation v3 (mise à jour d'une vidéo non validée)
- **Aucun prix dans une pub** (Roosevelt) : « les prix peuvent changer à tout moment ». Ni dans la voix, ni à l'écran, ni dans les captures
  (page des offres retirée, montants effacés dans l'interface ; le script de captures signale tout « $ » restant).
- **Source d'inspiration demandée** : recent.design/websites (filtre par catégorie ; chaque fiche décrit le style). Référence prise :
  Increase (Finance) : chapitres gris perle, typo noire très grasse, marque géométrique 3D. Appliqué en alternant clair / sombre.
- **Logo en volume sans 3D** : 22 couches du symbole en `mask-image` (SVG en data URI, car file:// bloque les masques externes),
  décalées en `translateZ`, de la face en dégradé citron au dos olive ; il tourne en `rotateY` : le volume se lit tout de suite.
- **Retouche d'une application qui a changé** : refaire seulement les phrases touchées (2 prises sur 4), garder accroche, musique et
  ordre ; rejouer une carte réservée aux connectés en simulant son API dans Playwright (`page.route`) avec des données fictives.

## 2026-11-04 · École de la Fiscalité (Kaspy), retours après validation
- **Bordure colorée sur le côté des cartes** (`borderLeft` d'accent) : Roosevelt la refuse partout, « ça fait trop IA ». Distinguer
  une carte par l'ombre, l'icône, la couleur du numéro ; jamais de barre latérale.
- **Chiffres inventés** : « des dizaines de diplômés » n'était pas dans le document du client, il a corrigé en « centaines ».
  Ne jamais estimer un chiffre de résultats : le demander ou ne pas le dire.
- **Noms de plateformes** : « E-Impôts » se dit « i-impôts » en Côte d'Ivoire ; la voix lisait « eu ». Écrire la prononciation
  dans le texte de la voix (« sur "I" impôts »), l'écran garde l'orthographe. Vérifiable sans écouter : F2 de la voyelle
  (≈ 1 300 Hz pour « eu », > 2 000 Hz pour « i »).
- **Noms anglais dans une voix française** : « Kaspy Corporation » lu « corpora-sion » ; le client veut l'anglais. Écrire
  la prononciation dans le texte de la voix (« Corporéïcheune »), l'écran garde l'orthographe.
- **Texte en dégradé coupé** (`background-clip:text` + `letter-spacing` négatif) : le bord du glyphe sort de la boîte et n'est
  pas peint. Ajouter `padding` + `margin` négative de même valeur.
- **Exposant « 3e »** géant : le « e » trop haut et trop loin du chiffre paraît détaché ; l'aligner sur le haut du chiffre, plus petit.
- **Musique inaudible** : volume 0,3 + compression 10:1 sous une voix continue = musique 20 dB sous la voix, le client « n'entend
  presque pas de musique ». Viser ≈ 11 dB sous la voix (volume 0,6, compression 3:1) et le MESURER (LUFS musique compressée vs voix).
- **Voix de la bibliothèque iziVoice** : ralenties à 0,845 par défaut (MiniMax), compter ×1,12 au calage pour un débit naturel.
- **Retouche de voix sans tout refaire** : regénérer seulement les phrases touchées avec la même voix, les insérer au milieu des
  silences d'origine en gardant les pauses et le niveau (RMS), puis retranscrire et recaler : les scènes suivent les cues.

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

## 2026-10-21 · École de la Fiscalité v2 (retours client + Roosevelt)
- **Rejeté (client)** : la v1 ne citait que 4 modules sur 17, « pas les plus pertinents » ; « la vidéo ne l'aide pas ». Leçon : quand le
  brief est un document complet (TDR), TOUT le programme doit être dit ET montré ; relire le document page par page avant d'écrire.
- **Brique** : parcours « ligne de métro » (stations = modules, chapitres, compteur « 06 / 17 », barre en segments) + vue d'ensemble en grille.
- **Voix en panne** : moteur monté sur une voix provisoire du Mac (`say -v Thomas`), puis remplacée par 4 prises iziVoice ; `tools/aligner.py`
  aligne `cues.txt` (id|texte|texte tel que Whisper l'écrit : chiffres) sur la transcription → recalage automatique.
- **Rejeté (Roosevelt)** : intro sans bruitages, ambiance sonore trop pauvre, musique de la v1, logo minuscule dans une pastille blanche.
  → mots géants qui claquent + impacts/tampons/fouets/glitch, ~100 bruitages calés sur les cues, musique iziVoice avec drop calé sur le titre,
  logo SANS fond et grand (version « Corporation en blanc » pour les fonds sombres, fondu selon la scène).
- **Pièges** : zsh `$n:l` dans une chaîne (écrire `${n}`) ; loudnorm en une passe sort à −13 LUFS → corriger le gain après mesure.
- **Rejeté (Roosevelt, son)** : « le volume est trop bas, on écoute à peine ». Cause : les prises iziVoice d'une même voix sortaient à −29 LUFS
  (prises 1-3) et −15 LUFS (prise 4). Règle : mesurer CHAQUE prise (ebur128) et la ramener à ~−16 LUFS avant l'assemblage (gain après le
  découpage des silences pour garder le calage), compresser la voix, musique ≈ 13 dB sous la voix (mesurer pendant la parole vs les pauses).

## 2026-10-22 · Récolte : École de la Fiscalité v2 (voix clonées, intro refaite, voix du client)
- **Voix** : clone de Roosevelt (21/10 soir) puis clone de M. Kessé, le formateur, créé à partir d'un vocal WhatsApp de 16 s (22/10 matin).
  L'outil iziVoice « hd » tourne en réalité sur MiniMax speech-02-hd : impossible de choisir le moteur (Roosevelt voulait le Turbo).
- **Rejeté (client + Roosevelt)** : la voix off, quelle qu'elle soit (« il aime la vidéo, pas la voix »). Le client enregistre lui-même :
  livraison d'un PDF du script (19 phrases, temps de chaque phrase, conseils d'enregistrement) + de la vidéo SANS voix ; à réception, on
  cale sa voix avec `tools/aligner.py`, puis mix + rendu.
- **Piège** : le PDF du script et la vidéo sans voix étaient calés sur une durée (2 min 38) qui a changé ensuite (2 min 27, puis 2 min 34
  avec la nouvelle intro) → à refaire à chaque changement de durée.
- **Rejeté (Roosevelt)** : l'intro en liste de mots (« Redressement. Pénalités. Contrôle fiscal. ») n'accroche pas. Nouvelle intro mise en
  scène : téléphone qui vibre, notification des impôts, « Êtes-vous prêt ? », 2 erreurs, facture en FCFA qui grimpe, « La bonne nouvelle :
  la fiscalité, ça s'apprend », puis la citation (gardée).
- **Musique** : nouvelle piste iziVoice « Audit Horizon », prise du début, 8 mesures sautées au milieu ; 5 bruitages iziVoice faits pour
  l'intro (vibreur, notification, cœur, compteur, révélation).
- **Prises assemblées** : décalage de chaque prise noté dans `decalages-<voix>.json` (refaire une prise sans tout recaler).
- **Outils** : `mix.mjs` et `sheet.py` écrivent dans `.tmp/` du projet (plus dans /tmp) ; `render.mjs` se rabat sur Chrome (déjà au modèle).
- **Modèle** : `tools/aligner.py` ajouté (cale un `cues.txt` sur la transcription au mot près, interpole chiffres et noms propres).

## 2026-10-22 · Roosevelt Mogo, réel actu « PHP2Shell » (faille PHP critique)
- **Demande** : réel vertical d'actu tech « comme la vidéo Tesla », mais Roosevelt a précisé en cours de route : « pas forcément tout motion design, il faut un peu de réalisme — images, vidéos, illustrations d'Internet, terminal, exploit ». → mélange de vrais plans récupérés sur le web ET de motion design, pas 100 % recréé.
- **Vrais plans** : démos officielles de l'exploit par Wiz Research récupérées sur YouTube (yt-dlp, 3 clips WordPress/Joomla/Drupal 18 s, terminal `PRE-AUTH RCE CONFIRMED`), ré-encodées en VP9 pour un calage image exact ; bannière + schémas RCE/mémoire de l'article Wiz (datocms-assets, pleine résolution) ; captures en direct via un petit `tools/capture.mjs` Playwright (impots.gouv.fr en page de maintenance, alerte php.net, presse FR) avec masquage des bandeaux cookies sans les accepter. Crédits à l'écran par scène (« Démo : Wiz Research », « Source : php.net »…).
- **Vérifier les faits avant d'écrire** : l'audio dicté disait « 70 % des sites, impôts + Météo France down » — tout confirmé par WebSearch (Wiz, Sansec, CERT-FR, presse FR) : PHP2Shell, CVE-2026-109618/-109619, CVSS 9,2, correctif 21/10, versions 8.2.35/8.3.36/8.4.27/8.5.12.
- **Métaphore pédagogique** : le use-after-free expliqué par un « bureau à guichets » (workers PHP) qui oublie de ranger un dossier → le pirate glisse le sien à l'adresse libérée. Brique motion design neuve (guichets, dossier jaune qui circule, dossier rouge du pirate, flèche d'adresse, flash d'erreur), pilotée par les cues.
- **Voix** : minimax (clone) prononçait mal « PHP2Shell » et épelait mal les versions ; phrase des versions refaite en prise 2 (« huit point deux point trente-cinq »), greffée (×1.25, +1.4 dB) sur la prise 1, et une pause de 2,8 s coupée au milieu. Transcription mlx-whisper au mot près pour le calage.
- **Durée** : 1 min 38 (règle TikTok > 1 min). Démo de l'exploit laissée ~12 s SANS VOIX (règle Tesla « laisse la démo parler »). Rendu 4K 2160×3840 via `render.mjs` + `deviceScaleFactor:2` (REGLAGES 16/10).
- **ADN** : pivot du 22/10 (« praticien IA généraliste », périmètre élargi au-delà du motion design) → un sujet cybersécurité/actu colle parfaitement au nouveau positionnement.
## 2026-10-23 · Récolte : PHP2Shell v2/v3, short « affaire IA », Kaspy présentation, Groupe Mideh v1→v3, rangement clients
- **Rangement** : les vidéos clients ont quitté `Motion/clients/` pour `~/Documents/PROJETS CLIENTS/<CLIENT>/VIDEO/` → `outils/recolter.py`
  accepte maintenant des racines absolues, `~` et `*` (`prive/racines.txt`) ; sans ça, 4 projets clients auraient été oubliés.
- **PHP2Shell v2 (rejeté v1)** : son et musique « pas dans l'univers hacking », partie « bureau / workers » trop peu illustrée →
  musique cyber iziVoice (coup calé sur le nom de la faille), 7 bruitages cyber générés (glitch, bips, alarme, accès, coupure), 54 effets
  calés sur les mots, musique remontée pendant la démo muette ; scène refaite avec la mascotte officielle (éléphant PHP) dont la tête en
  coupe = la mémoire, guichets reliés au cerveau, pirate encapuchonné, mascotte « possédée » en rouge à l'exécution.
- **PHP2Shell v3** : Roosevelt demande la voix des pubs KappGen (devient la voix par défaut de sa chaîne) ; 5 morceaux vérifiés par
  transcription, assemblés par `tools/voix-kappgen.py` qui écrit aussi `voice-segments.json` (bornes au mot près) → 98 s → 85 s.
- **Short « affaire IA / maison d'édition »** : montage BASIQUE et rapide demandé (pas de motion design) : `build.py` ffmpeg alterne
  carte-commentaire (source floutée et assombrie + narration) et 4 extraits Radio-Canada crédités (son d'origine, loudnorm −16) ; textes
  en PNG Pillow (`tools/cartes.py`, mots rouges entre crochets) posés en overlay ; pas de musique ; question clivante + commentaire épinglé.
- **Kaspy présentation (16:9, 1 min 54)** : passée de 9:16 à 16:9 « c'est pour YouTube » ; voix provisoire du Mac rejetée → voix iziVoice
  HD de la vidéo précédente du client ; « c'est une vidéo institutionnelle » → musique corporate (piano + cordes), bruitages feutrés (plus
  de glitch ni de fouets) ; 3 phrases revoicées seules et recollées (« Finances » au lieu de « Chiffres », nom du fondateur, « AI » dit
  à l'anglaise grâce à l'écriture « Eï-Aï », contrôlé par transcription anglaise) ; photo HD du fondateur extraite de la couverture PDF
  de son livre (la photo envoyée faisait 250 px).
- **Groupe universitaire (3 écoles), 16:9** : v1 (urgent, 1 h 30) puis v2 (prononciation d'un sigle réécrite, pauses ajoutées, globe 3D
  à points, logo construit depuis sa lettre-symbole) → **v2 rejetée par le client**. v3 : repartir de SON spot existant (sa narration,
  10 plans B-roll propres découpés sans texte incrusté, lus en séquences d'images 25 i/s), charte HYBRIDE (cadre du groupe + chaque
  école dans sa propre charte) ; un mot avalé par la voix (« France ») → phrase refaite seule.
- **Pièges** : la voix clone MiniMax avale parfois le dernier mot d'une phrase ou dit un sigle à l'anglaise → vérifier chaque mot-clé
  dans la transcription ; garder chaque ancienne voix assemblée avant un recollage (`voix-…-avant-xxx.wav`).

## 2026-10-24 · Récolte : Groupe universitaire v4 (spot du client intact + suite)
- **Rejeté (client, v3)** : son spot d'origine reformulé au début, et la présentation du fondateur. Il veut garder SON spot tel quel et
  seulement une SUITE pour les autres écoles. → v4 = spot du client INTACT (87,9 s, son d'origine) + suite de 49,5 s (2 écoles + signature),
  collés par concaténation ffmpeg. **Validé par Roosevelt (23/10)**, envoi au client à faire.
- **Raccord** : la suite démarre sur l'image de fin du spot (fond blanc) puis un volet ouvre la 1re école ; mix de la suite à −15,6 LUFS,
  le niveau mesuré du spot du client (pas −14), pour qu'on n'entende aucun saut de volume au raccord.
- **Prononciation** : la voix disait le nom d'une école « Negza » → réécrit « Nèksa » pour la voix (orthographe normale à l'écran) et les
  2 phrases concernées refaites avec le clone (vitesse 1.2), recollées aux prises d'origine ; `cues.txt` à 3 colonnes (texte pour la voix |
  texte tel que la transcription l'écrit) pour que `aligner.py` retrouve les mots.
- **Correction visuelle** : pastilles de pays posées devant le décor (colonnade) au lieu de derrière.
- **Modèle** : rien de neuf (les outils du projet sont des versions plus anciennes de ceux du modèle).

## 2026-10-25 · Récolte : vidéos « séjour PADEV Kigali 2026 » (deux clients, même événement)
- **Genre** : vlog professionnel raconté comme un reportage (voix off journaliste à la 3e personne, chronologique), vraies images en plein écran, son direct (présentation, discours, animateur) sous-titré ; 16:9 puis 9:16 (`?f=916`, une mise en page par écran, vidéos basse déf. en image entière sur fond flouté).
- **Deux clients, deux styles** : même événement, faits et plans officiels communs, mais DA propre à chaque marque (Mideh : reportage or/marine ; Kaspy : interface tech violet/orange, texte tapé, compteurs). Pas de copier-coller.
- **Rejeté** : petites cartes photo sur papier pour des scènes réelles (« fade ») ; papier/collage seulement pour illustrer ce qui n'a pas d'image. Pastille « Son direct » = « ça fait IA ». Doré pâle → or franc. Textes trop petits. Musique qui couvre la voix (−3 dB + effacement plus fort). Baisse de musique sur un seul passage = « la musique change ».
- **Voix** : un clone MiniMax a produit un souffle continu sur des passages entiers (détecter : `silencedetect` sans pauses) → refaire ces phrases ; un texte très court fait réciter autre chose ; les sigles en fin de vidéo sont mal dits → reprendre le sigle dans une phrase déjà bien prononcée.
- **Étalonnage « type Resolve »** : `outils/grade.sh` / `prep.sh` (débruitage hqdn3d, correction des dominantes tungstène, courbe douce, look commun, netteté) avant d'extraire les séquences 25 i/s.
- **Faits** : vérifier chaque lauréat cité sur Internet ; ne pas présenter un invité d'honneur comme lauréat ; ne pas utiliser un visuel promotionnel généré par IA comme image réelle.
- **Nouveau** : règles de marque par client (`PROJETS CLIENTS/<CLIENT>/REGLES-MARQUE.md`) et prix au coût réel (`_modeles/devis-projet.py`).

## 2026-10-27 · IziVoice Agent : vidéo de vente 16:9 (1 min 49) + 9:16 TikTok — validée par Roosevelt (v7)
- **7 tours de retours** en une journée (v1 → v7), tous notés dans `01-brief-et-retours/brief.md` du projet.
- **Rejeté** : centrer l'exemple sur un seul pays (« ceux qui ne sont pas camerounais ne se sentent pas concernés ») ; révélation
  « timide » sans rupture musicale ; nom de marque haché par des « … » ; interfaces « basiques » ; logos tiers génériques (il veut les
  VRAIS logos Google, interfaces ressemblant au produit) ; widget non fidèle au vrai ; noms de variables techniques à l'écran
  (« verifier_stock ») ; habillage des coins (chapitres, « temps réel ») qui « tue le visuel » ; vidéo de 1 min 20 « trop rapide »
  (« privilégier la qualité à la rapidité ») ; pas d'appel à l'action ; impacts sonores bruts sur le slogan.
- **Validé** : boutique de nuit qui s'éteint + questions qui partent des fenêtres de la ville ; lumière qui s'allume dans la boutique,
  plongée, tout passe au noir, elle devient l'orbe ; drop de la musique pile sur « Voici » (cassure + montée avant) ; 3 écrans pleins
  « Il parle / Il écrit / Il agit » avec un élément chacun ; vraie démo entendue (cliente / agent, interruption) dans le VRAI widget
  recréé d'après le code source ; connaissances absorbées par l'orbe ; relais humain ; Google Agenda / Sheets réalistes ; WhatsApp
  fidèle ; prix en crédits (deux tarifs) ; carte du monde à points réels (world-atlas) : Afrique d'abord puis le monde ; QR code + lien.
- **Techniques neuves** : assemblage de la voix phrase par phrase avec coupe dans le vrai silence (`tools/assembler.py`) et repères
  posés dans une phrase sans la couper (« marks ») ; mix qui coupe la musique en mesures entières, cale un drop sur un mot et finit sur la
  vraie fin du morceau quelle que soit la durée ; un seul moteur 16:9 + 9:16 (`?f=916`, `L(a, b)`), rendu vertical en 4K (`DSF=2`).
- **Pièges** : un nom de marque entre « … » fait étirer chaque mot ; la transcription déborde d'un mot sur l'autre (« Abidjan » doublé) ;
  la musique s'arrête avant la fin quand la vidéo s'allonge ; une prise sans pause entre deux mots ne se coupe pas.

## 2026-10-27 · IziVoice Racines (vidéo d'appel aux volontaires, 16:9 + 9:16, longue 4 min et courte 3 min)
- **Validé (Roosevelt)** : histoire du fondateur racontée par une chaîne de générations illustrée (portraits vectoriels « faits main »,
  trait foncé + aplats, visages simples, esprit Next Age Health, sans image générée) ; vraie démo du site capturée par Playwright
  avec TOUS les POST interceptés (aucune fausse inscription en prod) ; orbe officiel de l'agent pour « l'IA » ; logo de sous-marque
  animé = animation officielle de l'icône (logoAnim) + MORCEAUX DÉCOUPÉS du logo officiel (mot, « Racines ») révélés à leur place,
  puis bascule sur l'image officielle entière (rendu final au pixel près) ; le symbole qui rétrécit jusqu'à sa place exacte.
- **Rejeté / corrigé** : cercles sans visage (« on ne voit pas la grand-mère ») ; rupture de la transmission trop brusque (→ fils qui
  s'écartent, bout lointain qui retombe et grisonne, étincelles qui meurent avant la cassure) ; logo recomposé avec une police
  approchante (≠ officiel) ; « par les outils de demain » (on aide les générations futures, les outils sont un moyen) ; trop de vide
  au début ; signature « CEO & Founder » inutile ; démo pas à pas trop longue → vidéo courte ≤ 3 min pour WhatsApp (une version
  longue est gardée pour YouTube).
- **Prononciation** : un mot de langue locale mal dit = « notre IA ne sait pas parler nos langues ». Faire 3 à 5 variantes
  d'écriture (« Romala », « Roma-là », « Romalà ! »…), les déposer dans un dossier pour que le client choisisse à l'oreille.
  Adresse : « slash » donne « .com » à la transcription → « izi voïce, point, app, à la page banque de voix ».
- **Retours dictés en flux** : arrêter le rendu dès qu'un retour arrive, ne relancer qu'une fois la salve finie ; ne jamais vider
  « A-REGARDER » avant que la nouvelle version soit prête (le client veut toujours pouvoir partager).
- **Outils** : `assembler.py` option `{"from": mot}` pour sauter une phrase remplacée par une autre prise ; `mix.py` rallonge la musique
  en rejouant N mesures au milieu quand la vidéo dépasse le morceau ; `qr-check.mjs` (BarcodeDetector de Chrome) lit le QR d'une image
  du rendu ; `verif916.mjs` ; `L(16:9, 9:16)` + mode « téléphone bas » en vertical quand une carte doit passer au-dessus.

## 2026-10-27 · IziVoice Racines : moteur de la vidéo QUOTIDIENNE (Challenge 90 jours, 16:9, < 2 min)
- **Nouveau genre** : une série quotidienne fabriquée seule par une tâche planifiée. Gabarit fixe de 6 scènes et 10 repères de voix aux ids fixes
  (h1 h2 h3 c1 c2 c3 a1 s1 x1 f1) ; tout le contenu vient de deux fichiers du jour : `donnees.json` (vrais chiffres, script qui lit l'API et le code du site)
  et `script.json` (texte de la voix, appel, textes d'écran, « mots » clés). Une prise iziVoice par segment → assemblage sans recherche de dernier mot
  (`tools/voix-jour.py`), scènes calées sur les repères ; moments clés optionnels `ecran.mots` avec repli sur une fraction du repère.
- **Contrôle automatique avant livraison** (`tools/verifier.mjs`) : moteur sans erreur, mots interdits (secret industriel) relevés dans le texte visible de
  toute la vidéo + la voix + le texte de publication, chaque chiffre dit déclaré dans le script et comparé aux données, durée, QR lu sur une image du MP4.
- **Pièges** : la transcription écrit les nombres en chiffres (comparer le texte sans les nombres) et colle « easyvoice » en un mot ; « slash » se perd
  dans « .racine » (vérifié par une transcription ciblée) ; disque du Mac presque plein → supprimer les pistes intermédiaires du mix.
- Projet : `PROJETS CLIENTS/IZIVOICE/VIDEO/racines-challenge-90j/`.

## 2026-10-29 · Récolte : Challenge 90 jours (jours 1-2 + vidéo spéciale n° 1), démo LaReco (scènes Google Flow), Kaspy présentation (rien de neuf)
- **Challenge 90 jours, changement de discours (Roosevelt, 28/10 matin)** : plus de « course des langues » (ton de compétition) ; le travail suit les données,
  aucune langue favorisée ; chaque épisode appelle TOUS ceux qui peuvent aider, remercie ceux qui ont contribué et incite à partager. Jour 1 refait (v2),
  l'ancienne dans `versions/` ; une fois publiée par le client, une vidéo du jour n'est plus jamais retouchée.
- **Durée** : la limite de 1 min 30 est levée → durée libre entre 1 et 5 min (le vérificateur contrôle 1-5 min). Jour 1 : 2 min 06, jour 2 : 3 min 34.
- **Deux sorties par jour (Roosevelt, 28/10)** : LONGUE 16:9 pour YouTube + COURTE 9:16 (`tools/statut.mjs` : ≤ 45 s d'un passage fort, coupé en fin de phrase,
  + carte de fin 6 s « La vidéo complète sur YouTube », musique seule qui continue sous la carte) pour TikTok, Facebook et les statuts.
- **Miniature YouTube chaque jour** : `tools/miniature.mjs` assemble une page HTML 1280×720 aux couleurs de la marque (aucune image d'IA), texte de 2-3 lignes
  courtes dans `script.json` → `miniature` (« | » = ligne, `*mot*` = couleur d'accent), sans le nom de la marque (le logo y est déjà).
- **Routine sans trou** : `RESERVE.md` garde des avancées et des sujets en réserve pour ne pas tout dire le même jour ; tableaux « appels déjà utilisés »
  (jamais celui de la veille, chaque type au plus une fois tous les 4 jours) et « angles déjà utilisés » dans `ETAT.md` ; `NOTE-DU-JOUR.md` = message libre du
  client lu puis vidé par la tâche du soir. Pied de page permanent « Suivez <marque> » + logos des réseaux.
- **Vidéos SPÉCIALES** (sur demande, jamais par la tâche du soir) : même moteur, scènes à part (`parts-speciale/`, `build-speciale.sh`, chargées quand j=SNN),
  un seul sujet (résultats d'un entraînement…) ; un segment `extrait` fait ENTENDRE un vrai son produit par l'IA (musique baissée pendant l'extrait).
  S01 : 2 min 04 + court 27 s.
- **Piège** : voix-jour.py signale « texte éloigné » quand la phrase contient des chiffres (transcrits en chiffres) → réécouter avant de refaire ; noms de langues
  locales transcrits autrement (« Tshiluba » → « Chilouba ») : à faire écouter au client, pas à corriger à l'aveugle.
- **LaReco (démo offerte de 25 s pour accompagner un devis, 27/10)** : histoire d'une personne (serveuse qui part sans lettre → recommandation → pourboire →
  profil → fin logo + stores) ; 3 scènes réalistes Google Flow (image Nano Banana puis clip Veo 3.1 Fast, 20 crédits chacun), cartes de l'application faites en
  HTML (`habillage.html` → PNG) posées par-dessus en ffmpeg (fondu + glissé de 30 px), clip ralenti ×0,8, son d'ambiance des clips gardé bas (≈ 0,22) sous la
  voix, 3 bruitages (notification, caisse, logo), tout dans un seul `montage.sh` rejouable ; coûts réels notés dans `cout.json` (crédits voix, musique, vidéo, heures).
- **Kaspy présentation** : fichiers seulement retouchés (date), aucun retour nouveau.

## 2026-10-30 · Récolte : IziVoice « Ils ne sont pas réels » ép. 1 (nouveau), Challenge 90 jours (jour 3)
- **« Ils ne sont pas réels », ép. 1 (29-30/10, 9:16, 1 min 36)** : dialogue à deux voix (appel entre deux amis, l'un galère à enregistrer : voisin, coq,
  coupure de courant, couverture sur la tête) qui sonne humain, puis révélation « on est des IA » (glitch, souffle de ligne coupé net), éditeur Dialogue du
  produit recréé en HTML avec démo muette, fin logo + QR ≥ 5 s. Inspiré d'un reel de narration à deux. Personnages inventés : à signaler comme conversation fictive.
- **Voix** : une seule prise `generate_dialogue` (2 voix), transcrite mot à mot ; `tools/proj/segments.py` découpe en répliques (index du premier mot de
  chaque réplique) → une cue par réplique + une cue par mot ; correction à la main d'un mot que la transcription collait à la réplique précédente ;
  `inserts` dans voice-segments.json pour ajouter un silence (0,9 s avant la révélation) et une pause de 8,5 s (démo muette).
- **Image** : deux « mondes » de couleur selon qui parle (nuit / crème), un accessoire illustré par réplique (batterie qui se vide, compteur de prises,
  enceinte, coq, ampoule qui saute, voiture), sous-titres un morceau de phrase à la fois, caméra : poussée continue + petit coup à chaque réplique ;
  monde « éditeur » : entrée 3D puis zooms sur l'élément cité, le script s'allume au fil de la voix.
- **Rejeté par Roosevelt** : la musique (« pas bonne, pas besoin de musique ») → v4 = voix + bruitages seuls. Les bruitages portent le décor : sonnerie,
  souffle de ligne, musique du voisin à travers le mur, coupure, couverture qui tombe, bip du QR (banque + synthèse).
- **Pièges** : services de musique/bruitages en échec ou bloqués « en cours » alors que remboursés (prévoir une banque locale de bruitages) ;
  nom de marque transcrit autrement (« Easy Voicé ») : faire écouter, ne pas corriger à l'aveugle.
- **Challenge 90 jours, jour 3 (29/10)** : fait en session (la tâche du soir avait disparu du planificateur), intro réduite à 28 s (rappel du challenge ≤ 30 s).
  Nouvelles règles de Roosevelt (30/10) : plus de vidéo courte (16:9 + 9:16 seulement) ; les épisodes deviennent un suivi de projet (fait / raté et pourquoi /
  ce qui bloque, même les jours sans travail) nourri par `JOURNAL-DE-BORD.md` ; on n'attend plus la participation du public pour avancer.
- **Piège** : une prise de voix off a renvoyé l'audio d'une autre personne (une pub) → refaite ; contrôler chaque prise par transcription. Sujet de
  sécurité interne : jamais dans la vidéo. Rendu final en HD, jamais en 4K (règle du 29/10, déjà dans formats-reseaux).

## 2026-10-31 · Récolte : Binance piratée (nouveau), extension Claude Code piégée dans Cursor (nouveau), vlog Octobre Rose EEM v3, Challenge 90 jours (jour 4)
- **« Binance piratée » (31/10, longue 16:9 de 8 min 46 + short 9:16 de 1 min 07)** : demande dictée « pas besoin de motion design avancé, juste expliquer ».
  Faits vérifiés sur le web le jour même ; le brief sépare ce qui est CONFIRMÉ par Binance de ce qui est RAPPORTÉ (analystes, médias) et la vidéo le dit
  ainsi ; heures UTC converties en heure du public (UTC+1) ; promesse d'une suite au post-mortem officiel. Rendus, pas encore vus par Roosevelt.
- **Moteur unique `index.html?v=long|short`** (`timeline-long.js` / `timeline-short.js`), briques d'explication en HTML (compteur, schéma d'architecture,
  chaînes, gel des fonds, check-list, alerte arnaque, tampon), sous-titres karaoké + `.srt`, chapitres de la description tirés des débuts de parties.
- **Voix** : clone ×1.15, 19 prises pour la longue + 2 pour le short, transcrites par mlx-whisper (`tools/transcrire.py` → `audio/mots.json`) ;
  `tools/assembler.py` colle les prises avec des pauses (0,7 s entre prises, 2,6 s avant un chapitre, respirations ajoutées après certains mots dans le
  short pour laisser lire l'écran) et corrige les sous-titres par une table globale + une table « prise, mot, n-ième occurrence ».
- **Mixage `tools/mix.mjs`** : le moteur déclare ses bruitages (`window.SFX` = fichier, temps, volume, durée), 5 musiques « cyber » enchaînées en fondu de 3 s
  (jamais une piste en boucle sur la longue), ducking sous la voix, -14 LUFS, + piste musique seule.
- **Pièges** : une prise (p07) récitait une pub d'un autre produit → refaite (transcrire chaque prise) ; whisper ajoute « Merci » dans le silence final → retiré.
  Une vidéo laissée dans le dossier de travail est ignorée par l'extension de publication : la ranger dans le dossier de contenus attendu (réglage privé).
- **« Extension Claude Code piégée dans Cursor » (31/10)** : même format et mêmes réglages que Binance, fait à partir d'une page d'avis de sécurité + 5 sources.
  Nouvelle brique `sEditor` : fenêtre d'éditeur recréée (carte d'extension, mise à jour automatique avec barre qui se remplit, version qui change, carte qui
  vire au rouge + tampon « PIÉGÉE ») ; `tools/plan.js` regroupe les briques propres au sujet. Rendu en cours, pas de retour.
- **Vlog Octobre Rose (client école, 30/10, v3 9:16 de 2 min 35)** : rejeté en v2 « trop sombre » → voile retiré, étalonnage automatique par plan (luminance
  moyenne mesurée, gamma ramené vers 0,5, débruitage léger, saturation +12 %) : luminosité moyenne 132 contre 101. Ouverture sur un plan fort fourni par les
  élèves, narration storytelling d'une voix de femme (3 voix essayées, une choisie), son direct des discours gardé et sous-titré, musique toujours en fond,
  DEUX versions même image (avec et sans voix off ; dans la version sans, la narration reste écrite en bandeaux). Mots douteux de la transcription à faire
  vérifier par le client. En attente de l'avis de Roosevelt.
- **Challenge 90 jours, jour 4 (3 min 16)** : premier passage automatique réussi de la tâche du soir (16:9 + miniature + 9:16 HD + post + article) ;
  toutes les prises conformes ; noms de langues locales encore mal transcrits (à faire écouter) ; rendu ≈ 15 min par format.

## 2026-11-01 · Récolte : Challenge 90 jours (jour 5 + spéciale S02), écoute de la voix baoulé (nouveau), brief tutoriels d'application (nouveau), rangement de la formation « présentation de plateforme »
- **Challenge 90 jours, jour 5 (3 min 12)** : la fabrication passe à la routine KappGen de la marque (passages imposés à 6 h et 18 h) : après midi on fait
  l'épisode du lendemain, avant midi seulement le rattrapage du jour ; fichier `.routine-en-cours` (moins de 4 h) pour éviter deux passages en même temps.
  Le passage de 18 h n'a rien livré, celui de 23 h 21 oui ; vidéo rangée dans les contenus de la marque et programmée le matin.
- **Pièges du jour 5** : rappel du challenge encore trop long au premier jet (32,3 s pour 30 s maximum), trois prises refaites (crédits perdus) : compter
  les mots avant de générer ; verrou de montage abandonné depuis 11 h par une autre session (supprimé) ; rendu 9:16 très lent (≈ 55 min).
- **Vidéo d'écoute baoulé (31/10, 2 min 27)** : 20 phrases dites par le modèle, texte à l'écran, sons sans retouche ; faite avec des cartes fixes (Playwright)
  et ffmpeg (0,6 s avant, 1,2 s après chaque son). **Rejetée par Roosevelt** comme vidéo du challenge (« hors du challenge ») et remplacée par la spéciale S02.
  Roosevelt a aussi relevé que la voix était en ligne depuis la veille sans avoir été écoutée en entier.
- **Spéciale S02 « Tout ce que Racine a dit » (2 min 22, 16:9 + 9:16)** : même moteur que S01 ; la même phrase en version 1.0 puis 1.2 avec la note du juge
  indépendant (22,4 % → 53,5 %), puis éwé et baoulé, bilan téléphone contre studio (« la qualité des enregistrements compte plus que tout »).
- **Tutoriels d'application (nouveau client, RDC)** : 35 vidéos en 3 lots payés d'avance, le client filme son écran Android, vidéo 1 = pilote. Le client
  proposait un paiement au pourcentage lié à une collecte : refusé par Roosevelt, prix fixe. Pas commencé.
- **Formation « présentation de plateforme »** : `rendre.sh` libère toujours le verrou de montage (`trap … EXIT`) ; GUIDE.md rangé. Les `mix.mjs` des deux
  actus cyber ont seulement été retouchés juste après la dernière récolte (rien de neuf).
- Aucune mémoire Motion modifiée depuis hier. Modèle inchangé.
- **Retours du 31/10 sur les actus cyber (notés par une autre session dans les réglages privés, reportés ici)** : musique « bonne mais trop forte »
  (6 dB sous la voix) → 20 dB sous la voix et bruitages baissés de 40 % ; « moins de motion design, plus de vrai » : captures et images réelles des sources.

## 2026-11-01 · Pub Gokamo FX (SaaS de trading), faite seule pendant l'absence de Roosevelt
- Demande : pub sponsorisée qui joue sur la peur de perdre, « signaux vérifiés, backtestés plus de 1000 fois grâce à l'IA », 9:16, puis
  « deux créatives : une avec la musique, l'autre juste avec le sound design », puis un 16:9 pour la page d'accueil, envoi par e-mail.
- Promesse rendue VRAIE avant d'écrire : « 1000 fois » → « plus de 1 600 trades rejoués minute par minute sur 5 ans » (chiffre réel),
  « IA » → « testés avec l'IA » (vrai), « 8 sur 10 » sourcé (avertissements des courtiers), avertissement de risque à la fin, aucune promesse de gain.
- Preuve par les vraies données (courbe, calendrier, pertes comprises) plutôt que par des chiffres affirmés : à refaire pour toute pub de produit à résultats.
- Deux versions son : une seule image rendue, deux pistes son mixées (`mix2.py`) puis remplacement de la piste avec ffmpeg : gagne un rendu entier.
- Sous-titres karaoké mot à mot en bas de cadre (pubs regardées sans le son), mots clés en couleur ; zone basse du 9:16 laissée libre (boutons des réseaux).
- Inspiration : la vidéo de raivcoo.com ne se charge pas quand le navigateur intégré est masqué (pas d'analyse image par image possible sans l'utilisateur).
- Rendu rapide (≈ 15 images/s) : 9:16 en 30 i/s ≈ 3 min, 16:9 en 60 i/s ≈ 6 min. En attente de l'avis de Roosevelt.
- **Suite (02/11) : v1 REFUSÉE** (« rien ne va : narration, musique ; on ne m'a pas vendu l'application, ça ne m'a pas donné envie de rêver »).
  Leçons : une vidéo de présentation de SaaS montre la VRAIE application (captures Playwright des vraies pages, positions mesurées dans le DOM pour
  les surlignages, appareils en 3D), elle fait rêver (vraies vidéos de vie du public visé, notification par-dessus) et vend chaque fonction par son
  bénéfice ; la musique corporate est à proscrire pour le trading (trap / électro sombre, drop calé sur la marque) ; faire valider le script AVANT
  la voix (AskUserQuestion). Une idée « preuve seule » (backtests rejoués) a aussi paru « pas intéressante ». v2 livrée, en attente de l'avis.
- Technique v2 : vidéos Pexels 4K découpées en images 24 i/s (`assets/clips/<id>/v|h/`), `renderAt` attend le décodage des images posées
  (liste PENDING) ; ffmpeg dans une boucle `while read` doit avoir `-nostdin` (il mange l'entrée : un identifiant a perdu son premier chiffre).

## 2026-11-05 · Récolte : École de la Fiscalité v3 + v4 (retours client), pubs Meta IziVoice Afrique francophone (nouveau), Challenge 90 jours (jours 6 à 9), outils de détourage et de vignettes
- **École de la Fiscalité (retours du 04/11 sur la v2, vocaux transcrits mot pour mot dans `retours-client-04-11.md`)** : « des centaines de diplômés »,
  17 modules en frise Départ (généralités) → Arrivée (fiscalité avancée), « i-impôt » et pas « e-impôt », chapitre « L'ANALYSE », nom propre mal prononcé,
  « pour qui » élargi (« et toute personne qui souhaite maîtriser la fiscalité ») ; Roosevelt : petite bordure colorée sur le côté des cartes « ça fait trop IA », retirée partout.
- v3 : seuls les 4 passages concernés regénérés avec la même voix et posés dans les silences d'origine ; état d'avant sauvegardé (`sauvegarde-avant-retours-04-11/`, `etat-v3/`).
  « Le 3 est coupé à gauche » : dégradé du chiffre peint dans une boîte trop étroite (espacement négatif) → marge intérieure ; vrais exposants sur 1re / 2e / 3e.
- v4 : 6 autres voix essayées sur le même passage, Roosevelt choisit à l'oreille ; la voix choisie est ralentie par défaut (0,845) par le service → recalée à ×1,12.
  Roosevelt : rester en qualité « Turbo (hd) », jamais « Eco », pas le modèle « Over-Flow ». « Corporation » d'un nom anglais lu à la française : graphie phonétique
  dans le texte de la voix seulement, l'écran garde l'orthographe. « Presque pas de musique » : elle était 20 dB sous la voix (compression 10:1) → ≈ 11 dB (compression 3:1).
  Deux musiques neuves × 2 versions avec mix d'écoute ; « Blueprint for Growth » v1 VALIDÉE par Roosevelt. v3 et v4 à envoyer au client.
- **Pubs Meta IziVoice (04/11, nouveau)** : campagne ≈ 5 $/jour sur 10 jours en Afrique francophone, 9:16 1080×1920 30 i/s, QR ≥ 5 s avec `utm_content` par pub.
  Scripts v1 refusés : « ne parle pas de prix, les prix sont dynamiques » → fonctions + essai gratuit. v2 refusés : « tu oublies le clonage, c'est le plus intéressant »
  et « prends une des voix que j'ai clonées » → message central « ta voix à toi » (clonée ou créée), mention à l'écran du pack où la fonction commence.
- Casting mesuré : 9 voix clonées comparées sur la même phrase (hauteur Hz, intonation en demi-tons, débit car/s, relief dB) + page d'écoute ; voix plate (3,5 dB) écartée.
- Pubs 1 et 2 v2 jugées « assez sèches » (narrateur trop grave, pas d'accroche sur un problème, liste de fonctions, aucune preuve). Pub 5 « vraie voix » :
  v1 avec le clone de la voix de Roosevelt REFUSÉE (« n'utilise pas ma voix », « tu ne peux pas dire que c'est ma voix ni mon nom ») → v3 « Cette voix, personne ne l'a
  enregistrée » (22 s, voix des vidéos KappGen ×1,15 phrase par phrase, aucun nom, micro barré + tampon, studio reproduit qui tape le texte, musique dès la 1re image,
  drop calé sur la révélation) : VALIDÉE (« Oui, on continue »). Pubs 1 et 2 v3 refaites avec cette voix, musique dès la 1re image ; tout gardé, campagne pas lancée.
- Pièges : une prise TTS a renvoyé l'audio d'un autre texte ; les bruitages échouent dès qu'on impose une durée ; le clone grave dit « Da » pour « Ta » en début de phrase
  (mettre le mot en milieu de phrase) ; la voix Pro du client en erreur 503 toute la soirée (non comparée).
- Technique : `tools/construire.py` assemble `index.html` = coquille + fonctions communes + `main.src.js` (moteur v1 rangé dans `_v1/`, v2 dans `_v2/`).
- **Challenge 90 jours, jours 6 à 9** : jours 6, 7, 8 livrés par la routine (≈ 3 min 05 chacun, ≈ 4 000 à 4 500 crédits de voix). Jour 6 : 3e prise « audio étranger »
  (publicité d'un autre produit) repérée par la transcription ; une prise tronquée à 1 000 caractères par le service. Jour 7 : la transcription a sauté 27 s au milieu
  d'une prise alors que l'audio était bon → retranscrit à part et recollé. Disque à ≈ 1 Go : MP4 gardés seulement dans LIVRAISON. Publication du jour 6 ratée
  (YouTube Studio ne s'est pas ouvert), reprogrammée, jour 7 décalé d'une heure. Jour 9 : passage de 18 h absent, rattrapage à 6 h, mais rendu bloqué plus de 90 min
  par le verrou de montage d'autres séries automatiques → vidéo du 05/11 pas livrée à 8 h. Rappel du challenge : 27,8 à 29,9 s du premier coup depuis le jour 7.
- **Outils** : vignettes de services en HTML + Chrome sans fenêtre (`--headless=new --screenshot`, 1920×1080) ; image « avant / après détourage » (fond blanc relié au bord
  propagé depuis les coins, damier pour la transparence). Pub Gokamo v2 : déjà notée le 02/11, rien de neuf. Aucune mémoire Motion modifiée. Modèle inchangé (aligneur et détourage déjà dedans).

## 2026-11-06 · Récolte : cours Udemy « Business automatisé avec Claude » (nouveau, 30 leçons), découpe du cours « Motion Design IA », Challenge 90 jours (jour 10)
- **Cours vidéo sans visage (05/11, nouveau)** : 30 leçons (41 min, 1 min 15 à 2 min chacune) écrites, voixées et montées dans la journée, captures d'écran réelles + voix off IA,
  comme les cours concurrents. Roosevelt a choisi une voix française du catalogue (pas son clone) ; il relit les scripts. Envoyé à Udemy pour évaluation le soir même.
- Règles Udemy apprises : voix IA acceptée si elle est claire et l'image vivante ; un cours fait à 100 % par l'IA est refusé (ce sont les vrais projets du formateur qui le portent) ;
  Udemy a redemandé le 06/11 la mention IA en PREMIÈRE ligne de la description (formule officielle du Centre d'aide) ; aucune promotion (outil maison renommé « outil maison »,
  aucun lien, aucune plateforme) ; image de cours sans texte ; une leçon a dû être recompressée sous 10 Mo pour l'aperçu.
- Moteur de leçon générique (`outils/`) : `lecon.json` décrit les scènes par type (`title`, `shot` capture avec cadres `marks` et panoramiques `pans` déclenchés
  par un mot de la voix `cue`, `list`, `term`, `code`, `compare`, `grid`) ; `creer.py` écrit script.md + lecon.json depuis un dict Python par section (`s2_lecons.py`…) ;
  `assembler.py` découpe UNE prise de voix entière (`audio/full.mp3`) sur les silences les plus proches de la position estimée au prorata des caractères, puis loudnorm −16 LUFS ;
  `rendu.cjs` (Playwright → ffmpeg, 30 i/s) avec `STILLS=5,30,50` pour des aperçus ; `prendre.sh NN URL` = voix téléchargée + assemblage + planche 3×2 d'aperçus.
- Tout est vrai (routines, journaux, tableau de bord, épisode de chaîne réel) mais sans aucune valeur de secret ni nom de client ; un site client montré sans son nom.
  Une phrase fausse (« repris au passage suivant ») corrigée après vérification : on ne raconte pas un fait sans le revérifier dans les fichiers.
- Pièges : voix ≈ 1 600 à 1 900 crédits par leçon ; lancer les tâches de voix en parallèle a dépassé le délai (une à la fois) ; disque sous 1 Go pendant la série (caches vidés).
- **Cours « Motion Design IA »** : Roosevelt a refusé de tourner 27 leçons neuves → on découpe deux vidéos déjà tournées (tuto 43 min + vue d'ensemble 11 min) en 16 leçons ;
  la section 1 a dû être recoupée à la main sur de vrais creux de voix, car la musique de fond masque les silences (`silencedetect` ne les voit pas) ; fin promotionnelle coupée.
- **Challenge 90 jours, jour 10** : livré par la routine (2 min 52, 3 774 crédits, prises conformes) ; jour sans avancée → vidéo « ce qui bloque » + un sujet de réserve.
  Verrou de montage tenu par deux autres chaînes pendant 66 min, rendu fait ensuite sans retard de publication. Aucune mémoire Motion modifiée. Modèle inchangé.

## 2026-11-07 · Récolte : cours Udemy n° 3 « SaaS avec Claude Code » (nouveau, en préparation), suivi du cours « Business automatisé », Challenge 90 jours (jour 11)
- **Cours SaaS (06-07/11, nouveau)** : plan de 32 leçons + 5 leçons ajoutées (paiements africains, 12 langues). Fil rouge Facturo (SaaS de démo construit pour le cours) REJETÉ
  par Roosevelt le 06/11 au soir : on filme la vraie plateforme d'un client, construite sur le serveur. Accord du client obtenu, mais ANONYMAT : nom de démo à l'écran,
  jamais le nom, le logo, le domaine ni le pays du client ; barre d'adresse cachée. Les 32 scripts déjà écrits avec Facturo sont à réécrire.
- Roosevelt : « tout de zéro » : le kit maison qui a servi à bâtir la plateforme n'est jamais cité ni donné ; chaque brique est enseignée comme construite de zéro
  (code de référence = le SaaS de démo). La charte graphique est retirée du cours (autre chantier). Leçon « crédits » gardée comme brique générale même si coupée chez le client.
- Technique : `outils/anonymiser.cjs` (remplace nom, logo en SVG texte, villes par d'autres villes africaines, sans retirer aucun élément de la page sinon le site plante)
  + `capturer.cjs` (Playwright 1440×900 ×2, refuse les cookies, compte les traces restantes : « propre » ou « ATTENTION ») ; pour les pages connectées,
  `masquer-navigateur.js` collé dans le navigateur avant chaque photo (données du compte remplacées par une apprenante fictive).
- Pièges : un texte qui apparaît après un clic (correction d'exercice) n'est pas masqué → relancer le masquage juste avant chaque photo ; un écran d'accueil visible
  seulement à la première entrée ne se refait pas sur un compte qui l'a déjà vu ; Roosevelt veut seulement des données réelles (leçon des cours en direct en attente
  d'un vrai groupe) ; pages avec des données d'apprenants interdites sans masquage complet. Captures refaites le 07/11 après une mise en ligne qui avait changé les pages.
- Chiffres des prestataires de paiement vérifiés sur leurs sites le 06/11 dans un fichier daté, « à revérifier juste avant l'enregistrement » ; quand l'utilisateur
  connaît le vrai taux (il utilise le service), sa parole prime sur le site.
- **Cours « Business automatisé »** : publié (Actif) le 06/11, aperçu gratuit des leçons 1 à 7. Udemy (équipe confiance et sécurité) a demandé une déclaration sous serment
  de propriété à cause de la voix de synthèse : remplie et envoyée le 06/11 (contenu créé par le formateur, voix d'un tiers dont on peut prouver la licence).
- **Challenge 90 jours, jour 11** : livré par la routine (2 min 53), sujet de réserve « une voix propre vaut dix voix bruitées » ; publication auto du jour 10 ratée
  (court « étape Visibilité introuvable », Facebook bloqué à 0 %), YouTube rattrapé. Aucune mémoire Motion modifiée. Modèle inchangé (captures masquées = outil propre au cours).

## 2026-11-08 · Récolte : cours Udemy n° 3 « SaaS avec Claude Code » (envoyé), vidéo d'essai d'un cours d'anglais (nouveau), Challenge 90 jours (jour 12)
- **Cours SaaS (07/11)** : scripts validés par Roosevelt, 38 leçons montées, envoyées à Udemy pour évaluation et publiées sur son site le soir même.
  Voix : Stéphane David (catalogue) jugée « trop robot, trop lente » par un proche, puis Kigali refusée (« les gens ne les aiment pas ») → clone des vidéos KappGen
  (Scadrator, ×1,12) VALIDÉ. ≈ 70 000 crédits perdus en voix refusées : faire écouter une leçon pilote au public AVANT de voixer tout le cours.
- Couleur : Roosevelt refuse de reprendre l'orange du cours précédent → vert propre au cours. Demande : tout outil nommé par la voix a son logo à l'écran,
  aucune lettre ni symbole en guise d'icône (`outils/montage/icones/` : marques simple-icons colorées, Lucide dans la couleur du cours, licences jointes ; types `icon`, `logos`).
- Intro de vente v1 (captures + voix) REJETÉE : « pas waouh, pas de musique, pas d'animations ni de transitions ». Refaite en motion design avec le moteur de la pub KappGen
  (Remotion) : `tools/plan.py` (53 plans calés sur les mots), `tools/icones.mjs` (tuiles de logos), `tools/mixer.sh` (musique ≈ 10-11 dB sous la voix, compression 3:1, −14 LUFS).
  Retours v5 appliqués : plus de défilés de mots, chaque plan 0,3 s avant son mot, pluie de 14 logos d'outils GÉNÉRALISTES qui convergent sur Claude (aucun logo de la pile :
  ne pas dévoiler la recette), serveurs « Ubuntu, Linux » au lieu du nom de l'outil, bulles plus grandes. Musiques tech et afro-électro refusées ; cinématique « Signal Unveiled A » CHOISIE.
- Corrections de voix : « cent dollars » au lieu de « cent dix » repéré à la réécoute, phrase refaite ; mot ajouté (« offshore ») : phrase régénérée dans la même voix et recollée
  à la même durée, piste son de l'intro refaite seule (image inchangée). `caler.py` + `caler2-aligne-tout.py` recalent les segments sur les mots Whisper et refusent une voix
  non conforme (le clone a récité son enregistrement d'origine).
- Contrôle d'anonymat avant envoi : 1 880 images lues par OCR + transcriptions, zéro trace du client. Pages capturées agrandies ×2 en 4 morceaux recollés (`outils/recoller.sh`).
  Udemy refuse « Mobile Money / paiements » dans le sous-titre (alerte « références à l'argent »). Envoi des vidéos par un petit serveur local (pas de limite de 10 Mo).
- **Cours d'anglais en vidéo (07/11, nouveau, plateforme de langues d'un client)** : leçon 1 A1 de 2 min 30 en 16:9, script validé par Roosevelt, rendue, avis attendu.
  Concept : prof en français + 2 voix natives anglaises (les mêmes que sur le site), phrase anglaise en karaoké avec prononciation et traduction, bulle de dialogue fil rouge,
  moments « À vous » (anneau de 4 s pendant lequel l'apprenant parle, puis la réponse native), mini quiz final. Technique : `lignes.json` (id, voix, texte, pause),
  UNE prise par réplique, `tools/assembler.py` (rognage des silences, −16 LUFS, tempo par voix : la française du service sort ralentie → ×1,06), `tools/verifier-voix.py`
  (Whisper par réplique dans sa langue, score de ressemblance > 0,8), `tools/mix.mjs` (corps de la musique + fin naturelle du morceau en fondu enchaîné 1 s, calée sur le logo).
- **Challenge 90 jours, jour 12** : livré par la routine (2 min 51, 4 865 crédits) ; encore une prise « audio étranger » (629 crédits) ; « sept étapes » s'entendait
  « cette étape » → phrase réécrite « il nous reste sept étapes en retard ». Rappel du challenge à 29,95 s (limite). Verrou tenu 20 min par une autre série.
- Aucune mémoire Motion modifiée. Modèle inchangé (outils propres à chaque projet, briques déjà présentes : aligneur, mixage).

## 2026-11-12 · Récolte : réflexion « souveraineté numérique » 9:16 (nouveau, voix de Roosevelt), veille des pubs concurrentes + pub 6 (IziVoice), Challenge 90 jours (jours 13 à 16), consignes v2 du cours SaaS
- **Souveraineté numérique (09/11, nouveau, marque perso)** : deux mémos vocaux WhatsApp de Roosevelt (2 min chacun) transcrits par Whisper, nettoyés, puis remis dans un ordre qui accroche :
  choc (« si Google fermait Gmail demain »), constat, anecdote vécue au salon, exemple (le SaaS de voix), question en commentaire ; ≈ 250 mots, 1 min 30. Points douteux listés à valider (mot mal entendu, promesse non vérifiée).
- Technique : après réordonnancement, Roosevelt a réenregistré le texte (2 prises) et `tools/build_voice.py` monte la voix finale sur SA vraie voix : liste de passages
  (prise, début du 1er mot, début du dernier mot, pause, repère), bornes recalées sur le creux d'énergie le plus proche, sortie `voice.wav` 48 kHz + `timeline.js`
  (repères, mots, enveloppe). Les fautes de Whisper sont corrigées seulement dans les sous-titres (table `FIX`), le son reste celui de Roosevelt.
  Projet arrêté le 09/11 après la voix : aucun moteur ni rendu encore.
- **Veille des pubs concurrentes (11/11)** : bibliothèque publicitaire Meta, pubs actives triées par affichages + chiffres « Transparence UE » (couverture, date de début).
  Une pub qui tourne depuis 5 à 9 mois est une gagnante. Formats en tête pour un outil de voix : créateur face caméra publié depuis SA page + écran, tuto en étapes
  sur la vraie appli (curseur, flèches), porte-parole sur fond uni à coupes rapides, petit film fait avec l'outil + carte de fin claire. Sous-titres 2-3 mots blancs.
- Consigne de Roosevelt : « on copie seulement ce qui marche » → copies plan par plan (même phrase, même place, même durée) avec notre visage, nos vraies captures
  et notre texte ; jamais leurs vidéos, jamais de faux chiffres (on met un vrai chiffre à nous ou on retire la phrase). Méthode de lancement : 3 à 5 accroches par vidéo,
  on coupe les perdantes après 4-5 jours. Copie 1 en cours avec un avatar parlant (avatar créé, voix et montage à venir).
- Toutes les pubs du client réunies dans un dossier unique avec leurs résultats Meta (dépense, visites, inscriptions, coût par inscription) pour choisir les créatifs :
  la pub « musique gospel » sort à 0,74 $ l'inscription, « mobile money » à 4,26 $ (mise en pause).
- **Pub 6 « Ta voix off, sans micro » (11/11, script à valider)** : virage du client, plus de musique IA dans les pubs, tout sur la voix off et le clonage.
  Interface = VRAIES captures du studio, plus d'interface redessinée (changement par rapport à la pub 5). Variante Afrique avec « Paiement Mobile Money » écrit, pas dit.
- **Challenge 90 jours** : jour 13 préparé le 08/11 (script, prises, images de contrôle) mais jamais rendu ; jours 13, 14 et 15 manqués (panne de notre côté).
  Le jour 16 (12/11, 2 min 47) l'annonce franchement dès l'accroche (« trois jours sans vidéo, voici pourquoi ») et fait un rapport sans rien enjoliver.
- **Cours SaaS** : Udemy a refusé la v1 ; consignes v2 de Roosevelt (08/11, en pause faute de crédits) : leçons beaucoup plus longues, chaque terme technique expliqué
  avec un exemple du projet (GitHub, webhook, serveur, API, crédits d'API, agrégateur de paiement), VRAI code et terminal à l'écran, moins de motion design,
  le kit maison peut désormais être cité et donné. La leçon de remise au client oubliait l'essentiel (code, base, clés à son nom).
- Aucune mémoire Motion modifiée. Modèle inchangé (outils propres à chaque projet).

## 2026-11-14 · Récolte : présentation v3 du SaaS de trading (Gokamo FX), pub copie 1 « tuto sans avatar » (IziVoice), Challenge 90 jours (jours 16 et 17)
- **Gokamo FX v3 (12/11, à faire valider)** : l'offre a changé (robot vendu seulement dans l'hébergement Cloud) → seules 2 prises sur 4 refaites (p2, p4) dans la même voix clonée, le reste de la voix gardé ; anciennes prises rangées dans `audio/prises-v2/`.
- Règle de Roosevelt : AUCUN prix dans une pub (ni à l'écran ni dans la voix), « les prix peuvent changer à tout moment ». Page des offres retirée des captures, montant effacé dans la capture par un script injecté (`SANS_PRIX` dans `tools/capture3.mjs`).
- Captures : la carte « Mes MetaTrader 5 » du vrai site est rejouée en local avec une API simulée et des comptes FICTIFS (signalés au client) ; le code de la carte est extrait du fichier source par repères de texte (le fichier bouge).
- Design inspiré de recent.design (rubrique Finance, site d'Increase) : chapitres clairs gris perle qui alternent avec le noir, typo noire très grasse et géante, symbole du logo extrudé en 3D (`hexa3d()` : 22 calques masqués décalés en Z) comme fil rouge. On garde la charte, on refuse le défilement de site tel quel et les grandes zones vides.
- Rendus : 9:16 musique, 9:16 sound design seul, 16:9 ; musique ≈ 13,5 dB sous la voix, −14 LUFS.
- **Pub copie 1 (12/11)** : Roosevelt abandonne l'avatar HeyGen (connexion pénible, crédits) → version « tuto en étapes » : voix off du créateur (54,6 s) + 6 vraies captures du studio en format téléphone, badges Étape 1/2/3, touches animées, sous-titres 2-3 mots avec le mot en cours en orange.
- Technique : `construire.py` fait les sous-titres depuis le minutage Whisper avec une table de corrections (« Easy Voice » → IziVoice, « chat GPT » → ChatGPT, « clonère » → Cloner), blocs de 2-3 mots coupés après la ponctuation ; `mixer.py` en un seul filtre ffmpeg (voix −16, musique ≈ 20 dB dessous, taps et whooshs posés à la seconde, −14 LUFS).
- Texte d'annonce « Écris CLONE en commentaire » : il faut quelqu'un pour répondre aux commentaires avec le lien, sinon ne pas l'utiliser.
- **Challenge 90 jours** : jour 16 préparé à 6 h mais rendu coupé vers 8 h 19 (machine surchargée puis redémarrée) → MP4 tronqués, et le dossier KappGen marqué « prêt » SANS vidéo ; repéré le soir, re-rendu, contrôlé (`verifier.mjs`, QR lu, −14,0 LUFS), programmé au prochain quart d'heure pour sortir avant le jour 17.
- Jour 17 (2 min 51) livré par la routine ; verrou de montage tenu plus de 3 h par une autre série → supprimé comme abandonné ; machine à charge 300-400 : transcriptions ≈ 25 min, rendu ≈ 80 min par format.
- Aucune mémoire Motion modifiée. Modèle inchangé (`hexa3d` dépend du masque du logo du client : brique notée dans les références, pas dans le modèle).

## 2026-11-15 · Récolte : présentation v4 du SaaS de trading (Gokamo FX), Challenge 90 jours (jour 18 manquant, jour 19)
- **Gokamo FX v4 (14/11)** : Roosevelt valide l'animation et le style de montage (« j'aime l'animation, j'aime le style de montage ») mais rejette la voix (« la voix n'est pas bonne »). On ne touche à aucune scène.
- Technique : 5 voix essayées sur le même passage (`audio/essais-voix/1-…mp3` à `5-…mp3`), puis les 4 prises refaites dans la voix retenue ; `assembler.py voix.json` recale toute la timeline, les scènes suivent seules.
- Le retour dicté sortait déformé (« Arrête de devenir trade… ») : compris et noté comme slogan de fin « Arrête de deviner. Trade avec une méthode éprouvée, backtestée sur 5 ans, et deviens enfin un trader rentable. », prise p4 refaite.
- Nouvelle demande : une version SANS voix off où le motion design explique seul l'application. Même image ; `mix3.py` fabrique un 3e son : musique pleine (plus baissée sous la voix) + bruitages d'interface remontés de 4 dB, −14 LUFS.
- Rendus v4 : 9:16 voix + musique, 9:16 voix + sound design, 9:16 sans voix, 16:9 voix + musique, 16:9 sans voix (≈ 32-37 Mo chacun). À faire valider.
- **Challenge 90 jours** : le passage du 13/11 à 18 h n'a laissé AUCUNE trace (ni dossier, ni ETAT, ni journal) → jour 18 manquant ; le jour 19 l'annonce franchement (« un problème technique de notre côté »).
- Jour 19 (2 min 45) livré par la routine : rendu fini à 1 h 23 après 7 h d'attente du verrou tenu par une autre série ; prises h1, h2, c1 raccourcies pour tenir la scène « course » sous 30 s (29,5 s) ; 3 914 crédits de voix.
- Aucune mémoire Motion modifiée. Modèle inchangé (outils propres à chaque projet ; la version sans voix ne demande qu'un mixage de plus).

## 2026-11-16 · Récolte : Challenge 90 jours (jour 20)
- **Jour 20 (2 min 57)** livré par la routine (passage du 15/11 à 18 h 10), programmé dans KappGen le 16/11 à 8 h ; contrôles `verifier.mjs` OK en 16:9 et 9:16 (QR lu), −14,0 LUFS, 4 056 crédits de voix, aucun audio étranger.
- Rappel du challenge à 30,1 s dans la 1re version : prise h1 réécrite plus courte et refaite (28,8 s), l'ancienne rangée dans `audio/prises-v1/`. On ne force pas la scène au-delà de son plafond.
- Verrou de montage tenu plus de 3 h par une autre série : supprimé comme abandonné, mais un ffmpeg de cette série tournait encore (à surveiller de son côté). Rendu ≈ 26 min par format, machine chargée.
- Contenu : journal de bord vide depuis le 14/11, chiffres inchangés → rapport franc ; la vidéo s'appuie sur la réserve d'avancées (51 sources libres créditées) plutôt que d'inventer une nouveauté. Appel du jour de type `documents`.
- `scenes.js` retouché le 15/11 (scène de l'appel du jour). Aucune mémoire Motion modifiée. Modèle inchangé.

## 16/11/2026 Short IziVoice Henge v2 (retours client)
- Avant/après sur deux vidéos : mesurer la hauteur réelle des personnages (tête-pieds) sur une image de contrôle et régler échelle + point d'ancrage des pieds pour chaque moitié ; le client remarque tout de suite un personnage plus gros que l'autre ou un ballon coupé.
- Le curseur du rideau se dessine dans la même toile que la vidéo, sinon il se décale dès qu'on zoome.
- Une vidéo dans une capture de téléphone : la dessiner dans un canvas aux proportions natives (jamais object-fit fill).
- Démo d'app : le client veut voir le formulaire se remplir (fichiers, texte tapé, bouton qui s'active), clic simulé sans lancer.

## 2026-11-17 · Récolte : short IziVoice Henge (v1 et v2), Challenge 90 jours (jour 21)
- **Henge v2 (16/11, avis de Roosevelt attendu)** : voix changée pour une voix clonée de la bibliothèque, une prise par phrase (s1 à s5, refaites s2b, s4b, s5b, s5c jusqu'au bon calage) ; `assembler.py` refait `timeline.js` (31,5 s, `musicOffset` 21,88 s pour le drop) ; rendus v2 « voix + musique » et « musique seule » (≈ 20 Mo chacun), v1 gardée à côté (`index-v1.html`).
- Whisper entend « Easy Voice NG » pour « IziVoice Henge » : sous-titres à corriger par table, prononciation à juger à l'oreille.
- Règles reportées (rideau sur toile, mesure des personnages, téléphone en canvas, captures 2x, drop, script court, QR sur MP4, mot inventé) : les entrées du 16/11 ci-dessus venaient de la session du projet, elles sont maintenant dans `references/`.
- **Challenge 90 jours, jour 21 (bilan de la semaine 3, 2 min 46)** : préparé au passage du 16/11 à 18 h (prises de 18 h 53 à 19 h 31), puis le Mac a redémarré vers 3 h 24 ; repris le 17/11 au matin : prise c3 réécrite plus courte (« La prochaine langue, c'est vous qui la choisirez. », ancienne rangée en `.old`), rendu 16:9 à 7 h 28, 9:16 à 7 h 48, POST.md et miniature prêts. ETAT du challenge pas encore mis à jour au moment de la récolte (à vérifier : contrôles et rangement KappGen).
- Contenu : bilan franc, ce qui marche (écriture à 3 lettres sur 4, voix 1.2 compréhensible, éwé et baoulé) et ce qui ne marche pas, sans jury ni note.
- Aucune mémoire Motion modifiée. Modèle inchangé (outils propres au projet Henge, déjà notés dans les références).

## 2026-11-18 · Récolte : présentation SEO face caméra (Illiace Ziguime), Challenge 90 jours (jour 22)
- **Illiace v1 (17/11)** : 9 prises du client filmées au téléphone (carrées 1440x1440) → 16:9 de 2 min 31 : vidéo à gauche avec zoom alterné à chaque coupe, panneau animé à droite (moteurs de recherche, Top Rated, 59 projets, 100 % Job Success, avis, résultats réels de sa page, déroulé de l'heure, prix, 2 places par 24 h), sous-titres corrigés, carton final avec QR, musique 18 dB sous la voix.
- Prix : il dit « 39 euros », le vrai prix est 49€ → phrase coupée, « 49€ » affiché sur un temps muet de sa prise ; sa page de vente affiche environ 45€ en FCFA, incohérence à lui signaler.
- **v2 (18/11, retours de Roosevelt)** : logos officiels des moteurs dans l'accroche, bandeau du nom retiré, musique 25 dB sous la voix, 7 plans plein écran de vraies captures (profil public, page de vente, profil chiffré, section surlignée ligne par ligne, site d'un client à 21K clics, avis, 49€ plein écran) avec Illiace en bulle. **VALIDÉE par Roosevelt le 18/11** ; miniature 1280x720 en 2 variantes (sombre / jaune) à faire choisir.
- Technique : `decoupe.py` (liste de coupe ordonnée + `silencedetect` −40 dB / 0,45 s, silences ramenés à 0,22 s, marge 0,11 s), `assembler.py` (concat ffmpeg, fondus de 12 ms), Whisper large-v3-turbo avec `initial_prompt` des noms propres, `captures2.mjs` qui repère les sections de la page par leur texte avant de découper, plans animés par clés `[temps, fx, fy, zoom]`, `mix.py` qui remonte la musique de 16 dB sur le carton final.
- **Challenge 90 jours, jour 22 (2 min 40)** : passage du 17/11 à 18 h interrompu par un redémarrage vers 5 h 12 après les deux rendus ; le passage de 6 h a contrôlé les MP4 (complets) et fini la livraison sans rien refaire. Prise h1 refaite (ancienne dans `prises-v1/`), scène course 28,9 s, −14,1 LUFS, QR lu.
- KappGen : jours 20 et 21 en échec de publication le 17/11 (« YouTube Studio ne s'est pas ouvert ») et reportés ; le jour 22 est programmé après le jour 21 pour garder l'ordre.
- Contenu : étape du jour 22 (préparer l'arrivée du ghomálá' dans IziVoice) pas faite, dit franchement, rendez-vous du jour 30 menacé.
- `_formations/udemy-saas-claude` : seule une image de cours retouchée, rien à retenir. Aucune mémoire Motion modifiée. Modèle inchangé (outils propres aux prises d'un client, notés dans `references/effets-face-camera.md`).

## 2026-11-19 · Récolte : miniature de la présentation SEO (Illiace Ziguime), Challenge 90 jours (jour 23)
- **Illiace, miniature v2 (18/11)** : les 2 variantes de la v1 (sombre / jaune, `miniature/v1/miniature-A.jpg` et `-B.jpg`) gardées à part ; la v2 part du fond jaune avec le visage du client détouré (`src/photo-a-contour.png`, `photo-b-contour.png`) sur le tiers droit, regard sur la ligne du tiers haut, marges de 56 px partout.
- Contenu de la v2 : « INVISIBLE SUR [logo Google] ? » avec croix rouge, « Et dans les IA ? » + logos ChatGPT, Perplexity, Grok barrés, bouton lecture, pastille Top Rated en haut à droite, bloc noir « Audit SEO de 1 h en visio » avec logos Zoom et Meet. Choix entre les 2 photos encore à faire par Roosevelt.
- Technique : une seule page `miniature.html?p=a|b` (la variante change la photo et la position du bouton lecture), `tools/miniature.mjs` fait les 2 JPEG 1280x720 avec Playwright après `document.fonts.ready`.
- **Challenge 90 jours, jour 23 (2 min 35)** : passage du 18/11 au soir bloqué par le verrou de montage après les prises (20 h 44 à 20 h 50) ; le rattrapage du 19/11 à 6 h 05 a fait seulement les rendus (16:9 en 25 min, 9:16 en 21 min), contrôles OK, −14,0 LUFS, QR lu, programmé dans KappGen le 19/11 à 10 h après le jour 22.
- Contenu : étape du jour 23 (essais du ghomálá' dans le studio) reportée franchement, excuse pour le retard des vidéos de la semaine, rappel que Racine parle baoulé sans qu'aucun locuteur l'ait écoutée, appel du jour aux familles (faire parler un aîné). `scenes.js` retouché le 18/11.
- KappGen : le jour 20 n'a toujours pas de trace de publication après son report (à regarder côté KappGen, pas côté skill).
- Aucune mémoire Motion modifiée. Modèle inchangé (miniature propre au client, règle reportée dans `references/effets-face-camera.md`).

## 2026-11-20 · Récolte : présentation v5 et v6 du SaaS de trading (Gokamo FX), TikTok « trade sur l'or » (Gokamo FX), Challenge 90 jours (jour 24 commencé)
- **Gokamo FX v5 (19/11)** : rangée en `v5/` (le dossier `v3/` contenait déjà v3 et v4) ; voix de la v4 gardée, symbole à plat dessiné trait par trait, affiliation « 5 niveaux » sans pourcentages, Pro = un MT5 Cloud compris ; 1 min 32, 3 rendus. Roosevelt aime l'animation mais demande un nouveau script.
- **v6 (19/11 au soir)** : script `SCRIPT-v6.md` validé avant toute génération ; deux publics dès l'ouverture, alertes sur 4 canaux (notification, Gmail, groupe WhatsApp, Telegram, logos officiels simple-icons), capture « Mes MT5 » montrée en entier avec son bouton, offres, affiliation, sous-titres et phrase de risque retirés (demande explicite), invitation simple « Commence gratuitement ».
- Nouvelle voix clonée, puis « 5 ans » remplacé par « plusieurs années » partout : prises p1, p3, p4 refaites, textes à l'écran, et captures du site et de la page Performance corrigées au moment de la capture. Reste : la page d'accueil du vrai site dit encore « 5 ans ».
- Musique « Zero Margin » rejetée par Roosevelt : 3 extraits de sa bibliothèque proposés dans `audio/propositions/`, « Signal Unveiled » choisie, drop à 11 s sur « Voici » (`MUSIQUE=… DROP=11.0 mix6.py`).
- Technique : rendus image seule rangés dans `renders/_image-seule/` (à ne jamais envoyer), puis `livrer-v6.sh` pose les 2 mixages, fait les 720p et contrôle chaque fichier (ffprobe + volumedetect). v6 livrée, 1 min 31, −14 LUFS ; avis de Roosevelt attendu.
- **TikTok trade sur l'or (19/11, 1 min 09, 9:16)** : 8 enregistrements d'écran iPhone d'un trade sur compte DÉMO montés sans voix ni sous-titres : accroche sur l'image du résultat, passages accélérés ×4 à ×30 avec un badge « Accéléré ×N » toujours visible, barre d'étapes (positions, TP1, TP2, résultat), coup de zoom et léger flash à chaque coupe, lignes de l'historique surlignées, compteur du gain, logo en fin.
- Honnêteté : seuls les chiffres lus à l'écran sont montrés ; l'entrée et le 1er TP n'ont pas été filmés, on les montre par le graphique juste après et la ligne de l'historique ; un 9e enregistrement (autre compte, autre position) écarté.
- Confidentialité : bandeau du haut coupé sur tous les plans (notifications WhatsApp avec des noms), centre de contrôle et écran Réglages (nom, numéro, serveur du compte) retirés.
- Technique : `segments.json` (morceaux, vitesse, recadrage, images fixes) → `extract.py` (ffmpeg `setpts=PTS/N`, images 30 i/s) → `frames.json` lu image par image ; `mix.sh` = musique seule, corps du morceau pris à 40 s puis vraie fin enchaînée avant le carton final, −14 LUFS. Planche de contrôle livrée avec le MP4.
- **Challenge 90 jours, jour 24** : script, données et prises faits le 19/11 entre 18 h 27 et 18 h 32, puis plus rien (aucune ligne ETAT, aucun rendu) ; le passage a sans doute été coupé, à reprendre par la routine.
- Aucune mémoire Motion modifiée. Modèle inchangé (outils propres à ces projets ; la logique d'extraction accélérée tient dans un script court, notée dans les références).

## 2026-11-21 · Récolte : Challenge 90 jours (jours 24 et 25)
- **Jour 24 (2 min 33)** : le passage du 19/11 au soir avait été coupé par un redémarrage après 6 prises sur 10 ; le passage du 20/11 à 15 h 20 a gardé ces prises, fait les 4 manquantes, puis rendus 16:9 et 9:16, `verifier.mjs` OK, rangé dans KappGen. Sorti l'après-midi au lieu du matin.
- **Jour 25 (2 min 39)** : même passage ; rendu retardé de 1 h 30 par le verrou de montage (autre série), machine à charge ≈ 350. `verifier.mjs` OK, programmé dans KappGen le 21/11 à 8 h.
- Pièges : 2 prises (h2 du jour 24, c3 du jour 25) ont renvoyé une publicité d'un autre produit au lieu du texte (3e et 4e cas depuis le 29/10), repérées par la transcription, gardées dans `prises-incident/` et refaites ; une prise a1 de plus de 1 024 caractères coupée, refaite plus courte (règle des 1 000 caractères déjà notée).
- Contenu : étapes des jours 24 (ghomálá' sur textes longs) et 25 (bouton « Écouter le ghomálá' ») pas faites, dites franchement ; le jour 25 renvoie vers Racine Voix 1.2 et montre ses vrais résultats (14 phrases sur 20 s'arrêtent, 59 % des lettres contre 93,5 %).
- KappGen Publish ne publie plus rien depuis le 17/11 (jours 20 à 24 « programme ») : côté KappGen, pas côté skill.
- Aucune mémoire Motion modifiée. Règle ajoutée dans `references/pieges.md` (garder les prises fautives comme preuves). Modèle inchangé.

## 2026-11-22 · Récolte : échange de personnage sur 2 vidéos (IziVoice Henge), Challenge 90 jours (jour 26)
- **Henge, couple remplacé (21/11)** : vidéo couple à table (25,7 s, gardé 0 à 21 s) et vidéo canapé (14,8 s), le couple remplacé par le fondateur et l'influenceuse IA, en une génération chacune (photo 1 = l'homme, photo 2 = la femme), 480p, 81 440 crédits en tout.
- Piège : le devis acceptait 21 s mais le moteur refuse au-delà de 15 s (rien débité) ; la vidéo 1 a été coupée en 2 moitiés de 10,5 s puis recollée.
- Résultat : bons visages sur la vidéo 1, mais t-shirt noir devenu blanc dans la 2e moitié (la photo de référence montrait un t-shirt blanc, les 2 moitiés n'ont aucun lien) ; vidéo canapé ratée (femme d'origine gardée, personnages petits, plan de réaction d'un autre homme). Roosevelt laisse les deux telles quelles, pas de nouvel essai.
- Règles tirées : visage seul recadré comme référence, tenue décrite dans le prompt, partie 2 générée depuis une image du résultat de la partie 1 (reportées dans `references/images-ia.md`). Le correctif côté application (réglage « Tenue », limite 15 s) est suivi dans la fiche IziVoice, pas ici.
- **Challenge 90 jours, jour 26 (2 min 20)** : fait par le passage du 21/11 (18 h 10 à 21 h 20), `verifier.mjs` OK en 16:9 et 9:16 (QR lu), −14,1 LUFS, 11 prises conformes à leur transcription (aucun audio étranger). Scène course à 30,3 s dans la 1re version : h1 raccourcie et refaite (29,3 s). Programmé dans KappGen le 22/11 à 8 h.
- Contenu : étape du jour 26 (essais du ghomálá' par dix volontaires) pas faite, dit franchement ; appel du jour de type `soutien` (« trouvez-nous dix voix »). `scenes.js` retouché.
- KappGen Publish toujours bloqué (jours 20 à 25 encore « programme ») : côté KappGen, pas côté skill.
- Aucune mémoire Motion modifiée. Modèle inchangé (pas de brique de montage nouvelle).

## 2026-11-23 · Récolte : Challenge 90 jours (jour 27)
- **Jour 27 (prévu 2 min 37)** : passage du 22/11 au soir (18 h 07 à 20 h 05) : données, script, 10 prises conformes à leur transcription, mixage à −14,0 LUFS, planches 16:9 et 9:16 regardées, `verifier.mjs` OK sans MP4 (157,3 s), miniature, POST.md et article du blog (439 mots, sans vignette) faits.
- Échec au rendu : verrou de montage tenu plus de 90 min par 2 séries de guerre l'une après l'autre, machine à charge ≈ 200. L'état garde la commande de rendu exacte pour le rattrapage (2 rendus, contrôle, vignette du blog, rangement KappGen).
- Calage : c1 et c3 raccourcis et refaits pour garder la scène course sous 30 s (29,4 s), 3e jour de suite où cette scène frôle la limite.
- Contenu : étape 27 (dernières corrections du ghomálá') pas faite, dit franchement (sans essais ni avis, rien à corriger) ; franchise sur le jour 30 (la voix ne sera pas prête) ; appel du jour de type `documents` (« vos enregistrements qui dorment »), tiré de la réserve d'avancées. `scenes.js` retouché.
- KappGen a replanifié seul les jours 20 à 26 (du 23/11 au 29/11) ; toujours aucune publication depuis le 17/11 : côté KappGen, à arbitrer par Roosevelt.
- Aucune mémoire Motion modifiée. Règle ajoutée dans `references/pieges.md` (tout préparer avant le rendu et laisser la commande exacte quand le verrou manque). Modèle inchangé.

## 2026-11-26 · Récolte : présentation de l'application Tradecompagni (v1 musique seule, puis version voix off)
- **v1 (25/11, 67 s, 9:16, musique seule)** : faite d'après une vidéo modèle reçue par WhatsApp ; grille reprise (titre en haut, téléphone lumineux, étiquette, avertissement fixe, 7 à 9 s par scène) mais ressorts d'arnaque refusés (revenus quotidiens, parrainage sur 3 niveaux, nom d'un grand fonds usurpé) : on montre seulement ce que fait l'application. Moteur `core.js` repris de Gokamo FX v3.
- À nous : flèche du logo qui balaie chaque coupe et d'où naît le logo, champs tapés en direct dans la capture, cartes du portefeuille qui sortent de l'écran, plongée dans un graphique en bougies, historique parcouru par un cadre, interrupteur FR / EN, QR du site. Musique iziVoice prise à 13 s pour que le drop tombe sur le nom (4 s).
- **Version voix off (26/11)** : 8 phrases, une par scène, aucune promesse de gain, l'avertissement de risque dit à la fin. Une seule prise iziVoice HD (49,9 s), marque écrite comme elle se dit ; Whisper rend encore le nom comme un mot anglais courant et l'adresse avec un « e » de trop : écoute à faire. Pauses `inserts` (0,5 à 2,3 s) pour laisser chaque animation finir.
- Technique : les scènes lisent les repères s1 à s7 de `timeline.js` (départ 0,35 s avant la phrase) et reprennent les temps fixes de la v1 s'il n'y en a pas : un seul moteur sert les deux versions. État v1 sauvegardé dans `etat-v1/` avant la conversion.
- 16:9 essayé (texte à gauche, visuels à droite) puis écarté : Roosevelt veut le 9:16 seul. Mixages voix et musique seule à −13,7 LUFS.
- Signalé au client : graphique en bougies, numéro tapé et mot de passe inventés ; captures où figure le nom du titulaire écartées. Point ouvert : l'agrément pour recevoir l'argent du public n'est pas confirmé, à demander avant toute diffusion en publicité. Validation de Roosevelt attendue.
- Aucune mémoire Motion modifiée. Pas de fiche SUIVI pour ce client (fiche client seulement). Modèle inchangé (`timeline-voice.mjs` est déjà celui du modèle).

## 2026-11-27 · Récolte : conseils TikTok Gokamo FX (nouvelle série, pilote 001)
- **Nouvelle série** : conseils de trading en 9:16, ~45 s, 2 par jour, envoyés en brouillon sur le compte TikTok de la marque par une routine du serveur. Pilote 001 (« stratégie virale TikTok testée sur 5 ans d'or », 43,7 s) validé par Roosevelt le 27/11.
- Fabrique en une commande : `conseil.json` (4 sections : le piège, le test, la règle, à retenir) + une prise iziVoice par section → `outils/fabriquer.py` → `video.mp4` + `apercu.jpg`. Le calage vient de la durée des prises (voix taillée aux deux bouts, `atempo` 1,08, 0,3 s de pause), sans Whisper.
- Chaque section porte `texte` (ce que dit la voix, nombres en lettres) et `ecran` (même phrase, chiffres, pour les sous-titres) ; sous-titres par morceaux de ~5 mots, durée au prorata des caractères.
- Design : charte de la marque (noir, cartes sombres, citron, rouge des pertes, Inter), barre de 4 étapes qui se remplit, carte qui monte, barres de résultat par année qui poussent une à une, liste qui apparaît au rythme de la voix, carton de fin avec phrase de risque.
- Musique : piste choisie dans `assets/musique/` selon le numéro du conseil (rotation), prise à 20 s, ducking `sidechaincompress` sous la voix, le tout à −14 LUFS.
- Honnêteté : chaque conseil cite le fichier exact d'où viennent ses chiffres (backtests, formation gratuite) ; pertes montrées telles quelles (−30 %, perdante chaque année) ; aucune promesse de gain, avertissement à l'écran et dans la légende ; la partie payante de la formation n'est jamais utilisée comme sujet. Banque de sujets à cocher (`SUJETS.md`).
- Rendu protégé par `flock` : le moteur lit un seul fichier de données (`moteur/conseil.js`), deux rendus en même temps s'écraseraient.
- Aucune mémoire Motion modifiée. Règles reportées dans `voix-et-calage`, `son-et-rendu`, `formats-reseaux`, `pieges`, `narration-et-script`. Modèle inchangé (gabarit propre à la série, déjà complet).

## 2026-11-28 · Récolte : conseils TikTok Gokamo FX (épisode 002 préparé)
- **Conseil 002 « Le risque par trade : 1 % ou moins »** : `conseil.json`, 4 prises iziVoice, légende et images de contrôle faites le 28/11 au matin ; rendu pas encore fait (pas de `video.mp4`), prévu en brouillon TikTok le 28/11 à 17 h.
- Chiffres tirés d'un seul fichier cité (chapitre « Le risque par trade » de la formation gratuite) : ce qu'il reste de 1 000 $ après 10 pertes de suite à 10 %, 5 % et 1 % (348,68 $, 598,74 $, 904,38 $), et la remontée qu'exige une grosse perte.
- La barre d'étapes s'adapte au sujet : la 3e étape devient « La remontée » au lieu de « La règle ». Le visuel `liste` sert à comparer 3 cas chiffrés.
- Technique : `mettre-en-file.sh` par épisode (rendu avec `--stills`, contrôle de la durée entre 30 et 60 s, copie en `.part` puis renommage, `publication.json` écrit en dernier dans `a-publier/`), c'est cette commande qui part dans la file de rendus.
- `SUJETS.md` coché au fil des épisodes (banque tirée de la formation gratuite et des backtests réels, pertes comprises).
- Aucune mémoire Motion modifiée. Règle ajoutée dans `references/livraison.md` (dépôt dans une file de publication). Modèle inchangé.

## 2026-11-30 · Récolte : conseils TikTok Gokamo FX (épisodes 004 à 006 en place)
- **Épisode 004 « Les séries de pertes sont normales »** : rendu le 29/11 à 11 h 52 (`video.mp4`, `apercu.jpg`, `conseil-calcule.json`). Chiffres d'un seul chapitre de la formation gratuite : 34 % de réussite, donc 5 pertes d'affilée arrivent environ 1 fois sur 8, et 10 pertes environ 1 fois sur 64.
- **Épisode 005 « Le levier ne change pas le risque »** : rendu le 29/11 à 18 h 03, légende et `mettre-en-file.sh` prêts. Le script prévoit une publication le 30/11 à 9 h ; le dépôt dans la file n'est pas vérifié dans les fichiers.
- **Épisode 006 « Le stop loss ne s'éloigne jamais »** : `video.mp4` présent, mais ni légende ni script de dépôt à la date de la récolte. Dans `SUJETS.md`, ce sujet reste non coché alors que l'épisode existe.
- Validation de Roosevelt pour 004 à 006 : aucune trace dans les fichiers (ni retour écrit, ni case cochée).
- Technique : rien de nouveau, la chaîne `conseil.json` → `fabriquer.py` → `mettre-en-file.sh` a tourné sans changement.
- Mémoires Motion : le dossier de mémoires n'existe pas sur ce serveur, rien à relire.
- Règles reportées dans `references/pieges.md` (chiffre dérivé d'un taux) et `references/narration-et-script.md` (exemple en dollars pour une règle de gestion). Modèle inchangé (aucune brique nouvelle).

## 2026-12-01 · Récolte : conseils TikTok Gokamo FX (épisodes 006 à 008 rendus)
- **Épisode 006 « Le stop loss se place avant d'entrer »** : `video.mp4`, aperçu et calcul présents, coché dans `SUJETS.md`. Validation de Roosevelt non tracée dans les fichiers.
- **Épisode 007 « Les annonces à trois étoiles »** : dossier modifié le 30/11 à 15 h 50 (vidéo présente). Exemple d'un stop qui glisse : risque prévu 16 $, perte réelle 38 $ quand l'or saute de 4 003 à 4 019 $. La carte montre le prévu et le réel l'un à côté de l'autre.
- **Épisode 008 « Les sessions du marché »** : dossier modifié le 1er/12 à 7 h 41, vidéo de 44 s. Horaires convertis en heure du public, avec la mention de l'écart d'une heure en été.
- Technique : le fabricant réécrit `moteur/conseil.js` sous la forme `window.C = {…}`, avec `start` et `dur` par carte, `duree` et `fin.dur` calculés depuis la voix. Le moteur se lit sans serveur. Le verrou `flock` déjà noté dans `pieges.md` reste nécessaire.
- Pièges : aucun nouveau incident dans les fichiers. Le suivi de validation des épisodes 004 à 008 reste à tenir (cases cochées sans retour écrit).
- Mémoires Motion : toujours absentes sur ce serveur.
- Règles reportées dans `references/narration-et-script.md` (prévu contre réel sur une même carte, horaires avec l'écart de saison). Pas de doublon avec `formats-reseaux.md` (le format « conseil en 4 temps » y est déjà). Modèle inchangé : la carte de conseil est propre à cette série, rien de nouveau à extraire.
- `projets/CATALOGUE.md` : ligne `tiktok-conseils` mise à jour (001 à 008).

## 2026-12-03 · Récolte : conseils TikTok Gokamo FX (009 rendu)
- **Épisode 009 « Les arnaques à éviter »** : `video.mp4`, aperçu, calcul et légende présents, case cochée dans `SUJETS.md`. Pas de validation de Roosevelt tracée dans les fichiers (comme pour 004 à 008).
- Angle : un signe d'arnaque (« 30 % par mois garantis ») démontré par un calcul à l'écran : 1 000 $ à 30 % par mois font environ 23 300 $ en un an, plus de 500 000 $ en deux ans. Le chiffre absurde fait le travail, sans que la voix affirme quoi que ce soit de plus.
- Trois signes d'alerte en liste (mot de passe, envoi d'argent, frais de retrait), puis une carte qui finit par l'avertissement, comme les épisodes précédents.
- Contrôle du calcul : 1,3 puissance 12 = 23,3 et 1,3 puissance 24 = 542,8, donc les chiffres affichés tiennent.
- Technique : rien de nouveau dans le moteur ni dans `fabriquer.py`. `conseil-calcule.json` porte bien `start` et `dur` pour chaque carte.
- Mémoires Motion : toujours absentes sur ce serveur.
- Règle reportée dans `references/narration-et-script.md` (promesse irréaliste démontrée par un calcul). Modèle inchangé (la carte de calcul reste propre à cette série). Catalogue interne mis à jour (001 à 009). Catalogue public : ligne déjà à jour, rien à ajouter.

## 2026-12-04 · Récolte : conseils TikTok Gokamo FX (010 et 011 rendus, série complète à 11)
- **Épisode 010 « Le journal de trading »** : `video.mp4` rendu le 3/12 à 15 h 48, aperçu et calcul présents, case cochée dans `SUJETS.md`. Chiffres tirés du chapitre « Le journal de trading » de la formation gratuite (8 infos à noter, 30 min de relecture par semaine, une seule amélioration par semaine).
- **Épisode 011 « Le plan de trading écrit »** : conseil.json retouché le 4/12 à 7 h 30, rendu refait à 7 h 41 (`video.mp4`, aperçu, calcul). Case cochée. Liste de 3 rubriques sur la carte n° 2 ; pas de chiffre, donc pas de graphique (règle reportée dans `references/narration-et-script.md`).
- Validation de Roosevelt pour 010 et 011 : aucune trace dans les fichiers, comme pour 004 à 009.
- Technique : rien de nouveau dans `moteur/conseil.js` ni dans `fabriquer.py` ; le moteur réécrit bien `window.C` avec `start` et `dur` pour chaque carte.
- Mémoires Motion : le dossier n'existe pas sur ce serveur, rien à relire.
- Modèle inchangé (la carte de conseil reste propre à cette série). Catalogue interne mis à jour (001 à 011). Catalogue public : ligne générique déjà suffisante, rien à ajouter.

## 2026-12-05 · Récolte : conseils TikTok Gokamo FX (012 et 013 rendus, série à 13)
- **Épisode 012 « Juger une stratégie »** : `video.mp4` rendu le 4/12 à 15 h 59, 47,8 s, aperçu et calcul présents. Trois cartes de fond (taux de 70 % qui perd, trois cas en liste, formule) puis la carte « à retenir ». Case cochée dans `SUJETS.md`.
- **Épisode 013 « Les challenges prop firm »** : `video.mp4` de 40,5 s rendu ce matin à 7 h 35. Exemple sur 10 000 $ : 5 % par jour (500 $), 10 % au total (compte sous 9 000 $). Chiffres contrôlés, ils tiennent. La mention dit que les règles changent d'une société à l'autre.
- Validation de Roosevelt : aucune trace dans les fichiers, comme pour 004 à 011.
- Pièges : dans 012, deux cas sur trois n'affichent pas le gain moyen. Le -0,09 R (70 %) suppose un gain de 0,3 R, le +0,20 R (60 %) suppose 1 R gagné contre 1 R perdu. Le spectateur ne peut donc pas refaire le calcul à l'écran. Seul le cas à 34 % donne son gain (3 R).
- Technique : rien de nouveau dans `moteur/conseil.js` ni dans `fabriquer.py`. `conseil-calcule.json` porte `start` et `dur` par carte pour les deux épisodes.
- Mémoires Motion : absentes sur ce serveur, rien à relire.
- Règles reportées dans `references/narration-et-script.md` (taux de réussite jugé avec l'espérance ; règlement d'un challenge) et `references/pieges.md` (gain non chiffré dans un calcul affiché). Pas de doublon avec les lignes existantes sur les chiffres dérivés et les promesses irréalistes.
- Modèle inchangé : la carte de conseil reste propre à cette série.
- `projets/CATALOGUE.md` : ligne `tiktok-conseils` mise à jour (001 à 013). Catalogue public : ligne générique déjà suffisante.

## 2026-12-06 · Récolte : conseils TikTok Gokamo FX (014 et 015 rendus, série à 15)
- **Épisode 014 « Vivre du trading ? »** : `video.mp4` rendu le 5/12 à 15 h 38. Pour parler de revenu, le texte part de 1 000 $ à 1 % de risque par trade : 1 R = 10 $, 38 R par an dans le backtest, soit environ 380 $ par an, 32 $ par mois. Les deux années perdantes (2021 et 2022) sont montrées à l'écran, avec la mention « le passé n'est pas une promesse ».
- **Épisode 015 « Vendre : gagner quand le prix baisse »** : `video.mp4` refait le 6/12 à 7 h 35, après une retouche du `conseil.json` à 7 h 30. Un seul exemple sur 0,01 lot d'or vendu à 4 000 $ : +30 $ si le prix tombe à 3 970 $, -10 $ s'il monte à 4 010 $. Les deux issues sont chiffrées, pas seulement le gain.
- Validation de Roosevelt : aucune trace dans les fichiers, comme pour 004 à 013.
- Technique : rien de neuf dans `moteur/conseil.js` ni dans `fabriquer.py`. Une carte « liste » à trois lignes suffit pour la position courte. `conseil-calcule.json` porte `start` et `dur` par carte.
- Mémoires Motion : absentes sur ce serveur, rien à relire.
- Règles reportées dans `references/narration-et-script.md` (revenu exprimé en montant mensuel sur un capital donné, années perdantes montrées ; concept à sens inverse avec ses deux issues chiffrées).
- Modèle inchangé : la carte de conseil reste propre à cette série. `projets/CATALOGUE.md` : ligne `tiktok-conseils` mise à jour (001 à 015).

## 2026-12-07 · Récolte : conseils TikTok Gokamo FX (016 et 017, série à 17)
- **Épisode 016 « La revanche après une perte »** : carte de psychologie sans aucun chiffre. Trois réflexes en liste (trade hors des règles, lot plus gros, pris dans la colère), puis la règle : fermer la plateforme, un plan écrit à l'avance, pas de signal, pas de trade.
- **Épisode 017 « ICT 2022, testée sur 4 marchés »** : backtest sur l'or, le Nasdaq, l'US30, la livre et l'euro. À l'écran : « plus de 1 600 variantes par marché » (le rapport compte 1 728 par marché, arrondi vers le bas), 88 % des variantes perdent sur l'or, Nasdaq et US30 : 0 variante gagnante chaque année de 2022 à 2026, livre et euro : 5 chacune. Recoupé avec `TRADING/RAPPORT-SMC-MMXM.md` (1 728 variantes, 0 et 0, 5 et 5) ; le 88 % sur l'or n'a pas été recoupé.
- Validation de Roosevelt : aucune trace dans les fichiers (comme pour 004 à 015).
- Technique : rien de neuf dans le moteur. Le visuel en barres (`barres` dans `conseil-calcule.json`) sert à comparer des marchés ; la liste suffit pour 016.
- Pièges : un chiffre arrondi à l'écran doit rester vrai (« plus de », arrondi vers le bas) ; une méthode nommée d'un tiers se décrit par ce qu'on a testé, pas par un verdict sur son auteur.
- Mémoires Motion : absentes sur ce serveur, rien à relire.
- Règles reportées dans `references/narration-et-script.md` (méthode d'un tiers testée et publiée avec ses échecs ; réflexe émotionnel montré par le geste à faire) et `references/pieges.md` (chiffre arrondi à l'écran).
- Modèle inchangé. `projets/CATALOGUE.md` : ligne `tiktok-conseils` mise à jour (001 à 017).

## 2026-12-08 · Récolte : conseils TikTok Gokamo FX (SUJETS.md retouché, série toujours à 17)
- **Épisodes 001 à 017** : aucun nouvel épisode depuis le 07/12. Le seul changement est dans `SUJETS.md` (07/12 à 7 h 51) : la ligne « La même stratégie sur le DAX » est marquée SAUTÉE, car son fichier source (`resultats_kasper05_dax`) n'existe plus dans `TRADING/`. Le 017 n'a pas changé depuis son entrée du 07/12.
- Validation de Roosevelt : aucune trace dans les fichiers.
- Technique : rien de neuf dans le moteur ni dans `fabriquer.py`. `conseil-calcule.json` du 017 reste celui de la récolte précédente.
- Pièges : une source citée dans la banque de sujets peut disparaître du dossier. Vérifier que le fichier existe avant d'écrire le conseil, sinon le chiffre publié n'a plus de preuve. Une entrée sautée reste dans la liste, barrée avec sa raison, pour ne pas la refaire par erreur.
- Règles reportées dans `references/pieges.md` (source absente).
- Modèle inchangé. `projets/CATALOGUE.md` : ligne `tiktok-conseils` nettoyée (texte dupliqué sur 014 et 015 retiré), 001 à 017 inchangé.

## 2026-12-10 · Récolte : Gokamo FX conseils TikTok, conseil 018 (piège de l'optimisation)
- **Nouveau conseil 018** : rendu le 10/12 à 7 h 38, 9:16, 45,6 s, tiré de la ligne « Le piège de l'optimisation » de la banque SUJETS.md.
  Pas encore validé : aucune trace de retour de Roosevelt dans les fichiers.
- **Le fond** : la meilleure de 144 variantes, choisie sur 2021-2023, gagne puis perd sur 2024-2026. Le conseil montre ce piège et la règle
  (choisir sur une période, vérifier sur une autre). Chiffres repris du fichier de backtest, sans arrondi.
- **Écran : période et variante écrites en entier** : l'étiquette « 2021-23 » est devenue « 2021-2023 », et le titre dit « la meilleure
  variante de 2021 à 2023 ». Une étiquette courte laisse le spectateur deviner quelle variante et quelle période sont montrées.
- **Calage** : `conseil-calcule.json` ajoute `start` et `dur` à chaque section, calculés à partir des prises `voix/s1` à `s4`, plus la durée
  totale. Le moteur lit ces repères (`window.C` dans `moteur/conseil.js`, réécrit à 7 h 39) au lieu de temps fixes. `conseil.json` reste sans temps.
- **À vérifier avant publication** : la banque cite « kasper05, MEILLEUR n°1 » pour ce sujet, le conseil cite `resultats_kasper_2026-11-04.txt`.
  C'est probablement le même fichier, mais ce n'est pas vérifié ici.
- Pièges reportés dans `references/pieges.md` (période abrégée à l'écran) et `references/voix-et-calage.md` (repères calculés dans un fichier à part).
- Modèle inchangé. `projets/CATALOGUE.md` : ligne `tiktok-conseils` mise à jour (001 à 018).

## 2026-12-11 · Récolte : conseils TikTok Gokamo FX (019 rendu, 020 en cours)
- **Épisode 019 « Les frais comptent »** : `video.mp4` rendu le 10/12 à 15 h 50. Le même test sur l'or donne +1,5 R avec spread 0,30 $ et glissement 0,10 $, puis -18,2 R avec 0,50 $ et 0,20 $ (246 et 233 trades, `resultats_kasper_2026-11-04.txt`, chiffres recoupés). Les deux résultats sont montrés côte à côte en barres. Le 019 n'avait pas encore d'entrée dans ce journal.
- **Épisode 020 « Une preuve sans les pertes »** : pas encore rendu. Voix s1 à s4 faites, `conseil.js` calé le 11/12 à 7 h 33 (durée 35,96 s), `tmp/image.mp4` en cours. Source `TRADING/RAPPORT-KAIZENFX.md` recoupée : 640 variantes, 4 marchés, aucune positive chaque année, historique limité aux trades gagnants. 020 n'est pas encore dans `SUJETS.md`.
- Validation de Roosevelt : aucune trace dans les fichiers, comme pour 004 à 018.
- Piège : `SUJETS.md` dit du 019 « pas doublés » pour les frais. C'est faux pour le glissement (0,10 $ à 0,20 $, soit le double) ; le spread passe de 0,30 $ à 0,50 $ (+67 %). Le texte à l'écran dit seulement « un peu plus hauts », sans ratio, donc rien de faux n'est publié. La banque doit être corrigée.
- Technique : rien de neuf dans le moteur. `moteur/index.html` modifié le 10/12 à 15 h 42, pas de dépôt git dans le dossier client pour le diff. Les repères `start` et `dur` de 018 servent aussi à 019 et 020.
- Pas de fiche `SUIVI/` pour `tiktok-conseils` (seule `gokamo-pay.md` existe) : rien à mettre à jour côté fiche.
- Mémoires Motion : absentes sur ce serveur, rien à relire.
- Règles reportées dans `references/pieges.md` (proportion écrite sans calcul) et `references/narration-et-script.md` (résultat qui dépend d'un réglage).
- Modèle inchangé. `projets/CATALOGUE.md` : ligne `tiktok-conseils` mise à jour (001 à 019, 020 en cours).

## 2026-12-12 · Récolte : conseils TikTok Gokamo FX (020 et 021 rendus, banque épuisée)
- **Épisode 020 « Une preuve sans les pertes »** : `video.mp4` rendu le 11/12 à 8 h 21 (l'entrée du 11/12 le donnait encore en cours).
  La preuve d'un tiers ne montre que les trades gagnants : 640 variantes sur 4 marchés, aucune gagnante chaque année. Le conseil demande
  l'historique complet et propose de refaire le test sur un marché jamais vu. Source `RAPPORT-KAIZENFX.md` non rouverte ici.
- **Épisode 021 « SMC vue en vidéo »** : `video.mp4` rendu le 11/12 à 15 h 46, 9:16, 42 s. Une règle SMC codée et testée sur EUR/USD et GBP/USD,
  5 ans, spread compté : 0 version gagnante sur 32 par paire, exemple M5 à -422 R et -295 R. Premier conseil avec des barres à valeurs
  négatives (`visuel` `barres`). Source `RAPPORT-SMC-VIDEO.md` non rouverte ici.
- Validation de Roosevelt : aucune trace dans les fichiers, ni dans la fiche `youtube-chaines.md` pour 020 ou 021.
- Banque : les deux listes sont épuisées. 020 et 021 ont été ajoutés à partir des rapports `RAPPORT-*.md` (sujets ajoutés le 11/12).
  La ligne DAX reste barrée depuis le 07/12.
- Technique : rien de neuf dans le moteur. `moteur/conseil.js` ne porte qu'un conseil à la fois (`window.C` a été réécrit pour 021) :
  pour refaire 020, recalculer ses repères avant de lancer le rendu.
- Mémoires Motion : absentes sur ce serveur. Pas de fiche `SUIVI/` propre à `tiktok-conseils`, rien à mettre à jour côté fiche.
- Règles reportées dans `references/narration-et-script.md` (preuve qui ne montre que les gagnants).
- Modèle inchangé. `projets/CATALOGUE.md` : ligne `tiktok-conseils` mise à jour (001 à 021 rendus).

## 2026-12-14 · Récolte : conseils TikTok Gokamo FX (022 et 023 rendus, banque épuisée)
- **Épisode 022 « Les 70 % de réussite annoncés par une formation YouTube »** : `video.mp4` rendu le 13/12 à 7 h 42, 9:16 (1080×1920), 44,0 s.
  Une formation annonce 70 % de trades gagnants ; le test sur 5 ans d'or, frais compris, donne 37 % sur 246 trades. Chiffres repris de `SUJETS.md`, source (rapport de test de la formation) non rouverte ici.
  Validation de Roosevelt : aucune trace dans les fichiers.
- **Épisode 023 « Miser plus ne fait pas gagner plus »** : `video.mp4` présent, daté du 13/12 à 15 h 55, 9:16 (1080×1920), 47,2 s (durée prévue 47,18 s dans `moteur/conseil.js`).
  2 000 années tirées au sort sur les 1 671 trades réels d'un robot, départ 100$ : 0 %, 78 % et 100 % des comptes perdent la moitié à 1,25 %, 5 % et 8 % par trade. Source `RAPPORT-MODE-AGRESSIF.md` non rouverte ici.
  Le rendu n'a pas été visionné pour cette entrée, seule la présence du fichier et sa durée ont été contrôlées.
- **Pas de trace dans le journal pour 022** : la récolte du 13/12 l'avait déjà ajouté à `CATALOGUE.md` sans l'inscrire ici. Entrée ajoutée aujourd'hui.
- **Piège** : 023 dit « chez Gokamo FX, le risque par trade reste petit » en plus du test. Rien dans le conseil ne prouve ce réglage de la pratique réelle, à vérifier avant publication. Règle reportée dans `references/pieges.md`.
- **Règle reportée** : le nombre de tirages et le capital de départ s'écrivent à l'écran avant un pourcentage de simulation (`references/narration-et-script.md`).
- **Technique** : `moteur/index.html` inchangé depuis le 10/12. `moteur/conseil.js` réécrit le 13/12 à 15 h 44 : données du 023 avec repères `start` et `dur` par section, `fin.dur` 3,6 s. Rien de neuf dans le moteur.
- **Banque** : `SUJETS.md` marque 022 et 023 comme « liste épuisée ». Il faut une nouvelle source avant le prochain conseil.
- Modèle inchangé. `projets/CATALOGUE.md` : ligne `tiktok-conseils` mise à jour (001 à 023 rendus).

2026-12-15 : rien de nouveau

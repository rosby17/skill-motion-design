# Son et rendu

## Musique
- **Se teste comme la voix** : 2 ou 3 essais (iziVoice génère des musiques sur mesure), on garde celle qui porte le rythme.
- Couper une intro trop douce : la musique doit capter l'attention dès la première seconde.
- **Une musique par marque / par école** quand le client en a plusieurs : chacune son identité.
- Pour une vidéo longue : plusieurs pistes enchaînées (voir `videos-longues.md`).

## Mixage (`tools/mix.mjs`)
- Musique sous la voix avec compression déclenchée par la voix (`sidechaincompress`), puis `loudnorm=I=-14:TP=-1.5:LRA=11`.
- Repère : musique ≈ −14 dB sous la voix (on l'entend dans les pauses). Plus présente si le client le demande (compression plus douce).
- La fin naturelle du morceau est collée juste avant le logo (fondu enchaîné de 1 s) : la musique « conclut » avec la marque ;
  si la marque a une animation de logo, caler l'impact de la musique sur l'impact du logo.
- **Bruitages** discrets et liés au sujet : whoosh aux transitions, clics de l'interface, « logo » à la fin, bip de moniteur pour la
  santé, foule pour le foot. Une banque de bruitages réutilisable fait gagner beaucoup de temps.
- Version **musique seule** : `node tools/mix.mjs --musique-seule` (la musique prend la place de la voix, bruitages gardés).
- Vérifier : `ffmpeg -i x.mp4 -af ebur128 -f null - | grep I:` → −14 LUFS ± 0,5.

## Rendu (`tools/render.mjs <format> <sortie> [fps]`)
- Playwright : `renderAt(t)` pour chaque image (attend les vidéos `seeked`), capture JPEG 95, envoi à ffmpeg par un tube.
- `libx264 -preset slow -crf 20 -pix_fmt yuv420p -profile:v high`, audio `aac 160k`, `-movflags +faststart`.
- **Vidéos à grain ou à particules** : HEVC 3 Mb/s (`hevc_videotoolbox` sur Mac) : 2 à 3 fois plus léger sans perte visible.
- Temps indicatifs (Mac M1 Pro) : 84 s en 16:9 60 i/s ≈ 6-7 min ; 9:16 30 i/s ≈ 2,5 min ; 4:5 ≈ 2 min ; carré ≈ 1,5 min.
- Plusieurs rendus : un script séquentiel (`tools/rendu-livraison.sh`) qui recale chaque voix puis rend chaque version.
- Disque presque plein : copier un projet avec `cp -c` (clones APFS, aucun espace en plus).
- **loudnorm en une passe** sort à −13 LUFS au lieu de −14 → mesurer après, corriger le gain (ou loudnorm en deux passes).
- **Musique ≈ 13 dB sous la voix** : mesurer le niveau pendant la parole ET pendant les pauses ; « on écoute à peine » = voix trop basse, pas musique trop forte.
- **Spot sans bruitages = pauvre** (rejeté) : ~100 bruitages calés sur les cues pour un spot de 2 min 30 (impacts, tampons, fouets, glitch) ; faire générer les bruitages propres à une scène (vibreur, notification, compteur).
- **Rallonger ou raccourcir une musique** : sauter un nombre entier de mesures (8 ou 16) au milieu pour finir sur la vraie fin du morceau.
- **Univers sonore = univers du sujet** : un sujet hacking demande musique et bruitages « cyber » (glitch, bips, alarme, accès refusé) ; une vidéo institutionnelle demande une musique corporate (piano, cordes) et des bruitages feutrés, sans glitch ni fouets. Rejeté deux fois quand le son ne collait pas au sujet.
- **Démo muette** : remonter la musique pendant la démo sans voix (sinon un trou de niveau).
- **Suite collée à une vidéo existante** : mesurer le LUFS de la vidéo d'origine et normaliser la suite au MÊME niveau (ex. −15,6 au lieu de −14), sinon saut de volume au raccord ; démarrer la suite sur l'image de fin de l'original.
- **Révélation du produit** : silence de cassure + montée juste avant le nom, puis drop de la musique PILE sur le mot (rejeté sinon : « on dirait que rien n'a changé »).
- **Fin de musique** : recalculer la boucle (revenir au drop ou sauter en avant d'un nombre entier de mesures) à chaque changement de durée pour finir sur la vraie fin du morceau.
- **Slogan** : bruitages doux (souffle, coup sourd bas) ; les impacts forts ont été jugés « bruts ».
- **Faire entendre un vrai résultat audio** (phrase produite par une IA, enregistrement) : baisser la musique pendant l'extrait et ne pas le sous-titrer
  automatiquement ; le spectateur doit juger le son lui-même.
- **Version sans musique** : si la musique est rejetée, livrer voix + bruitages seuls ; les bruitages de décor (souffle de ligne téléphonique, musique d'un voisin
  à travers le mur, coupure de courant) suffisent à faire vivre la scène. Couper net le souffle d'ambiance sur le mot de la révélation.
- Garder une banque locale de bruitages : les services en ligne de bruitages/musique échouent ou restent bloqués « en cours ».
- **Bruitages déclarés par le moteur** (`window.SFX` = fichier, temps, volume, durée) et lus par le mixeur : le son suit l'image quand on retouche le minutage,
  aucune liste tenue à la main.
- **Rushes de téléphone trop sombres** (événement filmé par le client, rejeté « trop sombre ») : étalonnage automatique par plan : mesurer la luminance
  moyenne (`signalstats` YAVG sur quelques images), gamma = log(moyenne)/log(0,5) borné entre 0,85 et 1,55, + `hqdn3d` léger, contraste 1,04,
  saturation 1,12, `unsharp` doux ; jamais de voile coloré par-dessus. Contrôler la luminosité moyenne avant/après.
- **Vidéo d'écoute** (faire entendre des sons bruts, phrase par phrase) : pas besoin du moteur animé. Une carte fixe par phrase rendue par Playwright,
  puis ffmpeg `-loop 1 -tune stillimage` avec 0,6 s avant le son et 1,2 s après (`adelay` + `apad`), segments collés par `concat -c copy`. Rapide et sans risque de décalage.

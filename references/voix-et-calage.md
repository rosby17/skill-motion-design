# Voix off et calage au mot près

## Générer (iziVoice)
- Outil MCP `izivoice` : `generate_speech(voice_id, text, speed)` puis `get_task_status` → `audio_url` à télécharger avec curl.
- **Une seule prise pour tout le texte** sur un spot (ton homogène). Pour un texte long (≥ 1 min 30, ou une pub de plusieurs
  minutes) : **une prise par phrase ou par paragraphe**, chacune transcrite au mot près, puis assemblées : on refait une phrase sans
  tout régénérer.
- Vitesse : préciser la vitesse quand on présente des essais (certains outils appliquent un ralenti par défaut). « Voix plus forte »
  = vitesse naturelle (1.0) + compression + présence au mixage.
- Les réglages de la voix choisie (identifiant, vitesse) sont dans `prive/REGLAGES.md` s'il existe.
- Trouver une voix : `list_voices(language: fr, page_size: 300)` puis chercher dans le fichier (le résultat est trop gros pour le chat).
- Ne jamais cloner la voix d'un tiers sans son accord (narrateur d'une pub de référence, etc.).
- **Prises d'une même voix : volumes très différents** (−29 et −15 LUFS vus sur un même projet) → mesurer chaque prise (ebur128) et la ramener à ~−16 LUFS avant l'assemblage, gain appliqué après le découpage des silences pour garder le calage.
- **Clone fait à partir d'un vocal court** (16 s WhatsApp) : possible, mais le client et Roosevelt ont rejeté le rendu ; l'outil iziVoice « hd » = MiniMax speech-02-hd, moteur non choisissable → prévenir avant de promettre un « Turbo ».
- **Le client veut enregistrer lui-même** : lui livrer le script en PDF (une ligne par phrase, temps de début et durée, conseils : pièce calme, téléphone à 20 cm, une prise par phrase) + la vidéo sans voix ; à refaire dès que la durée change.

## Essais de voix
- 4 à 6 voix sur le **même passage** (accroche + titre + offre), fichiers `0-actuelle.mp3`, `1-nom-style.mp3`… dans `audio/tests-voix/`,
  dossier ouvert pour le client, tableau « voix / style ». Inclure au moins une voix au public local (accent du pays du client).
- Le client ne veut pas d'aller-retour : faire les essais, les transcrire, choisir la plus juste, garder les autres à disposition.
- **Toujours transcrire une prise avant de l'utiliser** : certains clones récitent un AUTRE texte que celui demandé.
- Client qui aime l'animation mais pas la voix : ne toucher à aucune scène ; essais sur le même passage, puis TOUTES les prises refaites dans la voix
  choisie (garder le même découpage en prises) et la timeline recalée : un mélange de deux voix s'entend.

## Temps des mots
- Transcrire en local (les outils de voix transcrivent mal leurs propres fichiers) : mlx-whisper sur Mac Apple Silicon,
  `mlx_whisper.transcribe(f, language="fr", word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo")`
  (ailleurs : faster-whisper ou whisper.cpp avec horodatage des mots).
- Compléter avec les silences : `ffmpeg -i voix.mp3 -af silencedetect=noise=-38dB:d=0.15 -f null -`.
- Whisper « invente » parfois du texte après la fin (souvent « Merci. ») : vérifier le volume réel de la fin avant de couper.
- Corrections de sous-titres en deux tables : une globale (mot transcrit → mot juste) et une par prise (« prise, mot, n-ième occurrence ») pour
  les mots justes ailleurs dans la vidéo ; la voix ne change pas, seul le texte affiché est corrigé.
- La transcription ne prouve pas la prononciation (un nom de marque peut être transcrit comme un mot courant) : écouter.

## voice-segments.json
`{ file, tempo, lead, tail, inserts: [{at, dur, why}], segments: [[cue, début, fin, texte]] }` (temps dans la prise source).
- `inserts` = respirations ajoutées au montage (laisser un numéro affiché, une page se charger, une pause musicale, une démo de 10 s
  sans voix : la voix reste d'une seule prise, le moteur décale tout ce qui suit).
- `node tools/timeline-voice.mjs <fichier>` → `audio/voice.wav` + `timeline.js` (cues recalées + enveloppe de la voix pour les effets).
- Plusieurs voix possibles pour un même moteur : un fichier `voice-segments-<voix>.json` par voix ; changer de voix = relancer
  timeline + mix, les scènes suivent toutes seules.
- Exemple complet : `modele/voice-segments-exemple.json`.
- **Ajouter une voix à une vidéo d'abord faite à temps fixes** : sauvegarder l'état dans `etat-v1/`, puis faire lire aux scènes les repères `s1…sN`
  (départ ≈ 0,35 s avant la phrase) avec repli sur les temps fixes quand `timeline.js` n'en a pas : un seul moteur rend la version musique seule et la version voix.
- **Changer de voix sans tout recaler** : `cues.txt` (id|texte|texte tel que Whisper l'écrit, ex. chiffres) + `python3 tools/aligner.py voix.wav mots.json [tempo] [lead]` → `voice-segments.json` ; les mots non reconnus sont interpolés. Vérifier le score « N/M mots reconnus ».
- **Plusieurs prises assemblées** : noter le début de chaque prise dans `decalages-<voix>.json` pour en refaire une seule.
- **Phrase ratée (mot avalé, nom mal dit, sigle à l'anglaise)** : revoicer la phrase seule, la recoller dans la voix assemblée en gardant l'ancienne (`voix-…-avant-xxx.wav`), contrôler par transcription (en anglais pour un sigle anglais). Les clones MiniMax avalent parfois le dernier mot d'une phrase : vérifier chaque mot-clé (pays, nom, chiffre).
- **Voix en morceaux** : un petit script qui rogne chaque morceau au premier/dernier mot transcrit, ajoute les pauses voulues et écrit directement `voice-segments.json` (repères au mot près) : changer de voix = relancer le script.
- **Nom de marque haché** : des « … » autour d'un nom font étirer chaque mot par la voix (rejeté : « timide, pas fluide »). Écrire le nom d'une traite et vérifier la durée de chaque mot dans la transcription horodatée (< 0,4 s). Une adresse web s'écrit avec des virgules : « studio, point, izi voïce, point, app ».

## Mots de langues locales et noms propres difficiles (appris le 27/10/2026)
- Un nom de langue ou de lieu mal prononcé décrédibilise tout le message (surtout pour un produit de voix) : générer 3 à 5
  variantes d'écriture phonétique (accent, trait d'union, voyelle doublée, point d'exclamation : « Roma-là », « Romalaa »,
  « Romalà ! »), les déposer dans un dossier `audio/essais-<mot>/`, et laisser le client choisir À L'OREILLE.
- La transcription confirme le mot entendu mais pas l'accent tonique : c'est l'écoute du client qui tranche.
- Adresse web : « slash » est mal lu (transcrit « .com ») → dire « point app, à la page banque de voix ».
- Pour remplacer une phrase au milieu d'une prise longue : option `{"from": "<premier mot gardé>"}` de `assembler.py`.
- **Dialogue à plusieurs voix** : une seule prise de dialogue, transcrite mot à mot, puis découpée en répliques par l'index du premier mot de chaque réplique
  (une cue par réplique + une par mot) ; vérifier les frontières : la transcription colle parfois le 1er mot d'une réplique à la précédente.
- **Silences ajoutés** (pause avant une révélation, démo muette) : les déclarer en `inserts` (instant, durée) dans voice-segments.json plutôt que de couper la prise.
- **Contrôler CHAQUE prise par transcription** : un service de voix a déjà renvoyé l'audio d'une autre personne.
- **Partie à durée plafonnée** (rappel d'une série ≤ 30 s) : compter les mots AVANT de générer (environ 2,5 mots par seconde à la vitesse choisie) ;
  une partie trop longue oblige à refaire plusieurs prises et coûte des crédits pour rien.
- **Retour sur quelques phrases** : regénérer seulement ces passages avec la même voix et les poser dans les silences d'origine, après avoir sauvegardé l'état
  (voice-segments + timeline) dans `etat-vN/` : on garde tout ce qui était validé et on peut revenir en arrière.
- **Nom étranger dans une voix française** (marque anglaise) : écrire la graphie phonétique dans le texte envoyé à la voix, garder la vraie orthographe à l'écran.
- **Proposer une autre voix** : 5 à 6 essais sur le MÊME passage dans `audio/essais-autres-voix/`, le client choisit à l'oreille ; vérifier que chacune prononce les noms propres.
- Certaines voix sont ralenties par défaut par le service de voix : mesurer le débit et recaler le tempo à l'assemblage (ex. ×1,12), sinon la vidéo s'allonge.
- **Casting** : mesurer chaque voix candidate sur la même phrase (hauteur, intonation en demi-tons, débit, relief en dB) et présenter un tableau + une page d'écoute ;
  écarter les voix plates (relief sous 5 dB). Une voix très grave peut rendre une pub « sèche ».
- Un mot court en début de phrase peut être mal attaqué par un clone (« Ta » → « Da ») : le placer en milieu de phrase.
- Garder chaque segment envoyé à la voix sous 1 000 caractères : au-delà, la prise peut être coupée (fin de phrase perdue).
- Transcription qui saute un passage alors que l'audio est bon : retranscrire le morceau seul et recoller les mots, ne pas refaire la prise (crédits).
- **Une seule prise pour une leçon entière** puis découpe automatique : position estimée au prorata des caractères de chaque segment, puis frontière posée sur le silence le plus long à moins de 4 s : un seul appel de voix au lieu d'un par segment (moins cher, ton plus régulier).
- **Musique sous la voix = silences invisibles** : `silencedetect` ne trouve plus les pauses ; couper sur une version sans musique ou vérifier les creux à l'oreille.
- **Leçon à plusieurs voix (prof + voix natives d'une langue étrangère)** : une prise PAR RÉPLIQUE décrite dans `lignes.json` (id, voix, texte, pause), rognée, −16 LUFS, tempo par voix, puis transcrite dans SA langue avec un score de ressemblance (> 0,8) : on ne refait que la réplique fausse.
- **Mot qui s'entend comme un autre** (« sept étapes » → « cette étape ») : réécrire la phrase pour la voix (« il nous reste sept étapes ») plutôt que relancer la même prise, le clone refera la même liaison.
- **Ajouter ou changer un mot dans une voix finale** : régénérer la phrase seule dans la même voix, la recoller à la MÊME durée et refaire seulement la piste son : l'image et le calage restent valides.
- **Texte réordonné sur la VRAIE voix d'une personne** : la faire réenregistrer d'une traite, puis monter les passages (prise, début du 1er mot, début du dernier mot,
  pause) avec des bornes recalées sur le creux d'énergie le plus proche ; corriger les fautes de transcription seulement dans les sous-titres : on garde sa voix sans recoller deux mémos dans le désordre.
- **Mise à jour d'une vidéo après un changement d'offre** : ne refaire que les prises qui changent, dans la même voix clonée et au même tempo, ranger les anciennes à part ; les repères des autres phrases restent valables.
- **Sous-titres depuis Whisper** : table de corrections des noms de marque (« Easy Voice », « chat GPT ») appliquée seulement au texte affiché, blocs de 2-3 mots coupés après la ponctuation.
- **Scène à durée plafonnée (rappel, générique) qui déborde** : réécrire la phrase plus courte et refaire la prise, garder l'ancienne à part ; accélérer la voix ou rogner l'animation casse le calage et le naturel.
- **Série de vidéos courtes faites en chaîne** : une prise par section, taillée aux deux bouts (`silenceremove` + `areverse`), `atempo` ≈ 1,08, posées bout à bout avec 0,3 s de pause : la durée des prises donne le calage, pas besoin de Whisper ni de repères à la main.
- **Deux textes par phrase** dans les données : `texte` pour la voix (nombres en lettres, sinon la voix les lit mal) et `ecran` pour les sous-titres (chiffres, plus lisibles) ; sous-titres par morceaux de ~5 mots, durée au prorata des caractères.
- **Repères de section calculés à part** : début et durée de chaque section sont écrits dans un fichier calculé à partir des prises réelles (`conseil-calcule.json`), le fichier source reste sans temps. Pourquoi : on recale après une nouvelle prise sans réécrire le texte, et le moteur ne garde aucun temps fixe qui décale la voix.

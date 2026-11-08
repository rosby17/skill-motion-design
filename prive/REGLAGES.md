# Réglages de Roosevelt Mogo (PRIVÉ : jamais publié)

Ce fichier remplace `REGLAGES.exemple.md` dans la version privée du skill. Le lire en premier.

## Dossiers
- Projets motion : `~/Documents/Motion/` (clients dans `clients/<client-sujet>/`, cours dans `_formations/<projet>/`).
- File des images ChatGPT : une ligne dans `~/Documents/Motion/IMAGES-A-GENERER.md` ; la tâche ChatGPT (mode Work, toutes les 3 h)
  range les images dans `assets/gen/flow/` ou `neuves/`.
- Bruitages : `~/Documents/YOUTUBE/_commun/PACK ULTIME DE MONTAGE/SFX/`.
- Transcription : `~/Documents/Motion/_outils/whisper-venv/bin/python` (mlx-whisper).
- Avatar 3D de Roosevelt : `YOUTUBE/BUSINESS-ONLINE/roosevelt-mogo/_projets-actifs/tuto-claude-code-motion/sprites/avatar-*.png`.

## Voix iziVoice déjà utilisées
- **VOIX PAR DÉFAUT DE LA CHAÎNE ROOSEVELT MOGO (décision du 22/10) : `clone_2676830` (voix des pubs KappGen), tempo 1.15.**
  Roosevelt n'aime plus l'ancienne voix `clone_2665237` (« The Last Game »). Utiliser `clone_2676830` par défaut pour TOUTES ses
  vidéos. Vérifier CHAQUE prise par transcription : cette voix récite parfois une autre pub et peut mal prononcer sigles/versions.
- Ancienne voix (ne plus utiliser par défaut) : clone « The Last Game » `clone_2665237`.
- Voix iziVoice HD (ElevenLabs multilingual v2) des vidéos Kaspy (École de la Fiscalité, présentation) : `IbbR6Av0dWuQJS0b8JVT`, vitesse 1.0.
- Clones du groupe universitaire (MiniMax) : `clone_2705660` (v1-v2), `clone_2705762` (v3).
- Clone choisi pour une formation (spot 4 formats, 08/10) : `clone_2680509`, tempo 1.0.
- Benjamin - Clear and Engaging `F9KUTOne5xOKqAbIU7yg` (vitesse 0.84, +3 % au montage) ; Emilie - Pro ; Fatou (voix africaine francophone).

## Charte de Roosevelt (ses propres vidéos)
Fond `#0D0D0D`, cartes `#141414` / `#1E1E1E`, halo rouge, accent unique `#C8102E`, texte `#FAFAFA`, police Neue Montreal (installée
dans `~/Library/Fonts`). Jamais d'orange. CTA WhatsApp + QR.
iziVoice : orange `#F6561B`, marine `#232B33`, fond `#0A0C0F`, Neue Montreal, animation de logo officielle (onde qui dessine la bulle).

## Règles de Roosevelt
- Par défaut UN format : 9:16 (voix + musique seule). 16:9 / 1:1 / 4:5 seulement s'il les demande (11/10/2026).
- Jamais iziVoice pour les images (10/10/2026) : prompts ChatGPT + file.
- Il valide une vidéo avant qu'on structure la suivante ; attention aux crédits.
- Les noms de clients restent dans le catalogue interne, jamais dans un contenu publié.

## Vidéos verticales tech de Roosevelt (TikTok monétisé, Reels, Shorts, Facebook) — validé le 16/10/2026
- **Durée** : toujours plus d'1 min (monétisation TikTok), viser 1 min 10 – 1 min 20, 5 min maximum.
- **Modèle** : `YOUTUBE/BUSINESS-ONLINE/roosevelt-mogo/_projets-actifs/tesla-roadster-9x16/index.html` (charte noir/rouge, Neue Montreal, voix
  `clone_2665237`, coup de fouet aux coupes, fil rouge, duel « A ou B » + bulle de commentaire).
- **Signature permanente** : photo ronde (anneau rouge qui respire avec la voix) + « Roosevelt Mogo ». JAMAIS le @ (TikTok finit par « 1 »,
  Facebook non → confusion).
- **Démos réelles laissées sans voix** (plans longs, « sans bavarder »), même si la vidéo s'allonge.
- **Promo quand c'est pertinent** : formation « Motion design avec l'IA » (roosevelt-formation.tools-cl.com), iziVoice, prestations du studio.
- **Qualité (16/10, TikTok a signalé la vidéo Roadster comme « basse résolution »)** : rendu vertical en **HD 1080×1920** (règle du 29/10 : JAMAIS de rendu 4K,
  « on n'a pas besoin de la 4K » ; l'ancien rendu 2160×3840 du 16/10 est abandonné), b-rolls TOUJOURS téléchargés dans la meilleure qualité disponible (4K), et jamais de plan agrandi :
  un recadrage vertical d'une source 16:9 doit venir d'une source 4K (bande de 1215×2160 réduite en 1080×1920, sans agrandissement).

## Prononciation de la marque iziVoice (corrigée par Roosevelt le 27/10/2026, vidéo IziVoice Agent)
- Écrire « Izi Voïce » (ou « Izivoïce ») pour la voix, JAMAIS « IziVoice » brut ; l'orthographe normale reste à l'écran.
- JAMAIS de points de suspension avant ou dans le nom (« Voici… Izi Voïce Agent ! ») : la voix étire chaque mot
  (0,6 s par mot mesurés), le nom sonne haché et « timide ». Écrire « Voici Izi Voïce Agent. » d'une traite.
- Adresse : « studio, point, izi voïce, point, app » (virgules = petites pauses). « point appe » ou « .app » donnaient « ap ».
- Contrôle : la transcription doit donner « Easy Voice » et chaque mot du nom doit durer moins de 0,4 s (mlx-whisper, mots horodatés).

## Vidéos IziVoice : appel à l'action obligatoire (règle de Roosevelt, 27/10/2026)
- TOUTE vidéo de motion design IziVoice finit par un appel à l'action : l'adresse du site ET un QR code qui mène directement
  à la page du produit mis en avant (ex. Agent → https://studio.izivoice.app/agent). « Ce qu'on vend, c'est un site web :
  il faut faciliter l'accès. » Les gens mettent la vidéo en pause et scannent.
- Le QR reste au moins 5 s à l'écran (correction d'erreur H si un logo est posé au centre). Générer le QR avec le paquet
  `qrcode` (déjà installé dans le dépôt IziVoice : `node_modules/qrcode`), en SVG, dans `assets/` du projet.

## Langues locales dans la voix off (Roosevelt, 27/10/2026, vidéo IziVoice Racines)
- Ghomálá' (sa langue maternelle) : écrire « le Romalà ! » pour la voix `clone_2676830` (le « gh » ne se dit pas G, appui sur le « la »).
  « Le plus proche, pas parfait ». Un nom de langue mal prononcé décrédibilise IziVoice : toujours proposer plusieurs écritures à l'écoute.
- Grand-mère de Roosevelt : Kaptche Madeleine. Sa mère, soignante, fait accoucher les femmes (anecdote de la patiente qui ne parlait que le foulfouldé).
- Vidéos à partager sur WhatsApp : 3 min maximum (au-delà, la vidéo est coupée à la réception) ; garder une version longue pour YouTube.

## Livraison pour KappGen Publish (chaîne Roosevelt Mogo, 31/10/2026)
- L'extension ignore tout dossier qui commence par « _ » ou « . » : une vidéo laissée dans `_projets-actifs/<projet>/renders/` n'apparaît JAMAIS dans le panneau.
- Une fois rendue, DÉPLACER la vidéo dans `roosevelt-mogo/contenus/<AAAA-MM-JJ>_<NNN>_<sujet>/06-rendu/` : `video.mp4` (longue 16:9), `short.mp4` (9:16, facultatif), `publication.md` (## Titre / ## Description / ## Mots-clés / ## Commentaire épinglé, chacun dans un bloc de code), `miniature.png`, `sous-titres.srt`. Pas de copie visible ailleurs. Norme complète : `~/Documents/YOUTUBE/NORME-PUBLICATION.md`.

## Vidéos d'actualité de la chaîne Roosevelt Mogo : retours du 31/10/2026 (Binance, Claude Code)
- **Musique trop forte** : « la musique est bonne, mais trop forte, elle empêche de se concentrer sur l'explication ». Mesuré : elle était à
  6 dB sous la voix. Désormais ≈ 20 dB sous la voix (volume 0,08 en 16:9, 0,10 en 9:16 sur ces pistes cyber, avant -14 LUFS), bruitages
  baissés de 40 %, ducking plus fort. Toujours mesurer l'écart voix / musique (ebur128) avant de livrer.
- **Moins de motion design, plus de vrai** : « cherche des illustrations réelles sur Internet, de la vidéo ; pas trop motion design, baisse
  un peu le niveau ». Pour les sujets d'actualité : captures des vraies sources (article, avis officiel, tweet, page de l'outil),
  photos et vidéos réelles du sujet (sites officiels, presse, banques libres de droits type Pexels/Pixabay, extraits courts cités),
  enregistrements d'écran réels (ex. taper la vraie commande dans le Terminal). Le motion design reste pour les schémas qui expliquent,
  en habillage léger. Noter la source de chaque image ; ne pas reprendre d'images de séries ou films protégées.
- **Voix iziVoice (04/11)** : qualité « Turbo (hd) » toujours, jamais « Eco », pas le modèle « Over-Flow ». Pubs IziVoice : voix des vidéos KappGen (Scadrator) ×1,15 phrase par phrase ;
  ne jamais utiliser le clone « Roosevelt Mogo » ni son nom dans une pub.
- **Voix des cours (07/11)** : voix du catalogue (Stéphane David) et Kigali refusées pour les cours (« robotisées ») ; voix retenue = Scadrator ×1,12, toujours contrôlée par transcription (elle peut réciter son enregistrement d'origine).

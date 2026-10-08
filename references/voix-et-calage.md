# Voix off et calage au mot près

## Générer
- iziVoice (MCP `izivoice`) : `generate_speech(voice_id, text, speed)` puis `get_task_status` → `audio_url` téléchargeable avec curl.
- Une seule prise pour tout le texte (ton homogène). Points de suspension « … » pour une respiration, « ! » pour l'énergie.
- Voix déjà utilisées : Benjamin - Clear and Engaging `F9KUTOne5xOKqAbIU7yg` (vitesse 0.84, +3 % au montage) ;
  clone `clone_2680509` (Enairgie v2, tempo 1.0) ; Emilie - Pro (UPES) ; clone Roosevelt « The Last Game » `clone_2665237`.
- Trouver une voix : `list_voices(language: fr, page_size: 300)` puis chercher dans le fichier (le résultat est trop gros pour le chat).
- iziVoice applique souvent une vitesse 0,845 par défaut : le préciser quand on présente des essais.

## Essais de voix
4 à 6 voix sur le même passage (accroche + titre + offre), fichiers `0-actuelle.mp3`, `1-nom-style.mp3`… dans `audio/tests-voix/`,
dossier ouvert pour le client, tableau « voix / style ». Inclure au moins une voix au public local (accent africain pour Abidjan).

## Temps des mots
- `speech_to_text` d'iziVoice échoue sur ses propres URL : transcrire en local.
- `~/Documents/Motion/_outils/whisper-venv/bin/python` + `mlx_whisper.transcribe(f, language="fr", word_timestamps=True, path_or_hf_repo="mlx-community/whisper-large-v3-turbo")`.
- Compléter avec les silences : `ffmpeg -i voix.mp3 -af silencedetect=noise=-38dB:d=0.15 -f null -`.
- Whisper « invente » parfois du texte après la fin (hallucinations) : vérifier le volume réel de la fin avant de couper.
- Whisper écrit « énergie » pour « Énairgie » : la transcription ne prouve pas la prononciation, faire écouter.

## voice-segments.json
`{ file, tempo, lead, tail, inserts: [{at, dur, why}], segments: [[cue, début, fin, texte]] }` (temps dans la prise source).
- `inserts` = respirations ajoutées au montage (laisser un numéro affiché, une page se charger, une pause musicale).
- `node tools/timeline-voice.mjs <fichier>` → `audio/voice.wav` + `timeline.js` (cues recalées + enveloppe de la voix pour les effets).
- Plusieurs voix possibles pour un même moteur : un fichier `voice-segments-<voix>.json` par voix ; changer de voix = relancer
  timeline + mix, les scènes suivent toutes seules.

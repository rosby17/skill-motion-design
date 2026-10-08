# Pièges rencontrés (à relire avant chaque rendu)

- **Chromium de Playwright ne lit pas le H.264** : vidéos de fond et vitrines en WebM VP9 (`-g 10` pour des recherches rapides).
- **Le ffmpeg du Mac n'a ni `drawtext` ni `libass`** : textes en HTML (moteur) ou en PNG + ffconcat, jamais via ffmpeg.
- **zsh ne découpe pas les variables** : `node tools/stills.mjs 169 $TS` passe UN seul argument → écrire `${=TS}`.
- **Ne jamais écrire avec ffmpeg dans le fichier qu'on lit** (`-i audio/voice.wav … audio/voice.wav` l'a vidé) : sortie dans un autre fichier.
- **Python** : `/usr/bin/python3` a numpy + Pillow ; le python de Homebrew non ; mlx-whisper dans `_outils/whisper-venv`.
- **Noms de variables** dans le moteur : ne pas appeler une fonction `s1()` si une scène s'appelle `s1` (erreur « already declared », page blanche).
- **BSD sed** (macOS) ne connaît pas `\b` : remplacements complexes en python ou perl.
- **Masques de titres** (`overflow: hidden`) : un texte trop large est coupé net → réduire la police par format.
- **Timings** : une scène qui finit juste quand la voix finit sa phrase ne laisse rien voir (le site qui se charge) → ajouter une respiration (`inserts`).
- **Clones de voix** : certains récitent un autre texte (pub Scalor) → toujours transcrire la prise avant de l'utiliser.
- **Transitions** : la première bande du balayage a la couleur du fond suivant ; si elle est de la même couleur que la scène, on croit à un texte coupé.
- **Une autre session peut modifier le projet** (voix, timeline) : vérifier `timeline.js` et la durée des rendus avant de livrer.

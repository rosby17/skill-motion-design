# Images IA (ChatGPT) dans un projet motion

- Claude ne génère pas les images : il écrit `assets/gen/prompt-chatgpt.txt` (liste `N. [nom.png] (format) description`) et ajoute
  une ligne à `~/Documents/Motion/IMAGES-A-GENERER.md` (la tâche ChatGPT les range dans `assets/gen/flow/`). Pour un client : « PAS de miniature ».
- Dans la réponse à Roosevelt : le prompt complet dans un bloc copiable + images de référence à joindre (chemin exact) + dossier et noms.
- Style des prompts client : photo cinématographique hyper-réaliste, lieu et personnes du pays du client, lumière dorée, accents aux
  couleurs de la charte, AUCUN texte ni logo, espace vide d'un côté pour le texte, même tenue que la photo de référence.
- Le moteur n'attend pas : `pick('assets/gen/flow/xx.png', 'secours.webm')` + `node tools/media-list.mjs` ; dès que l'image arrive, on relance le rendu.
- Une image par usage précis : fond d'ouverture, fond d'outil, écran d'un portable, page d'un site, public cible…
- Détourage d'un sujet (texte derrière lui, parallaxe) : `swift tools/cutout.swift photo.jpg sujet.png` (même cadrage que l'original).

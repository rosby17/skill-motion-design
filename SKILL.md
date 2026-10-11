---
name: motion-design
description: Créer n'importe quelle vidéo de motion design (spot publicitaire client, pub de lancement SaaS, vidéo de présentation, déclinaisons réseaux sociaux 16:9 / 9:16 / 4:5 / 1:1, vitrine multi-formats, vidéo YouTube animée) avec la méthode de Roosevelt Mogo : moteur HTML + Playwright + ffmpeg, voix iziVoice calée au mot près, musique à −14 LUFS, design « au-delà des standards ». Utilise-le dès qu'on parle de spot, pub vidéo, motion design, animation, montage d'une vidéo client, déclinaison de formats ou retours client sur une vidéo.
---

# Motion design (méthode Roosevelt Mogo)

Ce skill grandit à chaque projet : avant de commencer, lis `JOURNAL.md` (dernières leçons) et `projets/CATALOGUE.md`
(un projet proche existe sûrement : pars de son moteur). Après chaque projet, applique `APPRENTISSAGE.md`.

## Déroulé d'un projet

1. **Brief** : noter mot pour mot les demandes et retours du client (`01-brief-et-retours/`). Récupérer charte, logo, photos réelles,
   numéros, site. Ce qui est validé (voix, musique, ordre des scènes) ne bouge plus sans demande.
2. **Script** : une idée par phrase. Écrire pour la voix : nombres en lettres, sigles épelés (« P V syst », « C F A »), marque écrite
   comme elle se prononce. Voir `references/voix-et-calage.md`.
3. **Voix** : iziVoice, une seule prise pour tout le texte. Si la voix n'est pas imposée : 4 à 6 essais sur le MÊME passage, le client
   choisit. Transcription locale (mlx-whisper) → temps de chaque mot → `voice-segments.json` (cues + respirations).
4. **Moteur** : partir de `modele/index.html` (ou du moteur du projet le plus proche). Une scène = un `div.scene` + une fonction
   `renderN(t)` pure. Tout se déclenche sur les cues de la voix (`qs('cue')`), jamais sur des secondes en dur.
5. **Design** : appliquer `references/design-niveau-waouh.md`. Images IA : prompts ChatGPT (`references/images-ia.md`), le moteur
   tourne avec des images de secours en attendant.
6. **Contrôle** : `node tools/stills.mjs <format> t1 t2…` puis planche ; regarder CHAQUE scène avant le rendu complet
   (textes coupés, chevauchements, éléments hors cadre, ce que dit la voix à ce moment).
7. **Formats** : PAR DÉFAUT, seulement le **9:16 vertical** (TikTok, Reels, Stories), voix + musique seule. Le 16:9, le 1:1 et le 4:5
   seulement quand Roosevelt les demande (`?f=169|11|45`, une mise en page par scène, `references/formats-reseaux.md`).
8. **Son et rendu** : `references/son-et-rendu.md` (−14 LUFS, x264 CRF 20, 60 i/s en 16:9, 30 i/s réseaux).
9. **Livraison** : `references/livraison.md` (noms de fichiers, variantes voix / musique seule, ce qu'il faut signaler au client).
10. **Apprendre** : `APPRENTISSAGE.md`.

## Règles qui ne bougent pas
- **Un seul format par défaut : le vertical 9:16** (le plus partagé sur les réseaux). Ne rendre le 16:9 / carré / 4:5 que sur demande :
  chaque format en plus coûte du temps de rendu et de contrôle (règle de Roosevelt, 11/10/2026).
- Roosevelt veut l'effet « waouh, il a fait plus qu'il n'en faut » : jamais un diaporama, la caméra bouge toujours, les interfaces
  sont vivantes, les textes sont cinétiques.
- Toujours vérifier soi-même (planches d'images) avant de dire que c'est fini ; signaler honnêtement ce qui est inventé (chiffres
  d'exemple, maquette de site, conversation fictive).
- Les pièges connus sont dans `references/pieges.md` : à relire avant chaque rendu.

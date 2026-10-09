# Skill « motion design » de Roosevelt Mogo

Skill Claude Code qui crée n'importe quel motion design avec la méthode de Roosevelt (moteur HTML + Playwright + ffmpeg, voix iziVoice
calée au mot près, design « au-delà des standards », déclinaisons 16:9 / 9:16 / 4:5 / 1:1).
**Offert aux élèves de la formation Motion Design IA.**

- `SKILL.md` : le déroulé d'un projet (point d'entrée du skill)
- `references/` : voix et calage, design, formats réseaux, son et rendu, images IA, livraison, pièges
- `modele/` : moteur de départ (4 formats) + outils (`timeline-voice`, `mix`, `render`, `stills`, `media-list`, `cutout`)
- `projets/CATALOGUE.md` : les projets réalisés et ce que chacun apprend
- `JOURNAL.md` + `APPRENTISSAGE.md` + `outils/recolter.py` : le skill apprend de chaque nouveau projet

Installation : `ln -s "$PWD" ~/.claude/skills/motion-design` (les outils demandent Node + Playwright, ffmpeg, et pour la voix un compte iziVoice).

Police : le modèle utilise Neue Montreal (Pangram Pangram, gratuite pour un usage personnel) : télécharge-la sur https://pangrampangram.com/products/neue-montreal et place les .otf dans `modele/assets/fonts/`.

# Catalogue des projets (partir du plus proche)

Chemins relatifs à `~/Documents/Motion/`. Moteur = fichier à copier pour démarrer.

| Projet | Type | Moteur | Ce qu'il apprend |
|---|---|---|---|
| `clients/enairgie-formation-pv` | Spot formation, client, 77-85 s, 4 formats | `index.html` (multi-format) | Retours client → v2 « waouh », plongée dans un écran, interfaces vivantes, 2 voix interchangeables, 4 formats Facebook Ads. Cours : `_formations/spot-client-enairgie-4-formats/` |
| `clients/cpl-med-checkup-gyneco` | Spot santé client (labo, Douala), 79 s, 4 formats | `index.html` | Charte santé blanche, fil rouge ECG du logo (comète entre scènes, anneau final), 6 « mini-labos » vivants (écho en canvas speckle, Petri, tube, ELISA 96 puits, microscope, compte rendu), prix en compteur à rouleaux, WhatsApp vivant, carte + horaires, bruitages (bip moniteur) |
| `clients/cpl-med-bilan-fertilite` | 2e spot du même client (fertilité), 64 s, 9:16 | `index.html` (« Deux lumières ») | Même client = nouveau concept : nuit violette, deux lumières qui se cherchent (chemins 3D), alliances, carrousel 3D, QR en particules, volets, plan néon. Alternative « Deux qui deviennent un » dans `versions/` (fusion goo, photo dans les lettres, champ de spermatozoïdes, plan isométrique). Cours : `_formations/spot-client-cpl-med-bilan-fertilite/` |
| `YOUTUBE/BUSINESS-ONLINE/roosevelt-mogo/_projets-actifs/vitrine-enairgie-4-formats` | Vitrine 4:5 « 1 spot, 4 formats » | `index.html` | 4 vidéos synchronisées dans une page, charte Roosevelt, avatar 3D |
| `clients/tdr-ecole-fiscalite` | Spot école, 64 s, 16:9 + 9:16 + 1:1 | `index.html` (`L()` 3 formats) | Premier moteur multi-format, voix Benjamin, musique iziVoice rallongée |
| `clients/tdr-ecole-fiscalite/v2` | Spot école v2 après retours client, 2 min 34, 9:16 | `v2/index.html` + `v2/tools/aligner.py` | Programme complet (17 modules) en « ligne de métro », intro mise en scène (téléphone, notification, facture qui grimpe), ~100 bruitages, voix interchangeables par `cues.txt` + aligneur, volumes des prises égalisés, voix finale enregistrée par le client (script PDF + vidéo sans voix) |
| `clients/spot-upes-eem` | 4 spots 9:16 d'écoles (style pub IPAG) | `index.html`, `eem-v2.html` | Versions voix + musique seule, vraies photos détourées, une musique par école, prononciation des sigles |
| `YOUTUBE/BUSINESS-ONLINE/roosevelt-mogo/_projets-actifs/presentation-plateforme` | Vidéo de présentation de la plateforme Roosevelt Formation, ≈ 85 s | `core.js` + `scenes.js` (v2-3d) | Parcours du visiteur, une capture réelle par promesse, voix en 9 morceaux, v1 à plat → v2 3D (écrans qui pivotent, tunnel, constellation), 3 essais de musique. Cours : `_formations/video-presentation-plateforme-roosevelt-formation/` |
| `_formations/pub-kappgen-motion` | Pub SaaS 2 min 42 (KappGen) | Remotion (kappgen-2) | Analyse image par image d'une référence, caméra 3D, logos officiels, plan de 66 scènes |
| `izivoice/izivoice-lancement`, `izivoice/izivoice-pub` | Lancement SaaS iziVoice | `film.html` + `render.mjs` | Pub de lancement, interfaces du produit |
| `YOUTUBE/BUSINESS-ONLINE/roosevelt-mogo/_projets-actifs/pub-formation` | Pub de la formation, 33 s, 9:16 + 1:1 | HTML + Playwright | Version musique seule pour Meta Ads, pub intemporelle |
| `YOUTUBE/BUSINESS-ONLINE/roosevelt-mogo/_projets-actifs/roosevelt-motion-designer` | Présentation « motion designer » (structure 1600) | `film.html` | Charte sombre + rouge, CTA WhatsApp, 72 h |
| `YOUTUBE/BUSINESS-ONLINE/roosevelt-mogo/_projets-actifs/tuto-claude-code-motion` | Tuto avec avatar 3D | sprites `avatar-*.png` | Avatar de Roosevelt détouré, poses |
| `YOUTUBE/SANTE/next-age-health/…` | Vidéos santé 10 min (sprites dessinés) | `index.html` + sprites | Long format, images ChatGPT détourées, pack YouTube |
| `YOUTUBE/SPORT/BALLON-VIRAL/_montage` | Actu foot (Python + ffmpeg) | `montage.py`, `cartes.py` | Rythme JT, fond stade, ré-édition d'extraits en vertical (plans < 3 s) |
| `YOUTUBE/ASTUCES-MAISON/HIDDENFIX/_montage` | Astuces 13 min | `montage.py`, `textes.py` | Images calées phrase par phrase, sous-titres karaoké + .srt |
| `YOUTUBE/RELIGION/RIVIERE-DE-GRACE` | Prière 20 min (grain, particules) | moteur générique | HEVC 3 Mb/s pour les vidéos à grain |

| `YOUTUBE/BUSINESS-ONLINE/roosevelt-mogo/_projets-actifs/tesla-roadster-9x16` | Actu tech TikTok (Tesla Roadster), v2 55 s, 9:16 | `index.html` (9:16 seul) | B-rolls officiels d'une marque tierce (direct X repéré en 480p puis passages coupés en 1080p avec yt-dlp `--download-sections`), plans 16:9 posés au centre sur fond flou, arrêt sur image dans un média (`hold`), coup de fouet à chaque coupe, chrono / compteur / frise, duel « A ou B » + bulle de commentaire avec avatar ; v2 : 2 démos sans voix (scène « REPLAY » cadre 4:5 sur fond flou, `inserts`), signature permanente photo + nom |

Ajouter une ligne à chaque nouveau projet (voir `APPRENTISSAGE.md`).

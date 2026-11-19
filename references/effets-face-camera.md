# Effets autour d'une personne filmée (face caméra)

Sept effets repérés le 31/10/2026 dans une vidéo TikTok qui les présentait comme des « effets » d'une application de montage.
On les refait nous-mêmes avec notre moteur HTML, sur une vidéo où quelqu'un parle face caméra (nos vidéos tech verticales,
une pub où le client se filme, un témoignage). Ils marchent surtout en 9:16.

## Préparer la vidéo source (commun à tous les effets)
- Extraire les images : `ffmpeg -i source.mp4 -vf fps=30 frames/%05d.png`.
- Détourer la personne image par image pour pouvoir poser des éléments DERRIÈRE elle : Vision macOS
  (`VNGeneratePersonSegmentationRequest`, qualité `.accurate`), même logique que `modele/tools/cutout.swift` mais en boucle sur
  le dossier. On obtient `mask/%05d.png`. Lisser le masque d'une image à l'autre (moyenne sur 3 images) sinon le contour tremble.
- Dans le moteur : trois couches par image, fond vidéo, éléments « derrière », personne détourée, puis éléments « devant ».
- Transcrire la voix au mot près (`voice-segments.json`) : chaque effet démarre sur le mot qui l'annonce, jamais sur une seconde en dur.

## Les sept effets

**Glass Widget** (tableau de bord autour de soi). Des cartes en verre dépoli (`backdrop-filter: blur(18px)`, bord blanc à 20 %,
reflet en dégradé) flottent autour de la personne : chiffre qui compte, petite courbe, jauge, notification. Elles tournent
lentement en CSS 3D sur une orbite elliptique, passent derrière la personne quand elles sont « au fond » (couche derrière) et
devant quand elles reviennent. Parallaxe légère : les cartes proches bougent plus. Bon pour parler de résultats, de chiffres, d'un SaaS.

**Documentary** (la vidéo devient un reportage). Étalonnage plus froid et contrasté, grain, léger vignetage, format bandes noires
2.39:1 en option ; bandeau de nom en bas à gauche (nom, fonction) qui se trace ligne par ligne ; date et lieu en machine à écrire ;
coupes vers des images d'archive ou des captures en plein écran avec lent zoom (Ken Burns) ; sous-titres sobres. Pas de musique
forte : nappe grave à -20 dB sous la voix. Bon pour une histoire vraie, une enquête, une actualité tech.

**Orbit** (cartes et captures qui tournent autour de soi). Proche de Glass Widget mais avec de VRAIES captures d'écran (site, appli,
messages, articles) en cartes inclinées qui font le tour de la personne sur un anneau 3D. L'anneau peut accélérer sur un mot fort,
puis une carte sort de l'orbite et vient en plein écran pour la preuve. Bon pour montrer plusieurs sources ou fonctionnalités d'un coup.

**Colorway Split** (écran coupé en deux). Haut : graphique animé sur un aplat de la couleur de la marque (barres qui montent,
courbe qui se trace, chiffre géant qui compte). Bas : la personne recadrée. La ligne de coupe entre en glissant, avec un léger
trait lumineux. Changer la couleur du haut à chaque idée (une teinte par point). Bon pour une comparaison, une progression, un avant/après.

**Spotlight** (projecteur). Tout s'assombrit (calque noir à 70-80 %) sauf un cône ou un disque de lumière sur la personne, bord
doux en dégradé radial ; un peu de poussière dans le faisceau. Le projecteur « s'allume » avec un petit bruit de commutateur.
Bon pour la phrase clé, la révélation, la conclusion.

**Checklist** (liste qui se coche). Une carte avec 3 à 6 étapes apparaît à côté de la personne ; chaque case se coche au mot exact
où l'étape est dite (trait de coche qui se dessine en `stroke-dashoffset`, ligne qui se barre ou passe en couleur, petit « tic »
sonore). Bon pour un tuto, une méthode, « les étapes pour… ».

**Timeline** (logiciel de montage autour de soi). La vidéo se réduit et devient le moniteur d'un faux logiciel de montage :
pistes vidéo et audio en bas avec la forme d'onde de la VRAIE voix, tête de lecture qui avance en temps réel, clips colorés,
panneau d'effets sur le côté. On peut « glisser » un effet sur un clip et le voir s'appliquer. Bon pour parler de montage, d'outils
vidéo, de création de contenu. L'interface reste inventée : pas de copie d'un logiciel existant (logos, nom).

## Règles
- Un ou deux effets par vidéo, choisis selon ce que dit la voix ; jamais les sept à la suite (effet catalogue).
- Les éléments ne cachent jamais le visage ni la bouche ; garder la zone des yeux libre.
- Contenu réel dans les cartes (vraies captures, vrais chiffres) ou signalé comme exemple.
- Contrôler les planches (`stills.mjs`) sur le contour du détourage, surtout les cheveux et les mains qui bougent.

## Présentation d'un client filmé au téléphone (ses propres prises)
Cas Illiace Ziguime (consultant SEO, 17-18/11/2026) : 9 prises carrées 1440x1440 → présentation 16:9 de 2 min 31, v2 validée.
- Monter depuis une liste de coupe dans l'ordre du script (`prise, début, fin`) : silences de plus de 0,45 s (`silencedetect=n=-40dB:d=0.45`) réduits à environ 0,22 s, marge de 0,11 s autour des mots, micro-fondus de 12 ms. Pourquoi : les prises d'un non-professionnel ont des hésitations, le rythme serré se fait sans couper de syllabe.
- Zoom alterné à chaque coupe (1,0 / 1,13 / 1,05 / 1,18 + poussée lente de 2,5 %) : cache les sauts d'image quand deux morceaux viennent de la même prise.
- Le client dit un mauvais chiffre (« 39 euros » au lieu de 49€) : couper la phrase et afficher le bon prix en grand sur un temps muet de sa prise (segment gardé brut). Pourquoi : pas besoin de lui faire refaire la prise ; signaler l'erreur et toute incohérence avec sa page de vente.
- Alterner la mise en page « vidéo à gauche + panneau animé à droite » avec des plans plein écran de vraies captures (profil public, page de vente, avis, résultats d'un client) où la personne passe en bulle avec les sous-titres en bas. Pourquoi : la v1 tout en panneau a été retravaillée, la v2 avec 7 plans plein écran a été validée.
- Quand il énumère une liste de sa page (« ce que nous faisons pendant l'heure »), surligner chaque ligne au moment où il la dit, sur la vraie capture.
- Transcription Whisper avec `initial_prompt` qui contient ses noms propres et termes métier (Upwork, ComeUp, Job Success, GEO, AEO) : moins de corrections à faire dans les sous-titres.
- Plans de captures animés par des clés `[temps, fx, fy, zoom]` (point de l'image placé au centre de l'écran) : un seul format de données pour tous les plans.
- Miniature d'une vidéo face caméra : visage de la personne détouré sur le tiers droit (regard sur la ligne du tiers haut), question courte en très gros à gauche, logos réels barrés d'une croix rouge pour montrer le problème, preuve en pastille (badge, note) et l'offre dans un bloc en bas. Pourquoi : un vrai visage et des logos connus se lisent en une seconde dans la liste de YouTube.
- Une seule page HTML pour toutes les variantes de miniature (`miniature.html?p=a|b` change la photo et ce qui en dépend), rendue en JPEG par Playwright après `document.fonts.ready` ; la version précédente rangée dans `miniature/v1/`. Pourquoi : on propose plusieurs photos au client sans dupliquer la mise en page.

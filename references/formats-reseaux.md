# Décliner une vidéo en formats réseaux (Facebook / Instagram Ads)

**Par défaut : seulement le 9:16** (TikTok, Reels, Stories). Le moteur garde les 4 mises en page possibles, mais on ne rend et on ne
contrôle les autres formats que s'ils sont demandés : chaque format en plus coûte du temps de rendu et de contrôle.

| Format | Taille | Usage | i/s |
|---|---|---|---|
| 16:9 | 1920×1080 | YouTube, site, fil ordinateur | 60 |
| 9:16 | 1080×1920 | Reels, Stories, TikTok | 30 |
| 4:5 | 1080×1350 | Fil Facebook / Instagram mobile (le plus d'espace à l'écran) | 30 |
| 1:1 | 1080×1080 | Fil, carrousels, emplacements carrés | 30 |

## Qualité et durée sur les réseaux verticaux
- **Rendu final TOUJOURS en HD, jamais en 4K** (Roosevelt, 29/10/2026 : « on n'a pas besoin de la 4K ») : 16:9 en 1920×1080,
  9:16 en 1080×1920 (`deviceScaleFactor: 1`). Le flou signalé par TikTok venait d'un plan AGRANDI (source 1080p recadrée ×1,8), pas de la
  définition du rendu : un recadrage vertical se prend dans une source 4K (bande 1215×2160 réduite en 1080×1920, sans agrandissement).
- **Sources en 4K** (format le plus haut, seulement les passages utiles) ; un plan 16:9 qu'on ne peut pas recadrer se pose au centre
  sur un fond flou du même plan.
- **Plus d'1 minute** pour une vidéo TikTok qu'on veut monétiser (programme créateurs) ; viser 1 min 10 – 1 min 20.

## Dans le moteur
- `?f=169|916|11|45`, `W`/`H` selon le format, `L(valeur16:9, valeurVertical, valeurCarré)`, `Y()` pour les ordonnées.
- 4:5 = mise en page carrée décalée de 135 px vers le bas (`OY`) avec fonds étendus : une seule mise en page à maintenir pour 2 formats.
- Blocs complexes (fenêtres d'app, cartes, téléphone, navigateur, calendrier) : construits à leur taille d'origine dans un `frame([x, y, échelle])`.
- Titres : 1 ligne en 16:9, 2 lignes en vertical / carré (`mtitle`). Phrases longues : `whiteSpace: normal` + largeur W − 100.
- Textes centrés en vertical : `row()` (rangée flex centrée) pour les pastilles.
- Médias plein cadre en `W×H` + `object-fit: cover`.
- Points de zoom / d'ouverture (tablette, billet) calculés depuis le cadre du format, jamais en dur.
- Contrôler chaque format avec `stills.mjs` : textes coupés par le masque (réduire la police), éléments sous le logo de coin.

## Vitrine « 1 spot, 4 formats » (pour montrer le savoir-faire)
Page 4:5 sombre (charte du créateur) : 16:9 en haut, 9:16 + 4:5 + 1:1 en dessous, étiquettes de format, cadre rouge qui passe d'une
tuile à l'autre, étapes « Script → Voix off IA → Motion design → 4 formats » en bas. Les rendus sont convertis en WebM VP9 `-g 10`
(Chromium de Playwright ne lit pas le H.264) et recalés image par image (`video.currentTime` puis attente de `seeked`).
Demander l'accord du client avant de publier la vitrine.
- **Présentation d'entreprise ou vidéo institutionnelle pour YouTube** : 16:9 (le 9:16 par défaut vaut pour les spots réseaux) ; demander la destination avant de choisir.
- **Short « réaction » rapide (sans motion design)** : alterner carte-commentaire (source floutée et assombrie + narration) et extraits courts crédités à l'écran avec leur son d'origine (loudnorm −16) ; textes en PNG posés en overlay ; pas de musique (actu sobre) ; finir sur une question clivante, reprise en commentaire épinglé. Script ffmpeg qui recale les cartes tout seul si la voix change.

## Durées de partage (appris le 27/10/2026)
- WhatsApp : une vidéo de plus de 3 min arrive coupée chez le destinataire → version « partage » ≤ 3 min (couper d'abord
  la démo pas à pas, garder l'histoire et l'objectif ; resserrer les silences de 40 %), et garder la version longue pour YouTube.
- Le QR code se montre AU MOMENT de l'action (« scannez ce code » avant « touchez le bouton ») ET en rappel à la fin.
- **Longue + courte** : la longue (16:9) va sur YouTube ; la courte (9:16, ≤ 45 s, un passage fort coupé en fin de phrase) va sur TikTok, Reels et statuts et
  finit par une carte de 6 s « La vidéo complète sur YouTube » (musique seule dessous) : la courte attire, la longue explique.
- Pub mesurée : un lien par pub (`utm_content=<nom de la pub>`) dans le QR et le lien, pour savoir laquelle amène les inscriptions.
- Pub d'un outil en ligne : les formats qui tiennent des mois chez les leaders sont le créateur face caméra + écran, le tuto en étapes sur la vraie appli, et le petit film fait avec l'outil + carte de fin ;
  sous-titres 2-3 mots blancs ; 3 à 5 accroches par vidéo, on coupe les perdantes après 4-5 jours.
- Interface d'un logiciel dans une pub : VRAIES captures, plus d'interface redessinée : elles prouvent que c'est simple et que c'est vrai.
- **Pub « tuto en étapes » sans avatar** : voix off + vraies captures du produit en format téléphone, badges Étape 1/2/3, touches animées, sous-titres 2-3 mots (mot en cours en couleur) ; aussi efficace qu'un avatar et sans crédits ni compte à gérer. Un appel « écris X en commentaire » exige quelqu'un pour répondre.
- **Vidéo dans un écran de téléphone** : la dessiner dans un canvas à ses proportions natives (jamais `object-fit: fill`), sinon elle paraît étirée.
- **Captures mobiles nettes depuis le navigateur intégré** : il rend parfois en 1x ; fenêtre 750×1624 + `zoom: 2` sur la page = mise en page mobile en 2x.
- **TikTok tiré d'enregistrements d'écran (sans voix)** : un `segments.json` (morceaux, vitesse, recadrage, images fixes) puis extraction ffmpeg `setpts=PTS/N` en images 30 i/s ; accélérer les attentes (×4 à ×30) avec un badge « Accéléré ×N » toujours visible et une barre d'étapes : on raconte 1 h 30 en 1 min sans tricher sur le temps.
- **Accroche d'une vidéo de résultat** : ouvrir sur l'image du résultat final assombrie avec la promesse, puis remonter le déroulé ; coup de zoom de 5 % et léger flash à chaque coupe pour garder le rythme sans voix.
- **Conseil TikTok en 4 temps** (~45 s, 9:16) : barre de 4 étapes en haut (le piège, le test, la règle, à retenir) qui se remplit, une carte par étape avec un gros titre de 6 mots maximum, un visuel simple (barres ou liste), sous-titres en bas, carton de fin 3,6 s ; légende de 2 à 4 phrases + avertissement + 5 à 7 hashtags. Le spectateur sait où il en est, il reste jusqu'à la fin.

# Chercher une vidéo d'inspiration avant chaque projet (raivcoo.com)

Depuis que tout le monde monte ses vidéos avec l'IA, beaucoup se ressemblent : mêmes textes qui glissent, mêmes zooms, mêmes
transitions. Pour sortir de ce moule, CHAQUE vidéo commence par une vraie référence choisie sur raivcoo.com (bibliothèque de motion
design classée par type), puis on la dépasse avec le contenu du client. On s'inspire d'une grammaire, jamais d'une vidéo entière.

## 1. Filtrer avant de regarder
Écrire d'abord en 3 lignes dans le brief : le type de vidéo, l'émotion visée, ce que la vidéo doit montrer (interface, produit,
personne, chiffres). Une référence qui ne sert pas ces 3 lignes est écartée, même si elle est belle.

## 2. Chercher sur raivcoo.com (navigateur intégré)
Le filtre ne change pas l'adresse : ouvrir `https://raivcoo.com/` puis cliquer sur l'étiquette (et au besoin « All Software »,
« All Colors »).

| Projet | Étiquettes à essayer |
|---|---|
| Pub de lancement SaaS, application, IA | `Launch video`, `Saas`, `UI / UX`, `Smooth` |
| Spot client (commerce, service, formation) | `Commercial`, `Motion Graphics`, `Colorful`, `Character` |
| Vidéo de présentation, explication | `2d animation`, `Flat Design`, `Shapes`, `Text` |
| Vidéo YouTube longue, documentaire | `Documentary`, `Cinematic`, `Dust & scratches` |
| Logo animé, fin de vidéo | `Logo`, `Loop` |
| Liaisons entre scènes | `Transition`, `Wiggly` |
| Rendu premium, objets en volume | `3D`, `Aesthetic` |

Chaque fiche a sa propre adresse (`https://raivcoo.com/media/<id>`), le nom de l'auteur, un bouton « Details » et souvent le lien vers
la vidéo d'origine (YouTube, Vimeo). Parcourir 10 à 20 fiches, en garder 3 qui passent le filtre, puis en retenir UNE principale et au
plus une secondaire (pour un seul aspect : transitions, typo ou fin).

## 3. Décortiquer sans télécharger
La vidéo de la fiche se lit dans la page : on la met en pause, on la place à une seconde précise, puis on fait une capture.
```js
const v = document.querySelector('video'); v.pause(); v.currentTime = 12;
await new Promise(r => v.addEventListener('seeked', r, { once: true }));
```
Une capture toutes les 1 à 2 s suffit pour une pub de moins d'une minute. Puis suivre `analyser-une-reference.md` (tableau du plan,
règles visuelles, ce qui manque au moteur). Télécharger le fichier `.mp4` seulement avec l'accord de l'utilisateur, et le ranger
dans `_inspiration/` du projet : il ne sort jamais du projet ni d'une livraison.

## 4. Faire plus original que la référence
Noter dans le brief (`01-brief-et-retours/inspiration.md`) :
- **La fiche retenue** : lien, auteur, pourquoi elle sert ce projet.
- **Ce qu'on lui emprunte** (2 ou 3 idées au plus) : un rythme de coupes, un type de transition, une façon de montrer l'interface,
  une idée de typo.
- **Ce qu'on refuse** : ce qu'on voit partout (texte qui sort du flou mot par mot sur fond noir, écran incliné qui tourne, particules
  qui flottent) sauf si on le détourne.
- **Notre écart** : au moins 2 idées qu'aucune des fiches regardées n'a, tirées du métier du client, de son logo ou de son pays
  (un objet du quotidien qui devient l'interface, une matière, un geste, une lumière). C'est cet écart qui rend la vidéo à nous.

Jamais : reprendre le texte, la musique, la voix, les images ou le personnage d'une référence, ni refaire sa suite de plans à
l'identique. La charte du client prime toujours sur les couleurs de la référence.

## 5. Après le projet
Noter « inspiration : <lien de la fiche> » dans la ligne du projet de `projets/CATALOGUE.md` pour ne pas resservir la même référence au même client, et noter
dans `JOURNAL.md` si l'écart a plu ou non.

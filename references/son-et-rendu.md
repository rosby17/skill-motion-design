# Son et rendu

## Mixage (`tools/mix.mjs`)
- Musique sous la voix avec compression déclenchée par la voix (`sidechaincompress`), puis `loudnorm=I=-14:TP=-1.5:LRA=11`.
- La fin naturelle du morceau est collée juste avant le logo (fondu enchaîné de 1 s) : la musique « conclut » avec la marque.
- Vitrines / montages : intro et outro sur une musique de la marque, bruitages discrets (whoosh à la transition, « logo » à la fin)
  dans `YOUTUBE/_commun/PACK ULTIME DE MONTAGE/SFX/`.
- Vérifier : `ffmpeg -i x.mp4 -af ebur128 -f null - | grep I:` → −14 LUFS ± 0,5.

## Rendu (`tools/render.mjs <format> <sortie> [fps]`)
- Playwright : `renderAt(t)` pour chaque image (attend les vidéos `seeked`), capture JPEG 95, envoi à ffmpeg par un tube.
- `libx264 -preset slow -crf 20 -pix_fmt yuv420p -profile:v high`, audio `aac 160k`, `-movflags +faststart`.
- Temps (Mac M1 Pro) : 84 s en 16:9 60 i/s ≈ 6-7 min ; 9:16 30 i/s ≈ 2,5 min ; 4:5 ≈ 2 min ; carré ≈ 1,5 min.
- Plusieurs rendus : script séquentiel (`tools/rendu-livraison.sh`) qui recale chaque voix puis rend chaque format.
- Disque presque plein : copier les projets pour la formation avec `cp -c` (clones APFS, aucun espace en plus).

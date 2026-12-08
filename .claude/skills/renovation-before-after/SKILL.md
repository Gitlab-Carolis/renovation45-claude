---
name: renovation-before-after
description: Crée des comparaisons avant/après de chantier (photos ou vidéos) — volet qui glisse, écran partagé, fondu — au format 9:16 ou 16:9, avec étiquettes AVANT/APRÈS, logo et appel au devis, grâce à FFmpeg (gratuit, local) via r45video. À utiliser quand l'artisan a une photo ou vidéo « avant » et une « après » du même endroit. Ne pas utiliser pour monter un chantier complet avec plusieurs étapes (voir renovation-video-editor).
---

# Avant / Après de chantier

## La règle d'or : le même cadrage
Un avant/après convaincant montre **le même angle, la même hauteur, la même focale**. Avant de monter :
1. Regarder les deux images (ou une image extraite de chaque vidéo).
2. Si les angles sont trop différents, le dire et proposer : refaire la photo « après » au même endroit (donner la consigne : « mets-toi dans l'encadrement de la porte, téléphone à hauteur de poitrine, mode 0,5× désactivé »), ou utiliser le style `cote` (côte à côte) qui pardonne mieux.

## Commandes (r45video, gratuit)
- Volet qui glisse (le plus efficace en Reel) :
  `python r45video.py avantapres avant.jpg apres.jpg montage/aa.mp4 --style volet --format 9x16`
- Écran partagé (haut/bas en 9:16, gauche/droite en 16:9) :
  `python r45video.py avantapres avant.mp4 apres.mp4 montage/aa.mp4 --style cote --format 16x9`
- Fondu enchaîné : `--style fondu`. Durée d'une photo : `--duree-image 3`.
- Ensuite : `habiller` (logo + « Devis gratuit… »), puis `exporter`, puis `controle`.

## Série « avant/après » pour les réseaux
Proposer une série de 3 formats à partir d'un même chantier :
1. Volet 9:16 de 8 s (Reel/TikTok/Short).
2. Carrousel de 4 photos (avant, 2 étapes, après) — légendes rédigées par Claude.
3. Écran partagé 16:9 pour le site et la fiche Google.

## Confidentialité
Vérifier sur les deux images : pas de photo de famille, de courrier, de plaque, de numéro de maison, de visage. Sinon `r45video flouter`.

## Ce qui est exclu
Pas d'IA générative qui « améliore » l'après : un avant/après doit être **vrai**. Ne jamais retoucher le résultat des travaux au-delà de la lumière et des couleurs (risque de pratique commerciale trompeuse).

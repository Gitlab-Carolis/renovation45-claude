---
name: renovation-video-editor
description: Monte une vraie vidéo de chantier à partir de rushs filmés au smartphone — tri, coupe des temps morts, stabilisation, lumière, son, sous-titres français, logo, appel à demander un devis, export 9:16 et 16:9 — avec des outils gratuits et locaux (FFmpeg, auto-editor, faster-whisper) pilotés par l'outil r45video. À utiliser quand l'artisan dit « monte-moi une vidéo », « fais un Reel / Short / TikTok de ce chantier », « nettoie ces rushs ». Ne pas utiliser pour une simple comparaison avant/après (voir renovation-before-after), ni pour publier automatiquement sur un réseau social (interdit).
---

# Monteur vidéo de chantier (100 % gratuit, local)

## Règles qui ne se discutent pas
1. **Les originaux ne sont jamais touchés.** Travailler dans un dossier `montage/` à côté de `rushs/`. `r45video` refuse d'écraser un fichier d'origine.
2. **Confidentialité des clients** : pas de visage de client, de plaque, d'adresse, de numéro de rue, de document ou d'écran lisible. Repérer ces plans et les flouter (`r45video flouter`) ou les écarter. En cas de doute, demander.
3. **Aucune musique sans droits.** Uniquement une musique fournie par l'artisan avec sa licence, ou une musique libre de droits CC0 dont la source est notée dans `montage/LICENCES.txt`. Sinon : pas de musique, le son du chantier suffit.
4. **Jamais de publication automatique.** Produire les fichiers et le texte ; l'artisan publie lui-même.
5. **Ne rien installer sans accord.** Lancer d'abord `python r45video.py doctor` ; si un outil manque, l'expliquer et renvoyer à 07-INSTALLATION.md.

## Où est l'outil
`r45video.py` est livré dans `05-PACK-RENOVATION45/outils/`. Demander à l'artisan où il l'a copié (par défaut `~/R45-ATELIER/outils/r45video.py`). Chaque commande a une aide : `python r45video.py <commande> --help`.

## Déroulé
1. **Brief (2 questions max)** : quel chantier, quel message (« avant/après salle de bain », « les étapes du placo »), quels formats (Reel 9:16, YouTube 16:9, les deux).
2. **Inventaire** : `python r45video.py inventaire rushs/ montage/rushs.csv` → montrer le tableau (durée, orientation, sombre, flou). Proposer une sélection : écarter « trop court », « flou probable », plans en double.
3. **Plan de montage** : proposer l'ordre (accroche 2 s → problème/avant → étapes → résultat/après → appel à l'action) et une durée cible (Reel 20–45 s, YouTube 1–5 min). **Attendre la validation.**
4. **Nettoyage par rush retenu** (dans cet ordre) :
   - `couper` (parole : `--mode silences` ; plans muets avec auto-editor : `--mode mouvement`) ;
   - `stabiliser` seulement si le plan tremble ;
   - `corriger` (lumière, couleurs, débruitage, volume) ;
   - `flouter` si un élément privé apparaît.
5. **Préparer** chaque rush au format cible : `preparer x.mp4 montage/c01.mp4 --format 9x16` (30 i/s, HDR iPhone converti, son garanti).
6. **Assembler** : `assembler montage/assemble.mp4 montage/c01.mp4 montage/c02.mp4 … --effet fade` (autres effets : wipeleft, slideup, circleopen).
7. **Sous-titres FR** (si quelqu'un parle) : `soustitres montage/assemble.mp4 montage/st.srt --corrections references/corrections-metier.txt`, puis **relire et corriger le .srt avec l'artisan**.
8. **Habiller** : `habiller montage/assemble.mp4 montage/habille.mp4 --logo logo.png --srt montage/st.srt --cta "Devis gratuit · <ville> · <téléphone>"` — le texte de l'appel à l'action vient du CLAUDE.md de l'artisan, jamais inventé.
9. **Exporter** : `exporter montage/habille.mp4 livrables/<nom>-9x16.mp4 --format 9x16` (et `--format 16x9` à partir de clips préparés en 16x9 pour YouTube).
10. **Contrôler** : `controle livrables/<nom>-9x16.mp4` (durée, volume -14 LUFS, écran noir). Corriger ce qui sort.
11. **Texte de publication** : titre (≤ 60 caractères), description (3–5 lignes : quoi, où, bénéfice client, appel au devis), 5–8 hashtags locaux (#Orléans #Loiret #rénovation…). Pas de promesse chiffrée non fournie par l'artisan.

## Si l'artisan pilote depuis son iPad (Remote Control)
- Les pièces jointes arrivent sur l'ordinateur : photos dans `~/.claude/uploads/`, autres fichiers téléchargés et cités en `@chemin`. Les **copier** (jamais déplacer) dans `rushs/<chantier>/` avant tout traitement. Si le message indique « attachments did not arrive », demander d'envoyer ces fichiers par AirDrop.
- L'artisan ne voit pas l'écran de l'ordinateur : pour chaque validation, **extraire 2 ou 3 images** du résultat (`ffmpeg -ss <t> -i fichier -frames:v 1 apercu.jpg`) et les montrer, plutôt que de demander de « regarder la vidéo ».
- Réponses courtes, une décision à la fois ; annoncer la durée estimée des rendus et envoyer une notification à la fin si l'artisan le demande.
- Le fichier final va dans `livrables/` ; rappeler qu'il le récupère par AirDrop et publie lui-même.

## Ce que ce skill ne fait PAS bien (dire la vérité)
- Pas de détection automatique de plaques/visages : le floutage est manuel (zone en pixels).
- La stabilisation ne sauve pas un plan très flou ; mieux vaut le retirer.
- Les sous-titres automatiques font des fautes sur le vocabulaire du bâtiment : toujours relire.

## Solutions existantes réutilisées
- Recettes FFmpeg : `iamaanahmad/agents-video-editing-skills` (MIT) et `bryanwhl/ffmpeg-video-editor` (MIT) si l'artisan les a installés.
- Coupe intelligente : `auto-editor` (Unlicense).
- Exclu volontairement : outils à clé d'API (ElevenLabs, HeyGen, fal.ai, eachlabs…) et Remotion (licence payante au-delà de 3 salariés).

Voir `references/corrections-metier.txt` et `references/plan-reel.md`.

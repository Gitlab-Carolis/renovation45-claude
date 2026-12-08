---
name: renovation-brand-design
description: Crée les supports visuels d'un artisan avec des outils gratuits — charte (couleurs, polices libres, règles du logo), cartes de visite, flyers, affiches de chantier, bâche, signature d'e-mail, visuels de publication, carte de fin de vidéo — en HTML/CSS imprimable en PDF ou en SVG, et prépare les fichiers pour un imprimeur. À utiliser pour « fais-moi un flyer », « une carte de visite », « une affiche pour la publicité locale ». Ne pas utiliser pour copier le logo ou la marque d'une autre entreprise, ni pour des images générées par une IA payante.
---

# Charte et supports d'artisan (gratuit)

## Avant de dessiner
1. Lire la charte dans CLAUDE.md (couleurs, logo, slogan). S'il n'y en a pas, proposer **une** charte simple :
   - 2 couleurs + 1 neutre, contraste suffisant (texte lisible au soleil, sur un camion, sur un téléphone) ;
   - 1 police libre (OFL) installable gratuitement, par ex. une police disponible sur Google Fonts ;
   - règles du logo : zone de protection, taille minimale, version claire/foncée.
2. Demander le logo d'origine (PNG transparent ou SVG). Ne jamais redessiner un logo sans accord.

## Supports
| Support | Format | Sortie |
|---|---|---|
| Carte de visite | 85 × 55 mm, fond perdu 3 mm | HTML/CSS → PDF (impression navigateur) |
| Flyer | A5 recto/verso | HTML → PDF |
| Affiche de chantier | A3 / A2 | HTML → PDF ou SVG |
| Visuel réseau | 1080×1350 (portrait) ou 1080×1080 | HTML → capture, ou SVG |
| Carte de fin vidéo | 1080×1920 PNG transparent | à passer à `r45video habiller --logo` |
| Signature e-mail | HTML simple, sans image lourde | copier-coller |

## Règles de contenu
- Toujours : nom, métier(s), zone, téléphone, site, « Devis gratuit » si vrai.
- Jamais : certification, label ou chiffre non confirmé ; photo de client reconnaissable ; image de banque présentée comme un vrai chantier.
- Pour l'imprimeur : PDF, polices incorporées, fond perdu, demander son gabarit.

## Outils gratuits suggérés (aucun abonnement)
Navigateur (impression PDF), Inkscape (SVG, GPL), GIMP (retouche, GPL), LibreOffice Draw (GPL). Les outils en ligne « freemium » ne sont pas recommandés dans ce pack.

---
name: renovation-chantier-report
description: Organise les photos et vidéos de chantier et produit des comptes rendus — classement par chantier et par date, renommage lisible, sélection des meilleures images, journal de chantier, rapport d'avancement pour le client, procès-verbal de fin de travaux à faire signer, liste des réserves. À utiliser pour « range mes photos », « fais le compte rendu de la semaine », « prépare la réception des travaux ». Ne pas utiliser pour supprimer des fichiers sans confirmation, ni pour publier des photos de clients.
---

# Rapports et organisation des chantiers

## Arborescence proposée (créée seulement après accord)
```
CHANTIERS/
  2026-12_ville_type-de-travaux/        ← jamais le nom du client dans le nom du dossier public
    00-admin/      devis, factures, PV (PRIVÉ)
    01-avant/
    02-pendant/
    03-apres/
    04-rushs-video/     originaux, jamais modifiés
    05-montage/         fichiers de travail
    06-publie/          ce qui a été publié + texte + date
```

## Classer et renommer
1. Lister les fichiers (date de prise de vue, type). Proposer un plan de renommage `AAAA-MM-JJ_etape_NN.jpg`.
2. **Montrer le plan, attendre « oui »**, puis copier (pas déplacer) dans la nouvelle arborescence. Ne rien supprimer.
3. Pour les vidéos : `python r45video.py inventaire 04-rushs-video/ 05-montage/rushs.csv` pour repérer flous, sombres, trop courts.

## Comptes rendus
- **Journal de chantier** (1 page/jour ou /semaine) : date, présents, travaux faits, problèmes, décisions, photos de référence.
- **Rapport client** : avancement en %, ce qui est fait, ce qui vient, points à valider par le client, 3–6 photos légendées.
- **PV de réception** : identité des parties, adresse du chantier, date, réception avec ou sans réserves, liste des réserves avec délai de levée, signatures. Rappeler de faire vérifier le modèle par l'assureur ou un juriste.

## Confidentialité
Les dossiers `00-admin` et les photos où l'on reconnaît le client ou son logement restent privés. Seuls les fichiers copiés dans `06-publie/` (après vérification et floutage) peuvent servir à la communication, avec l'accord du client.

---
name: renovation-quotation
description: Prépare un devis de travaux de rénovation clair et professionnel (lignes de prestations, quantités, unités, prix fournis par l'artisan, TVA, conditions, mentions obligatoires) au format tableur LibreOffice/CSV, Markdown ou HTML imprimable en PDF ; vérifie les calculs et les mentions. À utiliser pour « fais-moi un devis », « mets au propre ce devis », « vérifie mon devis ». Ne pas utiliser pour inventer des prix, donner un avis fiscal ou juridique définitif, ni pour envoyer le devis au client.
---

# Devis de rénovation

## Règles
- **Les prix viennent de l'artisan.** Si un prix manque, laisser la case `À COMPLÉTER` et le signaler. Ne jamais estimer un prix « du marché ».
- **Taux de TVA** : demander lequel s'applique (taux normal, intermédiaire, réduit selon la nature des travaux et le logement). Claude rappelle que le choix du taux relève de l'artisan ou de son comptable et que l'attestation client peut être nécessaire ; il ne tranche pas.
- **Calculs vérifiés deux fois** : quantité × prix unitaire = total ligne ; somme HT ; TVA ; TTC. Les écrire en clair sous le tableau.
- **Données client** : rester dans le dossier local de l'artisan ; ne jamais les mettre dans un message public ou un exemple.

## Structure du devis
1. En-tête entreprise (depuis CLAUDE.md : raison sociale, adresse, SIRET, téléphone, e-mail, assurance décennale : assureur + zone de couverture).
2. Client (nom, adresse du chantier), numéro et date du devis, durée de validité.
3. Description du chantier en 2–3 phrases.
4. Tableau par lot (Dépose · Plomberie · Électricité · Placo/Isolation · Carrelage/Sols · Peinture · Nettoyage) : désignation précise, quantité, unité (m², ml, u, forfait), PU HT, total HT.
5. Totaux : HT, TVA par taux, TTC ; acompte éventuel ; modalités de paiement.
6. Délais prévisionnels, conditions (fournitures, évacuation des gravats, accès), mention « devis gratuit » si c'est le cas.
7. Zone de signature « Bon pour accord » + date.

## Mentions à vérifier (liste de contrôle, à faire valider par l'artisan)
Date, numéro, identité complète des deux parties, détail des prestations et des prix unitaires, durée de validité, conditions de paiement, assurance professionnelle obligatoire (décennale pour les travaux concernés), TVA. Rappeler que les règles exactes se vérifient sur les sites officiels (service-public.fr / economie.gouv.fr) et auprès du comptable.

## Formats de sortie (gratuits)
- `devis-AAAA-NNN.csv` à ouvrir dans **LibreOffice Calc** (gratuit) ;
- `devis-AAAA-NNN.html` mis en page, à imprimer en PDF depuis le navigateur ;
- un modèle est fourni dans `05-PACK-RENOVATION45/modeles-prompts/modele-devis.csv`.

# Prompts prêts à l'emploi — Rénovation 45

Copiez, remplacez les noms de fichiers et de villes, puis collez dans Claude Code.

## Vidéo

### V01 · Reel d'un chantier terminé  (Débutant, mission · skill `renovation-video-editor`)

```text
Utilise le skill renovation-video-editor. Dans le dossier rushs/chantier-sdb/, il y a les vidéos de la salle de bain qu'on vient de finir. Objectif : un Reel vertical de 30 secondes maximum pour donner envie de demander un devis. Fais d'abord l'inventaire des rushs, propose-moi une sélection et un plan de montage, et attends mon OK avant de monter. Pas de musique, pas de client visible. Livre le fichier 9:16 dans livrables/ avec un titre et une description.
```

### V02 · Trier les rushs  (Débutant, demande simple · skill `renovation-video-editor`)

```text
Lance l'inventaire des vidéos du dossier rushs/ et classe-les en trois groupes : à garder, à vérifier, à jeter (trop court, flou, sombre). Ne supprime rien, donne-moi seulement le tableau.
```

### V03 · Couper les temps morts  (Intermédiaire, demande simple · skill `renovation-video-editor`)

```text
Dans rushs/explication-isolation.mp4 je parle face caméra avec des blancs. Coupe les silences avec une marge naturelle et enregistre le résultat dans montage/isolation-coupee.mp4. Dis-moi la durée avant et après.
```

### V04 · Stabiliser un plan qui tremble  (Intermédiaire, demande simple · skill `renovation-video-editor`)

```text
Le plan rushs/facade-drone-main.mp4 tremble beaucoup. Stabilise-le dans montage/facade-stable.mp4, puis dis-moi honnêtement si le résultat est utilisable ou s'il vaut mieux le retirer.
```

### V05 · Éclaircir un plan sombre  (Intermédiaire, demande simple · skill `renovation-video-editor`)

```text
Les vidéos de la cave (rushs/cave-*.mp4) sont trop sombres et le son grésille. Corrige la lumière et nettoie le son, sans toucher aux originaux. Montre-moi une image avant/après correction pour que je valide.
```

### V06 · Sous-titres français relus  (Intermédiaire, mission · skill `renovation-video-editor`)

```text
Génère les sous-titres français de montage/assemble.mp4 avec le fichier corrections-metier.txt. Ensuite affiche-moi le texte complet pour que je corrige les mots du métier, puis incruste-les avec le logo et l'appel « Devis gratuit · Orléans & Loiret ».
```

### V07 · Deux formats d'un coup  (Avancé, mission · skill `renovation-video-editor`)

```text
À partir des mêmes rushs du chantier parquet, prépare deux versions : un Reel 9:16 de 25 secondes et une vidéo YouTube 16:9 de 2 minutes avec les étapes expliquées. Même logo, même appel au devis. Montre le plan des deux versions avant de commencer. Termine par le contrôle qualité des deux fichiers.
```

### V08 · Flouter une plaque  (Débutant, demande simple · skill `renovation-video-editor`)

```text
Dans livrables/facade-9x16.mp4, on voit une plaque d'immatriculation en bas à gauche entre 3 et 6 secondes. Floute-la et enregistre une nouvelle version. Montre-moi une image pour vérifier.
```

### V09 · Titre et description YouTube  (Intermédiaire, demande simple · skill `renovation-video-editor`)

```text
Voici ce que montre ma vidéo : pose d'une fenêtre PVC dans une maison à Olivet, dépose de l'ancienne en bois, calfeutrement, finitions. Propose 3 titres YouTube de moins de 60 caractères avec les mots que les gens cherchent, une description de 5 lignes et 6 hashtags locaux. N'invente aucun chiffre.
```

## Avant/après

### A01 · Avant/après en volet  (Débutant, demande simple · skill `renovation-before-after`)

```text
Utilise le skill renovation-before-after avec photos/avant-cuisine.jpg et photos/apres-cuisine.jpg. Fais un volet vertical 9:16, ajoute le logo et l'appel au devis, puis exporte et contrôle.
```

### A02 · Série avant/après pour la semaine  (Intermédiaire, mission · skill `renovation-before-after`)

```text
J'ai 4 chantiers avec une photo avant et une photo après dans photos/. Vérifie d'abord que les cadrages correspondent et dis-moi lesquels sont à refaire. Pour les bons, prépare un volet 9:16 par chantier et une légende Facebook pour chacun.
```

### A03 · Consigne pour la photo après  (Débutant, demande simple · skill `renovation-before-after`)

```text
Je vais refaire la photo après de la salle de bain. Regarde photos/avant-sdb.jpg et explique-moi en 4 consignes simples où me placer et comment tenir le téléphone pour avoir exactement le même cadrage.
```

## Réseaux sociaux

### R01 · Publication Facebook  (Débutant, demande simple · skill `renovation-content-creator`)

```text
Écris une publication Facebook pour le chantier de peinture terminé à Saint-Jean-de-Braye : salon et couloir, murs abîmés rebouchés, deux couches de blanc cassé. Ton chaleureux, un conseil utile pour les clients, appel au devis gratuit, 6 hashtags locaux. Pas plus de 150 mots.
```

### R02 · Légende Instagram  (Débutant, demande simple · skill `renovation-content-creator`)

```text
Propose 3 légendes Instagram différentes pour le Reel livrables/parquet-9x16.mp4 : une drôle, une sérieuse, une qui pose une question. Chaque légende commence par une phrase qui accroche.
```

### R03 · Calendrier éditorial du mois  (Intermédiaire, mission · skill `renovation-content-creator`)

```text
Prépare le calendrier de janvier : 3 publications par semaine en alternant résultat, coulisses, conseil et avis client. Base-toi sur les chantiers listés dans CHANTIERS/. Donne-le en tableau et en fichier CSV ouvrable dans LibreOffice. Ne programme rien.
```

### R04 · Recycler une vidéo YouTube  (Intermédiaire, demande simple · skill `renovation-content-creator`)

```text
Ma vidéo YouTube sur le renfort d'un mur en placo avec de l'OSB a bien marché. Propose 5 idées de Shorts à découper dedans, avec pour chacun le moment, le texte à l'écran et la légende.
```

### R05 · Post LinkedIn pour les pros  (Débutant, demande simple · skill `renovation-content-creator`)

```text
Écris un post LinkedIn qui s'adresse aux agences immobilières et syndics d'Orléans : on fait la remise en état des appartements entre deux locataires. 120 mots, ton professionnel, sans chiffre inventé.
```

## Devis

### D01 · Devis professionnel  (Débutant, mission · skill `renovation-quotation`)

```text
Utilise le skill renovation-quotation. Prépare le devis pour une salle de bain de 6 m² : dépose, receveur extra-plat, doublage placo hydrofuge, faïence 18 m² fournie par le client, peinture plafond. Mes prix sont dans mes-prix.csv. Laisse À COMPLÉTER ce qui manque, vérifie les calculs deux fois et donne-moi le fichier pour LibreOffice et une version à imprimer en PDF.
```

### D02 · Relire un devis  (Intermédiaire, demande simple · skill `renovation-quotation`)

```text
Relis le devis devis-2026-041.csv : vérifie chaque calcul, les totaux, et liste les mentions qui manquent par rapport à la liste de contrôle du skill. Ne change rien, fais juste la liste des corrections.
```

### D03 · Bibliothèque de prix  (Intermédiaire, demande simple · skill `renovation-quotation`)

```text
Crée-moi un fichier mes-prix.csv vide et bien organisé par lot (dépose, plomberie, électricité, placo, carrelage, peinture, menuiserie) avec les colonnes désignation, unité, prix HT, date de mise à jour. Mets 3 lignes d'exemple par lot avec le prix À COMPLÉTER.
```

## Clients

### C01 · Répondre à un prospect  (Débutant, demande simple · skill `renovation-client-communication`)

```text
Un prospect m'écrit sur Facebook : « Bonjour, combien pour refaire une salle de bain ? ». Rédige une réponse polie de 3 phrases qui pose les bonnes questions et propose une visite gratuite cette semaine.
```

### C02 · Relancer un devis  (Débutant, demande simple · skill `renovation-client-communication`)

```text
J'ai envoyé le devis 2026-038 il y a 8 jours sans réponse. Écris un SMS de relance de moins de 300 caractères, sans pression.
```

### C03 · Annoncer un retard  (Intermédiaire, demande simple · skill `renovation-client-communication`)

```text
Le carrelage du chantier de Fleury arrive avec une semaine de retard. Écris un e-mail au client qui explique la situation, donne la nouvelle date prévue et propose de commencer la peinture en attendant.
```

### C04 · Répondre à un avis négatif  (Intermédiaire, demande simple · skill `renovation-client-communication`)

```text
Voici un avis Google à 2 étoiles (je le colle ci-dessous). Propose une réponse publique calme et professionnelle, sans détail privé sur le client, qui propose d'en parler par téléphone. Propose aussi ce que je devrais vérifier avant de répondre.
```

### C05 · Demander un avis  (Débutant, demande simple · skill `renovation-client-communication`)

```text
Le chantier de la cuisine à Olivet est fini et le client est content. Écris un SMS de remerciement qui demande un avis Google, avec la place pour mon lien de fiche.
```

## Référencement local

### S01 · Audit du site  (Intermédiaire, mission · skill `renovation-local-seo`)

```text
Utilise le skill renovation-local-seo. Fais l'audit de mon site en lecture seule : mentions légales, titres, descriptions, données structurées, cohérence de l'adresse et du téléphone, pages services. Donne un tableau constat / gravité / correction, classé du plus urgent au moins urgent. Ne modifie rien.
```

### S02 · Description de la fiche Google  (Débutant, demande simple · skill `renovation-local-seo`)

```text
Rédige la description de ma fiche Google Business Profile en moins de 750 caractères : métiers, zone (Orléans et Loiret), points forts réels de CLAUDE.md. Pas de mots-clés empilés, pas de chiffres inventés.
```

### S03 · Page service par métier  (Intermédiaire, demande simple · skill `renovation-local-seo`)

```text
Écris le texte de la page « Rénovation de salle de bain à Orléans » : 400 mots, 4 intertitres, une FAQ de 4 questions que les clients me posent vraiment, et l'appel au devis. Indique où placer 3 photos de vrais chantiers.
```

## Publicité locale

### P01 · Préparer une pub locale  (Intermédiaire, mission · skill `renovation-marketing-strategy`)

```text
Prépare (sans la lancer) une publicité locale pour les salles de bain : objectif, zone de 20 km autour d'Orléans, public visé, 3 textes courts, le visuel ou la vidéo à utiliser parmi livrables/. Le budget, c'est moi qui le décide : ne propose pas de montant.
```

### P02 · Flyer A5  (Débutant, demande simple · skill `renovation-brand-design`)

```text
Crée un flyer A5 recto pour Rénovation 45 avec mes couleurs et mon logo : 4 métiers, zone, « Devis gratuit », téléphone et un QR code vers le site. Donne-moi un fichier HTML que j'imprime en PDF, avec fond perdu de 3 mm.
```

### P03 · Panneau de chantier  (Débutant, demande simple · skill `renovation-brand-design`)

```text
Fais un panneau de chantier A2 lisible à 10 mètres : logo, « Travaux réalisés par Rénovation 45 », téléphone, site. Trois versions de mise en page à comparer.
```

## Organisation

### O01 · Ranger les photos  (Débutant, mission · skill `renovation-chantier-report`)

```text
Utilise le skill renovation-chantier-report. Mes photos et vidéos de décembre sont en vrac dans Telephone-import/. Propose une arborescence par chantier et un plan de renommage. Montre-moi le plan et attends mon OUI. Copie, ne déplace pas, ne supprime rien.
```

### O02 · Compte rendu client  (Intermédiaire, demande simple · skill `renovation-chantier-report`)

```text
Rédige le point d'avancement de la semaine pour le client du chantier de Saran à partir de mes notes ci-dessous et de 4 photos de CHANTIERS/2026-12_saran/02-pendant/. Une page, ton rassurant, points à valider en fin de page.
```

### O03 · PV de réception  (Intermédiaire, demande simple · skill `renovation-chantier-report`)

```text
Prépare un modèle de procès-verbal de réception de travaux, avec ou sans réserves, à imprimer. Rappelle-moi de le faire valider par mon assureur.
```

## Stratégie

### M01 · Analyser le mois  (Intermédiaire, mission · skill `renovation-marketing-strategy`)

```text
Voici mon tableau suivi-contacts.csv de novembre. Calcule les contacts par source, le taux de devis signés, le panier moyen et le délai de réponse. Dis ce qui marche, ce qui ne marche pas, et propose UNE seule action pour décembre. Si les données manquent, dis-le.
```

### M02 · E-mail aux prescripteurs  (Intermédiaire, demande simple · skill `renovation-marketing-strategy`)

```text
Écris un e-mail de présentation court à envoyer à des agences immobilières d'Orléans : qui on est, ce qu'on fait pour eux (remise en état, petits travaux avant vente), comment nous joindre. 120 mots.
```

## Apprendre

### F01 · Améliorer ma demande  (Débutant, demande simple · skill `renovation-prompt-coach`)

```text
/renovation-prompt-coach Voici ma demande : « fais une vidéo de mon chantier ». Aide-moi à la transformer en vraie mission, une question à la fois.
```

### F02 · Comprendre ce que Claude a fait  (Débutant, demande simple · skill `renovation-prompt-coach`)

```text
Explique-moi en 5 phrases simples ce que tu viens de faire, quels fichiers tu as créés et où, et comment je peux vérifier le résultat moi-même.
```

## iPad

### I01 · Envoyer les rushs depuis l'iPad (parcours A)  (Débutant, demande simple · skill `renovation-video-editor`)

```text
Je t'envoie en pièces jointes 6 vidéos du chantier de Saran. Copie-les dans rushs/2026-12_saran/, fais l'inventaire et montre-moi le tableau. Ne supprime rien. Si un fichier n'est pas arrivé, dis-le-moi pour que je l'envoie par AirDrop.
```

### I02 · Monter un Reel piloté depuis l'iPad (parcours A)  (Intermédiaire, mission · skill `renovation-video-editor`)

```text
Utilise le skill renovation-video-editor sur rushs/2026-12_saran/. Montre-moi le plan, attends mon OK, monte le Reel 9:16, puis montre-moi 3 images du résultat et préviens-moi quand le fichier final est dans livrables/.
```

### I03 · Plan de montage pour iMovie (parcours B)  (Débutant, mission · skill `renovation-prompt-coach`)

```text
Voici 3 photos du chantier et la liste de mes vidéos : [liste]. Prépare un plan de montage pour iMovie sur iPad : ordre, durée de chaque plan, texte à l'écran (6 mots max), transition, durée totale 30 s, fin avec « Devis gratuit · Orléans & Loiret ». Donne-le étape par étape, comme pour un débutant.
```

### I04 · Légende depuis une photo (parcours B)  (Débutant, demande simple · skill `renovation-content-creator`)

```text
Utilise le skill renovation-content-creator. Écris la légende Instagram et Facebook de cette vidéo (photo jointe) : rénovation de salle de bain à Olivet. 120 mots maximum, 6 hashtags locaux, aucun chiffre inventé.
```

# Exercices corrigés

## Exercice 1 — Transformer des rushs de rénovation en Reel

**Consigne :** Tu as 14 vidéos du chantier de carrelage dans rushs/carrelage/. Écris le prompt qui donnera un Reel prêt à publier.

**Version faible :** « Fais un Reel avec mes vidéos de carrelage. »

**Correction :**

```text
Utilise le skill renovation-video-editor. Rôle : monteur vidéo pour mon entreprise de rénovation. Contexte : rushs/carrelage/ contient 14 vidéos de la pose de carrelage chez un client à Orléans. Objectif : un Reel 9:16 de 30 s maximum qui donne envie de demander un devis. Étapes : inventaire, sélection, plan de montage (montre-le-moi et attends mon OK), coupe, lumière, son, logo, appel « Devis gratuit · Orléans & Loiret ». Contraintes : originaux intouchables, aucun client ni adresse visible, pas de musique. Résultat : livrables/carrelage-9x16.mp4 + titre + description + hashtags. Validation : contrôle qualité sans problème, durée ≤ 30 s.
```

**Pourquoi c'est mieux :**

- Le skill est nommé : Claude suit la méthode du pack.
- La durée, le format et le but (des devis) sont précis.
- « Montre le plan et attends mon OK » garde la main à l'artisan.
- Les interdits protègent les clients et évitent la musique sans droits.

## Exercice 2 — Créer une vidéo avant/après

**Consigne :** Tu as une photo avant et une photo après d'une façade. Écris le prompt.

**Version faible :** « Avant après façade. »

**Correction :**

```text
Utilise le skill renovation-before-after avec photos/facade-avant.jpg et photos/facade-apres.jpg. Vérifie d'abord que le cadrage est le même ; si ce n'est pas le cas, dis-le-moi avant de continuer. Fais un volet 9:16 de 8 secondes avec les étiquettes AVANT/APRÈS, mon logo et l'appel au devis, puis exporte et contrôle. Vérifie qu'aucune plaque ni numéro de rue n'est lisible.
```

**Pourquoi c'est mieux :**

- On donne les deux fichiers exacts.
- La vérification du cadrage évite un avant/après raté.
- La confidentialité est demandée explicitement.

## Exercice 3 — Rédiger une publication Facebook

**Consigne :** Écris le prompt pour annoncer la fin d'un chantier de cuisine.

**Version faible :** « Écris un post Facebook sur la cuisine. »

**Correction :**

```text
Utilise le skill renovation-content-creator. Écris une publication Facebook sur la cuisine terminée à Olivet : dépose de l'ancienne, plomberie déplacée, crédence en carrelage métro, peinture. Ton : voisin de confiance, pas pub. Structure : accroche, ce qu'on a fait, un conseil d'entretien, appel au devis gratuit, 6 hashtags locaux. 150 mots maximum. N'invente aucun chiffre.
```

**Pourquoi c'est mieux :**

- Les faits viennent de l'artisan : Claude n'invente pas.
- Le ton et la structure sont donnés.
- La limite de mots rend le texte publiable tel quel.

## Exercice 4 — Créer un devis professionnel

**Consigne :** Écris le prompt pour un devis de peinture d'un appartement.

**Version faible :** « Fais-moi un devis peinture. »

**Correction :**

```text
Utilise le skill renovation-quotation. Devis pour la peinture d'un T3 à Orléans : séjour 25 m² de murs à reboucher, 2 chambres, couloir, plafonds partout, 2 couches. Prix : ceux de mes-prix.csv ; si un prix manque, écris À COMPLÉTER. TVA : laisse-moi la choisir. Vérifie chaque calcul deux fois. Sortie : devis-2026-050.csv pour LibreOffice et une version HTML à imprimer en PDF. Liste à la fin les mentions obligatoires à vérifier.
```

**Pourquoi c'est mieux :**

- Les prix et la TVA restent la décision de l'artisan.
- Le double contrôle des calculs est exigé.
- Le format de sortie est gratuit (LibreOffice, navigateur).

## Exercice 5 — Répondre à un prospect

**Consigne :** Un prospect écrit : « Vous faites les fenêtres ? C'est cher ? ». Écris le prompt.

**Version faible :** « Réponds au client. »

**Correction :**

```text
Utilise le skill renovation-client-communication. Un prospect m'écrit sur Messenger : « Vous faites les fenêtres ? C'est cher ? ». Rédige une réponse de 3 phrases maximum : oui on pose des fenêtres, le prix dépend du nombre, des dimensions et du matériau, propose une visite gratuite avec deux créneaux (mardi matin ou jeudi après-midi). Ton poli et simple, vouvoiement.
```

**Pourquoi c'est mieux :**

- Le message reçu est collé tel quel.
- La réponse ne donne pas de prix au hasard.
- Elle finit par une action concrète : la visite.

## Exercice 6 — Préparer une publicité locale

**Consigne :** Tu veux plus de demandes pour l'isolation. Écris le prompt.

**Version faible :** « Fais-moi une pub. »

**Correction :**

```text
Utilise le skill renovation-marketing-strategy. Prépare une publicité locale sur l'isolation des combles, sans la lancer : objectif (demandes de devis), zone de 25 km autour d'Orléans, public (propriétaires de maisons), 3 textes de 125 caractères, le visuel à choisir dans livrables/. Ne propose pas de budget : je décide. Ajoute une version gratuite de la même campagne (fiche Google, groupes locaux, flyer).
```

**Pourquoi c'est mieux :**

- Claude prépare, l'artisan décide et paie s'il le veut.
- Une alternative gratuite est demandée.
- Le public et la zone sont précis.

## Exercice 7 — Créer un calendrier éditorial

**Consigne :** Écris le prompt pour le planning de février.

**Version faible :** « Planning réseaux. »

**Correction :**

```text
Utilise le skill renovation-content-creator. Prépare le calendrier de février : 3 publications par semaine (Facebook + Instagram), en alternant résultat, coulisses, conseil, avis client réel. Base-toi uniquement sur les chantiers de CHANTIERS/. Pour chaque publication : date, réseau, idée, fichier à utiliser, légende courte. Sortie : tableau + fichier CSV. Ne programme rien.
```

**Pourquoi c'est mieux :**

- Rythme réaliste pour un artisan.
- Les contenus partent de vrais chantiers.
- Le CSV s'ouvre gratuitement dans LibreOffice.

## Exercice 8 — Analyser les performances commerciales

**Consigne :** Tu as noté tes contacts du trimestre dans un tableau. Écris le prompt.

**Version faible :** « Analyse mes chiffres. »

**Correction :**

```text
Utilise le skill renovation-marketing-strategy. Voici suivi-contacts.csv (octobre à décembre). Calcule par mois : contacts par source, devis envoyés, devis signés, taux de signature, panier moyen HT, délai moyen de réponse. Présente un tableau, puis 3 constats et UNE action à tester en janvier. Si une colonne est vide ou incohérente, signale-le au lieu de deviner.
```

**Pourquoi c'est mieux :**

- Les indicateurs sont nommés.
- « Signale au lieu de deviner » empêche les conclusions inventées.
- Une seule action : c'est applicable.

## Exercice 9 — Organiser les photos et vidéos des chantiers

**Consigne :** Ton téléphone contient 600 photos en vrac. Écris le prompt.

**Version faible :** « Range mes photos. »

**Correction :**

```text
Utilise le skill renovation-chantier-report. Le dossier Import-telephone/ contient environ 600 photos et vidéos de 5 chantiers. Propose une arborescence CHANTIERS/AAAA-MM_ville_travaux/ avec 01-avant, 02-pendant, 03-apres, 04-rushs-video, et un plan de renommage par date. Montre-moi le plan sur 10 exemples et attends mon OUI. Ensuite COPIE (ne déplace pas, ne supprime rien) et donne-moi le nombre de fichiers copiés par dossier.
```

**Pourquoi c'est mieux :**

- Aperçu sur 10 exemples avant d'agir en masse.
- Copier plutôt que déplacer : rien ne peut être perdu.
- Un comptage final permet de vérifier.

## Exercice 10 — Itérer sur un résultat

**Consigne :** Claude t'a donné une légende trop « pub ». Écris la correction.

**Version faible :** « C'est nul, refais. »

**Correction :**

```text
La légende est trop commerciale. Garde l'accroche, mais réécris la 2e et la 3e phrase comme si je parlais à un voisin, enlève « exceptionnel » et « n°1 », et termine par une question au lecteur. Ne change pas les hashtags.
```

**Pourquoi c'est mieux :**

- On dit précisément ce qui ne va pas.
- On garde ce qui marche.
- Une seule itération ciblée vaut mieux que tout refaire.

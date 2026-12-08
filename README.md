# Atelier Rénovation 45 pour Claude Code

Modèle de dépôt pour travailler avec **Claude Code depuis un iPad** (app Claude, onglet **Code**) :
10 skills gratuits pour un artisan rénovateur — devis, vidéos de chantier, avant/après, publications,
réponses aux clients, référencement local, stratégie, comptes rendus et coaching de prompts.

**100 % gratuit** : aucun abonnement, aucune API payante, aucun filigrane. Seul prérequis : un abonnement Claude Pro (ou supérieur).

## Installation (une fois, sur l'iPad)

1. Être connecté à GitHub dans Safari.
2. En haut de cette page : **Use this template → Create a new repository**.
   Nom : `atelier-renovation45`, choisir **Private**, puis **Create repository**.
3. Installer l'app GitHub de Claude sur votre compte (demandé lors de la première connexion de GitHub à Claude) et lui donner accès à `atelier-renovation45`.
4. Dans l'app **Claude** → onglet **Code** → choisir le dépôt `atelier-renovation45`.
5. Première demande : « Remplis mon profil d'entreprise avec moi, une question à la fois. »

Les skills et les consignes (`CLAUDE.md`) se chargent tout seuls à chaque session.

## Contenu

| Élément | Rôle |
|---|---|
| `CLAUDE.md` | Profil de l'entreprise et règles que Claude suit à chaque session |
| `.claude/skills/` | Les 10 skills `renovation-*` |
| `modeles/` | 42 demandes prêtes à l'emploi, modèle de devis |
| `procedures/` | Fiche de tournage, check-list avant publication |
| `outils/` | `r45video.py`, montage automatique avec FFmpeg (utilisable seulement là où FFmpeg est installé) |
| `chantiers/` | Un dossier par chantier : textes, devis, comptes rendus (pas de vidéos) |

## Règles communes

Aucun client reconnaissable · aucune musique sans licence · aucun prix, avis ou chiffre inventé ·
aucune publication ni envoi automatique · plan montré avant toute mission · vidéos et photos jamais dans le dépôt.

Licence MIT (voir `LICENSE`).

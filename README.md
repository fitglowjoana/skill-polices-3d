# Skill « Polices 3D » — House of Joana

Des titres en 3D esthétiques (fourrure, chrome, glace, miel, rubis, néon…) pour tes reels et tes visuels, sans graphiste et sans y passer des heures. Une skill pour Claude : 20 styles avec leurs prompts prêts à copier, et un outil qui enlève le fond pour poser le titre sur ta vidéo, même animé.

| Fourrure | Chrome | Glace | Miel | Rubis |
|---|---|---|---|---|
| ![](exemples/fourrure.png) | ![](exemples/chrome.png) | ![](exemples/glace.png) | ![](exemples/miel.png) | ![](exemples/rubis.png) |

## Installer la skill dans Claude

1. Télécharge la skill : **[polices.zip](https://github.com/fitglowjoana/skill-polices-3d/releases/latest/download/polices.zip)** (ne pas utiliser le bouton vert « Code », son zip ne s'installe pas dans Claude).
2. Dans Claude (claude.ai ou l'application) : **Plugins** dans la barre de gauche, puis **Ajouter › Importer un plugin**, et choisis `polices.zip`.
   Si ta barre de gauche affiche **Personnaliser** : **Personnaliser › Skills**, bouton **+**, **Créer une skill › Importer une skill**.
3. Demande à Claude : « Fais-moi un titre 3D en miel avec mon prénom » : il suit la méthode de la skill.

## Ce que contient la skill

- `polices/SKILL.md` : la méthode pas à pas.
- `polices/styles.md` : les 20 styles et le modèle de prompt « mot entier ».
- `polices/scripts/detourer-titre.py` : enlève le fond blanc d'un titre (creux des lettres compris).
- `polices/scripts/composer-mot.mjs` : assemble un mot à partir d'un alphabet lettre par lettre.

Les titres en exemple sont des créations House of Joana.

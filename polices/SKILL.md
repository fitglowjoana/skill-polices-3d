---
name: polices
description: 20 styles de titres en 3D (fourrure, chrome, glace, miel, rubis, néon…) avec leurs prompts prêts à copier, et un outil pour enlever le fond et poser le titre sur une vidéo, même animé. À lire dès qu'on veut un titre esthétique qui ne fait pas « police d'ordinateur ».
---

# Polices 3D — House of Joana

Ces « polices » ne sont pas des fichiers de police : ce sont des **titres en 3D fabriqués par une IA d'image** (Gemini, ChatGPT ou Midjourney), puis détourés pour être posés sur une vidéo ou une photo.

## Méthode (mot entier, la plus rapide)

1. **Choisir un style** dans `styles.md` (20 matières).
2. **Générer le titre** dans l'appli Gemini (gratuite) ou ChatGPT avec le modèle « mot entier » de `styles.md` : ton texte sur une ou deux lignes, en grosses lettres 3D, **sur fond blanc uni**.
   - Vérifier l'orthographe sur l'image : l'IA se trompe parfois d'une lettre. Sinon, regénérer.
   - Garder la même phrase pour tous les styles : seul le nom de la matière change. Tes titres forment une collection.
3. **Enlever le fond** : demander à Claude « enlève le fond blanc de ce titre » en lui donnant l'image, ou lancer
   `python3 scripts/detourer-titre.py titre.jpg titre.png` (besoin de Python avec numpy, scipy et pillow).
   - Le creux des lettres (O, A, D…) devient transparent et le sol blanc sous les lettres disparaît.
   - Chrome et matières grises : ajouter `--garder-sol`, sinon le bas des lettres est rogné.
   - Marbre blanc, perle, verre clair : à générer sur fond vert foncé (voir `styles.md`), sinon le détourage échoue.
4. **Poser le titre** sur ta vidéo : derrière toi (ta tête passe devant les lettres, il faut te détourer) ou au-dessus de toi.

## Titre animé (le miel qui coule, le rubis qui scintille)

1. Anime l'image du titre avec un outil d'image vers vidéo (une animation courte de 2 à 3 secondes : coulure, reflets, scintillement) et récupère-la en GIF ou en MP4.
2. Détoure chaque image de l'animation avec le même cadre :
   ```
   mkdir images detourees
   ffmpeg -i anime.gif -vf "scale=1280:-1:flags=lanczos" images/%03d.png
   for f in images/*.png; do python3 scripts/detourer-titre.py "$f" "detourees/$(basename "$f")" --sans-rognage; done
   ffmpeg -framerate 10 -i detourees/%03d.png -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 28 titre-anime.webm
   ```
3. `titre-anime.webm` garde la transparence : il se pose sur une vidéo comme l'image fixe.

## Alphabet complet (lettre par lettre)

Pour écrire n'importe quel mot dans le même style : générer chaque lettre avec les prompts `{LETTRE}` de `styles.md`, les ranger dans un dossier (`A.png`, `B.png`…), puis `node scripts/composer-mot.mjs <dossier> "MOT" sortie.png`.

## Dans une vidéo

- Titre derrière la personne : rush vertical → titre → personne détourée par-dessus. Placer le titre au-dessus de la tête (haut du cadre) pour qu'il reste lisible : seule la partie basse passe derrière.
- Enchaîner plusieurs styles très vite (0,4 s chacun, petit flash blanc à chaque changement) fait une accroche percutante dès la première seconde.
- Un style par moment fort : le reste du texte reste dans ta charte.

## Règles

- **Droits** : les images générées avec ces prompts sont à toi. Ne jamais reprendre les images d'exemple trouvées sur Pinterest ou Instagram.
- **Fond uni** obligatoire dans le prompt, sinon le détourage laisse des traces.
- Accents : écrire le texte avec ses accents dans le prompt et vérifier qu'ils sont bien sur l'image.

# Portfolio — Smail Ouakli

Portfolio de BUT Informatique (IUT de Blagnac), publié sur https://smail31.github.io.

## Structure
- `index.html` : accueil (présentation, compétences BUT, projets, parcours, contact)
- `sae-*.html` : une page par SAÉ (contexte, mission, réalisations, captures, bilan)
- `assets/css/style.css`, `assets/js/main.js` : style et petites interactions
- `assets/img/` : captures d'écran des projets (format WebP)
- `_outils/generer_site.py` : génère toutes les pages à partir des données (non publié)

## Mettre à jour
1. Modifier les données dans `_outils/generer_site.py` (liste `SAES`, `PERSONNE`).
2. Ajouter les images dans `assets/img/`.
3. Lancer `py -3 _outils/generer_site.py` depuis la racine du dépôt.
4. Vérifier en local : `py -3 -m http.server` puis ouvrir http://localhost:8000.

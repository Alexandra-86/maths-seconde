# Maths Seconde : révisions

Site de révision des mathématiques de Seconde générale, pensé pour le téléphone. Il suit le programme en vigueur en 2026-2027 (arrêté du 26 février 2026, BO n°14 du 2 avril 2026), avec les notions de transition demandées cette année (vecteurs traités comme dans l'ancien programme, arithmétique).

**Lien :** https://alexandra-86.github.io/maths-seconde/

## Contenu

16 chapitres, répartis en cinq parties : nombres et calculs, fonctions, géométrie, statistiques et probabilités, et les parties transversales (logique, Python).

Pour chaque chapitre :

- **Fiche** : définitions, propriétés, démonstrations exigibles, figures.
- **Méthodes** : exemples résolus pas à pas.
- **Pièges classiques.**
- **Exercices** auto-corrigés, classés ★ à ★★★, avec indice et correction détaillée (224 au total).
- **Devoir bilan** noté sur 20, comme un contrôle : chrono, corrigé avec barème, l'élève s'attribue ses points.

En plus :

- **Automatismes du jour** : séries de 10 questions sans calculatrice, générées au hasard (calcul, pourcentages, conversions, fonctions, géométrie, vecteurs, statistiques et probabilités).
- **Entraînement illimité sur les vecteurs**, accessible depuis les deux chapitres Vecteurs.

La progression (exercices réussis, notes des devoirs, séries d'automatismes) est enregistrée dans le navigateur, sur l'appareil utilisé.

## Modifier le contenu

Le site publié est le fichier `index.html`, généré à partir des sources de `src/` :

- `src/template.html` : la page (mise en page, exercices, devoirs, automatismes) ;
- `src/content/cXX_*.py` : un fichier par chapitre (fiche, méthodes, exercices, devoir bilan). Les formules sont écrites en LaTeX entre `$...$` ;
- `src/build.py` : vérifie le contenu (barème des devoirs = 20, réponses des QCM, etc.) et régénère `index.html`.

```bash
cd src
python3 build.py
```

Les formules sont affichées avec MathJax (chargé depuis cdn.jsdelivr.net).

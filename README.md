# Révisions de Seconde : maths et physique-chimie

Site de révision de Seconde générale, pensé pour le téléphone, avec deux matières : les **mathématiques** et la **physique-chimie**. Un bouton en haut de la page d'accueil permet de passer de l'une à l'autre.

**Lien :** https://alexandra-86.github.io/maths-seconde/ (la physique-chimie : https://alexandra-86.github.io/maths-seconde/#physique)

Programmes suivis, en vigueur en 2026-2027 :

- **Maths** : arrêté du 26 février 2026 (BO n°14 du 2 avril 2026), avec les notions de transition demandées cette année (vecteurs traités comme dans l'ancien programme, arithmétique).
- **Physique-chimie** : arrêté du 17 janvier 2019 (BO spécial n°1 du 22 janvier 2019).

## Contenu

**Maths : 16 chapitres** en cinq parties (nombres et calculs, fonctions, géométrie, statistiques et probabilités, parties transversales : logique et Python). 224 exercices.

**Physique-chimie : 16 chapitres** en quatre parties, 207 exercices :

- Constitution et transformations de la matière : corps purs et mélanges, solutions, atome, électrons et tableau périodique, mole, transformations physiques, chimiques et nucléaires.
- Mouvement et interactions : décrire un mouvement, les forces, le principe d'inertie.
- Ondes et signaux : le son, la lumière, les lentilles et l'œil, les signaux électriques et capteurs.
- Mesures et incertitudes.

Pour chaque chapitre :

- **Fiche** : définitions, propriétés, schémas.
- **Méthodes** : exemples résolus pas à pas.
- **Pièges classiques.**
- **Exercices** auto-corrigés, classés ★ à ★★★, avec correction détaillée.
- **Devoir bilan** noté sur 20, comme un contrôle : chrono, corrigé avec barème, l'élève s'attribue ses points.

En plus :

- **Automatismes** : séries de 10 questions générées au hasard, pour chaque matière (calcul, pourcentages, fonctions, vecteurs… ; unités et puissances de 10, formules, atomes et ions, équations de réaction, chiffres significatifs).
- **Entraînement illimité sur les vecteurs**, accessible depuis les deux chapitres Vecteurs.

La progression (exercices réussis, notes des devoirs, séries d'automatismes) est enregistrée dans le navigateur, sur l'appareil utilisé.

## Modifier le contenu

Le site publié est le fichier `index.html`, généré à partir des sources de `src/` :

- `src/template.html` : la page (mise en page, graphiques, exercices, devoirs, automatismes) ;
- `src/content/cXX_*.py` : un fichier par chapitre de maths ;
- `src/content/pXX_*.py` : un fichier par chapitre de physique-chimie (`_pc.py` contient les outils de dessin : circuits, schémas de Lewis, chromatogrammes) ;
- `src/build.py` : vérifie le contenu (barème des devoirs = 20, réponses des QCM, etc.) et régénère `index.html`.

Les formules sont écrites en LaTeX entre `$...$` (et `\ce{...}` pour les équations chimiques).

```bash
cd src
python3 build.py
```

Les formules sont affichées avec MathJax (chargé depuis cdn.jsdelivr.net).

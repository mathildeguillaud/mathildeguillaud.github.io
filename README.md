# Site académique bilingue — v2

Modèle statique et générique pour une personne travaillant en physique mathématique / théorie de jauge. Palette verte, sans dépendance JavaScript ni police externe. Les pages françaises sont à la racine de `dist/` et les pages anglaises dans `dist/en/`.

## Personnalisation

1. Dans `build.py`, remplacer `NAME`, `NAME_EN`, `EMAIL`, puis les contenus entre crochets des pages françaises et anglaises. Les rubriques `PAGES` correspondent à l’accueil, la recherche, l’enseignement, le CV et le contact.
2. Remplacer `dist/assets/cv-fr.pdf` et `dist/assets/cv-en.pdf` par les CV définitifs, en conservant ces noms. Les fichiers fournis sont uniquement des PDF modèles qui indiquent les emplacements à renseigner.
3. Ajuster les couleurs ou les espacements dans `dist/assets/style.css` si nécessaire.
4. Lancer `python3 build.py` pour régénérer les dix pages. Le script ne modifie pas les PDF, le CSS ou le favicon.

Sur la page Enseignement, une année correspond à un bloc `course-year-group`. Pour ajouter un cours à une année existante, insérer un nouvel `<article class="course">…</article>` dans son `course-list`. Pour une autre année, copier le bloc `course-year-group` et modifier l'année et ses cours. Procéder de même dans la version anglaise.

Ouvrir `dist/index.html` pour la version française ou `dist/en/index.html` pour la version anglaise. Pour un hébergement statique, publier le dossier `dist/`.

Le script `make_placeholder_cvs.py` permet de recréer les deux PDF modèles si nécessaire ; il n'est pas requis pour modifier le site.

**Avant publication :** remplacer toutes les mentions entre crochets et l’adresse `contact@example.org`, compléter les publications et exposés, puis fournir les deux véritables CV. Aucun contenu personnel de l’ancien site n’est repris.

"""Generate a simple bilingual academic website in dist/."""

from html import escape
from pathlib import Path


ROOT = Path(__file__).parent
DIST = ROOT / "dist"

# Replace these placeholders before publication.
NAME = "Mathilde Guillaud"
NAME_EN = "Mathilde Guillaud"
EMAIL = "mathilde.guillaud@univ-amu.fr"

NAV = {
    "fr": [
        ("index.html", "Accueil", "home"),
        ("recherche.html", "Recherche", "research"),
        ("enseignement.html", "Enseignement", "teaching"),
        ("cv.html", "CV", "cv"),
        ("contact.html", "Contact", "contact"),
    ],
    "en": [
        ("index.html", "Home", "home"),
        ("research.html", "Research", "research"),
        ("teaching.html", "Teaching", "teaching"),
        ("cv.html", "CV", "cv"),
        ("contact.html", "Contact", "contact"),
    ],
}

PAGES = {
    "home": {
        "fr": ("Accueil", """
          <section class="home-intro">
            <div class="home-heading">
              <div><p class="discipline">Physique mathématique · Théorie de jauge</p><h1>Mathilde Guillaud</h1></div>
              <img class="home-illustration" src="assets/fiber.png" alt="" width="310" height="240">
            </div>
            <p class="lead">Je suis actuellement ATER au sein de l'institut de mathématiques de Marseille (<a href="https://www.i2m.univ-amu.fr/"target="_blank" rel="noopener noreferrer">I2M</a>). Avant cela, j'étais en thèse au Centre de Physique Théorique de Marseille (<a href="https://www.cpt.univ-mrs.fr/fr/"
    target="_blank"
    rel="noopener noreferrer">CPT</a>) dans l'équipe GPS.</p>
            <p class="home-detail"></p>
          </section>
          <nav class="home-links" aria-label="Parcourir le site">
            <a href="recherche.html"><span>Recherche</span><small>Travaux, publications et exposés</small></a>
            <a href="enseignement.html"><span>Enseignement</span><small>Cours et activités pédagogiques</small></a>
            <a href="cv.html"><span>CV</span><small>Parcours et documents PDF</small></a>
          </nav>
        """),
        "en": ("Home", """
          <section class="home-intro">
            <div class="home-heading">
              <div><p class="discipline">Mathematical physics · Gauge theory</p><h1>Mathilde Guillaud</h1></div>
              <img class="home-illustration" src="../assets/fiber.png" alt="" width="310" height="240">
            </div>
            <p class="lead">I am currently a temporary teaching and research fellow (ATER) at the Institut de Mathématiques de Marseille (<a href="https://www.i2m.univ-amu.fr/" target="_blank" rel="noopener noreferrer">I2M</a>). Before that, I was a PhD student in the GPS team at the Centre de Physique Théorique de Marseille (<a href="https://www.cpt.univ-mrs.fr/fr/" target="_blank" rel="noopener noreferrer">CPT</a>).</p>
            <p class="home-detail"></p>
          </section>
          <nav class="home-links" aria-label="Explore the site">
            <a href="research.html"><span>Research</span><small>Work, publications and talks</small></a>
            <a href="teaching.html"><span>Teaching</span><small>Courses and teaching activities</small></a>
            <a href="cv.html"><span>CV</span><small>Background and PDF documents</small></a>
          </nav>
        """),
    },
    "research": {
        "fr": ("Recherche", """
          <header class="page-title"><h1>Recherche</h1><p>Physique mathématique et théorie de jauge.</p></header>
          <section class="section" id="themes"><h2>Thèmes de recherche</h2><div class="section-body">
          <p>Mes recherches se situent à l’interface de la physique mathématique et de la théorie de jauge.</p>
          </div></section>
          <section class="section" id="publications"><h2>Publications et prépublications</h2><div class="section-body"><ul>
  <li>
      M. Guillaud, « Réduction de symétries de jauge en théorie des champs quantiques : une tentative de quantification de la Méthode de Champ d’Habillage », Thèse de doctorat, <em>Université d’Aix-Marseille</em> (2026).
    [<a href="https://hal.science/tel-05902658v1">HAL</a>]
    [<a href="assets/these.pdf" target="_blank" rel="noopener noreferrer">PDF</a>]
  </li>
  <li>
    M. Guillaud, S. Lazzarini et T. Masson,
    « Gauge Fixing in QFT and the Dressing Field Method »,
    <em>International Journal of Geometric Methods in Modern Physics</em>
    <strong>22</strong> (07), 2550029 (2025).
    [<a href="https://arxiv.org/abs/2406.19937v1">arXiv</a>]
    [<a href="https://arxiv.org/pdf/2406.19937v1">PDF</a>]
  </li>
</ul></div></section>
          <section class="section" id="exposes">
  <h2>Exposés</h2>
  <div class="section-body">
    <ul>
      <li>
        <strong>Soutenance de thèse</strong> —
        CIRM, Marseille, Mars 2026.
        [<a href="assets/phdslides.pdf" target="_blank" rel="noopener noreferrer">Diapositives</a>]
      </li>
      <!-- <li>
        <strong>[Titre du deuxième exposé]</strong> —
        [Lieu], [date].
      </li> -->
    </ul>
  </div>
</section>
        """),
        "en": ("Research", """
          <header class="page-title"><h1>Research</h1><p>Mathematical physics and gauge theory.</p></header>
          <section class="section" id="themes"><h2>Research interests</h2><div class="section-body">
          <p>My research lies at the interface of mathematical physics and gauge theory.</p>
          </div></section>
          <section class="section" id="publications"><h2>Publications and preprints</h2><div class="section-body"><ul>
  <li>
      M. Guillaud, « Gauge symmetry reduction in Quantum Field Theory: an attempt at quantizing the Dressing Field Method », PhD Thesis, <em>Aix-Marseille University</em> (2026).
      [<a href="https://hal.science/tel-05902658v1">HAL</a>]
      [<a href="../assets/these.pdf" target="_blank" rel="noopener noreferrer">PDF</a>]
  </li>
  <li>
    M. Guillaud, S. Lazzarini and T. Masson,
    “Gauge Fixing in QFT and the Dressing Field Method”,
    <em>International Journal of Geometric Methods in Modern Physics</em>
    <strong>22</strong> (07), 2550029 (2025).
    [<a href="https://arxiv.org/abs/2406.19937v1">arXiv</a>]
    [<a href="https://arxiv.org/pdf/2406.19937v1">PDF</a>]
  </li>
</ul></div></section>
         <section class="section" id="exposes">
  <h2>Talks</h2>
  <div class="section-body">
    <ul>
      <li>
        <strong>PhD Defense</strong> —
        CIRM, Marseille, March 2026.
        [<a href="../assets/phdslides.pdf" target="_blank" rel="noopener noreferrer">Diapositives</a>]
      </li>
      <!-- <li>
        <strong>[Title of the second talk]</strong> —
        [Lieu], [date].
      </li> -->
    </ul>
  </div>
</section>
        """),
    },
    "teaching": {
        "fr": ("Enseignement", """
          <header class="page-title"><h1>Enseignement</h1></header>
          <section class="courses" aria-label="Liste des enseignements">
            <div class="course-year-group">
              <h2 class="course-year">2026–2027</h2>
              <div class="course-list">
                <article class="course"><h3>Mathématiques générales</h3><p>L1 · Aix-Marseille Université, Saint-Charles · CM + TD 60 h</p></article>
                <article class="course"><h3>Géométrie et polynômes</h3><p>L1 · Polytech' · CM + TD 60 h</p></article>
                <article class="course"><h3>Études de fonctions et nombres complexes</h3><p>L1 en 2 ans · Aix-Marseille Université, Luminy · CM + TD 41 h</p></article>
                <article class="course"><h3>Stage Hippocampe</h3><p>Élèves de troisième · TD 12 h · initiation à la recherche mathématique</p></article>
              </div>
            </div>
            <div class="course-year-group">
              <h2 class="course-year">2024–2025</h2>
              <div class="course-list">
                <article class="course"><h3>Phénomènes ondulatoires</h3><p>L1 · TP 20 h</p><p>Oscillateur harmonique, ondes stationnaires et interférences.</p></article>
                <article class="course"><h3>Physique</h3><p>L1 · TP 12 h</p></article>
                <article class="course"><h3>Outils formels 5</h3><p>L3 · TP 30 h</p><p>Programmation Python, résolution analytique et numérique d’équations différentielles.</p></article>
              </div>
            </div>
            <div class="course-year-group">
              <h2 class="course-year">2023–2024</h2>
              <div class="course-list">
                <article class="course"><h3>Bases de physique : optique et électricité</h3><p>L1 · TP 6 h</p></article>
                <article class="course"><h3>Optique</h3><p>L1 · TP 28 h</p><p>Optique géométrique et principe de Fermat.</p></article>
                <article class="course"><h3>Électricité</h3><p>L1 · TP 12 h</p><p>Circuits, mesures et calculs théoriques.</p></article>
                <article class="course"><h3>Ondes et introduction à la mécanique quantique</h3><p>L2 · TP 18 h</p><p>Dualité onde-corpuscule, interférométrie et diffraction.</p></article>
              </div>
            </div>
            <div class="course-year-group">
              <h2 class="course-year">2022–2023</h2>
              <div class="course-list">
                <article class="course"><h3>Bases de physique : optique et électricité</h3><p>L1 · TP 6 h</p></article>
                <article class="course"><h3>Optique</h3><p>L1 · TP 8 h</p><p>Optique géométrique et principe de Fermat.</p></article>
                <article class="course"><h3>Ondes et introduction à la mécanique quantique</h3><p>L2 · TP 18 h</p><p>Dualité onde-corpuscule, interférométrie et diffraction.</p></article>
                <article class="course"><h3>Électromagnétisme (Physique-Chimie)</h3><p>L3 · TP 12 h</p><p>Polarisation et biréfringence linéaire.</p></article>
                <article class="course"><h3>Électromagnétisme</h3><p>L2 · TP 18 h</p><p>Interférométrie, diffraction et électromagnétisme quantique.</p></article>
              </div>
            </div>
          </section>
        """),
        "en": ("Teaching", """
          <header class="page-title"><h1>Teaching</h1></header>
          <section class="courses" aria-label="List of courses">
            <div class="course-year-group">
              <h2 class="course-year">2026–2027</h2>
              <div class="course-list">
                <article class="course"><h3>General Mathematics</h3><p>First year (L1) · Aix-Marseille University, Saint-Charles · Lectures + Tutorials 60 h</p></article>
                <article class="course"><h3>Geometry and Polynomials</h3><p>First year (L1) · Polytech' · Lectures + Tutorials 60 h</p></article>
                <article class="course"><h3>Functions and Complex Numbers</h3><p>First year over two years (L1 en 2 ans) · Aix-Marseille University, Luminy · Lectures + Tutorials 41 h</p></article>
                <article class="course"><h3>Hippocampe Workshop</h3><p>Middle school students · Tutorials 12 h · introduction to mathematical research</p></article>
              </div>
            </div>
            <div class="course-year-group">
              <h2 class="course-year">2024–2025</h2>
              <div class="course-list">
                <article class="course"><h3>Wave Phenomena</h3><p>First year (L1) · Lab work 20 h</p><p>Harmonic oscillators, standing waves and interference.</p></article>
                <article class="course"><h3>Physics</h3><p>First year (L1) · Lab work 12 h</p></article>
                <article class="course"><h3>Formal Tools 5</h3><p>Third year (L3) · Lab work 30 h</p><p>Python programming; analytical and numerical solutions of differential equations.</p></article>
              </div>
            </div>
            <div class="course-year-group">
              <h2 class="course-year">2023–2024</h2>
              <div class="course-list">
                <article class="course"><h3>Fundamentals of Physics: Optics and Electricity</h3><p>First year (L1) · Lab work 6 h</p></article>
                <article class="course"><h3>Optics</h3><p>First year (L1) · Lab work 28 h</p><p>Geometrical optics and Fermat’s principle.</p></article>
                <article class="course"><h3>Electricity</h3><p>First year (L1) · Lab work 12 h</p><p>Circuits, measurements and theoretical calculations.</p></article>
                <article class="course"><h3>Waves and Introduction to Quantum Mechanics</h3><p>Second year (L2) · Lab work 18 h</p><p>Wave–particle duality, interferometry and diffraction.</p></article>
              </div>
            </div>
            <div class="course-year-group">
              <h2 class="course-year">2022–2023</h2>
              <div class="course-list">
                <article class="course"><h3>Fundamentals of Physics: Optics and Electricity</h3><p>First year (L1) · Lab work 6 h</p></article>
                <article class="course"><h3>Optics</h3><p>First year (L1) · Lab work 8 h</p><p>Geometrical optics and Fermat’s principle.</p></article>
                <article class="course"><h3>Waves and Introduction to Quantum Mechanics</h3><p>Second year (L2) · Lab work 18 h</p><p>Wave–particle duality, interferometry and diffraction.</p></article>
                <article class="course"><h3>Electromagnetism (Physics–Chemistry)</h3><p>Third year (L3) · Lab work 12 h</p><p>Polarization and linear birefringence.</p></article>
                <article class="course"><h3>Electromagnetism</h3><p>Second year (L2) · Lab work 18 h</p><p>Interferometry, diffraction and quantum electromagnetism.</p></article>
              </div>
            </div>
          </section>
        """),
    },
    "cv": {
        "fr": ("CV", """
          <header class="page-title cv-header">
            <h1>CV</h1>
            <div class="cv-downloads"><a class="download" href="assets/cv-fr.pdf" download>CV en français</a><a class="download" href="assets/cv-en.pdf" download>CV in English</a></div>
          </header>
          <section class="cv-summary" aria-labelledby="parcours-title">
            <h2 id="parcours-title">Parcours</h2>
            <ol class="cv-history">
              <li><span class="cv-period">2026–2027</span><p>ATER en mathématiques à l’Institut de Mathématiques de Marseille (I2M), Aix-Marseille Université.</p></li>
              <li><span class="cv-period">Oct. 2022 – mars 2026</span><p>Doctorat en physique mathématique au Centre de Physique Théorique (CPT), Aix-Marseille Université.</p></li>
              <li><span class="cv-period">2021–2022</span><p>Master 2 en physique fondamentale à Aix-Marseille Université.</p></li>
              <li><span class="cv-period">2018–2021</span><p>Double diplôme en Engineering Physics au KTH Royal Institute of Technology, Stockholm.</p></li>
              <li><span class="cv-period">2016–2021</span><p>Formation d’ingénieure à l’Institut d’Optique Graduate School (IOGS), Palaiseau / Bordeaux.</p></li>
              <li><span class="cv-period">2014–2016</span><p>Classes préparatoires MPSI/MP* au lycée La Martinière Monplaisir, Lyon.</p></li>
            </ol>
          </section>
        """),
        "en": ("CV", """
          <header class="page-title cv-header">
            <h1>CV</h1>
            <div class="cv-downloads"><a class="download" href="../assets/cv-en.pdf" download>CV in English</a><a class="download" href="../assets/cv-fr.pdf" download>CV en français</a></div>
          </header>
          <section class="cv-summary" aria-labelledby="background-title">
            <h2 id="background-title">Academic background</h2>
            <ol class="cv-history">
              <li><span class="cv-period">2026–2027</span><p>Temporary teaching and research fellow (ATER) in mathematics at the Institut de Mathématiques de Marseille (I2M), Aix-Marseille University.</p></li>
              <li><span class="cv-period">Oct. 2022 – Mar. 2026</span><p>PhD in mathematical physics at the Centre de Physique Théorique (CPT), Aix-Marseille University.</p></li>
              <li><span class="cv-period">2021–2022</span><p>Master’s degree (M2) in fundamental physics at Aix-Marseille University.</p></li>
              <li><span class="cv-period">2018–2021</span><p>Double degree in Engineering Physics at KTH Royal Institute of Technology, Stockholm.</p></li>
              <li><span class="cv-period">2016–2021</span><p>Engineering studies at the Institut d’Optique Graduate School (IOGS), Palaiseau / Bordeaux.</p></li>
              <li><span class="cv-period">2014–2016</span><p>MPSI/MP* preparatory classes at Lycée La Martinière Monplaisir, Lyon.</p></li>
            </ol>
          </section>
        """),
    },
    "contact": {
        "fr": ("Contact", """
          <header class="page-title"><h1>Contact</h1></header>
          <div class="contact-block">
  <h2>Courriel</h2>
  <p><a href="mailto:mathilde.guillaud@univ-amu.fr">mathilde.guillaud@univ-amu.fr</a></p>

  <h2>Adresse professionnelle</h2>
  <address>
    Institut de Mathématiques de Marseille (I2M)<br>
    Université d’Aix-Marseille<br>
    163 avenue de Luminy<br>
    13009 Marseille, France
  </address>

  <h2>Bureau</h2>
  <p>Bâtiment TPR2 · bureau 320</p>
</div>
        """),
        "en": ("Contact", """
          <header class="page-title"><h1>Contact</h1></header>
          <div class="contact-block">
  <h2>Email</h2>
  <p><a href="mailto:mathilde.guillaud@univ-amu.fr">mathilde.guillaud@univ-amu.fr</a></p>

          <h2>Professional address</h2>
<address>
  Institut de Mathématiques de Marseille (I2M)<br>
  Aix-Marseille University<br>
  163 avenue de Luminy<br>
  13009 Marseille, France
</address>

<h2>Office</h2>
<p>TPR2 building · office 320</p>
  </div>
        """),
    },
}


def filename(page: str, language: str) -> str:
    return next(href for href, _, key in NAV[language] if key == page)


def render(page: str, language: str) -> str:
    title, content = PAGES[page][language]
    other = "en" if language == "fr" else "fr"
    asset_prefix = "../" if language == "en" else ""
    language_prefix = "../" if language == "en" else "en/"
    name = NAME if language == "fr" else NAME_EN
    links = "".join(
        f'<a href="{href}"' + (' aria-current="page"' if key == page else '') + f'>{escape(label)}</a>'
        for href, label, key in NAV[language]
    )
    switch_label = "English version" if language == "fr" else "Version française"
    return f'''<!doctype html>
<html lang="{language}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{'Site académique en physique mathématique et théorie de jauge.' if language == 'fr' else 'Academic website in mathematical physics and gauge theory.'}">
  <title>{escape(title)} — {escape(name)}</title>
  <link rel="icon" type="image/png" href="{asset_prefix}assets/favicon-b.png">
  <link rel="stylesheet" href="{asset_prefix}assets/style.css">
  <link rel="alternate" hreflang="{other}" href="{language_prefix}{filename(page, other)}">
</head>
<body>
  <a class="skip-link" href="#content">{'Aller au contenu' if language == 'fr' else 'Skip to content'}</a>
  <div class="site">
    <header class="site-header">
      <a class="brand" href="index.html">{escape(name)}</a>
      <!-- <span class="header-art" aria-hidden="true"><img class="brand-image" src="{asset_prefix}assets/patate_sansfond.png" alt="" width="96" height="76"></span> -->
      <nav class="main-nav" aria-label="{'Navigation principale' if language == 'fr' else 'Main navigation'}">{links}</nav>
      <div class="languages" aria-label="{'Langue' if language == 'fr' else 'Language'}"><span aria-current="true">{language.upper()}</span><span aria-hidden="true">·</span><a href="{language_prefix}{filename(page, other)}" hreflang="{other}" lang="{other}" aria-label="{switch_label}">{other.upper()}</a></div>
    </header>
    <main id="content">{content}</main>
    <footer class="site-footer"><span>{escape(name)} · {'Physique mathématique' if language == 'fr' else 'Mathematical physics'}</span><a href="mailto:{EMAIL}">{EMAIL}</a></footer>
  </div>
</body>
</html>
'''


def main() -> None:
    for page in PAGES:
        for language in ("fr", "en"):
            target = DIST / ("en" if language == "en" else "") / filename(page, language)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(render(page, language), encoding="utf-8")
            print(target.relative_to(ROOT))


if __name__ == "__main__":
    main()

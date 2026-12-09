#!/usr/bin/env python3
"""Génère les pages statiques du site RK Développement (outil de travail, non livré)."""
import json, os, sys

OUT = sys.argv[1]
BASE = "https://riisalthkraa.github.io/RKDEVELOPPEMENT/"
MAIL = "riisalthkraal@gmail.com"
MAILTO = f"mailto:{MAIL}?subject=Demande%20de%20contact%20-%20RK%20D%C3%A9veloppement"
MAILTO_BC = f"mailto:{MAIL}?subject=BREACHCUT%20-%20me%20pr%C3%A9venir%20du%20lancement"
URL_AUTOCALC = "https://riisalthkraa.github.io/AutoCalc-ACOD/"
URL_CAPTAINE = "https://cap-tain.fr/"
URL_HOUCINE = "https://riisalthkraa.github.io/Fastfood-houcine/"

NAV = [("produits", "index.html#produits", "Produits"),
       ("sites", "sites-web.html", "Sites web"),
       ("apropos", "a-propos.html", "À propos")]

SHIELD = ('<svg width="{w}" height="{h}" viewBox="0 0 28 32" aria-hidden="true">'
          '<path d="M14 1 L26 6 V15 C26 23 20.5 28.5 14 31 C7.5 28.5 2 23 2 15 V6 Z" fill="#1E3A8A"></path>'
          '<path d="M4 22 L25 9" stroke="#EA580C" stroke-width="3.2" stroke-linecap="round"></path></svg>')

def bc_logo(size):
    w, h = (35, 40) if size == "lg" else (28, 32)
    return f'<div class="bc-logo bc-logo-{size}">{SHIELD.format(w=w, h=h)}<span>BREACHCUT</span></div>'

SEC_LABEL = '''<p class="label-title">Étiquette sécurité BREACHCUT · exemple</p>
<div class="sec-label" role="img" aria-label="Exemple d'étiquette de sécurité BREACHCUT : classe C, sur une échelle de A à G">
  <div class="a">A</div>
  <div class="b">B</div>
  <div class="row"><div class="c">C</div><div class="grade">C</div></div>
  <div class="d">D</div>
  <div class="e">E</div>
  <div class="f">F</div>
  <div class="g">G</div>
</div>'''


def page(path, title, desc, body, current=None, robots="index, follow", jsonld=None, absolute=False):
    depth = path.count("/")
    r = "/RKDEVELOPPEMENT/" if absolute else "../" * depth
    cur = ' aria-current="page"'
    nav = "".join('<a href="%s%s"%s>%s</a>' % (r, href, cur if key == current else "", label) for key, href, label in NAV)
    nav += '<a class="nav-cta" href="%scontact.html"%s>Contact</a>' % (r, cur if current == "contact" else "")
    ld = f'\n<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    canonical = BASE + ("" if path == "index.html" else path)
    html = f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="RK Développement">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{BASE}assets/img/og-rk-developpement.png">
<meta name="theme-color" content="#12161C">
<link rel="icon" type="image/svg+xml" href="{r}favicon.svg">
<link rel="preload" href="{r}assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css">{ld}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{r}index.html" aria-label="RK Développement, accueil">
      <span class="brand-mark" aria-hidden="true"><span>&lt;</span>RK<span>/&gt;</span></span>
      <span class="brand-name">RK Développement</span>
    </a>
    <nav class="nav" aria-label="Navigation principale">{nav}</nav>
  </div>
</header>
<main id="contenu">
{body.replace("{r}", r).strip()}
</main>
<footer class="site-footer">
  <div class="wrap">
    <span>© 2026 RK Développement · David Viey · Castillon-la-Bataille</span>
    <ul>
      <li><a href="{r}labo.html">Labo</a></li>
      <li><a href="{r}mentions-legales.html">Mentions légales</a></li>
      <li><a href="{r}cgv.html">CGV</a></li>
      <li><a href="{r}politique-confidentialite.html">Confidentialité</a></li>
    </ul>
  </div>
</footer>
</body>
</html>
'''
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)


CTA = f'''<section class="cta">
  <div class="wrap">
    <div>
      <h2>Un projet, une question ?</h2>
      <p>Écrivez-moi en décrivant votre besoin en quelques lignes. Réponse sous 48 heures, devis gratuit.</p>
    </div>
    <a class="btn btn-light" href="{MAILTO}">{MAIL}</a>
  </div>
</section>'''

# ---------------------------------------------------------------- Accueil
page("index.html",
     "RK Développement — Éditeur de logiciels et sites web en Gironde",
     "RK Développement édite ses propres logiciels (BREACHCUT, AutoCalc OptiDevis, Cap'taine) et réalise des sites web pour les artisans et commerces. Castillon-la-Bataille, Gironde.",
     f'''
<section class="wrap hero">
  <p class="eyebrow">Éditeur de logiciels · Castillon-la-Bataille, Gironde</p>
  <h1>Des logiciels utiles, conçus et édités en Gironde.</h1>
  <p class="lead">RK Développement édite ses propres logiciels pour les PME, les artisans et les écoles, et réalise des sites web pour les commerces de la région.</p>
  <div class="actions">
    <a class="btn btn-primary" href="#produits">Voir les produits</a>
    <a class="btn btn-ghost" href="{{r}}contact.html">Demander un devis</a>
  </div>
</section>

<section id="produits" class="wrap section section-tight">
  <div class="section-head">
    <h2>Produits</h2>
    <p>Conçus, développés et maintenus par RK Développement.</p>
  </div>

  <article class="card feature">
    <div class="feature-main">
      <span class="tag tag-soon">Prochainement</span>
      <h3 aria-label="BREACHCUT" style="margin-top: 20px">{bc_logo("lg")}</h3>
      <p class="tagline">L'audit de cybersécurité qu'un dirigeant de PME peut lire.</p>
      <p class="desc">BREACHCUT examine vos sites, serveurs et services exposés sur Internet, puis rend une note claire de A à G avec les correctifs classés par priorité.</p>
      <div class="actions">
        <a class="btn btn-dark" href="{{r}}produits/breachcut.html">Découvrir BREACHCUT</a>
        <a class="btn btn-ghost" href="{{r}}produits/breachcut.html#prevenir">Être prévenu du lancement</a>
      </div>
    </div>
    <div class="feature-side">
      {SEC_LABEL}
      <p class="label-note">Une classe de A à G, détaillée ensuite dans un rapport d'expert.</p>
    </div>
  </article>

  <div class="grid-2 mt">
    <article class="card">
      <img class="product-shot" src="{{r}}screenshots/autocalc.webp" alt="Capture d'écran d'AutoCalc OptiDevis" width="800" height="800" loading="lazy">
      <div class="product-body">
        <span class="tag tag-ok">Disponible · Windows</span>
        <div class="product-title">
          <img class="product-logo" src="{{r}}assets/img/logo-autocalc.png" alt="" width="64" height="64">
          <h3>AutoCalc OptiDevis</h3>
        </div>
        <p>Devis et factures pour les artisans du bâtiment. Fonctionne sans connexion. Licence à vie : 300 €.</p>
        <a class="more" href="{{r}}produits/autocalc.html">Voir AutoCalc OptiDevis →</a>
      </div>
    </article>
    <article class="card">
      <img class="product-shot" src="{{r}}assets/img/captaine-accueil.jpg" alt="Écran d'accueil de Cap'taine" width="1200" height="750" loading="lazy">
      <div class="product-body">
        <span class="tag tag-ok">Disponible · gratuit pour les familles</span>
        <div class="product-title">
          <img class="product-logo" src="{{r}}assets/img/logo-captaine.svg" alt="" width="64" height="64" style="border: 0">
          <h3>Cap'taine</h3>
        </div>
        <p>Révisions et exercices du CP à la 3e, en ligne ou installé sur l'ordinateur. L'IA y est facultative.</p>
        <a class="more" href="{{r}}produits/captaine.html">Voir Cap'taine →</a>
      </div>
    </article>
  </div>

  <div class="card dev-list mt">
    <p class="dev-head">En cours de développement</p>
    <div class="dev-row">
      <img src="{{r}}assets/img/logo-carelink.png" alt="" width="44" height="44">
      <h3>CareLink</h3>
      <p>Suivi de santé pour toute la famille, données chiffrées sur l'ordinateur.</p>
      <span class="tag tag-dev">En développement</span>
    </div>
    <div class="dev-row">
      <img src="{{r}}assets/img/logo-fixmate.png" alt="" width="44" height="44">
      <h3>FixMate</h3>
      <p>Diagnostic et entretien de PC, expliqués pas à pas.</p>
      <span class="tag tag-dev">En développement</span>
    </div>
  </div>
</section>

<section id="sites" class="band">
  <div class="wrap section">
    <div class="split">
      <div>
        <h2>Sites web pour artisans et commerces</h2>
        <p class="lead" style="font-size: 17px; margin-top: 14px">Un site clair, rapide et bien référencé localement, où le client trouve en dix secondes le menu, les horaires et le bouton pour appeler.</p>
        <a class="more" href="{{r}}sites-web.html">Voir l'offre et les réalisations →</a>
      </div>
      <div>
        <ul class="prices">
          <li><span>Site vitrine</span><strong>à partir de 800 €</strong></li>
          <li><span>Boutique en ligne</span><strong>à partir de 2 500 €</strong></li>
          <li><span>Maintenance</span><strong>à partir de 150 € / mois</strong></li>
        </ul>
        <p class="small">Tarifs hors taxes. Devis gratuit.</p>
      </div>
    </div>
    <div class="grid-3 mt-lg">
      <a class="card work" href="{URL_HOUCINE}">
        <img src="{{r}}assets/img/site-fast-food-houcine.jpg" alt="Site de Fast Food Houcine" width="960" height="600" loading="lazy">
        <div class="work-body"><h3>Fast Food Houcine</h3><p>Restauration rapide · Lamothe-Montravel</p></div>
      </a>
      <a class="card work" href="https://riisalthkraa.github.io/MS-PISCINE/">
        <img src="{{r}}screenshots/ms-piscine.webp" alt="Maquette de site pour un pisciniste" width="800" height="800" loading="lazy">
        <div class="work-body"><h3>MS Piscine</h3><p>Pisciniste · maquette de démonstration</p></div>
      </a>
      <a class="card work" href="https://riisalthkraa.github.io/LC-RENOVATION/">
        <img src="{{r}}screenshots/lc-renovation.webp" alt="Maquette de site pour une entreprise de rénovation" width="800" height="800" loading="lazy">
        <div class="work-body"><h3>LC Rénovation</h3><p>Rénovation · maquette de démonstration</p></div>
      </a>
    </div>
  </div>
</section>

<section id="apropos" class="wrap section">
  <div class="split">
    <img class="portrait" src="{{r}}assets/img/david-viey.jpg" alt="Portrait de David Viey" width="200" height="200" loading="lazy">
    <div style="flex: 999 1 420px">
      <h2>Un seul interlocuteur</h2>
      <p class="lead" style="font-size: 17px; margin-top: 14px">Je m'appelle David Viey. Je conçois, développe et maintiens moi-même chaque logiciel et chaque site présenté ici, depuis Castillon-la-Bataille. Quand vous écrivez à RK Développement, c'est moi qui réponds.</p>
      <a class="more" href="{{r}}a-propos.html">En savoir plus →</a>
    </div>
  </div>
</section>

{CTA}
''',
     jsonld={
         "@context": "https://schema.org",
         "@type": "ProfessionalService",
         "name": "RK Développement",
         "url": BASE,
         "email": MAIL,
         "founder": {"@type": "Person", "name": "David Viey"},
         "description": "Éditeur de logiciels et création de sites web pour artisans, commerces et PME.",
         "address": {"@type": "PostalAddress", "addressLocality": "Castillon-la-Bataille", "postalCode": "33350", "addressRegion": "Gironde", "addressCountry": "FR"},
         "areaServed": ["Gironde", "Dordogne", "France"],
     })

# ---------------------------------------------------------------- BREACHCUT
page("produits/breachcut.html",
     "BREACHCUT — Audit de cybersécurité pour PME | RK Développement",
     "BREACHCUT : une plateforme d'audit de cybersécurité pensée pour les PME. Une note de A à G, un rapport clair et les corrections à faire dans l'ordre. Prochainement.",
     f'''
<section class="wrap hero">
  <div class="split split-center">
    <div style="flex: 999 1 480px">
      <p class="crumb"><a href="{{r}}index.html#produits">Produits</a> / BREACHCUT</p>
      <div style="margin-top: 24px">{bc_logo("md")}</div>
      <p style="margin-top: 18px"><span class="tag tag-soon">Prochainement · en développement</span></p>
      <h1>Savoir où votre entreprise est exposée, avant les attaquants.</h1>
      <p class="lead">BREACHCUT est une plateforme d'audit de cybersécurité pensée pour les PME : une note de A à G, un rapport clair, et les corrections à faire dans l'ordre.</p>
      <div class="actions"><a class="btn btn-orange" href="#prevenir">Être prévenu du lancement</a></div>
    </div>
    <div class="card" style="flex: 1 1 340px; padding: 32px">
      {SEC_LABEL}
      <p class="label-note">Calculée sur ce qui est visible depuis Internet. L'audit complet la confirme.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap section">
    <h2>Ce que BREACHCUT examine</h2>
    <div class="rules" style="margin-top: 32px">
      <div><h3>Sites internet</h3><p>Configuration, certificats, composants à jour.</p></div>
      <div><h3>Applications</h3><p>Failles connues et erreurs de paramétrage.</p></div>
      <div><h3>Réseau d'entreprise</h3><p>Ce qui est visible depuis Internet.</p></div>
      <div><h3>Serveurs et systèmes</h3><p>Services ouverts, versions vulnérables.</p></div>
      <div><h3>API et bases de données</h3><p>Accès exposés, données atteignables.</p></div>
    </div>
  </div>
</section>

<section class="wrap section">
  <h2>Ce que vous recevez</h2>
  <div class="grid-3 steps steps-orange" style="margin-top: 32px">
    <div class="card info-card"><h3>Une note de A à G</h3><p>Lisible en un coup d'œil par le dirigeant, sans vocabulaire technique.</p></div>
    <div class="card info-card"><h3>Un rapport d'expert</h3><p>Chaque faille est expliquée, avec la correction à faire et son degré d'urgence.</p></div>
    <div class="card info-card"><h3>Des alertes</h3><p>Quand une nouvelle faille touche vos outils, vous êtes prévenu rapidement.</p></div>
  </div>
</section>

<section id="prevenir" class="cta">
  <div class="wrap">
    <div>
      <h2>BREACHCUT n'est pas encore en vente.</h2>
      <p>Le produit est en cours de développement. Écrivez-nous pour être prévenu à l'ouverture, sans engagement.</p>
    </div>
    <div>
      <a class="btn btn-orange" href="{MAILTO_BC}">Me prévenir par e-mail</a>
      <p class="small" style="margin-top: 14px">Un e-mail à {MAIL} suffit. Votre adresse sert uniquement à annoncer le lancement.</p>
    </div>
  </div>
</section>
''', current="produits")

# ---------------------------------------------------------------- AutoCalc
page("produits/autocalc.html",
     "AutoCalc OptiDevis — Devis et factures pour le bâtiment | RK Développement",
     "AutoCalc OptiDevis : logiciel de devis et factures pour les artisans du bâtiment. Sans abonnement, données sur votre ordinateur, licence à vie à 300 €.",
     f'''
<section class="wrap page-head">
  <p class="crumb"><a href="{{r}}index.html#produits">Produits</a> / AutoCalc OptiDevis</p>
  <div class="product-title" style="margin-top: 24px">
    <img class="product-logo" src="{{r}}assets/img/logo-autocalc.png" alt="Logo AutoCalc OptiDevis" width="64" height="64">
    <span class="tag tag-ok">Disponible · Windows</span>
  </div>
  <h1>AutoCalc OptiDevis : devis et factures pour le bâtiment, sans abonnement.</h1>
  <p class="lead">Un logiciel installé sur votre ordinateur, qui calcule les quantités à votre place et garde vos données chez vous.</p>
  <div class="actions">
    <a class="btn btn-primary" href="{URL_AUTOCALC}">Voir le site d'AutoCalc OptiDevis</a>
    <a class="btn btn-ghost" href="{{r}}contact.html">Demander une démonstration</a>
  </div>
</section>

<section class="wrap section section-tight">
  <figure>
    <img class="shot" src="{{r}}assets/img/autocalc-tableau-de-bord.jpg" alt="Tableau de bord d'AutoCalc OptiDevis" width="1400" height="788">
    <figcaption>Le tableau de bord : chiffre d'affaires, devis en cours, produits les plus vendus.</figcaption>
  </figure>
</section>

<section class="band">
  <div class="wrap section">
    <h2>Ce que fait le logiciel</h2>
    <div class="rules" style="margin-top: 32px; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr))">
      <div><h3>Calcul automatique des quantités</h3><p>Vous saisissez « 75 m² de plaque BA13 », le logiciel en déduit 79 plaques.</p></div>
      <div><h3>Devis, factures et relances</h3><p>Envoi en PDF, modèles de documents, export comptable.</p></div>
      <div><h3>Vos données chez vous</h3><p>Tout reste sur votre ordinateur. Le logiciel fonctionne sans connexion.</p></div>
      <div><h3>Scanner de codes-barres</h3><p>Ajout d'un produit au devis avec la webcam, pratique en magasin ou en négoce.</p></div>
      <div><h3>Tableau de bord</h3><p>Chiffre d'affaires, meilleurs produits, part des devis transformés en factures.</p></div>
      <div><h3>Facturation électronique</h3><p>Un module dédié est intégré au logiciel.</p></div>
    </div>
  </div>
</section>

<section class="wrap section">
  <div class="split split-center">
    <div>
      <h2>Un seul paiement</h2>
      <ul class="prices" style="margin-top: 24px">
        <li><span>Licence à vie</span><strong>300 €</strong></li>
        <li><span>Abonnement</span><strong>aucun</strong></li>
        <li><span>Essai gratuit</span><strong>60 jours</strong></li>
      </ul>
      <p class="small">Conditions détaillées et téléchargement sur le site du logiciel.</p>
      <a class="more" href="{URL_AUTOCALC}">Aller sur le site d'AutoCalc OptiDevis →</a>
    </div>
    <figure>
      <img class="shot" src="{{r}}assets/img/autocalc-devis.jpg" alt="Création d'un devis dans AutoCalc OptiDevis" width="1400" height="788" loading="lazy">
      <figcaption>La création d'un devis.</figcaption>
    </figure>
  </div>
</section>

{CTA}
''', current="produits")

# ---------------------------------------------------------------- Cap'taine
page("produits/captaine.html",
     "Cap'taine — Révisions du CP à la 3e, gratuit pour les familles | RK Développement",
     "Cap'taine : exercices, mini-jeux et explications pas à pas du CP à la 3e. Gratuit pour les familles, sans compte, sans publicité. En ligne ou sur Windows.",
     f'''
<section class="wrap page-head">
  <p class="crumb"><a href="{{r}}index.html#produits">Produits</a> / Cap'taine</p>
  <div class="product-title" style="margin-top: 24px">
    <img class="product-logo" src="{{r}}assets/img/logo-captaine.svg" alt="Logo Cap'taine" width="64" height="64" style="border: 0">
    <span class="tag tag-ok">Disponible · gratuit pour les familles</span>
  </div>
  <h1>Cap'taine : réviser du CP à la 3e, sans compte et sans publicité.</h1>
  <p class="lead">Des exercices, des mini-jeux et un capitaine qui explique pas à pas, sans donner la réponse tout de suite. En ligne, ou installé sur l'ordinateur.</p>
  <div class="actions">
    <a class="btn btn-primary" href="{URL_CAPTAINE}">Aller sur cap-tain.fr</a>
    <a class="btn btn-ghost" href="{{r}}contact.html">Vous êtes une école ? Écrivez-moi</a>
  </div>
</section>

<section class="wrap section section-tight">
  <figure>
    <img class="shot" src="{{r}}assets/img/captaine-accueil.jpg" alt="Écran d'accueil de Cap'taine : le cap du jour et les îles par matière" width="1200" height="750">
    <figcaption>L'accueil de l'enfant : son cap du jour et une île par matière.</figcaption>
  </figure>
</section>

<section class="band">
  <div class="wrap section">
    <h2>Ce que l'enfant y trouve</h2>
    <div class="rules" style="margin-top: 32px; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr))">
      <div><h3>Des exercices dans toutes les matières</h3><p>Maths, français, sciences, histoire-géo, langues, du CP à la 3e, avec des indices qui mettent sur la voie.</p></div>
      <div><h3>Des mini-jeux</h3><p>Course de calcul, tables, fractions, pendu, planètes : s'entraîner en jouant.</p></div>
      <div><h3>Un capitaine qui explique</h3><p>L'enfant demande un quiz, un jeu ou une explication, et Cap'taine le guide.</p></div>
      <div><h3>Une progression visible</h3><p>Des points, des badges et un carnet de voyage pour voir ce qui est acquis.</p></div>
    </div>
  </div>
</section>

<section class="wrap section">
  <div class="split">
    <div>
      <h2>Pensé pour des enfants</h2>
      <ul class="ticks" style="margin-top: 20px">
        <li>Gratuit pour toutes les familles.</li>
        <li>Pas de compte, pas d'adresse e-mail demandée à l'enfant.</li>
        <li>Pas de publicité.</li>
        <li>Les données restent sur l'appareil.</li>
        <li>L'intelligence artificielle est facultative : tout fonctionne sans elle.</li>
      </ul>
    </div>
    <div>
      <h2>Où l'utiliser</h2>
      <ul class="prices" style="margin-top: 24px">
        <li><span>En ligne</span><strong>dans le navigateur</strong></li>
        <li><span>Sur l'ordinateur</span><strong>Windows 10 et 11</strong></li>
      </ul>
      <p class="notice" style="margin-top: 24px">Cap'taine est encore en plein développement : il s'améliore chaque semaine et certains exercices peuvent contenir des erreurs.</p>
      <a class="more" href="{URL_CAPTAINE}">Essayer Cap'taine sur cap-tain.fr →</a>
    </div>
  </div>
</section>

{CTA}
''', current="produits")

# ---------------------------------------------------------------- Sites web
page("sites-web.html",
     "Création de sites web pour artisans et commerces en Gironde | RK Développement",
     "Sites vitrines et boutiques en ligne pour artisans, commerçants et PME. Site vitrine à partir de 800 €, devis gratuit. Castillon-la-Bataille, Gironde et Dordogne.",
     f'''
<section class="wrap page-head">
  <p class="eyebrow">Sites web</p>
  <h1>Un site clair, qui fait sonner le téléphone.</h1>
  <p class="lead">Pour un artisan ou un commerce, un bon site répond vite à trois questions : ce que vous faites, où vous êtes, comment vous joindre. C'est ce que je construis.</p>
  <div class="actions"><a class="btn btn-primary" href="{{r}}contact.html">Demander un devis gratuit</a></div>
</section>

<section class="wrap section section-tight">
  <div class="section-head"><h2>Réalisations</h2><p>Un site en activité, deux maquettes de démonstration.</p></div>
  <div class="grid-3">
    <a class="card work" href="{URL_HOUCINE}">
      <img src="{{r}}assets/img/site-fast-food-houcine.jpg" alt="Site de Fast Food Houcine" width="960" height="600">
      <div class="work-body"><h3>Fast Food Houcine</h3><p>Restauration rapide · Lamothe-Montravel</p><p class="desc">La carte avec les prix, les horaires du jour, l'itinéraire, et des boutons pour appeler ou commander par WhatsApp.</p></div>
    </a>
    <a class="card work" href="https://riisalthkraa.github.io/MS-PISCINE/">
      <img src="{{r}}screenshots/ms-piscine.webp" alt="Maquette de site pour un pisciniste" width="800" height="800" loading="lazy">
      <div class="work-body"><h3>MS Piscine</h3><p>Pisciniste · maquette de démonstration</p><p class="desc">Présentation des prestations, galerie de réalisations et demande de devis.</p></div>
    </a>
    <a class="card work" href="https://riisalthkraa.github.io/LC-RENOVATION/">
      <img src="{{r}}screenshots/lc-renovation.webp" alt="Maquette de site pour une entreprise de rénovation" width="800" height="800" loading="lazy">
      <div class="work-body"><h3>LC Rénovation</h3><p>Rénovation · maquette de démonstration</p><p class="desc">Services, photos avant et après, demande de devis en ligne.</p></div>
    </a>
  </div>
</section>

<section class="band">
  <div class="wrap section">
    <div class="split">
      <div>
        <h2>Tarifs</h2>
        <ul class="prices" style="margin-top: 24px">
          <li><span>Site vitrine</span><strong>à partir de 800 €</strong></li>
          <li><span>Boutique en ligne</span><strong>à partir de 2 500 €</strong></li>
          <li><span>Maintenance</span><strong>à partir de 150 € / mois</strong></li>
        </ul>
        <p class="small">Tarifs hors taxes. Le prix exact dépend du nombre de pages et des fonctions demandées : il est fixé par écrit dans le devis, avant de commencer.</p>
      </div>
      <div>
        <h2>Ce qui est compris</h2>
        <ul class="ticks" style="margin-top: 16px">
          <li>Un site lisible sur téléphone comme sur ordinateur.</li>
          <li>Vos horaires, votre adresse et un bouton d'appel visibles tout de suite.</li>
          <li>Le référencement local de base : titres, descriptions, données pour Google.</li>
          <li>La mise en ligne et l'explication de ce qui a été fait.</li>
          <li>Trois mois de corrections après la livraison.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section class="wrap section">
  <h2>Comment ça se passe</h2>
  <div class="rules steps" style="margin-top: 32px">
    <div><h3>On en parle</h3><p>Votre activité, vos clients, ce que le site doit vous apporter.</p></div>
    <div><h3>Le devis</h3><p>Gratuit, par écrit, sous 48 heures, avec le prix et le délai.</p></div>
    <div><h3>La réalisation</h3><p>Vous voyez le site avancer et vous demandez vos corrections.</p></div>
    <div><h3>La mise en ligne</h3><p>Le site est publié et je vous montre comment il fonctionne.</p></div>
  </div>
</section>

{CTA}
''', current="sites")

# ---------------------------------------------------------------- Labo
LABO = [
    ("Livres-jeux", "Fiction interactive", "Des histoires dont le lecteur choisit la suite, à lire dans le navigateur.", "interactive-stories.webp", "https://riisalthkraa.github.io/Interactive-Stories-by-Bloodmistik/"),
    ("JANUS", "Simulation", "Une visualisation en 3D d'un modèle cosmologique, réalisée avec Three.js.", "janus.webp", "https://riisalthkraa.github.io/Janus-Model/"),
    ("Decoded", "Analyse d'images", "Une lecture personnelle des couvertures annuelles d'un magazine.", "decoded.webp", "https://riisalthkraa.github.io/Decoded/"),
    ("Lux Aeterna", "Site artistique", "Une page d'ambiance, entre animations et parallaxe.", "lux-aeterna.webp", "https://riisalthkraa.github.io/lux-aeterna/"),
    ("RK Music Records", "Label musical", "Le site de mon label, avec le catalogue et des extraits à écouter.", "rk-music-records.webp", "https://riisalthkraa.github.io/rk-music-records/"),
]
labo_cards = "\n".join(f'''    <a class="card work" href="{url}">
      <img src="{{r}}screenshots/{img}" alt="Aperçu du projet {name}" width="800" height="800" loading="lazy">
      <div class="work-body"><h3>{name}</h3><p>{kind}</p><p class="desc">{desc}</p></div>
    </a>''' for name, kind, desc, img, url in LABO)
page("labo.html",
     "Labo — Projets personnels | RK Développement",
     "Le labo de RK Développement : projets personnels et expérimentations, hors de l'activité commerciale.",
     f'''
<section class="wrap page-head">
  <p class="eyebrow">Labo</p>
  <h1>Projets personnels et expérimentations.</h1>
  <p class="lead">Ce que je fabrique pour le plaisir ou pour apprendre. Ces projets ne font pas partie de l'offre commerciale de RK Développement.</p>
</section>
<section class="wrap section section-tight">
  <div class="grid-3">
{labo_cards}
  </div>
</section>
''')

# ---------------------------------------------------------------- À propos
page("a-propos.html",
     "À propos — David Viey | RK Développement",
     "RK Développement est la micro-entreprise de David Viey, développeur indépendant à Castillon-la-Bataille (Gironde) : édition de logiciels et création de sites web.",
     f'''
<section class="wrap page-head">
  <p class="eyebrow">À propos</p>
  <h1>RK Développement, c'est une seule personne.</h1>
</section>
<section class="wrap section section-tight">
  <div class="split">
    <img class="portrait" src="{{r}}assets/img/david-viey.jpg" alt="Portrait de David Viey" width="200" height="200">
    <div class="prose" style="flex: 999 1 420px">
      <p>Je m'appelle David Viey. RK Développement est ma micro-entreprise, installée à Castillon-la-Bataille, en Gironde.</p>
      <p>J'y fais deux choses. D'abord, j'édite mes propres logiciels : AutoCalc OptiDevis pour les artisans du bâtiment, Cap'taine pour les élèves du CP à la 3e, et bientôt BREACHCUT pour la cybersécurité des PME. Ensuite, je réalise des sites web pour les artisans et les commerces de la région.</p>
      <p>Je conçois, développe et maintiens tout moi-même. Vous n'aurez donc ni commercial ni intermédiaire : la personne qui vous répond est celle qui fait le travail.</p>
    </div>
  </div>
</section>
<section class="band">
  <div class="wrap section">
    <h2>Ma façon de travailler</h2>
    <div class="rules" style="margin-top: 32px; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr))">
      <div><h3>Un prix écrit avant de commencer</h3><p>Le devis est gratuit et fixe le prix et le délai. Pas de surprise à la facture.</p></div>
      <div><h3>Vous voyez l'avancement</h3><p>Vous suivez le travail en cours et vous demandez vos corrections au fur et à mesure.</p></div>
      <div><h3>Des outils qui vous appartiennent</h3><p>Pas d'abonnement caché : ce que vous payez est à vous, et vos données restent chez vous.</p></div>
      <div><h3>Des explications simples</h3><p>Je vous dis ce qui a été fait et pourquoi, sans jargon.</p></div>
    </div>
  </div>
</section>
{CTA}
''', current="apropos")

# ---------------------------------------------------------------- Contact
page("contact.html",
     "Contact — RK Développement",
     f"Contacter RK Développement : {MAIL}. Réponse sous 48 heures, devis gratuit. Castillon-la-Bataille, Gironde.",
     f'''
<section class="wrap page-head">
  <p class="eyebrow">Contact</p>
  <h1>Écrivez-moi, je réponds sous 48 heures.</h1>
  <p class="lead">Le plus simple est un e-mail. Quelques lignes suffisent pour commencer.</p>
  <div class="actions"><a class="btn btn-primary" href="{MAILTO}">{MAIL}</a></div>
</section>
<section class="wrap section section-tight">
  <div class="split">
    <div>
      <h2>Pour un devis, dites-moi</h2>
      <ul class="ticks" style="margin-top: 16px">
        <li>Votre activité et votre commune.</li>
        <li>Ce que vous voulez : un site, un logiciel, une démonstration.</li>
        <li>Si vous avez déjà un site ou un outil, et ce qui ne vous convient pas.</li>
        <li>Votre délai, si vous en avez un.</li>
      </ul>
    </div>
    <div>
      <h2>Coordonnées</h2>
      <ul class="prices" style="margin-top: 24px">
        <li><span>E-mail</span><strong><a href="{MAILTO}">{MAIL}</a></strong></li>
        <li><span>Lieu</span><strong>Castillon-la-Bataille (33)</strong></li>
        <li><span>Réponse</span><strong>sous 48 heures</strong></li>
        <li><span>Devis</span><strong>gratuit</strong></li>
      </ul>
      <p class="small">Travail possible à distance, partout en France.</p>
    </div>
  </div>
</section>
''', current="contact")

# ---------------------------------------------------------------- Mentions légales
page("mentions-legales.html",
     "Mentions légales — RK Développement",
     "Mentions légales du site RK Développement : éditeur, hébergeur, propriété intellectuelle, données personnelles.",
     f'''
<section class="wrap page-head">
  <p class="eyebrow">Informations légales</p>
  <h1>Mentions légales</h1>
  <p class="lead">Dernière mise à jour : décembre 2026.</p>
</section>
<section class="wrap section section-tight">
<div class="legal">
  <h2 style="margin-top: 0">1. Éditeur du site</h2>
  <address>
    Raison sociale : RK Développement<br>
    Forme juridique : micro-entreprise<br>
    Représentant légal : David Viey<br>
    Lieu : Castillon-la-Bataille (33350), France<br>
    E-mail : <a href="mailto:{MAIL}">{MAIL}</a><br>
    Numéro SIRET : en cours d'immatriculation
  </address>

  <h2>2. Hébergement</h2>
  <address>GitHub Pages — GitHub, Inc.<br>88 Colin P Kelly Jr St, San Francisco, CA 94107, États-Unis</address>

  <h2>3. Directeur de la publication</h2>
  <p>David Viey, en qualité de représentant légal de RK Développement.</p>

  <h2>4. Propriété intellectuelle</h2>
  <h3>4.1 Contenu du site</h3>
  <p>L'ensemble du contenu de ce site (textes, images, code source, design, logos) est la propriété exclusive de RK Développement, sauf mention contraire. Toute reproduction, représentation, modification, publication ou adaptation de tout ou partie des éléments du site, quel que soit le moyen ou le procédé utilisé, est interdite sans autorisation écrite préalable.</p>
  <h3>4.2 Logiciels et applications</h3>
  <p>Tous les logiciels, applications et projets présentés sur ce site sont la propriété intellectuelle exclusive de RK Développement (David Viey), sauf mention contraire explicite. Cela inclut notamment, sans s'y limiter :</p>
  <ul>
    <li>BREACHCUT, plateforme d'audit de cybersécurité ;</li>
    <li>AutoCalc OptiDevis, logiciel de devis et factures pour le bâtiment ;</li>
    <li>Cap'taine, application éducative ;</li>
    <li>CareLink, application de suivi de santé familial ;</li>
    <li>FixMate, application de diagnostic de PC ;</li>
    <li>les livres-jeux et les autres créations présentées dans le Labo.</li>
  </ul>
  <h3>4.3 Droits d'utilisation</h3>
  <p>Les applications mises gratuitement à la disposition du public restent la propriété de RK Développement. Leur utilisation est accordée à titre gratuit mais ne confère aucun droit de propriété, de modification, de redistribution ou d'exploitation commerciale sans autorisation écrite préalable.</p>
  <h3>4.4 Code source et technologies</h3>
  <p>Le code source, les algorithmes, les architectures logicielles, les bases de données et toutes les technologies développées par RK Développement sont protégés par le droit d'auteur et restent la propriété exclusive de l'éditeur.</p>
  <h3>4.5 Protection légale</h3>
  <p>Toute utilisation non autorisée, reproduction, modification, distribution ou exploitation commerciale des logiciels et applications de RK Développement constitue une contrefaçon et expose son auteur à des poursuites, conformément aux articles L.335-2 et suivants du Code de la propriété intellectuelle.</p>

  <h2>5. Données personnelles</h2>
  <p>Ce site ne comporte ni formulaire, ni inscription, ni outil de mesure d'audience. Les seules données personnelles traitées sont celles que vous transmettez en écrivant par e-mail. Le détail figure dans la <a href="{{r}}politique-confidentialite.html">politique de confidentialité</a>.</p>

  <h2>6. Cookies</h2>
  <p>Ce site ne dépose aucun cookie de suivi ou de publicité.</p>

  <h2>7. Liens hypertextes</h2>
  <p>Ce site contient des liens vers des sites externes. RK Développement ne saurait être tenu responsable du contenu de ces sites tiers.</p>

  <h2>8. Limitation de responsabilité</h2>
  <p>RK Développement s'efforce d'assurer l'exactitude et la mise à jour des informations diffusées sur ce site, sans pouvoir en garantir l'exhaustivité. RK Développement ne saurait être tenu responsable :</p>
  <ul>
    <li>des interruptions ou dysfonctionnements du site ;</li>
    <li>de l'impossibilité temporaire d'accéder au site ;</li>
    <li>des dommages directs ou indirects résultant de l'utilisation du site.</li>
  </ul>

  <h2>9. Droit applicable</h2>
  <p>Les présentes mentions légales sont régies par le droit français. En cas de litige et à défaut d'accord amiable, le litige sera porté devant les tribunaux français compétents.</p>

  <h2>10. Modification</h2>
  <p>RK Développement se réserve le droit de modifier les présentes mentions légales à tout moment. La date de dernière mise à jour est indiquée en haut de cette page.</p>

  <h2>11. Contact</h2>
  <p>Pour toute question concernant ces mentions légales : <a href="mailto:{MAIL}">{MAIL}</a>.</p>
</div>
</section>
''')

# ---------------------------------------------------------------- CGV
page("cgv.html",
     "Conditions générales de vente — RK Développement",
     "Conditions générales de vente des prestations de RK Développement : devis, paiement, délais, livraison, garanties.",
     f'''
<section class="wrap page-head">
  <p class="eyebrow">Informations légales</p>
  <h1>Conditions générales de vente</h1>
  <p class="lead">Dernière mise à jour : décembre 2026.</p>
</section>
<section class="wrap section section-tight">
<div class="legal">
  <h2 style="margin-top: 0">1. Préambule</h2>
  <p>Les présentes conditions générales de vente (CGV) régissent les relations contractuelles entre RK Développement, micro-entreprise représentée par David Viey (ci-après « le Prestataire »), et toute personne physique ou morale souhaitant bénéficier de ses services (ci-après « le Client »).</p>

  <h2>2. Objet</h2>
  <p>Les présentes CGV définissent les conditions dans lesquelles le Prestataire fournit ses services de développement informatique, notamment :</p>
  <ul>
    <li>la création de sites internet ;</li>
    <li>le développement d'applications web, mobiles et de bureau ;</li>
    <li>le développement de solutions sur mesure ;</li>
    <li>l'intégration d'intelligence artificielle ;</li>
    <li>la maintenance et le support technique ;</li>
    <li>le conseil et l'accompagnement technique.</li>
  </ul>
  <p>La vente des logiciels édités par le Prestataire peut faire l'objet de conditions propres, indiquées sur le site de chaque logiciel.</p>

  <h2>3. Devis et commande</h2>
  <h3>3.1 Devis</h3>
  <p>Tout devis établi par le Prestataire est gratuit et valable 30 jours à compter de sa date d'émission. Au-delà de ce délai, le Prestataire se réserve le droit de réviser les prix.</p>
  <h3>3.2 Acceptation</h3>
  <p>La commande est considérée comme définitive après :</p>
  <ul>
    <li>la signature du devis par le Client ;</li>
    <li>la réception de l'acompte de 30 % du montant total.</li>
  </ul>

  <h2>4. Tarifs et paiement</h2>
  <h3>4.1 Tarifs</h3>
  <p>Les tarifs applicables sont ceux en vigueur au jour de la commande. Tous les prix sont indiqués en euros hors taxes. Le Client est responsable du paiement de la TVA si elle est applicable.</p>
  <h3>4.2 Modalités de paiement</h3>
  <ul>
    <li>Projets : 30 % à la commande, 70 % à la livraison.</li>
    <li>Projets de 2 000 € et plus : paiement échelonné possible (30 % à la commande, 40 % à mi-parcours, 30 % à la livraison).</li>
    <li>Maintenance mensuelle : paiement à terme échu.</li>
  </ul>
  <h3>4.3 Moyens de paiement</h3>
  <p>Les paiements peuvent être effectués par virement bancaire, PayPal ou tout autre moyen convenu entre les parties.</p>
  <h3>4.4 Retard de paiement</h3>
  <p>En cas de retard de paiement, des pénalités égales à trois fois le taux d'intérêt légal seront applicables, ainsi qu'une indemnité forfaitaire de 40 € pour frais de recouvrement.</p>

  <h2>5. Délais d'exécution</h2>
  <p>Les délais d'exécution sont indiqués à titre indicatif dans le devis. Le Prestataire s'engage à respecter au mieux ces délais, mais ne saurait être tenu responsable en cas de retard dû à :</p>
  <ul>
    <li>un retard de fourniture d'éléments par le Client ;</li>
    <li>des modifications du cahier des charges en cours de projet ;</li>
    <li>un cas de force majeure.</li>
  </ul>

  <h2>6. Obligations du Client</h2>
  <p>Le Client s'engage à :</p>
  <ul>
    <li>fournir toutes les informations et tous les éléments nécessaires à la réalisation du projet ;</li>
    <li>collaborer activement avec le Prestataire ;</li>
    <li>valider les livrables dans les délais convenus ;</li>
    <li>respecter les échéances de paiement ;</li>
    <li>ne pas faire usage des livrables à des fins illégales ou contraires aux bonnes mœurs.</li>
  </ul>

  <h2>7. Obligations du Prestataire</h2>
  <p>Le Prestataire s'engage à :</p>
  <ul>
    <li>réaliser les prestations conformément au cahier des charges ;</li>
    <li>respecter les délais convenus ;</li>
    <li>assurer la confidentialité des informations du Client ;</li>
    <li>informer le Client de toute difficulté rencontrée ;</li>
    <li>fournir un code propre, documenté et testé.</li>
  </ul>

  <h2>8. Livraison et réception</h2>
  <h3>8.1 Livraison</h3>
  <p>La livraison s'effectue par voie électronique (e-mail, plateforme de partage, dépôt Git, etc.).</p>
  <h3>8.2 Réception</h3>
  <p>Le Client dispose de 15 jours ouvrés pour tester et valider les livrables. Passé ce délai sans retour, les livrables sont réputés acceptés.</p>
  <h3>8.3 Modifications</h3>
  <p>Deux phases de corrections mineures sont incluses dans le prix initial. Toute modification substantielle fera l'objet d'un devis complémentaire.</p>

  <h2>9. Propriété intellectuelle</h2>
  <h3>9.1 Transfert de propriété</h3>
  <p>La propriété intellectuelle des développements réalisés est transférée au Client après paiement intégral du prix convenu.</p>
  <h3>9.2 Éléments réutilisables</h3>
  <p>Le Prestataire conserve la propriété des bibliothèques, frameworks et composants génériques développés avant ou pendant le projet, qui pourront être réutilisés dans d'autres projets.</p>
  <h3>9.3 Portfolio</h3>
  <p>Le Prestataire se réserve le droit d'utiliser les réalisations à des fins de présentation (portfolio, études de cas), sauf mention contraire écrite du Client.</p>

  <h2>10. Garanties</h2>
  <h3>10.1 Garantie de conformité</h3>
  <p>Le Prestataire garantit que les livrables sont conformes aux spécifications du cahier des charges pendant 3 mois après la livraison.</p>
  <h3>10.2 Corrections de bugs</h3>
  <p>Les bugs constatés pendant la période de garantie seront corrigés gratuitement dans un délai raisonnable.</p>

  <h2>11. Maintenance et support</h2>
  <p>Les prestations de maintenance et de support font l'objet de contrats spécifiques, facturés mensuellement ou à l'heure selon la formule choisie.</p>

  <h2>12. Confidentialité</h2>
  <p>Les parties s'engagent à garder confidentiels tous les documents et informations échangés dans le cadre de leur collaboration.</p>

  <h2>13. Responsabilité</h2>
  <p>La responsabilité du Prestataire est limitée au montant total facturé pour le projet concerné. Le Prestataire ne saurait être tenu responsable des dommages indirects.</p>

  <h2>14. Force majeure</h2>
  <p>Aucune des parties ne pourra être tenue responsable d'un manquement à ses obligations en cas de force majeure (catastrophe naturelle, guerre, grève, panne généralisée, etc.).</p>

  <h2>15. Résiliation</h2>
  <h3>15.1 Par le Client</h3>
  <p>Le Client peut résilier le contrat moyennant un préavis de 15 jours. Les sommes déjà versées restent acquises au Prestataire au prorata des travaux réalisés.</p>
  <h3>15.2 Par le Prestataire</h3>
  <p>Le Prestataire peut résilier le contrat en cas de manquement grave du Client (non-paiement, non-fourniture d'éléments essentiels, etc.).</p>

  <h2>16. Droit applicable et litiges</h2>
  <p>Les présentes CGV sont soumises au droit français. En cas de litige, les parties s'engagent à rechercher une solution amiable avant toute action judiciaire. À défaut, le tribunal compétent sera celui du siège du Prestataire.</p>

  <h2>17. Contact</h2>
  <address>RK Développement — David Viey<br>E-mail : <a href="mailto:{MAIL}">{MAIL}</a></address>
</div>
</section>
''')

# ---------------------------------------------------------------- Confidentialité
page("politique-confidentialite.html",
     "Politique de confidentialité — RK Développement",
     "Politique de confidentialité du site RK Développement : aucune mesure d'audience, aucun cookie de suivi, aucun formulaire.",
     f'''
<section class="wrap page-head">
  <p class="eyebrow">Informations légales</p>
  <h1>Politique de confidentialité</h1>
  <p class="lead">Dernière mise à jour : décembre 2026. Ce site ne contient ni formulaire, ni mesure d'audience, ni cookie de suivi.</p>
</section>
<section class="wrap section section-tight">
<div class="legal">
  <h2 style="margin-top: 0">1. Responsable du traitement</h2>
  <address>RK Développement, représenté par David Viey<br>E-mail : <a href="mailto:{MAIL}">{MAIL}</a></address>

  <h2>2. Données collectées</h2>
  <h3>2.1 Données que vous nous transmettez</h3>
  <p>Les seules données personnelles traitées sont celles que vous choisissez de communiquer en écrivant par e-mail : votre adresse e-mail, votre nom, et le contenu de votre message (demande de contact, de devis, de démonstration, ou demande d'être prévenu du lancement d'un produit).</p>
  <h3>2.2 Données collectées automatiquement</h3>
  <p>Ce site n'utilise aucun outil de mesure d'audience, aucun cookie publicitaire, aucun pixel de suivi et aucun outil de reciblage. Les polices de caractères sont servies par le site lui-même, sans appel à un service tiers.</p>
  <p>Comme tout hébergeur, GitHub (qui héberge ce site) peut enregistrer des données techniques de connexion, dont l'adresse IP, pour assurer le fonctionnement et la sécurité du service.</p>

  <h2>3. Finalités</h2>
  <p>Vos données sont utilisées uniquement pour :</p>
  <ul>
    <li>répondre à vos demandes (contact, devis, questions techniques) ;</li>
    <li>gérer la relation client (suivi de projet, facturation, support) ;</li>
    <li>vous prévenir du lancement d'un produit, si vous l'avez demandé.</li>
  </ul>

  <h2>4. Base légale</h2>
  <ul>
    <li>Votre consentement, lorsque vous nous écrivez.</li>
    <li>L'exécution du contrat, pour la réalisation des prestations.</li>
    <li>Les obligations légales, notamment comptables.</li>
  </ul>

  <h2>5. Destinataires</h2>
  <p>Vos données sont traitées uniquement par RK Développement (David Viey). Elles ne sont jamais vendues, louées ni partagées avec des tiers à des fins commerciales. Les e-mails sont reçus sur une messagerie Gmail, fournie par Google.</p>

  <h2>6. Durée de conservation</h2>
  <ul>
    <li>Demandes de contact : 3 ans au maximum après le dernier échange.</li>
    <li>Clients : durée du contrat, puis le temps imposé par les obligations comptables.</li>
    <li>Devis non acceptés : 1 an au maximum.</li>
    <li>Demandes d'être prévenu d'un lancement : jusqu'au lancement, ou jusqu'à votre demande de retrait.</li>
  </ul>

  <h2>7. Vos droits</h2>
  <p>Conformément au Règlement général sur la protection des données (RGPD), vous disposez d'un droit d'accès, de rectification, d'effacement, de limitation, de portabilité et d'opposition. Pour les exercer, écrivez à <a href="mailto:{MAIL}">{MAIL}</a>. Une réponse vous sera apportée dans un délai maximal de 30 jours.</p>

  <h2>8. Sécurité</h2>
  <p>Le site est servi en HTTPS. Seul le responsable du traitement a accès aux messages reçus.</p>

  <h2>9. Transferts hors de l'Union européenne</h2>
  <p>Le site est hébergé par GitHub, Inc. et les e-mails sont reçus sur une messagerie Google : ces prestataires sont établis aux États-Unis et des données peuvent y être traitées, dans le cadre des garanties prévues par la réglementation.</p>

  <h2>10. Cookies</h2>
  <p>Ce site ne dépose aucun cookie de suivi ou de publicité.</p>

  <h2>11. Données des mineurs</h2>
  <p>Ce site s'adresse aux professionnels et aux adultes. Nous ne collectons pas sciemment de données concernant des mineurs. Les règles propres à l'application Cap'taine figurent sur son site.</p>

  <h2>12. Modifications</h2>
  <p>Cette politique peut être modifiée. La version à jour est toujours disponible sur cette page, avec sa date de dernière modification.</p>

  <h2>13. Réclamation</h2>
  <p>Si vous estimez que vos droits ne sont pas respectés, vous pouvez adresser une réclamation à la CNIL :</p>
  <address>Commission nationale de l'informatique et des libertés (CNIL)<br>3 place de Fontenoy, TSA 80715, 75334 Paris Cedex 07<br>Téléphone : 01 53 73 22 22 — <a href="https://www.cnil.fr">www.cnil.fr</a></address>

  <h2>14. Contact</h2>
  <p>Pour toute question concernant cette politique ou vos données : <a href="mailto:{MAIL}">{MAIL}</a>.</p>
</div>
</section>
''')

# ---------------------------------------------------------------- 404
page("404.html",
     "Page introuvable — RK Développement",
     "Cette page n'existe pas ou a été déplacée.",
     '''
<section class="wrap page-head" style="padding-bottom: 96px">
  <p class="eyebrow">Erreur 404</p>
  <h1>Cette page n'existe pas, ou elle a été déplacée.</h1>
  <p class="lead">Le site a été réorganisé. Vous trouverez tout depuis l'accueil.</p>
  <div class="actions">
    <a class="btn btn-primary" href="{r}index.html">Retour à l'accueil</a>
    <a class="btn btn-ghost" href="{r}contact.html">Contact</a>
  </div>
</section>
''', robots="noindex", absolute=True)

# ---------------------------------------------------------------- sitemap, robots
PAGES = [("", "1.0"), ("produits/breachcut.html", "0.9"), ("produits/autocalc.html", "0.9"),
         ("produits/captaine.html", "0.9"), ("sites-web.html", "0.9"), ("a-propos.html", "0.6"),
         ("contact.html", "0.7"), ("labo.html", "0.3"), ("mentions-legales.html", "0.2"),
         ("cgv.html", "0.2"), ("politique-confidentialite.html", "0.2")]
urls = "\n".join(f"  <url><loc>{BASE}{p}</loc><lastmod>2026-12-09</lastmod><priority>{pr}</priority></url>" for p, pr in PAGES)
open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
print("pages:", len(PAGES) + 1)

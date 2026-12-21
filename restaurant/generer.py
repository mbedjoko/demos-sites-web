"""Génère les pages du site de démo « Le Wouri Gourmand » (restaurant fictif)."""
import sys, pathlib

OUT = pathlib.Path(sys.argv[1])
NOM = "Le Wouri Gourmand"
TEL = "+237 600 00 00 00"          # faux numéro de démonstration
WA = "https://wa.me/237600000000?text=Bonjour%2C%20je%20souhaite%20r%C3%A9server%20une%20table"
PAGES = [("index.html", "Accueil"), ("histoire.html", "Notre histoire"),
         ("menu.html", "Menu"), ("contact.html", "Horaires et accès")]


def page(fichier, titre, corps, description):
    nav = "\n".join(
        f'<li class="nav-item px-lg-4"><a class="nav-link text-uppercase{" active" if f == fichier else ""}" href="{f}">{t}</a></li>'
        for f, t in PAGES)
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="description" content="{description}" />
<title>{titre} | {NOM}, restaurant camerounais à Douala</title>
<link rel="icon" type="image/x-icon" href="assets/favicon.ico" />
<link href="https://fonts.googleapis.com/css?family=Raleway:400,600,800,900" rel="stylesheet" />
<link href="https://fonts.googleapis.com/css?family=Lora:400,400i,700" rel="stylesheet" />
<link href="css/styles.css" rel="stylesheet" />
<link href="css/custom.css" rel="stylesheet" />
</head>
<body>
<header>
<h1 class="site-heading text-center text-faded d-none d-lg-block">
<span class="site-heading-upper text-primary mb-3">Cuisine camerounaise à Akwa, Douala</span>
<span class="site-heading-lower">{NOM}</span>
</h1>
</header>
<nav class="navbar navbar-expand-lg navbar-dark py-lg-4" id="mainNav">
<div class="container">
<a class="navbar-brand text-uppercase fw-bold d-lg-none" href="index.html">{NOM}</a>
<button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#nav" aria-controls="nav" aria-expanded="false" aria-label="Ouvrir le menu"><span class="navbar-toggler-icon"></span></button>
<div class="collapse navbar-collapse" id="nav"><ul class="navbar-nav mx-auto">
{nav}
</ul></div>
</div>
</nav>
{corps}
<footer class="footer text-faded text-center py-5">
<div class="container">
<p class="m-0 small">&copy; 2026 {NOM}, Akwa, Douala &middot; {TEL}</p>
<p class="m-0 small mt-2">Site de démonstration : restaurant fictif. <a class="text-faded" href="credits.html">Crédits photos</a></p>
</div>
</footer>
<a class="whatsapp-btn" href="{WA}" target="_blank" rel="noopener" aria-label="Réserver sur WhatsApp">Réserver sur WhatsApp</a>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"></script>
<script src="js/scripts.js"></script>
</body>
</html>
"""


def encadre(haut, bas, contenu):
    return f"""<section class="page-section cta"><div class="container"><div class="row"><div class="col-xl-9 mx-auto">
<div class="cta-inner bg-faded text-center rounded">
<h2 class="section-heading mb-5"><span class="section-heading-upper">{haut}</span><span class="section-heading-lower">{bas}</span></h2>
{contenu}
</div></div></div></div></section>"""


def liste(lignes):
    items = "\n".join(
        f'<li class="list-unstyled-item list-hours-item d-flex"><span>{a}</span><span class="ms-auto">{b}</span></li>'
        for a, b in lignes)
    return f'<ul class="list-unstyled list-hours mb-5 text-start mx-auto">\n{items}\n</ul>'


accueil = f"""<section class="page-section clearfix"><div class="container"><div class="intro">
<img class="intro-img img-fluid mb-3 mb-lg-0 rounded" src="assets/img/intro.jpg" alt="Salle du restaurant {NOM}" />
<div class="intro-text left-0 text-center bg-faded p-5 rounded">
<h2 class="section-heading mb-4"><span class="section-heading-upper">Les saveurs du pays</span><span class="section-heading-lower">Comme à la maison</span></h2>
<p class="mb-3">Ndolé, poulet DG, poisson braisé : nos plats sont préparés chaque jour avec des produits frais du marché. Sur place, à emporter ou en livraison dans Douala.</p>
<div class="intro-button mx-auto"><a class="btn btn-primary btn-xl" href="menu.html">Voir le menu</a></div>
</div></div></div></section>
""" + encadre("Notre promesse", "Pour vous", "<p class=\"mb-0\">Un accueil chaleureux, des portions généreuses et des prix justes. Pour un déjeuner rapide, un dîner en famille ou un événement, nous vous recevons comme des invités. Réservez en un message sur WhatsApp.</p>")

histoire = f"""<section class="page-section about-heading"><div class="container">
<img class="img-fluid rounded about-heading-img mb-3 mb-lg-0" src="assets/img/about.jpg" alt="Notre cuisine" />
<div class="about-heading-content"><div class="row"><div class="col-xl-9 col-lg-10 mx-auto"><div class="bg-faded rounded p-5">
<h2 class="section-heading mb-4"><span class="section-heading-upper">Une cuisine de famille</span><span class="section-heading-lower">Notre histoire</span></h2>
<p>{NOM} est né d'une idée simple : servir à Douala la cuisine que l'on mange chez soi le dimanche. Nos recettes viennent de toutes les régions du Cameroun, du Littoral au Nord-Ouest.</p>
<p class="mb-0">Notre équipe choisit chaque matin ses légumes, ses poissons et ses viandes au marché. Tout est cuisiné sur place, sans raccourci, pour que chaque assiette ait le goût d'autrefois.</p>
</div></div></div></div></div></section>
"""

galerie = """<section class="page-section"><div class="container"><div class="row g-3">""" + "".join(
    f'<div class="col-6 col-lg-3"><figure class="plat"><img class="img-fluid rounded" src="assets/img/plats/{f}.jpg" alt="{t}" loading="lazy" /><figcaption>{t}</figcaption></figure></div>'
    for f, t in [("ndole", "Ndolé et plantain"), ("eru", "Eru et water fufu"), ("koki", "Koki et plantain"), ("brochettes", "Brochettes et plantain frit")]
) + "</div></div></section>"

menu = galerie + (encadre("Nos plats", "Le menu", "<h3 class=\"menu-cat\">Plats</h3>" + liste([
    ("Ndolé aux crevettes, plantain mûr", "4 000 FCFA"),
    ("Poulet DG", "5 000 FCFA"),
    ("Poisson braisé (bar), miondo", "6 000 FCFA"),
    ("Mbongo tchobi", "4 500 FCFA"),
    ("Eru et water fufu", "3 500 FCFA"),
    ("Koki et plantain", "2 500 FCFA"),
]) + "<h3 class=\"menu-cat\">Accompagnements</h3>" + liste([
    ("Plantain mûr frit", "1 000 FCFA"),
    ("Bâton de manioc ou miondo", "500 FCFA"),
    ("Frites de plantain", "1 000 FCFA"),
]) + "<h3 class=\"menu-cat\">Boissons</h3>" + liste([
    ("Jus de foléré maison", "1 000 FCFA"),
    ("Jus de gingembre maison", "1 000 FCFA"),
    ("Eau minérale", "500 FCFA"),
]) + "<p class=\"mb-0 small\">Prix indicatifs. Commandes à emporter et livraison sur WhatsApp.</p>"))

contact = encadre("Entrez, c'est ouvert", "Horaires et accès", liste([
    ("Lundi à jeudi", "11 h à 22 h"),
    ("Vendredi et samedi", "11 h à 23 h"),
    ("Dimanche", "12 h à 21 h"),
]) + f"""<p class="address mb-4"><em><strong>Rue fictive, Akwa</strong><br />Douala, Cameroun</em></p>
<p class="mb-4"><small><em>Appelez ou écrivez-nous</em></small><br />{TEL}</p>
<p class="mb-4"><a class="btn btn-primary" href="{WA}" target="_blank" rel="noopener">Réserver sur WhatsApp</a></p>
<div class="ratio ratio-16x9"><iframe src="https://maps.google.com/maps?q=Akwa%2C%20Douala&amp;output=embed" title="Carte : Akwa, Douala" loading="lazy" style="border:0" allowfullscreen></iframe></div>""")

import json
cr = json.load(open(OUT / "assets" / "img" / "credits.json", encoding="utf-8"))
credits = encadre("Merci aux photographes", "Crédits photos", "<ul class=\"list-unstyled text-start\">" + "".join(
    f'<li class="mb-3"><strong>{c["usage"]}</strong> : <a href="{c["page"]}" target="_blank" rel="noopener">{c["title"][5:]}</a>, par {c["artist"]}, licence {c["license"]} (recadrée)</li>'
    for c in cr) + "</ul><p class=\"small mb-0\">Photos de Wikimedia Commons. Modèle du site : Start Bootstrap Business Casual, licence MIT.</p>")

D = "Restaurant de cuisine camerounaise à Akwa, Douala : ndolé, poulet DG, poisson braisé. Réservation sur WhatsApp."
for f, corps, t in [("index.html", accueil, "Accueil"), ("histoire.html", histoire, "Notre histoire"),
                    ("menu.html", menu, "Menu"), ("contact.html", contact, "Horaires et accès"), ("credits.html", credits, "Crédits photos")]:
    (OUT / f).write_text(page(f, t, corps, D), encoding="utf-8")

(OUT / "css" / "custom.css").write_text(""".menu-cat { font-family: Raleway, sans-serif; text-transform: uppercase; font-size: 1rem; letter-spacing: .1em; margin: 1.5rem 0 .75rem; }
.list-hours { max-width: 32rem; }
.plat { margin: 0; } .plat img { aspect-ratio: 1; object-fit: cover; width: 100%; }
.plat figcaption { text-align: center; color: #fff; font-family: Raleway, sans-serif; font-weight: 700; margin-top: .5rem; text-shadow: 0 1px 3px rgba(0,0,0,.8); }
.list-hours-item .ms-auto { white-space: nowrap; padding-left: 1rem; }
.footer { padding-bottom: 5rem !important; }
.whatsapp-btn { position: fixed; right: 1rem; bottom: 1rem; z-index: 1000; background: #25d366; color: #fff; font-weight: 700;
  padding: .8rem 1.2rem; border-radius: 2rem; text-decoration: none; box-shadow: 0 4px 12px rgba(0,0,0,.3); }
.whatsapp-btn:hover { color: #fff; background: #1ebe57; }
""", encoding="utf-8")
print("ok")

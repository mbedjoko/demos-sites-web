"""Génère le site de démo « Studio Éclat » (salon de coiffure et beauté fictif à Douala).

Usage : python3 generer.py [dossier_photos_sources]
Avec un dossier de photos, recadre aussi les images ; sans argument, ne régénère que le HTML.
"""
import json, pathlib, sys

OUT = pathlib.Path(__file__).parent
NOM = "Studio Éclat"
TEL = "+237 600 00 00 01"  # faux numéro de démonstration
WA = "https://wa.me/237600000001?text=Bonjour%2C%20je%20souhaite%20prendre%20rendez-vous"

# (photo source, nom de fichier, légende, catégorie)
GALERIE = [
    ("s0.jpg", "twists", "Twists longues", "Tresses"),
    ("s7.jpg", "meches", "Tresses avec mèches de couleur", "Tresses"),
    ("s8.jpg", "nattes", "Nattes couchées et grosse natte", "Coiffure"),
    ("s2.jpg", "chignon", "Chignon de box braids", "Coiffure"),
    ("s1.jpg", "perles", "Tresses avec perles", "Tresses"),
    ("s9.jpg", "manucure", "Manucure et pédicure", "Beauté"),
]
FOND = "s9.jpg"

if len(sys.argv) > 1:
    from PIL import Image
    S = pathlib.Path(sys.argv[1])

    def crop(src, ratio, w):
        im = Image.open(S / src).convert("RGB"); W, H = im.size
        if W / H > ratio:
            nw = int(H * ratio); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
        else:
            nh = int(W / ratio); top = int((H - nh) * 0.3); im = im.crop((0, top, W, top + nh))
        return im.resize((w, int(w / ratio)))

    crop(FOND, 16 / 9, 1600).save(OUT / "assets/img/bg-masthead.jpg", quality=82)
    src = json.load(open(S / "credits.json", encoding="utf-8"))
    credits = [dict(src[FOND], usage="Image d'accueil")]
    for s, f, t, _ in GALERIE:
        crop(s, 1, 800).save(OUT / f"assets/img/galerie/{f}.jpg", quality=85)
        credits.append(dict(src[s], usage=f"Galerie : {t.lower()}"))
    json.dump(credits, open(OUT / "assets/img/credits.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

CREDITS = json.load(open(OUT / "assets/img/credits.json", encoding="utf-8"))

SERVICES = [
    ("bi-scissors", "Tresses et nattes", "Box braids, twists, nattes couchées, tresses avec mèches ou perles."),
    ("bi-stars", "Tissage et perruques", "Pose de tissage, closure, perruque, coupe et mise en forme."),
    ("bi-droplet", "Soins du cheveu", "Shampoing, soin profond, défrisage, coloration, cheveux naturels."),
    ("bi-gem", "Ongles et beauté", "Manucure, pédicure, pose de capsules et vernis semi-permanent."),
]
TARIFS = [
    ("Nattes couchées simples", "3 000 FCFA"),
    ("Box braids (mi-longues)", "10 000 FCFA"),
    ("Twists longues", "12 000 FCFA"),
    ("Pose de tissage", "7 000 FCFA"),
    ("Pose de perruque", "5 000 FCFA"),
    ("Shampoing et soin profond", "4 000 FCFA"),
    ("Défrisage", "5 000 FCFA"),
    ("Manucure", "3 000 FCFA"),
    ("Pédicure", "4 000 FCFA"),
    ("Capsules et semi-permanent", "8 000 FCFA"),
]
HORAIRES = [("Lundi", "Fermé"), ("Mardi à vendredi", "9 h à 19 h"), ("Samedi", "8 h à 20 h"), ("Dimanche", "12 h à 18 h")]


def lignes(items):
    return "\n".join(f'<li class="d-flex border-bottom py-2"><span>{a}</span><span class="ms-auto fw-bold ps-3 text-nowrap">{b}</span></li>' for a, b in items)


services = "\n".join(f"""<div class="col-lg-3 col-md-6 text-center"><div class="mt-5">
<div class="mb-2"><i class="{i} fs-1 text-primary"></i></div>
<h3 class="h4 mb-2">{t}</h3><p class="text-muted mb-0">{d}</p></div></div>""" for i, t, d in SERVICES)

galerie = "\n".join(f"""<div class="col-lg-4 col-sm-6"><a class="portfolio-box" href="assets/img/galerie/{f}.jpg" title="{t}">
<img class="img-fluid" src="assets/img/galerie/{f}.jpg" alt="{t}" loading="lazy" />
<div class="portfolio-box-caption"><div class="project-category text-white-50">{c}</div><div class="project-name">{t}</div></div></a></div>""" for _, f, t, c in GALERIE)

credits = "\n".join(f'<li><a href="{c["page"]}" target="_blank" rel="noopener">{c["title"][5:]}</a>, {c["artist"]}, {c["license"]}, recadrée ({c["usage"]})</li>' for c in CREDITS)

html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="description" content="{NOM}, salon de coiffure et de beauté à Bonamoussadi, Douala : tresses, tissage, soins, ongles. Rendez-vous sur WhatsApp." />
<title>{NOM} | Salon de coiffure et beauté à Douala</title>
<link rel="icon" type="image/x-icon" href="assets/favicon.ico" />
<link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.5.0/font/bootstrap-icons.css" rel="stylesheet" />
<link href="https://fonts.googleapis.com/css?family=Merriweather+Sans:400,700" rel="stylesheet" />
<link href="https://fonts.googleapis.com/css?family=Merriweather:400,300,300italic,400italic,700,700italic" rel="stylesheet" />
<link href="https://cdnjs.cloudflare.com/ajax/libs/SimpleLightbox/2.1.0/simpleLightbox.min.css" rel="stylesheet" />
<link href="css/styles.css" rel="stylesheet" />
<link href="css/custom.css" rel="stylesheet" />
</head>
<body id="page-top">
<nav class="navbar navbar-expand-lg navbar-light fixed-top py-3" id="mainNav">
<div class="container px-4 px-lg-5">
<a class="navbar-brand" href="#page-top">{NOM}</a>
<button class="navbar-toggler navbar-toggler-right" type="button" data-bs-toggle="collapse" data-bs-target="#navbarResponsive" aria-controls="navbarResponsive" aria-expanded="false" aria-label="Ouvrir le menu"><span class="navbar-toggler-icon"></span></button>
<div class="collapse navbar-collapse" id="navbarResponsive">
<ul class="navbar-nav ms-auto my-2 my-lg-0">
<li class="nav-item"><a class="nav-link" href="#about">Le salon</a></li>
<li class="nav-item"><a class="nav-link" href="#services">Services</a></li>
<li class="nav-item"><a class="nav-link" href="#portfolio">Réalisations</a></li>
<li class="nav-item"><a class="nav-link" href="#tarifs">Tarifs</a></li>
<li class="nav-item"><a class="nav-link" href="#contact">Contact</a></li>
</ul></div></div>
</nav>

<header class="masthead">
<div class="container px-4 px-lg-5 h-100">
<div class="row gx-4 gx-lg-5 h-100 align-items-center justify-content-center text-center">
<div class="col-lg-8 align-self-end">
<h1 class="text-white font-weight-bold">Votre beauté, entre de bonnes mains</h1>
<hr class="divider" />
</div>
<div class="col-lg-8 align-self-baseline">
<p class="text-white-75 mb-5">Tresses, tissage, soins et ongles à Bonamoussadi, Douala. Prenez rendez-vous en un message.</p>
<a class="btn btn-primary btn-xl" href="{WA}" target="_blank" rel="noopener">Prendre rendez-vous</a>
</div></div></div>
</header>

<section class="page-section bg-primary" id="about">
<div class="container px-4 px-lg-5"><div class="row gx-4 gx-lg-5 justify-content-center"><div class="col-lg-8 text-center">
<h2 class="text-white mt-0">Un salon où l'on prend son temps</h2>
<hr class="divider divider-light" />
<p class="text-white-75 mb-4">Chez {NOM}, nos coiffeuses écoutent ce que vous voulez avant de commencer. Nous travaillons avec des produits adaptés aux cheveux naturels et défrisés, dans un salon propre, climatisé et accueillant.</p>
<a class="btn btn-light btn-xl" href="#services">Nos services</a>
</div></div></div>
</section>

<section class="page-section" id="services">
<div class="container px-4 px-lg-5">
<h2 class="text-center mt-0">Nos services</h2>
<hr class="divider" />
<div class="row gx-4 gx-lg-5">
{services}
</div></div>
</section>

<div id="portfolio"><div class="container-fluid p-0"><div class="row g-0">
{galerie}
</div></div></div>

<section class="page-section" id="tarifs">
<div class="container px-4 px-lg-5"><div class="row gx-4 gx-lg-5 justify-content-center"><div class="col-lg-6">
<h2 class="text-center mt-0">Tarifs</h2>
<hr class="divider" />
<ul class="list-unstyled mb-3">
{lignes(TARIFS)}
</ul>
<p class="small text-muted text-center">Prix de départ, selon la longueur et le volume. Mèches non comprises.</p>
</div></div></div>
</section>

<section class="page-section bg-dark text-white">
<div class="container px-4 px-lg-5 text-center">
<h2 class="mb-4">Réservez votre place en un message</h2>
<a class="btn btn-light btn-xl" href="{WA}" target="_blank" rel="noopener">Écrire sur WhatsApp</a>
</div>
</section>

<section class="page-section" id="contact">
<div class="container px-4 px-lg-5">
<div class="row gx-4 gx-lg-5 justify-content-center"><div class="col-lg-8 col-xl-6 text-center">
<h2 class="mt-0">Horaires et accès</h2>
<hr class="divider" />
</div></div>
<div class="row gx-4 gx-lg-5 justify-content-center mb-5">
<div class="col-lg-5 mb-4">
<ul class="list-unstyled">
{lignes(HORAIRES)}
</ul>
<p class="mt-4 mb-1"><i class="bi-geo-alt text-primary"></i> Rue fictive, Bonamoussadi, Douala</p>
<p class="mb-1"><i class="bi-phone text-primary"></i> {TEL}</p>
<p><a class="btn btn-primary mt-3" href="{WA}" target="_blank" rel="noopener"><i class="bi-whatsapp"></i> Prendre rendez-vous</a></p>
</div>
<div class="col-lg-6"><div class="ratio ratio-4x3"><iframe src="https://maps.google.com/maps?q=Bonamoussadi%2C%20Douala&amp;output=embed" title="Carte : Bonamoussadi, Douala" loading="lazy" style="border:0" allowfullscreen></iframe></div></div>
</div></div>
</section>

<footer class="bg-light py-5">
<div class="container px-4 px-lg-5 small text-center text-muted">
<p class="mb-2">&copy; 2026 {NOM}, Bonamoussadi, Douala. Site de démonstration : salon fictif.</p>
<details><summary>Crédits photos et modèle</summary>
<ul class="list-unstyled mt-2">
{credits}
<li>Modèle : Start Bootstrap Creative, licence MIT.</li>
</ul></details>
</div>
</footer>

<a class="whatsapp-btn" href="{WA}" target="_blank" rel="noopener" aria-label="Rendez-vous sur WhatsApp"><i class="bi-whatsapp"></i> Rendez-vous</a>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/SimpleLightbox/2.1.0/simpleLightbox.min.js"></script>
<script src="js/scripts.js"></script>
</body>
</html>
"""
(OUT / "index.html").write_text(html, encoding="utf-8")

(OUT / "css/custom.css").write_text("""/* Couleurs du salon : prune et rose doré */
:root { --bs-primary: #9c2a5b; --bs-primary-rgb: 156, 42, 91; }
.bg-primary { background-color: #9c2a5b !important; }
.text-primary { color: #9c2a5b !important; }
.btn-primary { background-color: #9c2a5b; border-color: #9c2a5b; }
.btn-primary:hover, .btn-primary:focus { background-color: #7d1f48; border-color: #7d1f48; }
hr.divider { background-color: #9c2a5b; }
hr.divider-light { background-color: #fff; }
#mainNav.navbar-shrink .navbar-nav .nav-item .nav-link:hover, #mainNav.navbar-shrink .navbar-nav .nav-item .nav-link.active { color: #9c2a5b; }
#mainNav.navbar-shrink .navbar-brand:hover { color: #9c2a5b; }
#mainNav .navbar-nav .nav-item .nav-link.active, #mainNav .navbar-nav .nav-item .nav-link:hover { color: #f3a6c8; }
#mainNav.navbar-shrink .navbar-nav .nav-item .nav-link.active { color: #9c2a5b; }
.portfolio-box .portfolio-box-caption { background: rgba(156, 42, 91, 0.9); }
.masthead { background: linear-gradient(to bottom, rgba(60, 20, 40, 0.75), rgba(60, 20, 40, 0.75)), url("../assets/img/bg-masthead.jpg"); background-position: center; background-size: cover; }
.whatsapp-btn { position: fixed; right: 1rem; bottom: 1rem; z-index: 1050; background: #25d366; color: #fff; font-weight: 700;
  padding: .8rem 1.2rem; border-radius: 2rem; text-decoration: none; box-shadow: 0 4px 12px rgba(0,0,0,.3); }
.whatsapp-btn:hover { color: #fff; background: #1ebe57; }
footer { padding-bottom: 5rem !important; }
footer details summary { cursor: pointer; }
""", encoding="utf-8")
print("ok")

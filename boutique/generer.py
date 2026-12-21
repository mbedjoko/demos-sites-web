"""Génère le site de démo « Sawa Pagnes » (boutique fictive de tissus et mode à Douala).

Usage : python3 generer.py [dossier_photos_sources]
Avec un dossier de photos, recadre aussi les images ; sans argument, ne régénère que le HTML.
"""
import json, pathlib, sys, urllib.parse

OUT = pathlib.Path(__file__).parent
NOM = "Sawa Pagnes"
TEL = "+237 600 00 00 02"  # faux numéro de démonstration
WA_NUM = "237600000002"

# (photo source, fichier, nom, catégorie, prix, badge)
PRODUITS = [
    ("b10.jpg", "wax-bleu", "Pagne wax bleu et vert (6 yards)", "Pagnes", "18 000 FCFA", "Nouveau"),
    ("b6.jpg", "indigo", "Pagne indigo motif carreaux (6 yards)", "Pagnes", "15 000 FCFA", ""),
    ("b7.jpg", "vert", "Pagne tissé vert et blanc (2 yards)", "Pagnes", "12 000 FCFA", ""),
    ("b8.jpg", "batik", "Pagne batik teint à la main", "Pagnes", "10 000 FCFA", "Promo"),
    ("b4.jpg", "kaba", "Kaba ngondo brodé, taille unique", "Vêtements", "25 000 FCFA", ""),
    ("b2.jpg", "sur-mesure", "Couture sur mesure (robe, chemise)", "Vêtements", "À partir de 8 000 FCFA", ""),
    ("b1.jpg", "colliers", "Colliers en perles faits main", "Accessoires", "5 000 FCFA", ""),
    ("b5.jpg", "bracelet", "Bracelet en perles multicolore", "Accessoires", "3 000 FCFA", ""),
]
ENTETE = "b11.jpg"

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

    crop(ENTETE, 16 / 6, 1600).save(OUT / "assets/img/entete.jpg", quality=82)
    src = json.load(open(S / "credits.json", encoding="utf-8"))
    credits = [dict(src[ENTETE], usage="Bandeau d'accueil")]
    for s, f, n, *_ in PRODUITS:
        crop(s, 4 / 3, 600).save(OUT / f"assets/img/produits/{f}.jpg", quality=85)
        credits.append(dict(src[s], usage=n))
    json.dump(credits, open(OUT / "assets/img/credits.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

CREDITS = json.load(open(OUT / "assets/img/credits.json", encoding="utf-8"))


def wa(texte):
    return f"https://wa.me/{WA_NUM}?text=" + urllib.parse.quote(texte)


CATS = ["Tous"] + sorted({p[3] for p in PRODUITS}, key=[p[3] for p in PRODUITS].index)
filtres = "\n".join(
    f'<button class="btn btn-outline-dark filtre{" active" if c == "Tous" else ""}" data-cat="{c}">{c}</button>' for c in CATS)

cartes = "\n".join(f"""<div class="col mb-5 produit" data-cat="{c}"><div class="card h-100">
{f'<div class="badge bg-dark text-white position-absolute" style="top:.5rem;right:.5rem">{b}</div>' if b else ''}
<img class="card-img-top" src="assets/img/produits/{f}.jpg" alt="{n}" loading="lazy" />
<div class="card-body p-4"><div class="text-center">
<div class="small text-muted mb-1">{c}</div>
<h5 class="fw-bolder">{n}</h5>
{p}
</div></div>
<div class="card-footer p-4 pt-0 border-top-0 bg-transparent"><div class="text-center">
<a class="btn btn-success mt-auto" href="{wa(f'Bonjour, je suis intéressé(e) par : {n} ({p}). Est-il disponible ?')}" target="_blank" rel="noopener"><i class="bi-whatsapp me-1"></i>Commander</a>
</div></div></div></div>""" for _, f, n, c, p, b in PRODUITS)

credits = "\n".join(
    f'<li><a href="{c["page"]}" target="_blank" rel="noopener">{c["title"][5:]}</a>, {c["artist"]}, {c["license"]}, recadrée ({c["usage"]})</li>'
    for c in CREDITS)

html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<meta name="description" content="{NOM} : pagnes wax, kaba, couture sur mesure et bijoux en perles à Douala. Commande sur WhatsApp, livraison dans toute la ville." />
<title>{NOM} | Pagnes, mode et accessoires à Douala</title>
<link rel="icon" type="image/x-icon" href="assets/favicon.ico" />
<link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.5.0/font/bootstrap-icons.css" rel="stylesheet" />
<link href="css/styles.css" rel="stylesheet" />
<link href="css/custom.css" rel="stylesheet" />
</head>
<body>
<nav class="navbar navbar-expand-lg navbar-light bg-light sticky-top">
<div class="container px-4 px-lg-5">
<a class="navbar-brand fw-bold" href="#">{NOM}</a>
<button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#nav" aria-controls="nav" aria-expanded="false" aria-label="Ouvrir le menu"><span class="navbar-toggler-icon"></span></button>
<div class="collapse navbar-collapse" id="nav">
<ul class="navbar-nav me-auto mb-2 mb-lg-0 ms-lg-4">
<li class="nav-item"><a class="nav-link" href="#produits">Produits</a></li>
<li class="nav-item"><a class="nav-link" href="#livraison">Livraison</a></li>
<li class="nav-item"><a class="nav-link" href="#contact">Contact</a></li>
</ul>
<a class="btn btn-success" href="{wa('Bonjour, je souhaite passer une commande.')}" target="_blank" rel="noopener"><i class="bi-whatsapp me-1"></i>{TEL}</a>
</div></div>
</nav>

<header class="entete py-5">
<div class="container px-4 px-lg-5 my-5"><div class="text-center text-white">
<h1 class="display-4 fw-bolder">Le pagne qui vous ressemble</h1>
<p class="lead fw-normal text-white-75 mb-4">Wax, kaba, couture sur mesure et bijoux faits main. Commande sur WhatsApp, livraison dans tout Douala.</p>
<a class="btn btn-light btn-lg" href="#produits">Voir les produits</a>
</div></div>
</header>

<section class="py-5" id="produits">
<div class="container px-4 px-lg-5 mt-3">
<div class="d-flex flex-wrap justify-content-center gap-2 mb-5">
{filtres}
</div>
<div class="row gx-4 gx-lg-5 row-cols-1 row-cols-sm-2 row-cols-md-3 row-cols-xl-4 justify-content-center">
{cartes}
</div></div>
</section>

<section class="py-5 bg-light" id="livraison">
<div class="container px-4 px-lg-5"><div class="row text-center g-4">
<div class="col-md-4"><i class="bi-truck fs-1"></i><h5 class="fw-bolder mt-2">Livraison à Douala</h5><p class="text-muted mb-0">En 24 h, de 1 000 à 2 000 FCFA selon le quartier. Expédition possible vers Yaoundé.</p></div>
<div class="col-md-4"><i class="bi-cash-coin fs-1"></i><h5 class="fw-bolder mt-2">Paiement simple</h5><p class="text-muted mb-0">Orange Money, MTN Mobile Money ou espèces à la livraison.</p></div>
<div class="col-md-4"><i class="bi-scissors fs-1"></i><h5 class="fw-bolder mt-2">Couture sur mesure</h5><p class="text-muted mb-0">Achetez votre pagne et faites-le coudre par notre couturière.</p></div>
</div></div>
</section>

<section class="py-5" id="contact">
<div class="container px-4 px-lg-5"><div class="row g-4 align-items-center">
<div class="col-lg-5">
<h2 class="fw-bolder">Passez nous voir</h2>
<p class="mb-1"><i class="bi-geo-alt me-1"></i>Rue fictive, Akwa, Douala</p>
<p class="mb-1"><i class="bi-clock me-1"></i>Lundi au samedi, 9 h à 19 h</p>
<p class="mb-3"><i class="bi-phone me-1"></i>{TEL}</p>
<a class="btn btn-success" href="{wa('Bonjour, je souhaite des informations.')}" target="_blank" rel="noopener"><i class="bi-whatsapp me-1"></i>Écrire sur WhatsApp</a>
</div>
<div class="col-lg-7"><div class="ratio ratio-16x9"><iframe src="https://maps.google.com/maps?q=Akwa%2C%20Douala&amp;output=embed" title="Carte : Akwa, Douala" loading="lazy" style="border:0" allowfullscreen></iframe></div></div>
</div></div>
</section>

<footer class="py-5 bg-dark">
<div class="container small text-center text-white-50">
<p class="mb-2">&copy; 2026 {NOM}, Akwa, Douala. Site de démonstration : boutique fictive.</p>
<details><summary>Crédits photos et modèle</summary>
<ul class="list-unstyled mt-2">
{credits}
<li>Modèle : Start Bootstrap Shop Homepage, licence MIT.</li>
</ul></details>
</div>
</footer>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.2.3/dist/js/bootstrap.bundle.min.js"></script>
<script>
document.querySelectorAll('.filtre').forEach(b => b.addEventListener('click', () => {{
  document.querySelectorAll('.filtre').forEach(x => x.classList.toggle('active', x === b));
  document.querySelectorAll('.produit').forEach(p => p.classList.toggle('d-none', b.dataset.cat !== 'Tous' && p.dataset.cat !== b.dataset.cat));
}}));
</script>
</body>
</html>
"""
(OUT / "index.html").write_text(html, encoding="utf-8")

(OUT / "css/custom.css").write_text("""html { scroll-behavior: smooth; }
.entete { background: linear-gradient(rgba(20, 20, 20, .6), rgba(20, 20, 20, .6)), url("../assets/img/entete.jpg") center / cover; }
.text-white-75 { color: rgba(255, 255, 255, .85); }
.card-img-top { aspect-ratio: 4 / 3; object-fit: cover; }
.produit .card { transition: transform .15s; } .produit .card:hover { transform: translateY(-4px); }
footer details summary { cursor: pointer; }
footer a { color: rgba(255, 255, 255, .7); }
""", encoding="utf-8")
print("ok")

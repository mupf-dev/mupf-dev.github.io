#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 mupf-dev
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Portfolio-Website von mupf-dev – Angaben der Website; der Generator ist der gemeinsame Kern site-kit (kit/sitekit.py).

Aufruf:  python3 build.py            # baut nach docs/
         python3 build.py --out DIR  # anderes Zielverzeichnis
Aufbau der Inhalte, Kopffelder und Prüfungen: README.md und tools/INHALTSREGELN.md.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "kit"))
import sitekit  # noqa: E402  (Kopie aus site-kit, siehe kit/README.md)

SITE_NAME = "mupf-dev"
SITE_SHORT = "Entwicklungsportfolio"
# Öffentliche Adresse (nur für Open-Graph-Angaben; alle Links der Seiten bleiben relativ)
SITE_URL = "https://mupf-dev.github.io/"
REPO_URL = "https://github.com/mupf-dev"
# Pfad der Website auf dem Server (nur für die 404-Seite, die GitHub Pages unter beliebigen Pfaden ausliefert).
BASE_PATH = "/"

LANGS = {
    "de": {
        "dir": "",
        "docs": "doku",
        "search": "suche.html",
        "index_json": "suche-index.json",
        "nav": [
            ("index.html", "Projekte"),
            ("impressum.html", "Impressum"),
        ],
        "groups": [("konzept", "Konzepte"), ("betrieb", "Betrieb")],
        "t": {
            "skip": "Zum Inhalt springen", "menu": "Menü", "mainnav": "Hauptnavigation",
            "search": "Suche", "search_ph": "Suchen …", "home_label": "Startseite",
            "toc_label": "Inhalt dieser Seite", "toc_title": "Auf dieser Seite",
            "anchor": "Link zu diesem Abschnitt", "crumbs": "Brotkrumen", "start": "Start",
            "docs": "Dokumentation", "pager": "Weitere Seiten", "source": "Aufbereitet aus",
            "switch": "English", "switch_short": "EN", "switch_label": "English version of this page",
            "tagline": "Software für Zuhause und die eigene Infrastruktur – selbst gehostet, im Browser, mit lokaler KI.",
            "og_title": "mupf-dev – Entwicklungsportfolio",
            "foot_license": 'Texte unter <a href="https://creativecommons.org/licenses/by/4.0/deed.de" rel="license noopener">CC BY 4.0</a>; Lizenzen der Projekte siehe jeweilige Projektseite. Keine Cookies, kein Tracking.',
            "foot_links": [(REPO_URL, "GitHub"), ("suche.html", "Suche"), ("impressum.html", "Impressum"), ("datenschutz.html", "Datenschutz")],
            "foot_nav": "Rechtliches und Service",
            "prefix_note": "",
            "docs_lead": "Aufbereitete Fassungen der Projektdokumente von PROJEKT.",
            "docs_desc": "Konzepte und Betrieb von PROJEKT.",
            "docs_index_s": "Übersicht aller Konzepte und Betriebsthemen",
            "pages": "Seiten",
            "search_label": "Suchbegriff", "search_btn": "Suchen", "search_desc": "Volltextsuche",
            "search_noscript": 'Die Suche benötigt JavaScript. Alternativ: <a href="doku/index.html">Dokumentationsübersicht</a>.',
            "nf_title": "Seite nicht gefunden",
        },
    },
    "en": {
        "dir": "en/",
        "docs": "docs",
        "search": "search.html",
        "index_json": "search-index.json",
        "nav": [
            ("index.html", "Projects"),
            ("legal-notice.html", "Legal notice"),
        ],
        "groups": [("konzept", "Concepts"), ("betrieb", "Operations")],
        "t": {
            "skip": "Skip to content", "menu": "Menu", "mainnav": "Main navigation",
            "search": "Search", "search_ph": "Search …", "home_label": "Home",
            "toc_label": "Contents of this page", "toc_title": "On this page",
            "anchor": "Link to this section", "crumbs": "Breadcrumb", "start": "Home",
            "docs": "Docs", "pager": "More pages", "source": "Adapted from",
            "switch": "Deutsch", "switch_short": "DE", "switch_label": "Deutsche Fassung dieser Seite",
            "tagline": "Software for the home and your own infrastructure – self-hosted, in the browser, with local AI.",
            "og_title": "mupf-dev – development portfolio",
            "foot_license": 'Texts under <a href="https://creativecommons.org/licenses/by/4.0/deed.en" rel="license noopener">CC BY 4.0</a>; see each project page for its license. No cookies, no tracking.',
            "foot_links": [(REPO_URL, "GitHub"), ("search.html", "Search"), ("legal-notice.html", "Legal notice"), ("privacy.html", "Privacy policy")],
            "foot_nav": "Legal and service",
            "prefix_note": "",
            "docs_lead": "Public editions of the PROJEKT project documents.",
            "docs_desc": "Concepts and operations of PROJEKT.",
            "docs_index_s": "Overview of all concepts and operations topics",
            "pages": "Pages",
            "search_label": "Search term", "search_btn": "Search", "search_desc": "Full-text search",
            "search_noscript": 'Search needs JavaScript. Alternatively, browse the <a href="docs/index.html">documentation overview</a>.',
            "nf_title": "Page not found",
        },
    },
}

# Logo (Inline-SVG, 32×32): Klassen logo-bg (Akzentfläche), logo-cloud (Kontur), logo-wire (Linien), logo-dots (Punkte)
LOGO_SVG = (
    '<svg class="logo" viewBox="0 0 32 32" width="28" height="28" aria-hidden="true" focusable="false">'
    '<rect width="32" height="32" rx="6" class="logo-bg"/>'
    '<path d="M12 10l-6 6 6 6M20 10l6 6-6 6" class="logo-wire" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="2.6"/></svg>'
)

# Umbruchstellen der Kopfzeile (px): kompakt, enger, Menü-Schalter – abhängig von der Länge der Navigation.
# Werte so wählen, dass die Kopfzeile bis zur dritten Stelle einzeilig bleibt (im Browser schmaler ziehen).
NAV_BREAKPOINTS = (900, 800, 700)

sitekit.configure(
    root=ROOT, site_name=SITE_NAME, site_short=SITE_SHORT, base_path=BASE_PATH,
    site_url=SITE_URL, og_image="assets/og.jpg", stage="", portfolio_url="",
    nav_breakpoints=NAV_BREAKPOINTS, langs=LANGS, logo_svg=LOGO_SVG,
)


# ------------------------------------------------------------------ Projektliste aus repos.json
import html as _h
import json as _json
import os as _os

REPOS_JSON = Path(_os.environ.get("REPOS_JSON", ROOT / "repos.json"))

HERO = {
    "de": ("Entwicklungsportfolio", "Software für <span class=\"hl\">Zuhause</span> und die <span class=\"hl\">eigene Infrastruktur</span>.",
           "Hier sammle ich meine Projekte: Web-Oberflächen für Geräte, die ohnehin im Haus stehen, Werkzeuge, mit denen man Räume in 3D plant, "
           "eine eigene Cloud-Plattform, ein KI-Gateway und einen KI-Desktop für private Infrastrukturen – selbst gehostet statt in fremden Clouds.",
           "Projekte", "Alle öffentlichen Projekte, neueste zuerst. Die Liste wird täglich automatisch aus GitHub erzeugt.",
           "Website", "Code", "aktualisiert", "Projekte ansehen", "Alle Repositories auf GitHub", "Noch keine öffentlichen Projekte."),
    "en": ("Development portfolio", "Software for the <span class=\"hl\">home</span> and your <span class=\"hl\">own infrastructure</span>.",
           "A collection of my projects: web interfaces for devices already in your home, tools for planning rooms in 3D, "
           "a cloud platform of your own, an AI gateway and an AI desktop for private infrastructure – self-hosted instead of someone else's cloud.",
           "Projects", "All public projects, most recent first. The list is generated automatically from GitHub every day.",
           "Website", "Code", "updated", "View projects", "All repositories on GitHub", "No public projects yet."),
}


def _cards(repos, lg):
    t = HERO[lg]
    out = []
    for r in repos:
        live = r.get("pages") or r.get("homepage")
        title = _h.escape(r.get("title") or r["name"])
        href = _h.escape(live or r["url"])
        img = (r.get("images") or [None])[0]
        shot = (f'<a class="thumb" href="{href}" tabindex="-1" aria-hidden="true"><img src="{_h.escape(img)}" alt="" decoding="async"></a>'
                if img else f'<a class="thumb none" href="{href}" tabindex="-1" aria-hidden="true">{_h.escape((r.get("title") or r["name"])[:1].upper())}</a>')
        meta = []
        if live:
            meta.append(f'<a href="{_h.escape(live)}">{t[5]}</a>')
        meta.append(f'<a href="{_h.escape(r["url"])}">{t[6]}</a>')
        if r.get("language"):
            meta.append(f'<span>{_h.escape(r["language"])}</span>')
        if r.get("updated"):
            meta.append(f'<span>{t[7]} {r["updated"][:10]}</span>')
        desc = f'<p class="desc">{_h.escape(r["description"])}</p>' if r.get("description") else ""
        out.append(f'<li>{shot}<div class="body"><h3><a href="{href}">{title}</a></h3>{desc}<p class="meta">{"".join(meta)}</p></div></li>')
    return "\n".join(out)


def write_index_pages():
    data = _json.loads(REPOS_JSON.read_text(encoding="utf-8")) if REPOS_JSON.exists() else {"repos": []}
    repos = [r for r in data["repos"] if not r.get("archived")]
    for lg, folder in (("de", ROOT / "content" / "seiten"), ("en", ROOT / "content" / "en" / "seiten")):
        t = HERO[lg]
        cards = _cards(repos, lg) or f"<li>{t[10]}</li>"
        head = ("---\ntitle: " + ("Projekte" if lg == "de" else "Projects") + "\nsummary: " + _h.escape(LANGS[lg]["t"]["tagline"])
                + "\nhero: ja\n" + ("" if lg == "de" else "de: index\n") + "---\n")
        body = f"""::: html
<section class="hero" aria-labelledby="hero-titel">
  <div class="wrap hero-grid single">
    <div>
    <p class="eyebrow">{t[0]}</p>
    <h1 id="hero-titel">{t[1]}</h1>
    <p class="lead">{t[2]}</p>
    <div class="buttons">
      <a class="btn primary" href="#projekte">{t[8]}</a>
      <a class="btn" href="{REPO_URL}">{t[9]}</a>
    </div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="projekte">
  <div class="wrap">
    <div class="section-head">
      <h2 id="projekte">{t[3]}</h2>
      <p>{t[4]}</p>
    </div>
    <ul class="projects">
{cards}
    </ul>
  </div>
</section>
:::
"""
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.md").write_text(head + body, encoding="utf-8")


def write_sitemap(out: Path):
    data = _json.loads(REPOS_JSON.read_text(encoding="utf-8")) if REPOS_JSON.exists() else {"repos": [], "generated": "1970-01-01"}
    day = data.get("generated", "")[:10]
    urls = [SITE_URL, SITE_URL + "en/index.html"] + [r["pages"] for r in data["repos"] if r.get("pages")]
    (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{_h.escape(u)}</loc><lastmod>{day}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8")

if __name__ == "__main__":
    write_index_pages()
    rc = sitekit.run()
    if rc == 0:
        out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else ROOT / "docs"
        write_sitemap(out)
        if REPOS_JSON.exists():
            (out / "repos.json").write_bytes(REPOS_JSON.read_bytes())
    sys.exit(rc)

#!/usr/bin/env python3
"""Build the search-targeted gift guides and the SEO extras around them.

Reads data/products.json (written by write_products.py). It:
  * writes guides/<slug>.html as static HTML for every guide that has a "seo" block,
    so the product list, FAQ and structured data are in the page source for crawlers;
  * adds canonical, Open Graph, ItemList JSON-LD, a disclosure line and related-guide links to the
    older JS-rendered guides (between <!-- seo:... --> markers, safe to re-run);
  * writes sitemap.xml.
Run after write_products.py:  python3 scripts/write_products.py && python3 scripts/build_guides.py
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://www.thegateofnyandor.com"
BASE = SITE + "/gifts"
OG_IMAGE = SITE + "/assets/og-gate.jpg"
UPDATED_ISO = "2026-12-04"
UPDATED_HUMAN = "December 4, 2026"
HOME_UPDATED_ISO = "2026-12-07"  # index.html gained the Valentine's guide link


def human_date(iso: str) -> str:
    import datetime
    d = datetime.date.fromisoformat(iso)
    return f"{d.strftime('%B')} {d.day}, {d.year}"
DISCLOSURE = ("As an Amazon Associate I earn from qualifying purchases. If you buy through a link on this page, "
              "Page &amp; Quest may earn a small commission at no extra cost to you.")

BANDS = {"under15": "Under $15", "under25": "Under $25", "under50": "Under $50", "under100": "Under $100", "over100": "Over $100"}
CATS = {"books": "Books", "boxed-sets": "Boxed sets", "e-readers": "E-readers", "book-lights": "Book lights", "bookends": "Bookends",
        "maps": "Maps & art", "dice": "Dice & D&D", "merch": "Merch", "reading-gear": "Reading gear"}

e = html.escape


def tag() -> str:
    for line in (ROOT / "js/config.js").read_text().splitlines():
        if "AMAZON_TAG" in line and "=" in line:
            return line.split("=", 1)[1].strip().strip(";").strip().strip('"').strip("'")
    return "pageandquest-20"


TAG = tag()


def amazon(asin: str) -> str:
    return f"https://www.amazon.com/dp/{quote(asin)}?tag={quote(TAG)}"


NAV = """<header>
  <div class="wrap nav">
    <a class="logo" href="index.html">Page &amp; <span>Quest</span></a>
    <nav>
      <ul>
        <li><a href="index.html#catalog">All gifts</a></li>
        <li><a href="guides/under-25.html">Under $25</a></li>
        <li><a href="guides/lotr.html">LotR gifts</a></li>
        <li><a href="about.html">About</a></li>
        <li><a href="rss.xml">RSS</a></li>
      </ul>
    </nav>
  </div>
</header>"""

FOOTER = """<footer>
  <div class="wrap">
    <a class="logo" href="index.html">Page &amp; <span>Quest</span></a>
    <p>Curated gifts for fantasy readers. We check that each product exists on Amazon before it goes on this list. We do not invent prices or ratings.</p>
    <p><a href="about.html">About &amp; disclosure</a> · <a href="rss.xml">RSS feed for Pinterest</a></p>
    <p class="legal">As an Amazon Associate I earn from qualifying purchases. Page &amp; Quest is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com. Prices and availability change; Amazon shows the current price.</p>
  </div>
</footer>"""

FONTS = """  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@700&family=Cinzel:wght@500;600;700&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">"""


def jsonld(obj) -> str:
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + "</script>"


def item_list(guide, by_id, canon):
    return {"@type": "ItemList", "name": guide["title"], "numberOfItems": len(guide["products"]),
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": by_id[pid]["title"],
                                 "url": f"{canon}#pick-{pid}", "image": by_id[pid]["image"]}
                                for i, pid in enumerate(guide["products"])]}


def og_block(title, desc, url, kind="article"):
    return "\n".join([
        f'  <link rel="canonical" href="{e(url)}">',
        '  <meta name="robots" content="index, follow, max-image-preview:large">',
        '  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">',
        '  <meta property="og:site_name" content="Page &amp; Quest">',
        f'  <meta property="og:type" content="{kind}">',
        f'  <meta property="og:title" content="{e(title)}">',
        f'  <meta property="og:description" content="{e(desc)}">',
        f'  <meta property="og:url" content="{e(url)}">',
        f'  <meta property="og:image" content="{OG_IMAGE}">',
        '  <meta property="og:image:alt" content="The Gate of Nyandor, a fantasy world with an all-cat cast">',
        '  <meta name="twitter:card" content="summary_large_image">',
        f'  <meta name="twitter:title" content="{e(title)}">',
        f'  <meta name="twitter:description" content="{e(desc)}">',
        f'  <meta name="twitter:image" content="{OG_IMAGE}">',
    ])


def card(p, why):
    badge = '<span class="badge">Featured · The Gate of Nyandor</span>' if p.get("authorFeatured") else ""
    link = amazon(p["asin"])
    return (
        f'<article class="card{" card-featured" if p.get("authorFeatured") else ""}" id="pick-{e(p["id"])}">\n'
        f'  <a class="card-media" href="{e(link)}" rel="sponsored nofollow noopener" target="_blank">'
        f'<img src="{e(p["image"])}" alt="{e(p["title"])}" loading="lazy" decoding="async" width="400" height="400"></a>\n'
        f'  <div class="card-body">\n    {badge}\n'
        f'    <p class="meta">{e(CATS.get(p["category"], p["category"]))} · {e(BANDS.get(p["priceBand"], ""))}</p>\n'
        f'    <h3>{e(p["title"])}</h3>\n    <p>{e(why)}</p>\n'
        f'    <a class="btn" href="{e(link)}" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon</a>\n'
        f'  </div>\n</article>')


def related_html(slugs, guides_by_slug):
    items = "\n".join(f'      <li><a href="guides/{s}.html">{e(guides_by_slug[s]["title"])}</a></li>' for s in slugs if s in guides_by_slug)
    return ('<section class="related">\n    <div class="wrap">\n      <h2>More gift guides</h2>\n      <ul class="related-list">\n'
            + items + '\n      </ul>\n      <p><a href="index.html#catalog">Browse all hand-checked gifts</a></p>\n    </div>\n  </section>')


def build_new(guide, by_id, guides_by_slug):
    seo = guide["seo"]
    slug = guide["slug"]
    canon = f"{BASE}/guides/{slug}.html"
    picks = seo["picks"]
    faq = seo["faq"]
    graph = [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Page & Quest", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": guide["title"], "item": canon}]},
        {"@type": "WebPage", "@id": canon, "url": canon, "name": seo["seoTitle"], "description": seo["metaDescription"],
         "inLanguage": "en-US", "dateModified": guide.get("updated", UPDATED_ISO), "isPartOf": {"@type": "WebSite", "name": "Page & Quest", "url": BASE + "/"}},
        item_list(guide, by_id, canon),
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q["q"], "acceptedAnswer": {"@type": "Answer", "text": q["a"]}} for q in faq]},
    ]
    ld = jsonld({"@context": "https://schema.org", "@graph": graph})
    cards = "\n".join(card(by_id[p["id"]], p["why"]) for p in picks)
    intro = "\n      ".join(f"<p>{e(t)}</p>" for t in seo["intro"])
    faq_html = "\n".join(f'      <div class="faq-item">\n        <h3>{e(q["q"])}</h3>\n        <p>{e(q["a"])}</p>\n      </div>' for q in faq)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <base href="/gifts/">
  <title>{e(seo["seoTitle"])}</title>
  <meta name="description" content="{e(seo["metaDescription"])}">
{og_block(seo["seoTitle"], seo["metaDescription"], canon)}
{FONTS}
  <link rel="alternate" type="application/rss+xml" title="Page &amp; Quest gift guides" href="rss.xml">
  {ld}
  <!-- visitor counter (XKey), gifts pages only -->
  <script defer data-site="8IEpiZjHQJ" src="https://xkey.co.uk/a.js"></script>
</head>
<body data-page="guide-static" data-guide="{e(slug)}" data-base="">
{NAV}
<main>
  <section>
    <div class="wrap guide-intro">
      <p class="breadcrumb"><a href="index.html">Page &amp; Quest</a> › Gift guide</p>
      <h1>{e(guide["title"])}</h1>
      <p class="updated">Updated {human_date(guide.get("updated", UPDATED_ISO)) if guide.get("updated") else UPDATED_HUMAN} · {len(picks)} picks</p>
      <p class="disclosure"><strong>Disclosure:</strong> {DISCLOSURE}</p>
      {intro}
    </div>
    <div class="wrap">
      <h2>Our picks</h2>
      <div class="grid" id="product-grid">
{cards}
      </div>
    </div>
  </section>
  <section class="faq">
    <div class="wrap guide-intro">
      <h2>Questions people ask</h2>
{faq_html}
    </div>
  </section>
  {related_html(seo["related"], guides_by_slug)}
</main>
{FOOTER}
</body>
</html>
"""


def patch_old(guide, by_id, guides_by_slug, related):
    path = ROOT / "guides" / f"{guide['slug']}.html"
    text = path.read_text()
    canon = f"{BASE}/guides/{guide['slug']}.html"
    desc = re.search(r'<meta name="description" content="([^"]*)"', text).group(1)
    title = re.search(r"<title>(.*?)</title>", text).group(1)
    graph = [{"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Page & Quest", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": guide["title"], "item": canon}]},
             item_list(guide, by_id, canon)]
    head = ("<!-- seo:head -->\n" + og_block(html.unescape(title), html.unescape(desc), canon) + "\n  "
            + jsonld({"@context": "https://schema.org", "@graph": graph}) + "\n  <!-- /seo:head -->")
    text = re.sub(r"\s*<!-- seo:head -->.*?<!-- /seo:head -->", "", text, flags=re.S)
    text = text.replace("</head>", "  " + head + "\n</head>", 1)
    disc = f'<!-- seo:disclosure -->\n      <p class="disclosure"><strong>Disclosure:</strong> {DISCLOSURE}</p>\n      <!-- /seo:disclosure -->\n      '
    text = re.sub(r"<!-- seo:disclosure -->.*?<!-- /seo:disclosure -->\s*", "", text, flags=re.S)
    text = text.replace('<p id="result-count"></p>', disc + '<p id="result-count"></p>', 1)
    rel = "<!-- seo:related -->\n  " + related_html(related, guides_by_slug) + "\n  <!-- /seo:related -->\n"
    text = re.sub(r"\s*<!-- seo:related -->.*?<!-- /seo:related -->\n?", "\n", text, flags=re.S)
    text = text.replace("</main>", rel + "</main>", 1)
    path.write_text(text)


def sitemap(guides):
    urls = [(BASE + "/", "1.0", HOME_UPDATED_ISO), (BASE + "/about.html", "0.3", UPDATED_ISO)] + [(f"{BASE}/guides/{g['slug']}.html", "0.9" if g.get("seo") else "0.7", g.get("updated", UPDATED_ISO)) for g in guides]
    body = "\n".join(f"  <url><loc>{u}</loc><lastmod>{lm}</lastmod><priority>{p}</priority></url>" for u, p, lm in urls)
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "\n</urlset>\n")


def main():
    data = json.loads((ROOT / "data/products.json").read_text())
    by_id = {p["id"]: p for p in data["products"]}
    guides = data["guides"]
    gbs = {g["slug"]: g for g in guides}
    old_related = {
        "lotr": ["superfan", "fantasy-gifts-for-men", "gifts-for-fantasy-book-lovers", "under-25", "new-readers", "teens", "gifts-for-dnd-players", "stocking-stuffers-for-fantasy-readers"],
        "under-25": ["stocking-stuffers-for-fantasy-readers", "gifts-for-dnd-players", "new-readers", "teens", "lotr", "superfan", "fantasy-gifts-for-men", "gifts-for-fantasy-book-lovers"],
        "teens": ["gifts-for-dnd-players", "stocking-stuffers-for-fantasy-readers", "new-readers", "under-25", "lotr", "superfan", "gifts-for-fantasy-book-lovers", "fantasy-gifts-for-men"],
        "new-readers": ["gifts-for-fantasy-book-lovers", "stocking-stuffers-for-fantasy-readers", "teens", "under-25", "lotr", "superfan", "fantasy-gifts-for-men", "gifts-for-dnd-players"],
        "superfan": ["fantasy-gifts-for-men", "valentines-gifts-for-fantasy-readers", "gifts-for-fantasy-book-lovers", "lotr", "gifts-for-dnd-players", "stocking-stuffers-for-fantasy-readers", "under-25", "new-readers", "teens"],
    }
    for g in guides:
        for pid in g["products"]:
            assert pid in by_id, (g["slug"], pid)
        if g.get("seo"):
            for r in g["seo"]["related"]:
                assert r in gbs, r
            (ROOT / "guides" / f"{g['slug']}.html").write_text(build_new(g, by_id, gbs))
            print("wrote", g["slug"])
        else:
            patch_old(g, by_id, gbs, old_related[g["slug"]])
            print("patched", g["slug"])
    sitemap(guides)
    print("wrote sitemap.xml with", len(guides) + 2, "urls")


if __name__ == "__main__":
    main()

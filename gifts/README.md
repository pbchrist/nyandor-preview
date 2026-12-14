# Page & Quest

A static Amazon-affiliate gift finder for fantasy readers. Plain HTML, CSS, and JS, plus `data/products.json`.

This folder is a local draft. It has not been deployed, and no accounts were created.

## Run it locally

```bash
cd /workspace/giftsite
python3 -m http.server 8080
```

Then open http://127.0.0.1:8080/

## What is already done

- 68 products, each with a verified Amazon ASIN and URL (37 checked 2026-12-02, 31 checked on live Amazon pages 2026-12-04)
- Filters for budget, recipient, and category
- Nine gift guides (four static, search-targeted guides with FAQs, plus five older ones)
- Featured picks for *The Gate of Nyandor*
- Amazon Associates disclosure
- `rss.xml` with an image on every item, for a Pinterest RSS tool
- All Amazon links use one tag value from `js/config.js`

Prices are not shown on the cards. Budget bands reflect live Amazon prices from December 2, 2026. Ratings appear only when a live product page was opened (Book One of *The Gate of Nyandor*).

## Live site

Public URL: https://www.thegateofnyandor.com/gifts/

The Amazon Associates tag is `pageandquest-20`, set in `js/config.js`. After changing the tag or `SITE_URL` in `scripts/generate_rss.py`, run `python3 scripts/generate_rss.py`.

Pages is served from the `main` branch root. HTML uses `<base href="/gifts/">` so relative paths work at thegateofnyandor.com/gifts/. Source of truth is `website/gifts/` in `pbchrist/nyandor-dossier` on the `website` branch. It goes live only through `website/publish.sh`.

Do not invent ASINs, prices, or ratings when you add products. If a field cannot be verified, leave it out.

## Holiday guides and SEO build
- `scripts/write_products.py` writes `data/products.json` (it also merges `scripts/holiday_picks.json`, which holds the 31 newer products and the four search-targeted guides with their copy and FAQs).
- `scripts/build_guides.py` writes the four static guide pages, adds SEO tags to the older guides (between `<!-- seo:... -->` markers, safe to re-run) and writes `sitemap.xml`.
- `scripts/generate_rss.py` rebuilds `rss.xml`.
- Order: `write_products.py`, then `build_guides.py`, then `generate_rss.py`. The `scripts/` folder is not published.
- `sitemap.xml` lives at `/gifts/sitemap.xml`. A site-root `robots.txt` that points to it is not part of the publish allowlist.

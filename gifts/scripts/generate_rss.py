#!/usr/bin/env python3
"""Build a Pinterest-ready RSS feed from products.json."""
from __future__ import annotations

import html
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
# Change this when the site has a real public URL.
SITE_URL = "https://www.thegateofnyandor.com/gifts"
TAG_PLACEHOLDER = "pageandquest-20"


def load_tag() -> str:
    text = (ROOT / "js/config.js").read_text()
    for line in text.splitlines():
        if "AMAZON_TAG" in line and "=" in line:
            return line.split("=", 1)[1].strip().strip(";").strip().strip('"').strip("'")
    return TAG_PLACEHOLDER


def amazon_url(asin: str, tag: str) -> str:
    return f"https://www.amazon.com/dp/{quote(asin)}?tag={quote(tag)}"


def cdata(text: str) -> str:
    return "<![CDATA[" + text.replace("]]>", "]]]]><![CDATA[>") + "]]>"


def item_xml(title: str, link: str, desc: str, image: str, pub: str, guid: str, cats: list[str]) -> str:
    cats_xml = "".join(f"    <category>{html.escape(c)}</category>\n" for c in cats if c)
    img = html.escape(image, quote=True)
    lower = image.lower().split("?")[0]
    mime = "image/jpeg"
    if lower.endswith(".png"):
        mime = "image/png"
    elif lower.endswith(".webp"):
        mime = "image/webp"
    elif lower.endswith(".gif"):
        mime = "image/gif"
    return f"""  <item>
    <title>{html.escape(title)}</title>
    <link>{html.escape(link, quote=True)}</link>
    <guid isPermaLink="false">{html.escape(guid)}</guid>
    <pubDate>{pub}</pubDate>
    <description>{cdata(desc)}</description>
    <enclosure url="{img}" type="{mime}" />
    <media:content url="{img}" medium="image" />
    <media:thumbnail url="{img}" />
{cats_xml}  </item>"""


def main() -> None:
    data = json.loads((ROOT / "data/products.json").read_text())
    tag = load_tag()
    products = {p["id"]: p for p in data["products"]}
    now = datetime(2026, 12, 5, 2, 0, tzinfo=timezone.utc)  # 2026-12-04 6:00 PM PT
    pub = now.strftime("%a, %d %b %Y %H:%M:%S +0000")

    def pub_for(entry):
        d = entry.get("updated") or entry.get("added")
        if not d:
            return pub
        return datetime.fromisoformat(d).replace(hour=18, tzinfo=timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")

    items = []
    for g in data["guides"]:
        link = f"{SITE_URL}/guides/{g['slug']}.html"
        # first product image as the guide image
        first = next((products[i] for i in g["products"] if i in products), None)
        image = first["image"] if first else f"{SITE_URL}/css/styles.css"
        desc = f"{g['dek']} See the full guide: {link}"
        items.append(item_xml(g["title"], link, desc, image, pub_for(g), f"guide:{g['slug']}", ["guide", "fantasy gifts"]))

    for p in data["products"]:
        link = amazon_url(p["asin"], tag)
        desc = f"{p['blurb']} Check the current price on Amazon."
        cats = [p["category"], p["priceBand"], *p.get("recipients", [])]
        items.append(item_xml(p["title"], link, desc, p["image"], pub_for(p), f"product:{p['asin']}", cats))

    newest = max([g.get("updated", "") for g in data["guides"]] + [x.get("added", "") for x in data["products"]])
    build_pub = pub_for({"updated": newest}) if newest else pub

    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"
  xmlns:media="http://search.yahoo.com/mrss/"
  xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>Page &amp; Quest · Gifts for fantasy readers</title>
    <link>{SITE_URL}/</link>
    <description>Curated Amazon gift guides for fantasy readers. Prices live on Amazon.</description>
    <language>en-us</language>
    <lastBuildDate>{build_pub}</lastBuildDate>
    <atom:link href="{SITE_URL}/rss.xml" rel="self" type="application/rss+xml"/>
    <image>
      <url>{html.escape(products['furbidden-voyd']['image'], quote=True)}</url>
      <title>Page &amp; Quest</title>
      <link>{SITE_URL}/</link>
    </image>
{chr(10).join(items)}
  </channel>
</rss>
"""
    out = ROOT / "rss.xml"
    out.write_text(xml)
    print(f"Wrote {out} with {len(items)} items (tag={tag}, site={SITE_URL})")


if __name__ == "__main__":
    main()

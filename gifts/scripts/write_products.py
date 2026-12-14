#!/usr/bin/env python3
"""Write products.json from verified Amazon listings (2026-12-02)."""
import json
from pathlib import Path

# Every product was confirmed this turn via Amazon Product Search
# and/or a live Amazon product page / official author site.
# priceBand comes from that live price; the site does not display prices.
# Ratings are included only when a live Amazon page was opened.

products = [
  {
    "id": "furbidden-voyd",
    "title": "The Furbidden Voyd: The Gate of Nyandor, Book One",
    "blurb": "Patrick Christell's all-cat epic: Sory'n fails her Assessment and walks a forbidden path through the Voyd. A strong start for readers who want something new.",
    "asin": "B0G5Z7HNQK",
    "url": "https://www.amazon.com/dp/B0G5Z7HNQK",
    "image": "https://www.thegateofnyandor.com/assets/furbidden-voyd-720.webp",
    "category": "books",
    "priceBand": "under15",
    "recipients": ["adult", "teen", "new-reader", "superfan"],
    "featured": True,
    "authorFeatured": True,
    "rating": 5.0,
    "reviewCount": 9,
    "source": "Live Amazon product page, 2026-12-02. Cover from thegateofnyandor.com."
  },
  {
    "id": "divergent-path",
    "title": "The Divergent Path: The Gate of Nyandor, Book Two",
    "blurb": "The sibling timestream: Sory'n passes the Assessment, then watches another life bleed into this one. Reads on its own; hits harder after Book One.",
    "asin": "B0GDM8QB5H",
    "url": "https://www.amazon.com/dp/B0GDM8QB5H",
    "image": "https://www.thegateofnyandor.com/assets/divergent-path-720.webp",
    "category": "books",
    "priceBand": "under25",
    "recipients": ["adult", "teen", "superfan"],
    "featured": True,
    "authorFeatured": True,
    "source": "Amazon listing confirmed 2026-12-02. Cover from thegateofnyandor.com. Rating left off; live page was blocked on a later fetch."
  },
  {
    "id": "lotr-3-paperback",
    "title": "The Lord of the Rings 3-Book Paperback Box Set",
    "blurb": "The Fellowship, The Two Towers, and The Return of the King in one paperback set from Clarion Books. The classic gift for almost any fantasy reader.",
    "asin": "0358439191",
    "url": "https://www.amazon.com/dp/0358439191",
    "image": "https://m.media-amazon.com/images/I/61cP8-CI40L._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under25",
    "recipients": ["teen", "adult", "new-reader", "superfan"],
    "featured": True
  },
  {
    "id": "hobbit-lotr-boxed",
    "title": "The Hobbit and The Lord of the Rings Boxed Set",
    "blurb": "Four-book paperback set: The Hobbit plus the trilogy, in the familiar William Morrow anniversary edition.",
    "asin": "0547928181",
    "url": "https://www.amazon.com/dp/0547928181",
    "image": "https://m.media-amazon.com/images/I/71Mv51N0XmL._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under50",
    "recipients": ["teen", "adult", "superfan"]
  },
  {
    "id": "hobbit-lotr-pocket",
    "title": "The Hobbit and The Lord of the Rings: Deluxe Pocket Boxed Set",
    "blurb": "A compact four-volume pocket set. Easy to wrap, easy to travel with, still the whole journey.",
    "asin": "0544445783",
    "url": "https://www.amazon.com/dp/0544445783",
    "image": "https://m.media-amazon.com/images/I/61f5qt8LhhL._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under50",
    "recipients": ["teen", "adult"]
  },
  {
    "id": "hobbit-lotr-alan-lee",
    "title": "The Hobbit & The Lord of the Rings Illustrated by Alan Lee Box Set",
    "blurb": "The deluxe illustrated edition with Alan Lee's paintings. A splurge for someone who already owns a reading copy.",
    "asin": "0063451964",
    "url": "https://www.amazon.com/dp/0063451964",
    "image": "https://m.media-amazon.com/images/I/91ec5cgSTkL._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under100",
    "recipients": ["adult", "superfan"]
  },
  {
    "id": "the-hobbit",
    "title": "The Hobbit",
    "blurb": "Tolkien's shorter adventure, and the gentlest way into Middle-earth. A safe first fantasy gift for teens and new readers.",
    "asin": "0395071224",
    "url": "https://www.amazon.com/dp/0395071224",
    "image": "https://m.media-amazon.com/images/I/71mK6W2wMrL._SL1500_.jpg",
    "category": "books",
    "priceBand": "under15",
    "recipients": ["teen", "new-reader", "adult"]
  },
  {
    "id": "asoiaf-5",
    "title": "A Game of Thrones 5-Book Boxed Set (A Song of Ice and Fire)",
    "blurb": "George R. R. Martin's five published novels in one boxed set. For readers who want a long, political epic.",
    "asin": "0345535529",
    "url": "https://www.amazon.com/dp/0345535529",
    "image": "https://m.media-amazon.com/images/I/81T+mTScA8L._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under50",
    "recipients": ["adult", "superfan"]
  },
  {
    "id": "harry-potter-17",
    "title": "Harry Potter Paperback Box Set (Books 1–7)",
    "blurb": "The official Scholastic paperback set of all seven books. Still the default gift for a teen who is just getting started.",
    "asin": "0545162076",
    "url": "https://www.amazon.com/dp/0545162076",
    "image": "https://m.media-amazon.com/images/I/81GJMtnxqDL._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under100",
    "recipients": ["teen", "new-reader"]
  },
  {
    "id": "acotar-5",
    "title": "A Court of Thorns and Roses Paperback Box Set (5 books)",
    "blurb": "Sarah J. Maas's five-book set from Bloomsbury. A frequent request from adult and older-teen romantasy readers.",
    "asin": "1639730192",
    "url": "https://www.amazon.com/dp/1639730192",
    "image": "https://m.media-amazon.com/images/I/814MA2SBd4L._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under50",
    "recipients": ["adult", "teen"]
  },
  {
    "id": "his-dark-materials",
    "title": "His Dark Materials 3-Book Paperback Boxed Set",
    "blurb": "The Golden Compass, The Subtle Knife, and The Amber Spyglass. A sharp, complete trilogy for teens and adults.",
    "asin": "0440419514",
    "url": "https://www.amazon.com/dp/0440419514",
    "image": "https://m.media-amazon.com/images/I/914hf3JUwJL._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under15",
    "recipients": ["teen", "new-reader", "adult"]
  },
  {
    "id": "percy-jackson-5",
    "title": "Percy Jackson and the Olympians 5-Book Paperback Boxed Set",
    "blurb": "Rick Riordan's original five-book cycle, with a poster, from Disney Hyperion. A reliable teen starter set.",
    "asin": "1368098045",
    "url": "https://www.amazon.com/dp/1368098045",
    "image": "https://m.media-amazon.com/images/I/71pW8ShEc7L._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under50",
    "recipients": ["teen", "new-reader"]
  },
  {
    "id": "heroes-of-olympus",
    "title": "The Heroes of Olympus Paperback Boxed Set, 10th Anniversary Edition",
    "blurb": "The five-book sequel cycle to Percy Jackson. A strong next step for a teen who already finished the first series.",
    "asin": "1368053092",
    "url": "https://www.amazon.com/dp/1368053092",
    "image": "https://m.media-amazon.com/images/I/81p6PiiJTxL._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under25",
    "recipients": ["teen"]
  },
  {
    "id": "trials-of-apollo",
    "title": "The Trials of Apollo 5-Book Paperback Boxed Set",
    "blurb": "The complete five-book Apollo cycle. For the teen who has already run through Camp Half-Blood once or twice.",
    "asin": "1368024130",
    "url": "https://www.amazon.com/dp/1368024130",
    "image": "https://m.media-amazon.com/images/I/81IsauutYNL._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under50",
    "recipients": ["teen"]
  },
  {
    "id": "kane-chronicles",
    "title": "The Kane Chronicles Paperback Box Set",
    "blurb": "Riordan's Egyptian trilogy, plus a graphic-novel sampler. A good side path for a Percy Jackson reader.",
    "asin": "1368013619",
    "url": "https://www.amazon.com/dp/1368013619",
    "image": "https://m.media-amazon.com/images/I/91W4zoHBUZL._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under50",
    "recipients": ["teen"]
  },
  {
    "id": "folk-of-the-air",
    "title": "The Folk of the Air Complete Paperback Boxed Set",
    "blurb": "Holly Black's complete trilogy, starting with The Cruel Prince. Sharp, courtly fantasy for older teens and adults.",
    "asin": "0316582085",
    "url": "https://www.amazon.com/dp/0316582085",
    "image": "https://m.media-amazon.com/images/I/818Yv10+etL._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under50",
    "recipients": ["teen", "adult"]
  },
  {
    "id": "wings-of-fire-gn",
    "title": "Wings of Fire Graphic Novels #1–#4 Box Set",
    "blurb": "Four graphic-novel adaptations of Tui T. Sutherland's dragon series. A strong pick for younger teens who like visual stories.",
    "asin": "1338796879",
    "url": "https://www.amazon.com/dp/1338796879",
    "image": "https://m.media-amazon.com/images/I/81DRCBLjapL._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under50",
    "recipients": ["teen", "new-reader"]
  },
  {
    "id": "art-of-lotr",
    "title": "The Art of The Lord of the Rings by J.R.R. Tolkien",
    "blurb": "Tolkien's own illustrations, maps, and sketches, collected in one William Morrow volume. A gift that sits well on a coffee table.",
    "asin": "0544636341",
    "url": "https://www.amazon.com/dp/0544636341",
    "image": "https://m.media-amazon.com/images/I/71ioSFIqR9L._SL1500_.jpg",
    "category": "books",
    "priceBand": "under50",
    "recipients": ["adult", "superfan"]
  },
  {
    "id": "atlas-tolkien",
    "title": "Atlas of Tolkien Deluxe Edition",
    "blurb": "An illustrated guide to the maps of Middle-earth. For the reader who traces journeys with a finger on the page.",
    "asin": "1667207733",
    "url": "https://www.amazon.com/dp/1667207733",
    "image": "https://m.media-amazon.com/images/I/81VsM+6o5eL._SL1500_.jpg",
    "category": "maps",
    "priceBand": "under25",
    "recipients": ["teen", "adult", "superfan"]
  },
  {
    "id": "dictionary-tolkien",
    "title": "A Dictionary of Tolkien Deluxe Edition",
    "blurb": "A compact illustrated reference to people, places, and terms. An inexpensive add-on for a Tolkien fan.",
    "asin": "1667207741",
    "url": "https://www.amazon.com/dp/1667207741",
    "image": "https://m.media-amazon.com/images/I/71KFCcJyFcL._SL1500_.jpg",
    "category": "books",
    "priceBand": "under15",
    "recipients": ["adult", "superfan"]
  },
  {
    "id": "home-box-4",
    "title": "The History of Middle-earth Box Set #4",
    "blurb": "Morgoth’s Ring, The War of the Jewels, The Peoples of Middle-earth, and the Index. Deep-cut reading for a committed Tolkien reader.",
    "asin": "006339085X",
    "url": "https://www.amazon.com/dp/006339085X",
    "image": "https://m.media-amazon.com/images/I/818LtwROArL._SL1500_.jpg",
    "category": "boxed-sets",
    "priceBand": "under100",
    "recipients": ["superfan", "adult"]
  },
  {
    "id": "kindle-32gb",
    "title": "Amazon Kindle 32GB (all-new), 6-inch display",
    "blurb": "The current basic Kindle: thinner aluminum body, 6-inch glare-free screen, no lockscreen ads on this listing. A solid first e-reader.",
    "asin": "B0FZDCHT4J",
    "url": "https://www.amazon.com/dp/B0FZDCHT4J",
    "image": "https://m.media-amazon.com/images/I/51CmCmvn94L._AC_SL1500_.jpg",
    "category": "e-readers",
    "priceBand": "over100",
    "recipients": ["adult", "new-reader", "teen"]
  },
  {
    "id": "kindle-paperwhite",
    "title": "Amazon Kindle Paperwhite 16GB (newest model)",
    "blurb": "The 7-inch waterproof Paperwhite with warm light and weeks of battery. The usual upgrade gift for someone who already reads on a phone.",
    "asin": "B0GHTD6Q5C",
    "url": "https://www.amazon.com/dp/B0GHTD6Q5C",
    "image": "https://m.media-amazon.com/images/I/61mUPskG7WL._AC_SL1500_.jpg",
    "category": "e-readers",
    "priceBand": "over100",
    "recipients": ["adult", "superfan"]
  },
  {
    "id": "kindle-colorsoft",
    "title": "Amazon Kindle Colorsoft 16GB (newest model)",
    "blurb": "A 7-inch color e-reader for comics, graphic novels, and highlighted pages. A splurge for a reader who wants more than black and white.",
    "asin": "B0GHT5P56N",
    "url": "https://www.amazon.com/dp/B0GHT5P56N",
    "image": "https://m.media-amazon.com/images/I/61K75qqgLdL._AC_SL1500_.jpg",
    "category": "e-readers",
    "priceBand": "over100",
    "recipients": ["adult", "superfan"]
  },
  {
    "id": "glocusent-clip-light",
    "title": "Glocusent 12-LED Clip-On Book Light",
    "blurb": "A rechargeable USB-C clip light with multiple colors and brightness levels. A practical, inexpensive gift that almost any reader can use.",
    "asin": "B0GT95FPMV",
    "url": "https://www.amazon.com/dp/B0GT95FPMV",
    "image": "https://m.media-amazon.com/images/I/714gZVLHtfL._AC_SL1500_.jpg",
    "category": "book-lights",
    "priceBand": "under15",
    "recipients": ["adult", "teen", "new-reader"]
  },
  {
    "id": "glocusent-neck-light",
    "title": "Glocusent Book Light & Neck Light",
    "blurb": "A hands-free neck light for reading in bed. Useful when a clip-on light will not stay put on a thick hardcover.",
    "asin": "B0GRVD5JS1",
    "url": "https://www.amazon.com/dp/B0GRVD5JS1",
    "image": "https://m.media-amazon.com/images/I/71ukSFzD1HL._AC_SL1500_.jpg",
    "category": "book-lights",
    "priceBand": "under15",
    "recipients": ["adult", "teen"]
  },
  {
    "id": "lux86-book-light",
    "title": "86lux Rechargeable Book Light",
    "blurb": "A compact clip-on light with three color modes and stepless dimming. Small enough to keep in a bag.",
    "asin": "B0D5D1ZMR8",
    "url": "https://www.amazon.com/dp/B0D5D1ZMR8",
    "image": "https://m.media-amazon.com/images/I/71X25GJypQL._AC_SL1500_.jpg",
    "category": "book-lights",
    "priceBand": "under25",
    "recipients": ["adult", "teen"]
  },
  {
    "id": "vfine-bookends",
    "title": "VFINE Heavy Metal Bookends (1 pair)",
    "blurb": "Simple black steel bookends that actually hold a heavy set upright. Unflashy, and that is the point.",
    "asin": "B08RPB6LRS",
    "url": "https://www.amazon.com/dp/B08RPB6LRS",
    "image": "https://m.media-amazon.com/images/I/51plAiV3niL._AC_SL1500_.jpg",
    "category": "bookends",
    "priceBand": "under15",
    "recipients": ["adult", "new-reader"]
  },
  {
    "id": "maxgear-bookends",
    "title": "MaxGear Heavy-Duty Metal Bookends (2 pairs)",
    "blurb": "Four painted metal bookends for a longer shelf. A practical gift if someone just brought home a boxed set.",
    "asin": "B077ZRMJ83",
    "url": "https://www.amazon.com/dp/B077ZRMJ83",
    "image": "https://m.media-amazon.com/images/I/61qq-kotE3L._AC_SL1500_.jpg",
    "category": "bookends",
    "priceBand": "under15",
    "recipients": ["adult"]
  },
  {
    "id": "acrylic-bookends",
    "title": "Suneerplay Acrylic Bookends (4 pieces)",
    "blurb": "Clear acrylic holders that disappear on a shelf. Good when the books themselves are the decoration.",
    "asin": "B0FVDX6CQF",
    "url": "https://www.amazon.com/dp/B0FVDX6CQF",
    "image": "https://m.media-amazon.com/images/I/51GsuXGqSiL._AC_SL1500_.jpg",
    "category": "bookends",
    "priceBand": "under15",
    "recipients": ["adult"]
  },
  {
    "id": "ciaraq-teal-dice",
    "title": "CiaraQ Translucent Teal 7-Piece Dice Set",
    "blurb": "A complete polyhedral set with a bag, in a clear teal. An easy, inexpensive gift for a D&D night.",
    "asin": "B0CB573YLV",
    "url": "https://www.amazon.com/dp/B0CB573YLV",
    "image": "https://m.media-amazon.com/images/I/91mFzpDEwmL._AC_SL1500_.jpg",
    "category": "dice",
    "priceBand": "under15",
    "recipients": ["teen", "adult", "superfan"]
  },
  {
    "id": "haxtec-metal-dice",
    "title": "Haxtec Blood-Splattered Metal D&D Dice Set",
    "blurb": "Seven antique-finish metal dice with a leather bag. A sturdier, more collectible set than basic plastic.",
    "asin": "B09NY4CJ9X",
    "url": "https://www.amazon.com/dp/B09NY4CJ9X",
    "image": "https://m.media-amazon.com/images/I/71DwV31jAxL._AC_SL1500_.jpg",
    "category": "dice",
    "priceBand": "under25",
    "recipients": ["adult", "superfan", "teen"]
  },
  {
    "id": "ciaraq-182-dice",
    "title": "CiaraQ 182-Piece Polyhedral Dice Bundle (26 sets)",
    "blurb": "Twenty-six complete 7-piece sets. Built for a table that needs a set for every player, or a dungeon master who shares dice.",
    "asin": "B09HH87PKF",
    "url": "https://www.amazon.com/dp/B09HH87PKF",
    "image": "https://m.media-amazon.com/images/I/819OPR7t7RL._AC_SL1500_.jpg",
    "category": "dice",
    "priceBand": "under25",
    "recipients": ["teen", "adult", "superfan"]
  },
  {
    "id": "heroes-feast",
    "title": "Heroes' Feast Legends of the Table (Official D&D Cookbook)",
    "blurb": "An official Dungeons & Dragons cookbook from Ten Speed Press. For the friend who already has more dice than shelf space.",
    "asin": "0593838270",
    "url": "https://www.amazon.com/dp/0593838270",
    "image": "https://m.media-amazon.com/images/I/81LB+afnkfL._SL1500_.jpg",
    "category": "merch",
    "priceBand": "under25",
    "recipients": ["adult", "superfan"]
  },
  {
    "id": "lotr-pint-glass",
    "title": "Officially Licensed Map of Middle-earth Pint Glass",
    "blurb": "A 16-ounce pint glass laser-engraved with a map of Middle-earth, licensed by Middle-earth Enterprises.",
    "asin": "B0GVW496X2",
    "url": "https://www.amazon.com/dp/B0GVW496X2",
    "image": "https://m.media-amazon.com/images/I/61F4c2pFwRL._AC_SL1500_.jpg",
    "category": "merch",
    "priceBand": "under50",
    "recipients": ["adult", "superfan"]
  },
  {
    "id": "vyrana-dragon-bookmarks",
    "title": "VYRANA Fantasy Dragon Metal Bookmarks (set of 4)",
    "blurb": "Four elemental dragon designs in metal. A small, wrap-ready gift for a fantasy reader.",
    "asin": "B0FSZCHDT8",
    "url": "https://www.amazon.com/dp/B0FSZCHDT8",
    "image": "https://m.media-amazon.com/images/I/81Z1VRyBGML._AC_SL1500_.jpg",
    "category": "merch",
    "priceBand": "under15",
    "recipients": ["teen", "adult"]
  },
  {
    "id": "dragon-sword-bookmark",
    "title": "Dragon Sword Tassel Bookmark",
    "blurb": "A metal sword-and-dragon bookmark with a chain tassel. Decorative, and it stays put in a hardcover.",
    "asin": "B0FB457NGL",
    "url": "https://www.amazon.com/dp/B0FB457NGL",
    "image": "https://m.media-amazon.com/images/I/61aqVAmL6XL._AC_SL1500_.jpg",
    "category": "merch",
    "priceBand": "under15",
    "recipients": ["teen", "adult"]
  },
]

for p in products:
    p.setdefault("featured", False)
    p.setdefault("authorFeatured", False)
    p["verified"] = True

guides = [
  {
    "slug": "lotr",
    "title": "Gifts for someone who loved Lord of the Rings",
    "dek": "Start with a set they can reread, then add a map, a licensed glass, or the illustrated edition if they already own a paperback.",
    "products": [
      "lotr-3-paperback", "hobbit-lotr-boxed", "the-hobbit", "hobbit-lotr-alan-lee",
      "art-of-lotr", "atlas-tolkien", "dictionary-tolkien", "lotr-pint-glass",
      "home-box-4", "hobbit-lotr-pocket"
    ]
  },
  {
    "slug": "under-25",
    "title": "Under $25 fantasy gifts",
    "dek": "Small, useful, or a complete book they can start tonight. Bands are based on Amazon prices checked on December 2, 2026; always confirm the live price.",
    "products": [
      "furbidden-voyd", "divergent-path", "the-hobbit", "lotr-3-paperback",
      "his-dark-materials", "heroes-of-olympus", "dictionary-tolkien",
      "atlas-tolkien", "glocusent-clip-light", "glocusent-neck-light",
      "lux86-book-light", "vfine-bookends", "maxgear-bookends", "acrylic-bookends",
      "ciaraq-teal-dice", "haxtec-metal-dice", "ciaraq-182-dice",
      "vyrana-dragon-bookmarks", "dragon-sword-bookmark", "heroes-feast"
    ]
  },
  {
    "slug": "teens",
    "title": "Fantasy gifts for teens",
    "dek": "Complete series they can finish, plus a few accessories that do not feel like homework.",
    "products": [
      "harry-potter-17", "percy-jackson-5", "heroes-of-olympus", "trials-of-apollo",
      "kane-chronicles", "his-dark-materials", "the-hobbit", "lotr-3-paperback",
      "wings-of-fire-gn", "folk-of-the-air", "ciaraq-teal-dice",
      "vyrana-dragon-bookmarks", "glocusent-clip-light", "furbidden-voyd"
    ]
  },
  {
    "slug": "new-readers",
    "title": "Gifts for a new fantasy reader",
    "dek": "Shorter doors into the genre, complete trilogies, and a light or bookend if they are just building a shelf.",
    "products": [
      "the-hobbit", "his-dark-materials", "furbidden-voyd", "lotr-3-paperback",
      "percy-jackson-5", "harry-potter-17", "wings-of-fire-gn",
      "glocusent-clip-light", "vfine-bookends", "kindle-32gb"
    ]
  },
  {
    "slug": "superfan",
    "title": "Gifts for the fantasy superfan",
    "dek": "Deluxe editions, reference shelves, a better e-reader, and a few objects that are not another paperback they already own.",
    "products": [
      "hobbit-lotr-alan-lee", "art-of-lotr", "home-box-4", "atlas-tolkien",
      "asoiaf-5", "kindle-paperwhite", "kindle-colorsoft", "lotr-pint-glass",
      "haxtec-metal-dice", "heroes-feast", "divergent-path", "furbidden-voyd"
    ]
  },
]

data = {
  "generated": "2026-12-02",
  "timezone": "America/Los_Angeles",
  "amazonTagConfig": "js/config.js",
  "note": "All ASINs and URLs were verified on 2026-12-02 from Amazon product search or a live Amazon page. Prices are not shown on the site because they change; priceBand reflects the live price that day. Ratings are included only when a live product page was opened.",
  "products": products,
  "guides": guides,
}

# Holiday guides: extra products and four search-targeted guides live in holiday_picks.json.
HERE = Path(__file__).resolve().parent
holiday = json.loads((HERE / "holiday_picks.json").read_text())
products += holiday["products"]
for g in holiday["guides"]:
    ids = [pid for pid, _why in g["picks"]]
    guides.append({"slug": g["slug"], "title": g["title"], "dek": g["dek"], "products": ids, **({"updated": g["updated"]} if g.get("updated") else {}), "seo": {
        "keyword": g["keyword"], "seoTitle": g["seoTitle"], "metaDescription": g["metaDescription"],
        "intro": g["intro"], "picks": [{"id": pid, "why": why} for pid, why in g["picks"]],
        "faq": [{"q": q, "a": a} for q, a in g["faq"]], "related": g["related"]}})
data["products"] = products
data["guides"] = guides
data["generated"] = "2026-12-04"
data["note"] = data["note"] + " Products added 2026-12-04 were each confirmed on a live Amazon product page (title, image, availability). Ratings and review counts are not shown, and the site shows no prices."

out = HERE.parent / "data" / "products.json"
out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
print(f"Wrote {len(products)} products and {len(guides)} guides to {out}")
print("IDs:", ", ".join(p["id"] for p in products))

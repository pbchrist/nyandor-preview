(function () {
  const TAG = window.AMAZON_TAG || "pageandquest-20";
  const base = document.body.getAttribute("data-base") || "";
  const page = document.body.getAttribute("data-page") || "home";
  const guideSlug = document.body.getAttribute("data-guide") || "";

  const BANDS = [
    { id: "under15", label: "Under $15", hint: "Stocking stuffers" },
    { id: "under25", label: "Under $25", hint: "The sweet spot" },
    { id: "under50", label: "Under $50", hint: "Boxed sets & bigger gifts" },
    { id: "under100", label: "Under $100", hint: "Complete series" },
    { id: "over100", label: "Over $100", hint: "E-readers & splurges" }
  ];
  const CATS = [
    { id: "books", label: "Books" },
    { id: "boxed-sets", label: "Boxed sets" },
    { id: "e-readers", label: "E-readers" },
    { id: "book-lights", label: "Book lights" },
    { id: "bookends", label: "Bookends" },
    { id: "maps", label: "Maps & art" },
    { id: "dice", label: "Dice & D&D" },
    { id: "reading-gear", label: "Reading gear" },
    { id: "merch", label: "Merch" }
  ];
  const RECS = [
    { id: "teen", label: "Teen" },
    { id: "adult", label: "Adult" },
    { id: "superfan", label: "Superfan" },
    { id: "new-reader", label: "New reader" }
  ];
  const BAND_RANK = { under15: 1, under25: 2, under50: 3, under100: 4, over100: 5 };

  function amazonUrl(asin) {
    return "https://www.amazon.com/dp/" + encodeURIComponent(asin) + "?tag=" + encodeURIComponent(TAG);
  }

  function bandLabel(id) {
    const b = BANDS.find((x) => x.id === id);
    return b ? b.label : "";
  }

  function catLabel(id) {
    const c = CATS.find((x) => x.id === id);
    return c ? c.label : id;
  }

  function escapeHtml(s) {
    return String(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function card(p, opts) {
    opts = opts || {};
    const rating = p.rating && p.reviewCount
      ? '<p class="rating">' + escapeHtml(p.rating.toFixed(1)) + " from " + p.reviewCount + " Amazon reviews</p>"
      : "";
    const badge = p.authorFeatured
      ? '<span class="badge">Featured · The Gate of Nyandor</span>'
      : "";
    return (
      '<article class="card' + (p.authorFeatured ? " card-featured" : "") + '">' +
        '<a class="card-media" href="' + amazonUrl(p.asin) + '" rel="sponsored nofollow noopener" target="_blank">' +
          '<img src="' + escapeHtml(p.image) + '" alt="' + escapeHtml(p.title) + '" loading="lazy" width="400" height="400">' +
        "</a>" +
        '<div class="card-body">' +
          badge +
          '<p class="meta">' + escapeHtml(catLabel(p.category)) + " · " + escapeHtml(bandLabel(p.priceBand)) + "</p>" +
          "<h3>" + escapeHtml(p.title) + "</h3>" +
          "<p>" + escapeHtml(p.blurb) + "</p>" +
          rating +
          '<a class="btn" href="' + amazonUrl(p.asin) + '" rel="sponsored nofollow noopener" target="_blank">Check price on Amazon</a>' +
        "</div>" +
      "</article>"
    );
  }

  function params() {
    const q = new URLSearchParams(location.search);
    return {
      band: q.get("band") || "",
      category: q.get("category") || "",
      recipient: q.get("recipient") || "",
      q: q.get("q") || ""
    };
  }

  function setParam(key, value) {
    const q = new URLSearchParams(location.search);
    if (value) q.set(key, value);
    else q.delete(key);
    const s = q.toString();
    history.replaceState(null, "", location.pathname + (s ? "?" + s : "") + location.hash);
  }

  function matches(p, f) {
    if (f.band) {
      if (f.band === "under15" && BAND_RANK[p.priceBand] > 1) return false;
      if (f.band === "under25" && BAND_RANK[p.priceBand] > 2) return false;
      if (f.band === "under50" && BAND_RANK[p.priceBand] > 3) return false;
      if (f.band === "under100" && BAND_RANK[p.priceBand] > 4) return false;
      if (f.band === "over100" && p.priceBand !== "over100") return false;
    }
    if (f.category && p.category !== f.category) return false;
    if (f.recipient && !(p.recipients || []).includes(f.recipient)) return false;
    if (f.q && f.q.trim().length >= 2) {
      const hay = (p.title + " " + p.blurb + " " + p.asin).toLowerCase();
      if (!hay.includes(f.q.trim().toLowerCase())) return false;
    }
    return true;
  }

  function byId(data, id) {
    return data.products.find((p) => p.id === id);
  }

  function renderChips(el, items, key, current, allLabel) {
    if (!el) return;
    const bits = ['<button type="button" class="chip' + (!current ? " on" : "") + '" data-key="' + key + '" data-value="">' + allLabel + "</button>"];
    items.forEach(function (it) {
      bits.push(
        '<button type="button" class="chip' + (current === it.id ? " on" : "") + '" data-key="' + key + '" data-value="' + it.id + '">' +
          escapeHtml(it.label) +
        "</button>"
      );
    });
    el.innerHTML = bits.join("");
  }

  function fillCounts(data) {
    BANDS.forEach(function (b) {
      const n = data.products.filter(function (p) {
        return matches(p, { band: b.id, category: "", recipient: "", q: "" });
      }).length;
      const el = document.querySelector('[data-count="' + b.id + '"]');
      if (el) el.textContent = n + (n === 1 ? " gift" : " gifts");
    });
    const total = document.querySelector("[data-total]");
    if (total) total.textContent = String(data.products.length);
  }

  function render(data) {
    const f = params();
    fillCounts(data);

    const search = document.getElementById("search");
    if (search && f.q) search.value = f.q;

    renderChips(document.getElementById("band-chips"), BANDS, "band", f.band, "Any budget");
    renderChips(document.getElementById("cat-chips"), CATS, "category", f.category, "All categories");
    renderChips(document.getElementById("rec-chips"), RECS, "recipient", f.recipient, "Anyone");

    if (page === "home") {
      const featured = data.products.filter(function (p) { return p.authorFeatured; });
      const featEl = document.getElementById("featured-grid");
      if (featEl) featEl.innerHTML = featured.map(function (p) { return card(p); }).join("");

      const picks = data.products.filter(function (p) { return p.featured && !p.authorFeatured; });
      // mix in a few more standouts if needed
      const extra = data.products.filter(function (p) {
        return !p.featured && !p.authorFeatured && ["his-dark-materials", "percy-jackson-5", "glocusent-clip-light", "kindle-paperwhite"].includes(p.id);
      });
      const pickEl = document.getElementById("picks-grid");
      if (pickEl) pickEl.innerHTML = picks.concat(extra).map(function (p) { return card(p); }).join("");
    }

    if (page === "guide") {
      const guide = data.guides.find(function (g) { return g.slug === guideSlug; });
      if (guide) {
        const items = guide.products.map(function (id) { return byId(data, id); }).filter(Boolean);
        const grid = document.getElementById("product-grid");
        const count = document.getElementById("result-count");
        if (grid) grid.innerHTML = items.map(function (p) { return card(p); }).join("");
        if (count) count.textContent = items.length + (items.length === 1 ? " gift" : " gifts");
      }
      return;
    }

    const listPage = page === "home" || page === "catalog";
    if (listPage) {
      const items = data.products.filter(function (p) { return matches(p, f); });
      const grid = document.getElementById("product-grid");
      const count = document.getElementById("result-count");
      const empty = document.getElementById("empty");
      if (grid) grid.innerHTML = items.map(function (p) { return card(p); }).join("");
      if (count) count.textContent = items.length + (items.length === 1 ? " gift" : " gifts");
      if (empty) empty.hidden = items.length > 0;
    }
  }

  function bind(data) {
    document.body.addEventListener("click", function (e) {
      const chip = e.target.closest(".chip, .budget");
      if (chip && chip.dataset.key) {
        e.preventDefault();
        setParam(chip.dataset.key, chip.dataset.value);
        render(data);
        const catalog = document.getElementById("catalog");
        if (catalog && page === "home") catalog.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    });
    const search = document.getElementById("search");
    if (search) {
      let t;
      search.addEventListener("input", function () {
        clearTimeout(t);
        t = setTimeout(function () {
          setParam("q", search.value.trim());
          render(data);
        }, 120);
      });
    }
  }

  fetch(base + "data/products.json")
    .then(function (r) {
      if (!r.ok) throw new Error("Could not load products");
      return r.json();
    })
    .then(function (data) {
      bind(data);
      render(data);
    })
    .catch(function (err) {
      const grid = document.getElementById("product-grid") || document.getElementById("picks-grid");
      if (grid) grid.innerHTML = "<p class='empty'>The catalog could not be loaded. Serve this folder over HTTP (not as a file) and try again.</p>";
      console.error(err);
    });
})();


// Subtle living starfield matching thegateofnyandor.com
(function () {
  if (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var cv = document.createElement("canvas");
  cv.id = "pq-sky";
  cv.setAttribute("aria-hidden", "true");
  document.body.insertBefore(cv, document.body.firstChild);
  var ctx = cv.getContext("2d");
  if (!ctx) return;
  var stars = [], w = 0, h = 0, dpr = 1;
  function fit() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    w = cv.width = Math.round(innerWidth * dpr);
    h = cv.height = Math.round(innerHeight * dpr);
    var n = Math.min(180, Math.max(70, Math.round((innerWidth * innerHeight) / 9500)));
    stars = [];
    for (var i = 0; i < n; i++) {
      var z = Math.random();
      stars.push({ x: Math.random() * innerWidth, y: Math.random() * innerHeight, z: z, r: 0.45 + z * 1.15, o: 0.25 + z * 0.55, p: Math.random() * 6.283, tw: 0.0005 + Math.random() * 0.0012, vy: -(0.04 + z * 0.12) });
    }
  }
  function draw(t) {
    requestAnimationFrame(draw);
    if (document.hidden) return;
    ctx.clearRect(0, 0, w, h);
    for (var i = 0; i < stars.length; i++) {
      var s = stars[i];
      s.y += s.vy;
      if (s.y < -4) { s.y = innerHeight + 4; s.x = Math.random() * innerWidth; }
      ctx.globalAlpha = s.o * (0.65 + 0.35 * Math.sin(t * s.tw + s.p));
      ctx.fillStyle = s.z > 0.78 ? "#f6e7c2" : "#dde5ff";
      var rr = s.r * dpr;
      ctx.fillRect(s.x * dpr - rr, s.y * dpr - rr, rr * 2, rr * 2);
    }
    ctx.globalAlpha = 1;
  }
  fit();
  addEventListener("resize", fit);
  requestAnimationFrame(draw);
})();

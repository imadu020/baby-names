/* NameNest — Sibling Matcher (runs 100% in the browser).
   Style matching over the same published data as the name pages:
   origin, style tags, SSA 2020-2025 popularity band, letter count,
   syllables from the published pronunciation, and first letter.
   The scoring mirrors build.py's sib_score/sibling_matches exactly.
   Nothing typed is sent anywhere; there is no account. */
(function () {
  var STYLE_TAGS = ["biblical", "classic", "nature", "virtue", "royal"];
  var STYLE_PHRASE = {
    biblical: "Both biblical names",
    classic: "Both classic, timeless names",
    nature: "Both nature names",
    virtue: "Both virtue names",
    royal: "Both royal names"
  };

  function norm(s) {
    return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  }

  function syllablesOf(pron) {
    var first = (pron || "").split(",")[0];
    var parts = first.split("-").filter(function (p) { return p.trim().length > 0; });
    return Math.max(1, parts.length);
  }

  function rankOf(e, prefer) {
    var r = e.r || {};
    if (prefer && r[prefer]) return [r[prefer], prefer];
    if (r[e.g]) return [r[e.g], e.g];
    var best = null, bg = null;
    for (var g in r) {
      if (best === null || r[g] < best) { best = r[g]; bg = g; }
    }
    return [best, bg];
  }

  function popBand(rank) {
    if (rank === null || rank === undefined) return 4;
    if (rank <= 10) return 0;
    if (rank <= 50) return 1;
    if (rank <= 100) return 2;
    return 3;
  }

  function sibScore(a, c, mode) {
    var score = 0, reasons = [];
    if (c.o === a.o) {
      score += 3;
      reasons.push("Same " + a.o + " origin");
    }
    var at = (a.t || "").split(" "), ct = (c.t || "").split(" ");
    var shared = STYLE_TAGS.filter(function (t) {
      return at.indexOf(t) >= 0 && ct.indexOf(t) >= 0;
    });
    score += 2 * Math.min(shared.length, 2);
    shared.forEach(function (t) { reasons.push(STYLE_PHRASE[t]); });
    var prefer = mode === "sister" ? "F" : mode === "brother" ? "M" : null;
    var ra = rankOf(a, null), rc = rankOf(c, prefer);
    if (ra[0] !== null && rc[0] !== null) {
      var ba = popBand(ra[0]), bc = popBand(rc[0]);
      if (ba === bc) score += 2;
      else if (Math.abs(ba - bc) === 1) score += 1;
      if (ba === bc || Math.abs(ba - bc) === 1) {
        reasons.push("Similar US popularity — " + a.n + " #" + ra[0] + " for " +
          (ra[1] === "M" ? "boys" : "girls") + ", " + c.n + " #" + rc[0] + " for " +
          (rc[1] === "M" ? "boys" : "girls") + " (SSA 2020–2025)");
      }
    } else if (ra[0] === null && rc[0] === null) {
      score += 1;
      reasons.push("Both under the radar — outside the SSA top 200 for 2020–2025");
    }
    var la = a.n.replace(/ /g, "").length, lc = c.n.replace(/ /g, "").length;
    if (la === lc) {
      score += 2;
      reasons.push("Same length — " + la + " letters");
    } else if (Math.abs(la - lc) === 1) {
      score += 1;
      reasons.push("Nearly the same length — " + la + " and " + lc + " letters");
    }
    var sa = syllablesOf(a.p), sc = syllablesOf(c.p);
    if (sa === sc) {
      score += 1;
      reasons.push("Same rhythm — " + sa + (sa === 1 ? " syllable" : " syllables"));
    }
    if (a.s.charAt(0) === c.s.charAt(0)) {
      score += 1;
      reasons.push("Both start with " + a.s.charAt(0).toUpperCase());
    }
    return { score: score, reasons: reasons };
  }

  function siblingMatches(data, anchor, mode, limit) {
    var genders = mode === "sister" ? ["F", "U"] : mode === "brother" ? ["M", "U"] : ["M", "F", "U"];
    var prefer = mode === "sister" ? "F" : mode === "brother" ? "M" : null;
    var avars = {};
    (anchor.v || []).forEach(function (v) { avars[v] = true; });
    var an = norm(anchor.n);
    var out = [];
    data.forEach(function (c) {
      if (c.s === anchor.s) return;
      if (genders.indexOf(c.g) < 0) return;
      if (avars[norm(c.n)]) return;
      if ((c.v || []).indexOf(an) >= 0) return;
      var s = sibScore(anchor, c, mode);
      var rc = rankOf(c, prefer);
      out.push({ e: c, score: s.score, reasons: s.reasons, rank: rc[0] === null ? 9999 : rc[0] });
    });
    out.sort(function (x, y) {
      if (y.score !== x.score) return y.score - x.score;
      if (x.rank !== y.rank) return x.rank - y.rank;
      return norm(x.e.n) < norm(y.e.n) ? -1 : norm(x.e.n) > norm(y.e.n) ? 1 : 0;
    });
    return out.slice(0, limit || 12);
  }

  /* Exposed for the parity test (Node) — harmless in the browser. */
  if (typeof module !== "undefined" && module.exports) {
    module.exports = { siblingMatches: siblingMatches, sibScore: sibScore, syllablesOf: syllablesOf };
  }
  if (typeof document === "undefined") return;

  /* ---------------------------------------------------------- UI */
  var DATA = window.NAMES_INDEX || [];
  var form = document.getElementById("sib-form");
  var input = document.getElementById("sib-q");
  var pick = document.getElementById("sib-pick");
  var out = document.getElementById("sib-out");
  if (!form || !input || !pick || !out) return;
  var current = null;

  function esc(s) {
    return (s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }
  function gWord(g) { return g === "M" ? "Boy" : g === "F" ? "Girl" : "Unisex"; }
  function mode() {
    var r = document.querySelector('input[name="sib-mode"]:checked');
    return r ? r.value : "sister";
  }
  function setMode(m) {
    var r = document.querySelector('input[name="sib-mode"][value="' + m + '"]');
    if (r) r.checked = true;
  }
  function findNames(q, cap) {
    q = norm(q || "");
    if (!q) return [];
    var hits = [];
    DATA.forEach(function (e) {
      var n = norm(e.n), rank = -1;
      if (n === q) rank = 0;
      else if (n.indexOf(q) === 0) rank = 1;
      else if (n.indexOf(q) >= 0) rank = 2;
      else if ((e.v || []).some(function (v) { return v.indexOf(q) >= 0; })) rank = 3;
      if (rank >= 0) hits.push({ e: e, rank: rank });
    });
    hits.sort(function (x, y) {
      if (x.rank !== y.rank) return x.rank - y.rank;
      return x.e.n.localeCompare(y.e.n, "en");
    });
    return hits.slice(0, cap || 8).map(function (h) { return h.e; });
  }
  function cardHTML(item) {
    var e = item.e;
    var m = e.m.length > 130 ? e.m.slice(0, 130) + "…" : e.m;
    var chips = item.reasons.map(function (r) {
      return '<span class="tag plain">' + esc(r) + "</span>";
    }).join("");
    return '<a class="card" href="/names/' + e.s + '/">' +
      '<span class="card-title">' + esc(e.n) + "</span>" +
      '<span><span class="tag">' + esc(e.o) + '</span><span class="tag plain">' + gWord(e.g) + "</span></span>" +
      '<span class="card-ex">' + esc(m) + "</span>" +
      '<span class="sib-reasons">' + chips + "</span>" +
      '<span class="card-go">See meaning →</span></a>';
  }
  function run() {
    if (!current) return;
    var m = mode();
    var label = m === "sister" ? "sister" : m === "brother" ? "brother" : "brother or sister";
    var res = siblingMatches(DATA, current, m, 12);
    out.innerHTML =
      '<section><h2>Names that pair with ' + esc(current.n) + "</h2>" +
      "<p>Suggestions for a <strong>" + label + "</strong> for " + esc(current.n) +
      " — scored on origin, style, US popularity (SSA 2020–2025), length and rhythm. " +
      "Tap any name for its full meaning, and save the ones you love to your shortlist from its page.</p>" +
      '<div class="cards">' + res.map(cardHTML).join("") + "</div></section>";
  }
  function setAnchor(e, keepMode) {
    current = e;
    input.value = e.n;
    pick.innerHTML = "";
    if (!keepMode) {
      setMode(e.g === "F" ? "sister" : e.g === "M" ? "brother" : "either");
    }
    run();
  }
  input.addEventListener("input", function () {
    var q = input.value.trim();
    if (q.length < 2) { pick.innerHTML = ""; return; }
    var hits = findNames(q, 8);
    if (!hits.length) {
      pick.innerHTML = '<p class="small">No name in the database matches that — try another spelling.</p>';
      return;
    }
    pick.innerHTML = hits.map(function (e) {
      return '<a href="/sibling-matcher/?name=' + e.s + '" data-slug="' + e.s + '">' +
        "<span>" + esc(e.n) + '</span><span class="sr-m">' + esc(e.o) + " · " + gWord(e.g) + "</span></a>";
    }).join("");
  });
  pick.addEventListener("click", function (ev) {
    var a = ev.target.closest ? ev.target.closest("a[data-slug]") : null;
    if (!a) return;
    ev.preventDefault();
    var slug = a.getAttribute("data-slug");
    for (var i = 0; i < DATA.length; i++) {
      if (DATA[i].s === slug) { setAnchor(DATA[i]); break; }
    }
  });
  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var hits = findNames(input.value.trim(), 1);
    if (hits.length) setAnchor(hits[0]);
  });
  document.querySelectorAll('input[name="sib-mode"]').forEach(function (r) {
    r.addEventListener("change", run);
  });
  /* Deep link: /sibling-matcher/?name=olivia */
  var want = new URLSearchParams(window.location.search).get("name");
  if (want) {
    var w = norm(want);
    for (var i = 0; i < DATA.length; i++) {
      if (DATA[i].s === want || norm(DATA[i].n) === w) { setAnchor(DATA[i]); break; }
    }
  }
})();

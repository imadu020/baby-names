/* NameNest — instant search + filters (runs 100% in the browser).
   Search matches the name, its variants, and words in the meaning. */
(function () {
  var DATA = window.NAMES_INDEX || [];
  function norm(s) {
    return (s || "").toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  }
  function matchRank(e, q) {
    var n = norm(e.n);
    if (n === q) return 0;
    if (n.indexOf(q) === 0) return 1;
    if (n.indexOf(q) >= 0) return 2;
    for (var i = 0; i < (e.v || []).length; i++) {
      if (e.v[i].indexOf(q) >= 0) return 3;
    }
    if (norm(e.m).indexOf(q) >= 0) return 4; /* meaning keyword */
    return -1;
  }
  function search(q, gender, origin, letter, meaning, cap) {
    q = norm(q || "");
    meaning = norm(meaning || "");
    var out = [];
    for (var i = 0; i < DATA.length; i++) {
      var e = DATA[i];
      if (gender && e.g !== gender) continue;
      if (origin && e.o !== origin) continue;
      if (letter && e.s.charAt(0).toUpperCase() !== letter) continue;
      if (meaning && norm(e.m).indexOf(meaning) < 0) continue;
      var r = q ? matchRank(e, q) : 5;
      if (r < 0) continue;
      out.push({ e: e, r: r });
    }
    out.sort(function (a, b) {
      if (a.r !== b.r) return a.r - b.r;
      return a.e.n.localeCompare(b.e.n, "en");
    });
    return { total: out.length, items: out.slice(0, cap || 240) };
  }
  function gWord(g) { return g === "M" ? "Boy" : g === "F" ? "Girl" : "Unisex"; }
  function esc(s) {
    return (s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }
  function cardHTML(e) {
    var m = e.m.length > 130 ? e.m.slice(0, 130) + "…" : e.m;
    return '<a class="card" href="/names/' + e.s + '/">' +
      '<span><span class="tag">' + esc(e.o) + '</span><span class="tag plain">' + gWord(e.g) + "</span></span>" +
      '<span class="card-title">' + esc(e.n) + "</span>" +
      '<span class="card-ex">' + esc(m) + "</span>" +
      '<span class="card-go">See meaning →</span></a>';
  }

  /* --- live search (any page with .searchbox) --- */
  var input = document.getElementById("q");
  var box = document.getElementById("search-results");
  if (input && box) {
    input.addEventListener("input", function () {
      var q = input.value.trim();
      if (q.length < 2) { box.innerHTML = ""; return; }
      var res = search(q, "", "", "", "", 8);
      if (!res.items.length) {
        box.innerHTML = '<a href="/names/">No match — browse all names →</a>';
        return;
      }
      box.innerHTML = res.items.map(function (it) {
        var e = it.e;
        var m = e.m.length > 60 ? e.m.slice(0, 60) + "…" : e.m;
        return '<a href="/names/' + e.s + '/"><span><strong>' + esc(e.n) + "</strong> · " +
          gWord(e.g) + '</span><span class="sr-m">' + esc(m) + "</span></a>";
      }).join("");
    });
  }

  /* --- browse page filters --- */
  var fg = document.getElementById("f-gender"),
      fo = document.getElementById("f-origin"),
      fl = document.getElementById("f-letter"),
      fm = document.getElementById("f-meaning"),
      fq = document.getElementById("q"),
      results = document.getElementById("filter-results"),
      count = document.getElementById("filter-count");
  if (results && fg) {
    function render() {
      var res = search(fq ? fq.value : "", fg.value, fo.value, fl.value, fm ? fm.value : "", 240);
      count.textContent = res.total + (res.total === 1 ? " name" : " names") +
        (res.total > res.items.length ? " (showing first " + res.items.length + ")" : "");
      results.innerHTML = res.items.map(function (it) { return cardHTML(it.e); }).join("");
    }
    [fg, fo, fl].forEach(function (el) { el.addEventListener("change", render); });
    if (fm) fm.addEventListener("input", render);
    if (fq) fq.addEventListener("input", render);
    var params = new URLSearchParams(location.search);
    if (params.get("q") && fq) fq.value = params.get("q");
    render();
  }
})();

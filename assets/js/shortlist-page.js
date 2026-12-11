/* NameNest — shortlist page: side-by-side compare + printable list.
   Every field shown comes verbatim from window.NAMES_INDEX, which is
   generated from the same records as the name pages (meaning, origin,
   pronunciation, and the SSA popularity line exactly as published).
   A name with no "pop" entry is not in the SSA 2020-2025 top 200 —
   the table says so instead of inventing a ranking. */
(function () {
  var DATA = window.NAMES_INDEX || [];
  var bySlug = {};
  DATA.forEach(function (e) { bySlug[e.s] = e; });
  function esc(s) {
    return (s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }
  function gWord(g) { return g === "M" ? "Boy" : g === "F" ? "Girl" : "Unisex"; }
  function changed() { window.dispatchEvent(new Event("namenest-shortlist-changed")); }
  function savedEntries() {
    if (!window.NameNestShortlist) return [];
    return window.NameNestShortlist.read().map(function (s) { return bySlug[s]; }).filter(Boolean);
  }
  function render() {
    var entries = savedEntries();
    var empty = document.getElementById("shortlist-empty");
    var compare = document.getElementById("shortlist-compare");
    var announce = document.getElementById("announcement-list");
    var clearBtn = document.getElementById("shortlist-clear");
    if (!compare) return;
    empty.style.display = entries.length ? "none" : "";
    if (clearBtn) clearBtn.style.display = entries.length ? "" : "none";
    if (!entries.length) {
      compare.innerHTML = "";
      announce.innerHTML = "<p class='small'>Your announcement-style list will appear here once you save a name.</p>";
      return;
    }
    var rows = entries.map(function (e) {
      return "<tr><td><strong><a href='/names/" + e.s + "/'>" + esc(e.n) + "</a></strong></td>" +
        "<td>" + gWord(e.g) + "</td><td>" + esc(e.o) + "</td><td>" + esc(e.m) + "</td>" +
        "<td>" + esc(e.p || "") + "</td>" +
        "<td>" + (e.pop ? esc(e.pop) + " (Source: US Social Security Administration.)"
                        : "Not in the SSA top 200 for 2020–2025") + "</td>" +
        "<td class='no-print'><button type='button' class='btn dark' data-remove-slug='" + e.s + "'>Remove</button></td></tr>";
    }).join("");
    compare.innerHTML = "<div class='table-scroll'><table class='data'><thead><tr>" +
      "<th>Name</th><th>Gender</th><th>Origin</th><th>Meaning</th><th>Pronunciation</th>" +
      "<th>US popularity (SSA, 2020–2025)</th><th class='no-print'></th></tr></thead>" +
      "<tbody>" + rows + "</tbody></table></div>";
    announce.innerHTML = "<ul class='announce-list'>" + entries.map(function (e) {
      return "<li><strong>" + esc(e.n) + "</strong> — " + esc(e.m) +
        " <span class='small'>(" + esc(e.o) + " · " + gWord(e.g) + ")</span></li>";
    }).join("") + "</ul>";
  }
  document.addEventListener("click", function (ev) {
    var btn = ev.target.closest ? ev.target.closest("[data-remove-slug]") : null;
    if (btn && window.NameNestShortlist) {
      window.NameNestShortlist.remove(btn.getAttribute("data-remove-slug"));
      changed(); render();
    }
  });
  var clearBtn = document.getElementById("shortlist-clear");
  if (clearBtn) clearBtn.addEventListener("click", function () {
    if (window.NameNestShortlist) { window.NameNestShortlist.clear(); changed(); render(); }
  });
  var printBtn = document.getElementById("shortlist-print");
  if (printBtn) printBtn.addEventListener("click", function () { window.print(); });
  var copyBtn = document.getElementById("shortlist-copy");
  if (copyBtn) copyBtn.addEventListener("click", function () {
    var entries = savedEntries();
    if (!entries.length) { copyBtn.textContent = "Save a name first"; return; }
    var text = "Our baby-name shortlist (NameNest):\n" + entries.map(function (e) {
      return "- " + e.n + " (" + e.o + ", " + gWord(e.g) + ") — " + e.m +
        "\n  https://baby-names-e4f.pages.dev/names/" + e.s + "/";
    }).join("\n");
    function done() { copyBtn.textContent = "Shortlist copied ✓"; }
    if (navigator.share) {
      navigator.share({ title: "Our baby-name shortlist", text: text }).catch(function () {});
    } else if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done).catch(function () {});
    }
  });
  /* Add-by-search: the live results are rendered by app.js as links to
     name pages; on this page, tapping one adds it instead of leaving. */
  var results = document.getElementById("search-results");
  function addFromLink(a) {
    var m = (a.getAttribute("href") || "").match(/^\/names\/([a-z0-9-]+)\/$/);
    if (m && window.NameNestShortlist && bySlug[m[1]]) {
      if (!window.NameNestShortlist.has(m[1])) window.NameNestShortlist.toggle(m[1]);
      changed(); render();
      return true;
    }
    return false;
  }
  if (results) results.addEventListener("click", function (ev) {
    var a = ev.target.closest ? ev.target.closest("a") : null;
    if (a && addFromLink(a)) ev.preventDefault();
  });
  var form = document.getElementById("shortlist-add");
  if (form) form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var first = results ? results.querySelector("a") : null;
    if (first) addFromLink(first);
  });
  window.addEventListener("namenest-shortlist-changed", render);
  render();
})();

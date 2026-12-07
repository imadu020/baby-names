/* NameNest — "My shortlist" saved state.
   Slugs only, stored in this browser's localStorage. Nothing is sent
   anywhere; there is no account. Loaded on every page so the save
   button on name pages and the nav count stay in sync. */
(function () {
  var KEY = "namenest-shortlist-v1";
  function read() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY) || "[]");
      return Array.isArray(v) ? v.filter(function (s) { return typeof s === "string"; }) : [];
    } catch (e) { return []; }
  }
  function write(list) {
    try { localStorage.setItem(KEY, JSON.stringify(list)); } catch (e) {}
  }
  window.NameNestShortlist = {
    read: read,
    has: function (slug) { return read().indexOf(slug) >= 0; },
    toggle: function (slug) {
      var list = read(), i = list.indexOf(slug);
      if (i >= 0) { list.splice(i, 1); } else { list.push(slug); }
      write(list);
      return list.indexOf(slug) >= 0;
    },
    remove: function (slug) {
      write(read().filter(function (s) { return s !== slug; }));
    },
    clear: function () { write([]); }
  };
  function paint() {
    var list = read();
    document.querySelectorAll("[data-save-slug]").forEach(function (btn) {
      var saved = list.indexOf(btn.getAttribute("data-save-slug")) >= 0;
      btn.textContent = saved ? "Saved to my shortlist ✓ — tap to remove" : "Save to my shortlist";
      btn.setAttribute("aria-pressed", saved ? "true" : "false");
    });
    document.querySelectorAll('nav a[href="/shortlist/"]').forEach(function (a) {
      a.textContent = list.length ? "My shortlist (" + list.length + ")" : "My shortlist";
    });
  }
  document.addEventListener("click", function (ev) {
    var btn = ev.target.closest ? ev.target.closest("[data-save-slug]") : null;
    if (!btn) return;
    window.NameNestShortlist.toggle(btn.getAttribute("data-save-slug"));
    paint();
  });
  window.addEventListener("namenest-shortlist-changed", paint);
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", paint);
  } else { paint(); }
})();

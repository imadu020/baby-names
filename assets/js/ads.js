/* NameNest — ad loader (fleet pattern).
   Slot structure is in place (page-top = leaderboard position,
   page-bottom = banner + native position). Wave 4 added in-content
   structures: home-after-popular (homepage, after the popular lists),
   name-after-meaning (name pages, after the meaning section),
   list-mid (list pages, mid-list) and sibling-after-tool (the
   sibling matcher page, after the tool). All are labelled, in-flow slots —
   never covering content, never disguised as content.
   Adsterra registration for this site is a console step still owed —
   until its codes are wired here, empty slots remove themselves and
   nothing shows. No keys are invented in this file.
   NO popunder, NO social bar (fleet rule for new sites). */
window.ADS_CONFIG = {
  slots: {
    "page-top": "",
    "page-bottom": "",
    "home-after-popular": "",
    "name-after-meaning": "",
    "list-mid": "",
    "sibling-after-tool": ""
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();

/* Feedback: choose an addon, the buttons lead to its GitHub form and comments, next to them what its latest version changed.
   /feedback/#procflare chooses one. */
"use strict";
(function () {
  const $ = id => document.getElementById(id), addons = JSON.parse($("addonData").textContent), picks = [...document.querySelectorAll(".picks button")];
  function choose(id) {
    const a = addons.find(x => x.id === id) || addons[0];
    picks.forEach(b => b.setAttribute("aria-pressed", b.dataset.id === a.id));
    $("fb").style.setProperty("--card", a.color);
    $("fbBug").href = a.bug; $("fbIdea").href = a.cf ? a.cf + "#comments" : a.bug;
    $("fbWhere").textContent = a.cf ? "Write your idea as a comment on CurseForge." : "Write your idea on GitHub."; $("fbLog").href = "../" + a.id + "/changelog/";
    $("fbTitle").textContent = "New in " + a.name + " " + a.version;
    $("fbNews").replaceChildren(...a.news.map(t => Object.assign(document.createElement("li"), { textContent: t })));
  }
  picks.forEach(b => b.onclick = () => choose(b.dataset.id));
  choose(location.hash.slice(1));
})();

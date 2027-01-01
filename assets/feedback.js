/* Feedback: the two buttons lead to the chosen addon. /feedback/#procflare chooses one. */
"use strict";
(function () {
  const addons = JSON.parse(document.getElementById("addonData").textContent), picks = [...document.querySelectorAll(".picks button")];
  function choose(id) {
    const a = addons.find(x => x.id === id) || addons[0];
    picks.forEach(b => b.setAttribute("aria-pressed", b.dataset.id === a.id));
    document.getElementById("fbBug").href = a.bug;
    document.getElementById("fbIdea").href = a.cf + "#comments";
    document.querySelector("#fbBug b").textContent = "Report a bug in " + a.name;
    document.querySelector("#fbIdea b").textContent = "Suggest a feature for " + a.name;
  }
  picks.forEach(b => b.onclick = () => choose(b.dataset.id));
  choose(location.hash.slice(1));
})();

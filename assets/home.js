/* Home: switch the addons on the game screen on and off. */
"use strict";
(function () {
  const $ = id => document.getElementById(id);
  const live = document.querySelector(".live"), dock = [...document.querySelectorAll(".dockrow button")];
  const slot = id => document.querySelector(`.slot[data-addon="${id}"]`);
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const isOn = id => slot(id).classList.contains("on");

  function flash() { live.classList.remove("flash"); void live.offsetWidth; live.classList.add("flash"); }
  function set(id, on) {
    slot(id).classList.toggle("on", on);
    dock.find(b => b.dataset.addon === id).setAttribute("aria-pressed", on);
    if (id === "procflare" && on) { cc = 15; flash(); }
    $("allBtn").textContent = dock.every(b => isOn(b.dataset.addon)) ? "All off" : "All on";
  }
  function pick(b) {
    const id = b.dataset.addon, on = !isOn(id);
    set(id, on);
    $("curName").textContent = b.dataset.name; $("curLine").textContent = b.dataset.line;
    $("curOpen").textContent = "Open " + b.dataset.name; $("curOpen").href = id + "/";
    if (on && innerWidth <= 900) slot(id).scrollIntoView({ block: "nearest", behavior: calm.matches ? "auto" : "smooth" });
  }
  dock.forEach(b => b.onclick = () => pick(b));
  document.querySelectorAll(".ghost").forEach(g => g.onclick = () => {
    const b = dock.find(x => x.dataset.addon === g.parentNode.dataset.addon); pick(b); b.focus({ preventScroll: true });
  });
  $("allBtn").onclick = () => { const on = !dock.every(b => isOn(b.dataset.addon)); dock.forEach(b => set(b.dataset.addon, on)); };

  // The windows react like in game.
  const money = c => (c >= 100 ? Math.floor(c / 100) + "g " : "") + c % 100 + "s";
  let profit = 0;
  document.querySelectorAll("[data-profit]").forEach(r => r.onclick = () => {
    const done = r.classList.toggle("done");
    profit += (done ? 1 : -1) * r.dataset.profit;
    $("vfSum").textContent = profit ? "+" + money(profit) : "";
  });
  document.querySelectorAll(".looksrow button").forEach(b => b.onclick = () => b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") !== "true"));
  document.querySelectorAll(".stat").forEach(b => b.onclick = () => b.setAttribute("aria-pressed", b.classList.toggle("done")));
  document.querySelectorAll(".trk").forEach(b => b.onclick = () => {
    let n = 9; b.disabled = true; b.textContent = n;
    const t = setInterval(() => { b.textContent = --n || ""; if (!n) { clearInterval(t); b.disabled = false; } }, 1000);
  });

  // Running numbers; they stand still for visitors who prefer less motion and in hidden tabs.
  let cc = 12, gold = 1840;
  setInterval(() => {
    if (calm.matches || document.hidden) return;
    if (--cc < 1) { cc = 15; if (isOn("procflare")) flash(); }
    $("ccT").textContent = cc;
    gold += Math.round(Math.random() * 14 - 6); $("gph").textContent = money(gold);
    $("xph").textContent = (gold / 75.7).toFixed(1) + "k";
  }, 1000);
  (function frame(t) {
    if (!calm.matches) {
      const c = t / 1000 % 3.4, s = t / 1000 % 2.1;
      $("castFill").style.width = Math.min(1, c / 3) * 100 + "%";
      $("castT").textContent = Math.max(0, 3 - c).toFixed(1) + " / 3.0";
      $("swingFill").style.width = s / 2.1 * 100 + "%";
    }
    requestAnimationFrame(frame);
  })(0);
})();

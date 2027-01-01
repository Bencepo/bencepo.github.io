/* Set page: pick addons, get them, share the set as a link (#vendorfloor,bonanza). */
"use strict";
(function () {
  const $ = id => document.getElementById(id), all = sel => [...document.querySelectorAll(sel)];
  const addons = JSON.parse($("addonData").textContent), by = new Map(addons.map(a => [a.id, a]));
  const read = () => decodeURIComponent(location.hash.slice(1)).split(",").filter(id => by.has(id));
  const start = read();
  let set = new Set(start.length ? start : ["bonanza", "vendorfloor", "profcd"]), last = [...set][0];

  const same = ids => ids.length === set.size && ids.every(i => set.has(i));
  function draw() {
    const list = addons.filter(a => set.has(a.id)), a = by.get(last);
    all(".node").forEach(n => n.setAttribute("aria-pressed", set.has(n.dataset.id)));
    all(".tree path").forEach(p => p.classList.toggle("on", set.has(p.dataset.a) && set.has(p.dataset.b)));
    all("[data-count]").forEach(c => { const g = addons.filter(x => x.group === c.dataset.count); c.textContent = g.filter(x => set.has(x.id)).length + "/" + g.length; });
    all("[data-set]").forEach(b => b.setAttribute("aria-pressed", same(b.dataset.set.split(","))));
    $("lastName").textContent = a.name; $("lastTag").textContent = a.tag + "."; $("lastOpen").href = a.page;
    $("picked").replaceChildren(...list.map(x => Object.assign(new Image(44, 44), { src: x.icon, alt: x.name })));
    $("getBtn").textContent = list.length === 1 ? "Get this addon" : list.length ? `Get these ${list.length} addons` : "Pick an addon";
    $("getBtn").disabled = $("shareBtn").disabled = !list.length;
  }
  const save = () => history.replaceState(null, "", set.size ? "#" + [...set].join(",") : location.pathname);

  all(".node").forEach(n => n.onclick = () => { last = n.dataset.id; set.has(last) ? set.delete(last) : set.add(last); save(); draw(); });
  all("[data-set]").forEach(b => b.onclick = () => { set = new Set(b.dataset.set.split(",")); last = [...set][0]; save(); draw(); });
  addEventListener("hashchange", () => { const s = read(); if (s.length) { set = new Set(s); last = s[0]; draw(); } });

  $("getBtn").onclick = () => {
    const link = (href, text, cls) => Object.assign(document.createElement("a"), { href, textContent: text, className: cls, target: "_blank", rel: "noopener" });
    $("getList").replaceChildren(...addons.filter(a => set.has(a.id)).map(a => {
      const r = document.createElement("div"), b = document.createElement("b");
      r.className = "getrow"; b.textContent = a.name;
      r.append(Object.assign(new Image(44, 44), { src: a.icon, alt: "" }), b, link(a.cf, "CurseForge", "btn primary"), link(a.wago, "Wago", "btn"));
      return r;
    }));
    $("getBox").showModal();
  };
  $("getClose").onclick = () => $("getBox").close();
  $("getBox").onclick = e => { if (e.target === $("getBox")) $("getBox").close(); };
  $("shareBtn").onclick = () => { save(); BENCEPO.copy(location.href, "Link copied."); };
  draw();
})();

// Renders Bencepo addon windows (BencepoUI 18 look) for gallery images.
const IMG = "img/";
const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
const icon = (name, color, size) => `<span class="ic" style="--i:url(${IMG}${name}.png);${color ? `--icc:${color};` : ""}${size ? `width:${size}px;height:${size}px` : ""}"></span>`;

// one control, positioned like BencepoUI (x, y from the section's top left)
function control(c, W) {
  const [type, col, y, label, val] = c;
  const x = typeof col === "number" ? col : (col === "L" ? 16 : (col === "R" ? Math.round(W / 2) - 10 : 16));
  let e;
  if (type === "Check") {
    e = el("div", "ctl check" + (val === false ? "" : " on"), `<span class="sw"><i></i></span><span class="lb">${label}</span>`);
  } else if (type === "Slider") {
    const v = val || [0.5, "50%"];
    e = el("div", "ctl slider", `<div class="st">${label}</div><div class="row"><div class="track" style="width:${v[2] || 150}px"><i style="left:${v[0] * 100}%"></i></div><span class="val">${v[1]}</span></div>`);
  } else if (type === "Dropdown") {
    e = el("div", "ctl dd", `<div class="st">${label}</div><div class="box" style="width:${(val && val[1]) || 170}px"><span>${(val && val[0]) || ""}</span>${icon("chevron_down", "var(--muted)", 12)}</div>`);
  } else if (type === "Btn") {
    e = el("div", "ctl btn", (val ? icon(val, "var(--accent)", 14) : "") + `<span>${label}</span>`);
  } else if (type === "Swatch") {
    e = el("div", "ctl swatch", `<i style="background:${val}"></i>`);
  } else {
    e = el("div", "ctl text", label); if (val) e.style.width = val + "px";
  }
  e.style.left = x + "px"; e.style.top = -y + "px";
  return e;
}

function windowFrame(cfg) {
  const W = cfg.width || 420;
  const win = el("div", "win"); win.style.width = W + "px";
  win.style.setProperty("--accent", cfg.accent);
  // crest header
  const head = el("div", "crest",
    `<div class="rb l">${["bug", "kofi", "compass"].map(n => `<span class="rbtn">${icon(n, "var(--muted)", 14)}</span>`).join("")}</div>
     <div class="rb r"><span class="rbtn">${icon("close", "var(--muted)", 12)}</span></div>
     <img class="logo" src="${IMG}${cfg.logo}-256.png">
     <div class="name">${cfg.name}</div><div class="ver">${cfg.ver}</div>
     <div class="div"><i></i></div>`);
  win.appendChild(head);
  if (cfg.tiles && cfg.tiles.length) {
    const t = el("div", "tiles"); t.style.gridTemplateColumns = `repeat(${cfg.tiles.length},1fr)`;
    cfg.tiles.forEach(([ic, lb]) => t.appendChild(el("div", "tile", icon(ic, "var(--accent)", 18) + `<span>${lb}</span>`)));
    win.appendChild(t);
    if (cfg.info) win.appendChild(el("div", "info", cfg.info));
  }
  (cfg.sections || []).forEach(s => {
    win.appendChild(el("div", "shead", `${icon(s.icon || "gear", "var(--accent)", 15)}<span>${s.title}</span>${icon(s.open ? "chevron_down" : "chevron_right", "var(--muted)", 12)}`));
    if (s.open) {
      const b = el("div", "sbody"); b.style.height = s.h + "px";
      s.ctl.forEach(c => b.appendChild(control(c, W)));
      b._ctl = s.ctl; b._W = W;
      win.appendChild(b);
    }
  });
  return win;
}

// BencepoUI 17: sections centred top to bottom, one-column ones also left to right
function centreSections(root) {
  root.querySelectorAll(".sbody").forEach(b => {
    const kids = [...b.children]; if (!kids.length) return;
    const br = b.getBoundingClientRect();
    let l = 1e9, r = -1e9, t = 1e9, bo = -1e9;
    kids.forEach(k => { const q = k.getBoundingClientRect(); l = Math.min(l, q.left); r = Math.max(r, q.right); t = Math.min(t, q.top); bo = Math.max(bo, q.bottom); });
    const twoCols = (b._ctl || []).some(c => c[1] === "R" || (typeof c[1] === "number" && c[1] > b._W * 0.4));
    const dx = twoCols ? 0 : (br.left + (br.width - (r - l)) / 2) - l;
    const dy = (br.top + (br.height - (bo - t)) / 2) - t;
    kids.forEach(k => { k.style.left = (parseFloat(k.style.left) + dx) + "px"; k.style.top = (parseFloat(k.style.top) + dy) + "px"; });
  });
}

// a gallery image: scene with the addon's own frame and/or its menu, plus a title block
function scene(cfg) {
  document.documentElement.style.setProperty("--accent", cfg.accent);
  const root = el("div", "scene" + (cfg.layout ? " " + cfg.layout : ""));
  root.style.setProperty("--accent", cfg.accent);
  if (cfg.title) {
    root.appendChild(el("div", "title",
      `<img src="${IMG}${cfg.logo}-256.png"><div><div class="tn">${cfg.name}</div><div class="tt">${cfg.title}</div>${cfg.points ? `<ul>${cfg.points.map(p => `<li>${icon(p[0], "var(--accent)", 16)}<span>${p[1]}</span></li>`).join("")}</ul>` : ""}</div>`));
  }
  const stage = el("div", "stage");
  (cfg.parts || []).forEach(p => stage.appendChild(p));
  root.appendChild(stage);
  document.body.appendChild(root);
  centreSections(root);
  // fit tall windows into the 720 px picture
  stage.querySelectorAll(":scope>*").forEach(p => {
    const h = p.getBoundingClientRect().height, max = 660;
    if (h > max) { p.style.transform = `scale(${max / h})`; p.style.transformOrigin = "center"; }
  });
}

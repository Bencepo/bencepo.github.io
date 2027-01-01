/* Import hub: recognises the addon that wrote the export and opens its page. */
"use strict";
(function(){
  const t = document.getElementById("hubText"), msg = document.getElementById("hubMsg"), kind = document.getElementById("hubKind"), hub = document.getElementById("hub");
  const NAMES = { leveltrail: "Bonanza", vendorfloor: "VendorFloor" };
  function check() {
    const k = BENCEPO.detect(t.value);
    kind.textContent = k ? `Recognised: ${NAMES[k]} export.` : t.value.trim() ? "Not recognised yet." : "Detects the addon on its own.";
    kind.className = "small" + (k ? " good" : "");
    return k;
  }
  function go() {
    const k = check();
    if (!t.value.trim()) { msg.textContent = "Paste an export first."; msg.className = "msg err"; return; }
    if (!k) { msg.textContent = "This is not a Bonanza or VendorFloor export. Copy it again with Ctrl+C in the addon's export window."; msg.className = "msg err"; return; }
    BENCEPO.handoff(k, t.value, "../");
  }
  t.addEventListener("input", check);
  t.addEventListener("paste", () => setTimeout(() => { if (check()) go(); }, 0));
  document.getElementById("hubGo").onclick = go;
  ["dragenter","dragover"].forEach(e => hub.addEventListener(e, ev => { ev.preventDefault(); hub.classList.add("over"); }));
  ["dragleave","drop"].forEach(e => hub.addEventListener(e, () => hub.classList.remove("over")));
  hub.addEventListener("drop", ev => { ev.preventDefault(); const f = ev.dataTransfer.files && ev.dataTransfer.files[0];
    if (f) f.text().then(x => { t.value = x; go(); }); else { t.value = ev.dataTransfer.getData("text"); go(); } });
})();

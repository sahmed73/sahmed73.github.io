// Visitor counting for the website and the molecule viewer (sahmed73/molecule-viewer loads this file too).
// GoatCounter: https://shihabahmed.goatcounter.com. Cloudflare Web Analytics feeds the private /stats/ page.
// Elements with a data-goatcounter-click attribute are counted as events when clicked.
(() => {
  // Set by the "Don't count visits from this browser" checkbox on /stats/.
  try { if (localStorage.getItem("site-analytics-opt-out") === "1") return; } catch (error) {}

  // Both scripts find their settings through these attributes on their own script tag.
  const add = (src, attribute, value) => {
    const script = document.createElement("script");
    script.src = src;
    script.setAttribute(attribute, value);
    document.body.append(script);
  };
  add("https://gc.zgo.at/count.js", "data-goatcounter", "https://shihabahmed.goatcounter.com/count");
  add("https://static.cloudflareinsights.com/beacon.min.js", "data-cf-beacon", '{"token": "5a2ba45227194962884afd365410bcbb"}');
})();

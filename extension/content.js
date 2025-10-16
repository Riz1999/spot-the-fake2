chrome.runtime.onMessage.addListener((msg, sender, sendResponse) => {
  if (msg.type === "SCAN_RESULT" && msg.result && msg.result.score !== undefined) {
    const score = msg.result.score;
    if (score >= 0.8) injectBanner("High", msg.result);
    else if (score >= 0.6) injectBanner("Medium", msg.result);
  }
});

function injectBanner(level, result) {
  if (document.getElementById("spot-the-fake-banner")) return;
  const div = document.createElement("div");
  div.id = "spot-the-fake-banner";
  div.style.cssText = "position:fixed;z-index:2147483647;top:0;left:0;right:0;padding:10px;font:14px sans-serif;background:#111;color:#fff;box-shadow:0 2px 8px rgba(0,0,0,.3)";
  div.innerHTML = `⚠️ <b>${level} Risk</b>: ${result.label} (${Math.round(result.score*100)}%)
  <button id="stf-details" style="margin-left:12px;">View evidence</button>
  <button id="stf-close" style="float:right;">×</button>`;
  document.body.appendChild(div);
  document.getElementById("stf-close").onclick = () => div.remove();
  document.getElementById("stf-details").onclick = () => {
    const ev = (result.evidence||[]).map(e=>`• ${e.type}: ${e.reason}${e.detail?` — ${e.detail}`:""}`).join("\n") || "No details.";
    alert(ev);
  };
}

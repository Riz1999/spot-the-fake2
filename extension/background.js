chrome.runtime.onInstalled.addListener(() => {});

async function analyzeUrl(u) {
  try {
    const res = await fetch("http://localhost:8000/analyze_url", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({url: u})
    });
    return await res.json();
  } catch(e) { return {error: String(e)}; }
}

chrome.tabs.onUpdated.addListener((tabId, changeInfo, tab) => {
  if (changeInfo.status === "complete" && tab.url) {
    analyzeUrl(tab.url).then(result => {
      chrome.tabs.sendMessage(tabId, {type:"SCAN_RESULT", result});
    });
  }
});

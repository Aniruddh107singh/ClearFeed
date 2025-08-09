chrome.action.onClicked.addListener((tab) => {
  fetch('http://localhost:5000/url', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ url: tab.url })
  })
  .then(response => response.json())
  .then(data => {
    chrome.storage.local.set({ newsBiasResult: data }, () => {
      chrome.windows.create({
        url: chrome.runtime.getURL("popup.html"),
        type: "popup",
        width: 400,
        height: 600
      });
    });
  });
});
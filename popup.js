chrome.storage.local.get('newsBiasResult', ({ newsBiasResult }) => {
  if (!newsBiasResult || newsBiasResult.error) {
    document.getElementById('result').textContent = newsBiasResult?.error || "No result.";
    return;
  }
  document.getElementById('result').innerHTML = `
    <div><b>Summary:</b> ${newsBiasResult.summary}</div>
    <div><b>Bias:</b> <span class="bias">${newsBiasResult.bias}</span> (${Math.round(newsBiasResult.confidence * 100)}%)</div>
    <div><b>Sentiment:</b> ${newsBiasResult.sentiment} (${newsBiasResult.polarity})</div>
    <div><b>Explanation:</b> ${newsBiasResult.explanation}</div>
  `;
});
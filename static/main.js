// app/static/main.js
document.getElementById('check').addEventListener('click', async () => {
  const text = document.getElementById('text').value.trim();
  if (!text) {
    return alert('Please paste some text first.');
  }

  document.getElementById('result').innerText = 'Checking...';

  try {
    const resp = await fetch('/api/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text })
    });

    const data = await resp.json();

    if (!resp.ok) {
      document.getElementById('result').innerText = data.error || 'Prediction failed';
      return;
    }

    if (data.error) {
      document.getElementById('result').innerText = data.error;
      return;
    }

    const label = data.prediction === 1 ? 'FAKE' : 'REAL';
    const conf = data.confidence ? Math.round(data.confidence * 100) + '%' : 'N/A';
    document.getElementById('result').innerText = `Prediction: ${label} (Confidence: ${conf})`;

    // Save result (fire and forget)
    fetch('/api/save', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text, prediction: data.prediction, confidence: data.confidence })
    }).catch(e => console.warn('Save failed', e));
  } catch (err) {
    document.getElementById('result').innerText = 'Error: ' + err.message;
  }
});

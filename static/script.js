const submitBtn = document.getElementById('submitBtn')
const inputText = document.getElementById('inputText')
const resultEl = document.getElementById('result')
const statusEl = document.getElementById('status')
const modeEl = document.getElementById('mode')

submitBtn.addEventListener('click', async () => {
  const text = inputText.value.trim()
  if (!text) return alert('Skriv in text först.')

  submitBtn.disabled = true
  statusEl.textContent = 'Bearbetar…'
  resultEl.textContent = ''

  try {
    const resp = await fetch('/api/process', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({text, mode: modeEl.value}),
    })

    if (!resp.ok) {
      const err = await resp.json()
      statusEl.textContent = err.error || 'Ett fel uppstod'
      submitBtn.disabled = false
      return
    }

    const data = await resp.json()
    resultEl.textContent = data.result
    statusEl.textContent = 'Klar'
  } catch (e) {
    statusEl.textContent = 'Nätverksfel: ' + e.message
  } finally {
    submitBtn.disabled = false
  }
})

// Node.js 20+. Run from the repository root with SCRAPEIT_API_KEY set.
const key = process.env.SCRAPEIT_API_KEY?.trim()
if (!key) throw new Error('Set SCRAPEIT_API_KEY to a key with the scrape:web scope.')

const response = await fetch('https://api.scrapeit.io/api/v1/scrape/web', {
  method: 'POST',
  redirect: 'error',
  signal: AbortSignal.timeout(90000),
  headers: { 'Content-Type': 'application/json', 'x-api-key': key },
  body: JSON.stringify({ url: 'https://example.com', outputFormat: ['text'] }),
})
if (!response.ok) throw new Error(`ScrapeIt API returned HTTP ${response.status}`)

const { data } = await response.json()
if (data?.execution_status === 'non_billable_failure') {
  throw new Error(`No credits charged. Reason: ${data.non_billable_failure_category ?? 'unknown'}`)
}
if (data?.execution_status !== 'billable_success') throw new Error('Unexpected execution status')

console.log('Credits charged:', data.cost?.charged_credits ?? 'unknown')
if (!Number.isInteger(data.target_http_status) || data.target_http_status < 200 || data.target_http_status >= 300) {
  throw new Error(`Target returned HTTP ${data.target_http_status ?? 'unknown'}`)
}
if (typeof data.content?.text !== 'string' || !data.content.text.trim()) throw new Error('No page text returned')
console.log(data.content.text.slice(0, 300))

// Optional local browser check. It binds only to loopback and uses a fresh browser context.
import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { createServer } from 'node:http'
import { once } from 'node:events'
import { webkit } from 'playwright'

const html = await readFile(new URL('../docs/index.html', import.meta.url))
const server = createServer((_, res) => {
  res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' })
  res.end(html)
})
server.listen(0, '127.0.0.1')
await once(server, 'listening')
let browser
const seed = Number(process.argv[2] ?? 617)
let state = seed >>> 0
const draw = () => (state = (Math.imul(state, 1664525) + 1013904223) >>> 0)
const trace = []
try {
  assert.ok(Number.isInteger(seed) && seed >= 0 && seed <= 0xffffffff, 'Seed must be an unsigned 32-bit integer')
  browser = await webkit.launch()
  const page = await browser.newPage({ viewport: { width: 375, height: 812 } })
  await page.goto('http://127.0.0.1:' + server.address().port)
  await page.getByRole('link', {name:'Try the exercise'}).click()
  assert.equal(new URL(page.url()).hash, '#lab')
  async function edit(list, value, rule) {
    await page.getByLabel('Lookup rule').selectOption(rule)
    await page.getByLabel('List', {exact:true}).selectOption(list)
    await page.getByLabel('Cable count').fill(String(value))
    await page.getByRole('button', {name:'Save count'}).click()
  }
  const counts = () => page.locator('.readback b').allTextContents()
  await edit('Studio', 7, 'label')
  assert.deepEqual(await counts(), ['7','7'], 'The deliberately faulty example must expose the neighbor mutation')
  await page.getByRole('button', {name:'Reset example'}).click()
  const model = [1,2]
  for (let i=0; i<18; i++) {
    // Includes both owners and reloads. The oracle tracks requested edits only.
    if (i % 5 === 4) {
      trace.push('reload')
      await page.reload()
    } else {
      const index = (draw() >>> 16) % 2, value = (draw() >>> 16) % 100
      const list = ['Studio','Travel'][index]
      trace.push([list, value])
      await edit(list, value, 'owner')
      model[index] = value
    }
    assert.deepEqual(await counts(), model.map(String))
  }
  for (const width of [320, 1280]) {
    await page.setViewportSize({width,height:800})
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'Overflow at ' + width)
  }
  console.log('WebKit accepted scoped edits, preserved the other list on reload, and exposed the faulty lookup. Seed ' + seed)
} catch (error) {
  console.error('First failing prefix for seed ' + seed, JSON.stringify(trace))
  throw error
} finally {
  try { await browser?.close() } finally { server.close() }
}

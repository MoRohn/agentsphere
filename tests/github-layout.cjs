// Check the Markdown actually served by github.com. See CONTRIBUTING.md.
const { execFileSync } = require("node:child_process")
const { readFileSync } = require("node:fs")
const { chromium } = require("playwright-core")

const repo = "https://github.com/MoRohn/agentsphere"
const files = execFileSync("git", ["ls-files", "*.md"], { encoding: "utf8" })
  .trim().split("\n").filter(file => !file.startsWith("docs-src/"))
const queue = process.argv.length > 2 ? process.argv.slice(2) : ["/", ...files]
const widths = [320, 360, 375, 390, 430, 600, 660, 661, 768, 1024, 1280, 1440, 1920]
const failures = []
let views = 0

async function inspect(article, expected) {
  const errors = []
  if (!article.querySelector("h1")) errors.push("Missing article heading")
  if (article.querySelector("iframe, pre")) errors.push("Unwrapped example or diagram")
  if (article.querySelectorAll("table").length !== expected) errors.push("Unexpected table count")
  for (const image of article.querySelectorAll("img")) {
    // A responsive source change during decode rejects the old promise.
    try {
      await image.decode()
    } catch {
      await new Promise(resolve => requestAnimationFrame(resolve))
      await image.decode().catch(() => {})
    }
    if (!image.naturalWidth) errors.push("Image unavailable: " + (image.currentSrc || image.src))
  }
  const elements = article.querySelectorAll(
    "markdown-accessiblity-table,table,th,td,pre,div,p,ul,li,summary,blockquote,ol,dl,dd,details,code"
  )
  for (const el of [article, ...elements]) {
    if (!el.clientWidth || el.closest(".zeroclipboard-container,.octicon")) continue
    if (el.scrollWidth > el.clientWidth + 1)
      errors.push([el.tagName, el.clientWidth, el.scrollWidth, el.innerText.trim().slice(0, 50)])
  }
  return errors
}

async function worker(browser) {
  const page = await browser.newPage({ colorScheme: process.env.THEME || "light" })
  while (queue.length) {
    const file = queue.shift()
    try {
      if (file !== "/" && !files.includes(file)) throw Error("Unknown guide file")
      const source = readFileSync(file === "/" ? "README.md" : file, "utf8")
      const expected = (source.match(/^\|[ :|-]+\|$/gm) || []).length
      const url = file === "/" ? repo : repo + "/blob/main/" + file
      // Load at the first width so Chromium doesn't cancel pending desktop
      // image requests while choosing the mobile picture source.
      await page.setViewportSize({ width: widths[0], height: 960 })
      const response = await page.goto(url, { waitUntil: "domcontentloaded" })
      if (!response.ok()) throw Error("HTTP " + response.status())
      const article = page.locator("article.markdown-body").first()
      await article.evaluate(el => {
        el.querySelectorAll("details").forEach(d => { d.open = true })
        el.querySelectorAll("img").forEach(i => { i.loading = "eager" })
      })
      for (const width of widths) {
        await page.setViewportSize({ width, height: 960 })
        const errors = await article.evaluate(inspect, expected)
        if (errors.length) failures.push({ file, width, errors })
        views++
      }
    } catch (error) {
      failures.push({ file, error: error.message })
    }
  }
  await page.close()
}

;(async () => {
  const browser = await chromium.launch({ channel: "chrome", headless: true })
  try {
    await Promise.all([worker(browser), worker(browser)])
    console.log(views, "native Markdown views,", failures.length, "failures")
    if (failures.length) {
      console.error(JSON.stringify(failures, null, 2))
      process.exitCode = 1
    }
  } finally {
    await browser.close()
  }
})()

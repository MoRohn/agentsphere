// Optional browser regression check. See CONTRIBUTING.md for setup.
const { readdirSync, readFileSync } = require("node:fs")
const { chromium } = require("playwright-core")

const base = new URL(process.argv[2] || "http://127.0.0.1:8172/")
const pages = readdirSync("site", { recursive: true })
  .filter(file => file.endsWith(".html") && file !== "404.html")
const widths = [320, 375, 390, 430, 560, 600, 640, 768, 960, 1024, 1219, 1220, 1280, 1440, 1920]
const components = [".as-brief", ".as-data", ".as-flow", ".as-plate"]

// Measure nested overflow too. The page can fit while a diagram is cut off.
function inspect() {
  const errors = new Set()
  for (const theme of ["default", "slate"]) {
    document.body.setAttribute("data-md-color-scheme", theme)
    if (document.documentElement.scrollWidth > innerWidth) errors.add("page overflow")
    for (const el of document.querySelectorAll("article, article *:not(svg, svg *)")) {
      // A stacked table retains a visually hidden header for assistive technology.
      if (!el.clientWidth || el.matches("thead, thead *, .as-sr, .md-clipboard, .headerlink")) continue
      const style = getComputedStyle(el)
      const label = el.tagName + "." + el.className + " " + el.innerText?.trim().slice(0, 40)
      if (el.scrollWidth > el.clientWidth + 1) errors.add(label + " overflows horizontally")
      if (/scroll|auto/.test(style.overflowY) && el.scrollHeight > el.clientHeight + 1)
        errors.add(label + " scrolls vertically")
    }
    for (const figure of document.querySelectorAll(".as-plate")) {
      if (Array.from(figure.querySelectorAll(".as-vector")).filter(a => a.offsetWidth).length !== 1)
        errors.add("missing or duplicated original diagram link")
    }
  }
  if (document.querySelector("article :is(.md-typeset__scrollwrap, .as-mermaid, .as-scroll, table:not(.as-table))"))
    errors.add("unexpected renderer or scroll wrapper")
  return Array.from(errors)
}

async function run(browser) {
  const queue = pages.slice()
  const failures = []
  const totals = components.map(() => 0)
  async function worker() {
    const page = await browser.newPage()
    page.on("pageerror", error => failures.push([page.url(), error.message]))
    while (queue.length) {
      const file = queue.shift()
      const response = await page.goto(new URL(file, base).href)
      if (!response.ok()) throw Error(file + " returned " + response.status())
      const counts = await page.evaluate(selectors => {
        document.querySelectorAll("article details").forEach(el => { el.open = true })
        return selectors.map(selector => document.querySelectorAll(selector).length)
      }, components)
      const local = readFileSync("site/" + file, "utf8")
      components.forEach((selector, i) => {
        totals[i] += counts[i]
        const expected = local.split('class="' + selector.slice(1)).length - 1
        if (counts[i] !== expected) failures.push([file, selector, counts[i], expected])
      })
      await page.addStyleTag({ content: "* { transition: none !important }" })
      for (const width of widths) {
        await page.setViewportSize({ width, height: 900 })
        const errors = await page.evaluate(inspect)
        if (errors.length) failures.push([file, width, errors])
      }
    }
    await page.close()
  }
  await Promise.all(Array.from({ length: 4 }, worker))
  console.log(pages.length, "pages,", widths.length, "widths, both themes", components, totals)
  if (!pages.length || totals.includes(0) || failures.length) {
    console.error(failures)
    throw Error("Layout check failed")
  }
}

;(async () => {
  const browser = await chromium.launch({ channel: "chrome", headless: true })
  try {
    await run(browser)
  } finally {
    await browser.close()
  }
})()

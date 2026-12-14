# Changelog

The guide version tracks the pages. Dates are the day the change landed in this repository.

## 0.6.0 — 2026-12-14

- Added an illustrated [product guide](docs/10-hosted-agents/product-map.md) covering hosted work, open-source assistants, coding agents, frameworks and managed runs. Linked [December releases and licenses](docs/references.md#agent-software) to the features each project documents.
- Added a [four-case product comparison](docs/09-playbooks/compare-agents.md) with a printable answer key, review sheet and offline cost calculator. Try a [coding defect](docs/10-hosted-agents/coding-agents.md#give-both-workers-one-small-defect) or [recover a lost receipt](docs/10-hosted-agents/agent-runtimes.md#rehearse-a-lost-receipt) for a deeper test.

## 0.5.2 — 2026-12-14

- Added illustrated path links, responsive diagrams and compact comparisons to the repository Markdown. Long examples wrap on GitHub. Use the linked source files for exact indentation.

## 0.5.1 — 2026-12-14

- Rebuilt lesson summaries, comparisons and illustrated flows for the width of the reading column. Narrow screens show labeled records and vertical paths. Code wraps without changing the copied text.
- Rendered the [diagrams](docs/diagrams.md) at build time so readers can follow branches and loops without a separate script or horizontal panning.

## 0.5.0 — 2026-12-14

- Follow one meeting correction across [four paths](docs/learning-paths.md). Check a draft, verify a saved file, grade failures and measure one gate change. The optional SDK runs use pinned packages. Local fixtures cover tool exchange, without testing a live model.
- Reworked [evals](docs/06-evals/index.md) around final state, permissions, repeated trials, calibration and cost. Added interruption, rollback and approval drills to the existing playbooks.
- Qualified SWE-bench comparisons and BitNet measurements. Updated retrieval, learning, orchestration, MCP, A2A and [hosted examples](docs/10-hosted-agents/index.md) with an [evidence record](docs/references.md#evidence-record) through 13 December. Living pages may change.
- Refreshed the README and Pages landing page with one path selector, a short evidence exercise and a compact topic map.
- Added offline example and SVG checks to the Pages build and a full-size diagram control to the site.

## 0.4.6 — 2026-10-11

- Rewrote [Builder](paths/builder/README.md) as a hands-on build: a loop, one tool, a notes file, a skill, and a check, with a no-code path and short samples from the current OpenAI Agents SDK. The route diagram is those five steps.

## 0.4.5 — 2026-10-11

- Opened each section in plain language, matching the map cards. The two lists of six parts now say how they differ. Evals, security, and hosted agents define their words in the first paragraph.

## 0.4.4 — 2026-10-11

- Rewrote the README opening in plain language. The four level pills are the first choice. The harness is explained before it is used.
- Every guide page now says where you are and what to open next.
- The level diagram says what you leave with: try one safely, leave a page, leave a score, change one thing.

## 0.4.3 — 2026-10-11

- Rewrote [Explorer](paths/explorer/README.md) in plain language: what an agent is, what one can do today, four products you can try, a ten-minute walkthrough, good instructions, and how to stay safe.
- Replaced the README map with linked cards. Each card has an icon, a plain one-line description, and the section's level pill.

## 0.4.2 — 2026-10-11

- The four README pills link to dedicated guides: [Explorer](paths/explorer/README.md), [Builder](paths/builder/README.md), [Operator](paths/operator/README.md), and [Power user](paths/power-user/README.md). Each guide has its own route, exercises, checklist, and diagram.

## 0.4.1 — 2026-10-11

- Replaced the hand-drawn logo with the owner's artwork. The masthead, the icon, and the marks on section headers are cropped from that art, with the background removed. Light pages use the navy crescent. Dark pages use the white crescent and the glow on `sphere`. The README chooses them with `<picture>`.

## 0.4.0 — 2026-10-11

- Added [Hosted agents](docs/10-hosted-agents/index.md): Grok Bot, Muse, Dots, Claude Cowork, and Copilot Studio computer use, each mapped onto the six harness parts. Facts come from official pages opened on this date. Where two official pages disagree, both are kept. Dollar prices are omitted.
- Linked the section from the README, the guide map, the diagram atlas, the learning paths, harness engineering, and cloud and local.
- Redrew the masthead, section openers, and every diagram at an 830-wide viewBox, with titles at 36px and labels at 16px or larger. Each figure is a transparent light file and a transparent dark file, chosen with `<picture>`.
- Replaced the orb with the robot mark. Light art uses the orange disc and navy crescent. Dark art uses the navy disc and orange glow. The wordmark is outlined `Agentsphere`, with the tagline `AI AGENTS REPOSITORY` between orange rules. The guide palette is navy and orange.

## 0.3.0 — 2026-10-11

- Added a start-here path and a "if you need to" index so a newcomer can move from a definition to a finished agent card.
- Added four playbooks: your first agent, write a skill, score a run, and unstick a loop. Each one ends in a checklist and an artifact.
- Pointed every section at the playbook that practices it. Learning paths now end with that artifact.
- Added a filled wiki page on the memory pattern, and aligned diagram headers with the mark.
- Rebuilt how a research agent keeps what it learns: a six-step loop, a map of working, episodic, semantic, and procedural memory, and a chapter on write-back, reflection, compaction, and when to forget.
- Added harness engineering from Guo et al. 2026: the model-plus-harness thesis, six runtime parts, four eras, task-to-harness matching, and the survey's SWE-bench Verified reading.
- Citations name the author and link the source. Internal reference codes are gone.
- Put harness engineering on the front door: a hero diagram, the landscape map, the four-level journey, and a five-minute start. Level badges mark every guide page.

## 0.2.0 — 2026-10-11

- Redrew the mark and the masthead. The name is one word. Light and dark variants ship together.
- Collected the posts, articles, and repositories that shaped the pages under [Social references & inspirations](docs/references.md).
- Rewrote the contribution guide around pages, citations, and diagrams.

## 0.1.0 — 2026-10-10

First public version of agentsphere.

- Added the field-guide structure: foundations, patterns, tools and MCP, prompting and skills, multi-agent orchestration, runtime, evals, security, case studies, and playbooks.
- Added four learning paths: Explorer, Builder, Operator, and Power user.
- Cited the posts and primary sources the pages rely on. Claims from posts are marked **per post** and linked.
- Added section art and architecture diagrams under `assets/`, with Mermaid twins for the agent loop, wiki memory, MCP, gateway routing, phased orchestration, cloud and local runs, the security loop, and the research loop.
- Evals is a working primer. The references do not yet include an evaluation write-up, so that section teaches established practice.

## Unreleased

- The guide is also a website. MkDocs Material builds these same pages for GitHub Pages. Preview with `mkdocs serve`. See [Contributing](CONTRIBUTING.md).
- The README links to that website with a read-online badge. The site home page leaves the badge out.
- Added a 1280×640 share image at `assets/social-preview.png`. The site puts it on every page as the Open Graph and Twitter card. The GitHub repository social preview is uploaded by hand.
- The website home page leads with the banner and the four levels. The guide map no longer repeats that banner. Section overviews in the sidebar are labeled Overview, and Explorer stays in the learning-path list. Wide tables scroll inside the page.
- The website home page no longer repeats the title under the banner. The four levels are cards, with the level name and the "start here if you" and "you will be able to" lines from the table. The GitHub README still shows the title and the pills.

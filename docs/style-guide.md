<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-dark.png">
    <img src="../assets/banner-light.png" alt="agentsphere" width="100%">
  </picture>
</p>

<p>
  <a href="../paths/power-user/README.md"><img src="../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Style guide

<p><strong>You are here:</strong> Style guide · <a href="../paths/power-user/README.md">Power user</a><br>
<strong>Next:</strong> <a href="../CONTRIBUTING.md">Contributing</a></p>


One visual system, so a page added in six months still looks like it belongs.

| <img src="../assets/native/path.svg" width="17" alt=""> Path | Power user |
| :--- | :--- |
| <img src="../assets/native/time.svg" width="17" alt=""> Time | About 10 minutes |
| <img src="../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [Contributing](../CONTRIBUTING.md) |

## Name and mark

The name in prose is `agentsphere`, one word. The wordmark is `Agentsphere`: `Agent` in navy on a light page and white on a dark page, `sphere` in orange. The mark is the owner's artwork: a white robot head, dark visor, orange eyes, an orange antenna, and circuit traces, on an orange disc. Light pages use the navy crescent. Dark pages use the white crescent, and `sphere` keeps its orange glow. The files are that artwork, cropped, with the page color removed. Do not redraw them.

| File · Role |
| :--- |
| <strong>[logo-dark.png](../assets/logo-dark.png), [logo-light.png](../assets/logo-light.png)</strong><br>App-icon mark, 640×640. Transparent outside the disc |
| <strong>[banner-dark.png](../assets/banner-dark.png), [banner-light.png](../assets/banner-light.png)</strong><br>Masthead. Light is 1600×542, dark is 1600×546. Transparent |
| <strong>[social-preview.png](../assets/social-preview.png)</strong><br>Share image, 1280×640. Dark page color, the mark, and the four levels |
| <strong>[badges/](../assets/badges/README.md)</strong><br>README pills, and the four level marks: Explorer, Builder, Operator, Power user |
| <strong>[assets/sections/](../assets/sections/README.md)</strong><br>Section openers, 1660×376. The mark on the right is the same circle. Light and dark pair |
| <strong>[assets/diagrams/](../assets/diagrams/README.md)</strong><br>Architecture figures, 830 wide. Light and dark pair |

The README chooses the light or dark masthead with a `<picture>` element and `prefers-color-scheme`. The accessible name of the image is `Agentsphere. AI agents repository.` The icon is transparent outside the disc. The tagline `AI AGENTS REPOSITORY` sits between two thin orange rules.

## Palette

| Token · Hex · Role |
| :--- |
| <strong>Navy</strong><br>**Hex** — `#10243F`<br>**Role** — Crescent, visor, structure, light-theme dots |
| <strong>Orange</strong><br>**Hex** — `#F5A31A`<br>**Role** — Disc, antenna, eyes, wordmark, rules |
| <strong>Deep orange</strong><br>**Hex** — `#C96E00`<br>**Role** — Second accent on a light figure |
| <strong>Cream</strong><br>**Hex** — `#FFE0B0`<br>**Role** — Second accent on a dark figure |
| <strong>Ink</strong><br>**Hex** — `#1F2328`<br>**Role** — Primary text on the light figure |
| <strong>Graphite</strong><br>**Hex** — `#424A53`<br>**Role** — Secondary text on the light figure |
| <strong>Paper text</strong><br>**Hex** — `#E6EDF3`<br>**Role** — Primary text on the dark figure |
| <strong>Mist</strong><br>**Hex** — `#C9D1D9`<br>**Role** — Secondary text on the dark figure |
| <strong>Hairline</strong><br>**Hex** — `#D0D7DE` / `#30363D`<br>**Role** — Rules on light / dark figures |

The masthead, section openers, and diagrams have a transparent background. GitHub’s page shows through: `#ffffff` in light theme, `#0d1117` in dark theme. Do not paint a dark panel behind the type. Orange is for marks, dots, and the word `sphere`, not for a paragraph on white. Each figure ships two files, and the page chooses with `<picture>`.

## Diagram anatomy

Every architecture SVG shares:

- A viewBox 830 wide, so a font size is the size GitHub shows in a README column
- A title at 36px, item names at 28px, gloss at 18px, and nothing under 16px
- Few words on each line. A name and one gloss, not a paragraph
- A short accent bar or a colored dot, not a filled card
- A transparent canvas. No full-bleed rectangle
- A light file (`-light.svg`) and a dark file (`-dark.svg`)

Architecture lessons use a source SVG pair and an editable Mermaid file under `assets/flows/`. Three overview figures are SVG only, because they are maps rather than a second copy of a lesson: [harness-hero-light.svg](../assets/diagrams/harness-hero-light.svg), [journey-map-light.svg](../assets/diagrams/journey-map-light.svg), and [landscape-light.svg](../assets/diagrams/landscape-light.svg). Pairs live in the [diagram atlas](diagrams.md). Keep the SVG labels and flow source in agreement.

## Responsive layouts

Start a lesson summary with the icon and `Path` in the first cell. Copy the pattern from [Explorer](../paths/explorer/README.md). Keep short two-column tables. For wider comparisons use one column with headings separated by ` · `. Start a record with `<strong>` around its subject. Separate fields with `<br>`. For three or more fields repeat each subsequent label in bold followed by ` — ` and its value. GitHub wraps these records, and Pages rebuilds the table for wider columns.

For a flowchart, add a Mermaid comment for each route or group. The website uses the node labels, the order in the comment and the icons bundled with Material. The same layout generates the two image widths for GitHub. A route connects consecutive steps. A group shows choices or parallel workers without implying an order.

<blockquote lang="text"><samp>flowchart LR<br>
&nbsp;&nbsp;Read["Read the note"] --&gt; Check["Check the source"]<br>
&nbsp;&nbsp;%% route Review | Read/notebook-outline Check/file-check-outline | Stop if the source is missing.</samp></blockquote>

Include every node. Use `@NodeId` in the title to reuse a parent label. Describe any loop or condition that a linear route cannot show. Keep a new overview's label and caption pairs in the SVG and assign their icons in `hooks/visuals.py`. Check narrow and wide reading columns in both themes.

## Page anatomy

1. For lessons that open with a detailed workflow, place it after the title and introduction so a phone reader can see the task first. Otherwise use a centered section or diagram image, `width="100%"`, with alt text, inside `<picture>` so the dark file loads when `prefers-color-scheme: dark`. The `img` fallback is the light file.
2. Level badges for every path named in the meta table, from [assets/badges/](../assets/badges/README.md). Each badge links to its guide: [Explorer](../paths/explorer/README.md), [Builder](../paths/builder/README.md), [Operator](../paths/operator/README.md), or [Power user](../paths/power-user/README.md).
3. One H1.
4. A three-row meta table: path, time, prerequisites.
5. "What you will be able to do."
6. The teaching, with claim callouts.
7. "Check yourself."
8. "Sources."
9. "Continue," then the footer links.

Callouts use GitHub alerts:

[Open style-guide.md to copy the source](../assets/examples/style-guide.md.txt)

<blockquote lang="markdown"><samp>&gt; [!NOTE]<br>
&gt; **Per post.** …<br>
<br>
&gt; [!TIP]<br>
&gt; **Established.** …<br>
<br>
&gt; [!WARNING]<br>
&gt; **Check this before you route traffic or install it.** …</samp></blockquote>

## Voice

Plain sentences. Define a term the first time a page uses it, even if the glossary also defines it. Put numbers in tables with a status column. Leave a post's jokes in the post. Write the page as a field guide.

## GitHub rendering

- Keep Mermaid flow sources in `assets/flows/`. Run `python -m hooks.artwork` to refresh the repository images.
- Node labels with `/`, `:`, or `()` are quoted.
- SVG uses presentation attributes, system sans-serif, and no scripts, external images, or `foreignObject`.
- Diagram and masthead text is at least 16px inside an 830-wide viewBox. Raster a new figure at 830px wide on white and on `#0d1117` before you call it done.
- Internal links are relative. From `docs/00-foundations/a-page.md`, assets are `../../assets/...` and the references page is `../references.md`.

## Check yourself

1. Which file is the hero, and which file is the mark?
2. What has to be updated together when a routing diagram changes?
3. Why does each diagram ship a light file and a dark file?

## Continue

- [Contributing](../CONTRIBUTING.md)
- [Diagram atlas](diagrams.md)

---

[Map](README.md) | [Paths](learning-paths.md) | [Glossary](glossary.md) | [References](references.md)

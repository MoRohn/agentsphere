<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../assets/native/knowledge-flow-phone.svg">
  <source media="(min-width: 661px)" srcset="../assets/native/knowledge-flow-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../assets/diagrams/knowledge-flow-dark.svg">
  <img src="../assets/diagrams/knowledge-flow-light.svg" alt="Six moves: question, notes, sources, write back, reflect, next run." width="100%">
</picture>
</p>

<p>
  <a href="../paths/explorer/README.md"><img src="../assets/badges/level-explorer.svg" alt="Explorer" height="28"></a>
  &nbsp;
  <a href="../paths/builder/README.md"><img src="../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
  &nbsp;
  <a href="../paths/operator/README.md"><img src="../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
  &nbsp;
  <a href="../paths/power-user/README.md"><img src="../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# How to read agentsphere

<p><strong>You are here:</strong> How to read agentsphere · <a href="learning-paths.md">Every level</a><br>
<strong>Next:</strong> <a href="learning-paths.md">Learning paths</a></p>


The pages teach. The labels tell you how much weight a sentence can hold.

| <img src="../assets/native/path.svg" width="17" alt=""> Path | Every path starts here if you will quote the guide |
| :--- | :--- |
| <img src="../assets/native/time.svg" width="17" alt=""> Time | About 8 minutes |
| <img src="../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | Nothing |

## Three labels

| Label · Use it when · Example |
| :--- |
| <strong>**Established**</strong><br>**Use it when** — A source supports this precise statement under named conditions<br>**Example** — The MCP July revision documents request-scoped capabilities. This says nothing about a particular client build. |
| <strong>**Per post**</strong><br>**Use it when** — A linked post is the only evidence used for this claim<br>**Example** — A gateway claims automatic fallback. |
| <strong>**Synthesis**</strong><br>**Use it when** — The guide proposes an interpretation, decision rule or exercise<br>**Example** — Test the route with synthetic data before allowing private documents. |

A specification establishes a contract. A maintainer's test establishes what the team reports for that setup. An independent replication requires a separate test. Name the task, version and baseline when they affect the conclusion. An unresolved claim without a source is a gap. Do not label it “per post.”

See the [evidence record](references.md#evidence-record) for the source, date, limits and page behind each major revision. For example, Microsoft's own [reported measurements](05-runtime-infra/efficient-inference.md) support an upper endpoint in a range. They do not predict your energy use.

> [!NOTE]
> **Per post** means the claim is kept on purpose. Social posts are how this guide hears about new work. They are a weak place to stop.

## What a citation looks like

Inline, name the author and link the status:

[@fleyta88](https://x.com/fleyta88/status/2108619644399415565) describes a research agent that searches a wiki before it searches the web (per post).

At the bottom of a page, the source list names the author and links the post:

- [@fleyta88](https://x.com/fleyta88/status/2108619644399415565) — 2026-10-09. Wiki-memory loop.

The full list is [Evidence and sources](references.md).

## What this guide will not fill in

- Destination URLs that a post left shortened.
- Benchmarks the post stated and no primary source here confirms.
- Unspecified routing strategies, the bodies of the unnamed motion repositories, or the feature lists of products that were only @-mentioned.
- Exploit steps, payloads, or instructions for drawing down other people's free quotas.

When a primary source and a post disagree, the page says so and links both. The [LittleBit](05-runtime-infra/efficient-inference.md) page is the worked example: the post describes a bitwise XOR core, and the paper describes binarized factors plus scaling.

## How the repository is the example

| Piece · In the Karpathy-style story · In this repo |
| :--- |
| <strong>Raw</strong><br>**In the Karpathy-style story** — `raw/`<br>**In this repo** — The original post, linked from the page |
| <strong>Wiki</strong><br>**In the Karpathy-style story** — `wiki/`<br>**In this repo** — [`docs/`](README.md) |
| <strong>Schema</strong><br>**In the Karpathy-style story** — rules for edits<br>**In this repo** — [CONTRIBUTING.md](../CONTRIBUTING.md) |

You are encouraged to read a page, open the post, and correct the page if the distillation drifted. That correction is the system working.

## Check yourself

1. Which label belongs on a speedup that appears only in a post?
2. Where does the explanation live, and where do you open the original post?
3. What should you do with a shortened link the post did not expand?

## Continue

- Next: [Learning paths](learning-paths.md)
- Map: [All sections](README.md)

---

[Map](README.md) | [Paths](learning-paths.md) | [Glossary](glossary.md) | [References](references.md)

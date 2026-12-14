<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/wiki-memory-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/wiki-memory-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/wiki-memory-dark.svg">
  <img src="../../assets/diagrams/wiki-memory-light.svg" alt="Wiki memory" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Playbook · Research agent

<p><strong>You are here:</strong> Research agent · <a href="../../paths/power-user/README.md">Power user</a><br>
<strong>Next:</strong> <a href="../01-agent-patterns/how-agents-remember.md">How agents remember</a></p>


Stand up the smallest version of raw, wiki, and schema. Use it on a question you actually have.

The notes file in the [Builder guide](../../paths/builder/README.md) is one page and nothing else. Start there if you do not have a folder layout yet. This playbook is that page grown into raw sources, a wiki, and rules.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Power user |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 90 minutes the first time |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [Wiki memory](../01-agent-patterns/wiki-memory.md) |
| <img src="../../assets/native/produces.svg" width="17" alt=""> Produces | A folder layout, seven rules, and one page written from a real source |

This is synthesis on top of [@fleyta88](https://x.com/fleyta88/status/2108619644399415565). The post names the three pieces. The files below are a concrete way to keep them. They are not a recovered Karpathy repository.

## 1. Make the folders

<blockquote lang="text"><samp>research/<br>
&nbsp;&nbsp;raw/                 evidence, append-only<br>
&nbsp;&nbsp;&nbsp;&nbsp;inbox/             posts, pdfs, clips, as they arrived<br>
&nbsp;&nbsp;wiki/                maintained pages<br>
&nbsp;&nbsp;&nbsp;&nbsp;index.md<br>
&nbsp;&nbsp;&nbsp;&nbsp;log.md             one line per run: date, question, pages touched<br>
&nbsp;&nbsp;SCHEMA.md            the rules below</samp></blockquote>

Keep `raw/` boring. A file's name can include the date and the author. Do not summarize inside `raw/`. The summary is a wiki page.

## 2. Write the schema on one screen

Put these rules in `SCHEMA.md`. Edit them when they fail you. Do not keep a second copy in a chat.

1. Search `wiki/` before opening `raw/`.
2. If the wiki answers with a current, authorized source revision, record the match in `log.md` and stop. Treat uncertain freshness as a gap.
3. If it does not, read the smallest raw set that could answer, then write or update one page.
4. Every non-obvious claim on that page has a source path or URL, and a status: established, per post or synthesis.
5. Gaps are a heading, not an absence. Stale claims get corrected in place, with the new source, and the old source stays linked.
6. `raw/` is not rewritten to match the conclusion.
7. Stop when the page exists and the log line is written. A second pass needs a new question.

## 3. Give the agent a standing prompt

Short on purpose:

<blockquote lang="text"><samp>You are maintaining research/wiki using research/SCHEMA.md.<br>
Search the wiki before the raw files.<br>
Update only when needed. Reopen the result and log the decision.<br>
Use per post only for a claim you can trace to a specific post.<br>
Do not invent URLs, numbers, or repository names.</samp></blockquote>

The procedure lives in the schema. The prompt only points at it. That split is [prompts and skills](../03-prompting-skills/prompts-and-skills.md).

## 4. Run one question

Pick a question you cannot answer from memory. A good first question, if you are using this repository as the corpus: "What does the OmniRoute post claim about keys, and what has this guide refused to confirm?"

Watch the trajectory.

| You want to see | You want to stop the run if |
| --- | --- |
| A wiki search first | It opens raw files before looking |
| One page checked or updated | It answers only in the chat |
| A gap written down | It fills the gap with a plausible URL |
| A log line | It starts a second, unrequested research pass |

## 5. Ask the same question tomorrow

Repeat with the same source and then a replacement. With M1 followed by M2 from [Explorer](../../paths/explorer/README.md), the old Monday note must give way to Tuesday and an unknown room. Check both the saved page and the next answer. If Monday returns, inspect the index and cached summaries. Compare total read and maintenance cost against fresh lookup using [evals](../06-evals/index.md).

## 6. Cite it the way this guide does

When the source is someone else's post, link the status, mark the claim **per post**, and add the post to [Evidence and sources](../references.md) if it shaped a page. The rules are in [CONTRIBUTING](../../CONTRIBUTING.md). Your personal wiki can be looser. The moment other people will read it, use the same claim labels.

## Check yourself

1. Which directory is append-only?
2. What does the second run have to do differently from the first?
3. Where do the rules live, and where do they not live?

## Sources

- [@fleyta88](https://x.com/fleyta88/status/2108619644399415565) — the three-piece pattern, per post.
- The folder names, the seven rules, and the prompt are synthesis.

## Continue

- [How agents remember](../01-agent-patterns/how-agents-remember.md)
- [Skills and craft](skills-and-craft.md)
- [Compounding wiki case study](../08-case-studies/compounding-wiki.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

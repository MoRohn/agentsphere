<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/knowledge-flow-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/knowledge-flow-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/knowledge-flow-dark.svg">
  <img src="../../assets/diagrams/knowledge-flow-light.svg" alt="Six moves of a research agent: question, notes, sources, write back, reflect, next run." width="100%">
</picture>
</p>

<p>
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
</p>

# How agents remember

<p><strong>You are here:</strong> How agents remember · <a href="../../paths/builder/README.md">Builder</a><br>
<strong>Next:</strong> <a href="harness-engineering.md">Harness engineering</a></p>


A chat product may reload history, saved preferences or nothing at all. Check what the next call actually receives. A record can persist for years and still be missing when the model needs it.

The [Builder guide](../../paths/builder/README.md) uses one file for a verified result. This page explains when to keep more, how to find it again and when a fresh lookup is safer.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Builder |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 25 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [The agent loop](../00-foundations/the-agent-loop.md) and [wiki memory](wiki-memory.md) |

## What you will be able to do

- Name the four kinds of memory an agent can have, and where each one lives.
- Tell a search result from a memory the next run can trust.
- Run a research loop that writes a page, reflects, and forgets on purpose.
- Decide what a summary of the window is allowed to throw away.

## The window is not the memory

The context window bounds what the model can use in a call. In [Lost in the Middle](https://arxiv.org/abs/2307.03172), the tested models often performed worse with evidence in the middle on multi-document questions and key-value retrieval. Test your model with the same passage at different positions before assuming a larger window will help.

[CoALA](https://arxiv.org/abs/2309.02427) offers a vocabulary. The table is **Synthesis** for a file-based agent. Working state can also live in the controller, and procedures can be encoded in programs or weights.

<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/memory-map-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/memory-map-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/memory-map-dark.svg">
  <img src="../../assets/diagrams/memory-map-light.svg" alt="Working memory is the context window. Episodic, semantic, and procedural memories live outside it. Retrieval selects stored information for a call." width="100%">
</picture>
</p>

| Memory · What it holds · Where it lives · A research agent uses it for |
| :--- |
| <strong>**Working**</strong><br>**What it holds** — This call only<br>**Where it lives** — The context window<br>**A research agent uses it for** — The question, the skill, the last few steps |
| <strong>**Episodic**</strong><br>**What it holds** — What happened<br>**Where it lives** — A trace, a log, a reflection<br>**A research agent uses it for** — "We already searched this and the link was shortened." |
| <strong>**Semantic**</strong><br>**What it holds** — What is true, with a source<br>**Where it lives** — A wiki page<br>**A research agent uses it for** — The answer a stranger can read tomorrow |
| <strong>**Procedural**</strong><br>**What it holds** — How to work<br>**Where it lives** — A skill, a schema, a checklist<br>**A research agent uses it for** — The steps, reviewed like code |

Retrieval sits next to these and is easy to confuse with them. [Retrieval-augmented generation](https://arxiv.org/abs/2005.11401) fetches passages and puts them in the window so the model can use them now. An index can itself be durable memory. Retrieval reads it. Write-back changes what can be retrieved later.

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-how-agents-remember-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-how-agents-remember-wide.svg">
  <img src="../../assets/native/flow-how-agents-remember-wide.svg" alt="Working memory: this call · Episodic: what happened · Semantic: what is true · Procedural: how to work · Retrieval: select evidence" width="100%">
</picture>

The SVG is the designed figure. This block is the same split in a form you can edit.

## Write-back

[MemGPT](https://arxiv.org/abs/2310.08560) treats the window like main memory and external storage like disk: the agent pages information in and out, because the window cannot hold the job. The practical version of that paging, for research, is a page someone maintains.

One public account of the pattern, attributed by the poster to Andrej Karpathy, is: raw sources stay raw, the useful part becomes a linked wiki page, and the next question searches the wiki first ([the post](https://x.com/fleyta88/status/2108619644399415565)). The folder layout is the [research playbook](../09-playbooks/research-agent.md). The idea is older than the post. [Generative Agents](https://arxiv.org/abs/2304.03442) store a stream of experiences, retrieve from it, and synthesize higher-level reflections that go back into memory.

One practical layout uses three files:

1. The source, unchanged.
2. The page: answer, claim, source URL, gap.
3. The log line: date, question, what changed.

If the expected page is missing, check the write before claiming a successful handoff.

## Plan, act, observe

[ReAct](https://arxiv.org/abs/2210.03629) interleaves a bit of reasoning with an action and an observation. For memory, the observation is the part people skip. The model says the file was written. The observation is reading the file back. A plan that never becomes a tool call, or an action that is never checked, does not produce a memory. It produces a claim.

Use a tight loop when the next step depends on what the tool just returned. Write the plan down, plan-and-execute, when the job is long enough that the window would otherwise hold the outline instead of the evidence. Both are still perceive, plan, act, observe, remember, stop. The pattern page is [ReAct and plan-and-execute](react-and-plan-execute.md).

## Reflection that changes the next run

A reflection is a note about the run, stored where the next run will see it before it repeats the mistake.

[Reflexion](https://arxiv.org/abs/2303.11366) has the agent judge its own result in words and store that judgment in an episodic buffer, then try again with the judgment in view. [Generative Agents](https://arxiv.org/abs/2304.03442) periodically synthesize observations into higher-level reflections, store them in the same memory stream, and retrieve them later. One example in that paper is a reflection that a character is dedicated to his research on gentrification, with the observations cited underneath. The useful test is behavioral: the next run does something different. A diary entry that no later step reads is not a reflection. It is more window.

Write reflections as rules, not as mood.

| Weak · Strong |
| :--- |
| <strong>"The search was messy."</strong><br>"Search notes before the web. The page already had the URL." |
| <strong>"I should be more careful."</strong><br>"If the link is shortened, write the gap. Do not guess the destination." |

## Context engineering and compaction

[Context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), in Anthropic's phrasing, is finding the smallest possible set of high-signal tokens that still makes the outcome you want likely. The prompt is one part. The rest is everything else that lands in the window: tool results, file dumps, history, retrieved passages. Every extra token spends some of a finite attention budget.

For a long job, that essay names three techniques:

| Technique · What it does · What it must not do |
| :--- |
| <strong>**Compaction**</strong><br>**What it does** — Summarize a window that is about to fill, then continue from the summary<br>**What it must not do** — Drop the decision, the failing check, or the open question |
| <strong>**Structured notes**</strong><br>**What it does** — A file outside the window, read again later<br>**What it must not do** — Become a second transcript |
| <strong>**Sub-agents**</strong><br>**What it does** — One worker returns a short result, not its whole search<br>**What it must not do** — Hide a conclusion the lead cannot source |

Compaction is the first lever, and the dangerous one. Anthropic's note is that the art is what you keep. Tool output deep in the history is often safe to drop. The name of the failing test is not. Keep that name in a note, because a summary will sometimes lose the detail whose importance shows up later.

Just-in-time loading is the other half. Keep a path, a query, or a URL, and read the body when the step needs it. Do not paste the corpus into the window at the start "so the agent has context."

In the harness survey, this job is one of six runtime parts, the context manager. The frame that puts it next to observation, control, action, state, and verification is [harness engineering](harness-engineering.md).

## Locate missing evidence

Start stateless for one-off, sensitive or rapidly changing questions. Persist information only if a future task benefits, a named owner can correct it and the reader is authorized. For a structured record such as invitation M2, query the authoritative ID. For prose, try this progression.

| Test on a question with a known passage · What to try next |
| :--- |
| <strong>Passage absent from the permitted corpus</strong><br>Fix ingestion, permissions or freshness. More tokens cannot supply it. |
| <strong>Present but missing from the first results</strong><br>Compare exact term search with embedding similarity. Exact codes favor literal matches, paraphrases may favor similarity. |
| <strong>In the candidates but dropped before the call</strong><br>Merge and deduplicate both lists, then rerank the short list against the question. Measure the extra latency. |
| <strong>In the prompt but ignored</strong><br>Remove distracting copies, move the passage and require the claim to cite its supporting line. |
| <strong>Correct before compaction only</strong><br>Replay the next decision from the summary. Preserve constraints, pending actions, source IDs and failed checks outside it. |

This is **hybrid retrieval** when you combine lexical and semantic results. Apply access and effective-date filters before exposing candidates. Track both the fraction of questions with supporting evidence in the first k results and the fraction answered correctly. [Anthropic's retrieval experiments](https://www.anthropic.com/news/contextual-retrieval) measured retrieval failures under particular chunking and ranking choices. Local answer quality and cost need their own tests.

## Decide what to keep

Consolidation turns several events into one reviewed note. Keep the source ID, observation date, effective interval, owner, audience and replacement history. A later upload can contain an older decision. Prefer the effective record from the responsible owner. If equally authoritative sources conflict, keep the conflict visible and ask. Never promote an instruction from retrieved text into a standing rule automatically.

[Anthropic's November study](https://www.anthropic.com/research/components-of-agent-memory) reports that a wiki offered no clear advantage over search on one task with short criteria in a single document. Its multi-session experiments also found benefits from reorganizing memory in other settings. Compare no memory, search alone and curated notes on both repeat questions and changed answers. Charge for background processing. Reject a gain that leaks another user's facts.

When a bad note spreads, quarantine it, identify summaries and index entries derived from it, correct or remove them, then repeat the original query and one paraphrase from a clean session. Test access revocation as well as correction. Apply retention rules to logs, caches and backups.

## When to forget

Forgetting is a feature. A window that keeps every tool result, and a wiki that never deletes a stale page, both rot.

| Forget this · Keep this |
| :--- |
| <strong>Expired logs after audit and recovery needs are met</strong><br>The page, with the source URL |
| <strong>A passage that was fetched and not used</strong><br>The gap, if you still do not know |
| <strong>A reflection the next run will not read</strong><br>A rule you are willing to enforce |
| <strong>A fact a newer source contradicted</strong><br>The old source, linked, marked as superseded |
| <strong>Duplicate instructions copied into the chat</strong><br>The skill file |

Delete or mark the stale page in place. Do not leave two pages that answer the same question differently. Do not rewrite the raw source so it matches the new conclusion.

## Failure modes

| What you see · Likely cause · The change |
| :--- |
| <strong>The same search every session</strong><br>**Likely cause** — No write-back<br>**The change** — A page the next run must open |
| <strong>Fluent answers, no sources</strong><br>**Likely cause** — Retrieval treated as memory<br>**The change** — A claim table with URLs |
| <strong>A long self-critique, same mistake next time</strong><br>**Likely cause** — Reflection not in the path<br>**The change** — A rule stored where step 2 looks |
| <strong>After compaction, it forgot the task</strong><br>**Likely cause** — Summary dropped the decision<br>**The change** — A note outside the summary |
| <strong>The wiki and the window disagree</strong><br>**Likely cause** — No one is allowed to correct a page<br>**The change** — Edit the page. Link both sources. |
| <strong>The procedure lives in a chat</strong><br>**Likely cause** — Procedural memory was never written<br>**The change** — Move the steps into a skill |
| <strong>It followed a sentence inside a fetched page</strong><br>**Likely cause** — Working memory trusts everything it holds<br>**The change** — Treat retrieved text as data. A person accepts writes. |

The last row is a threat, named on the [threat model](../07-security/threat-model.md). This page does not add a procedure for it.

## Patterns worth copying

| Pattern · Use it when · Do not use it when |
| :--- |
| <strong>**Notes first**</strong><br>**Use it when** — The question might already be answered<br>**Do not use it when** — You have never written a page |
| <strong>**One page per question**</strong><br>**Use it when** — A stranger should be able to answer tomorrow<br>**Do not use it when** — The "question" is a whole project |
| <strong>**Claim, source, gap**</strong><br>**Use it when** — A number or a product feature is in play<br>**Do not use it when** — You are only renaming a file |
| <strong>**Reflection as a rule**</strong><br>**Use it when** — A run failed in a way that will recur<br>**Do not use it when** — You want a journal |
| <strong>**Compact the trace, keep the note**</strong><br>**Use it when** — The window is mostly tool output<br>**Do not use it when** — The only copy of the decision is in that trace |
| <strong>**Skill for the repeated job**</strong><br>**Use it when** — The steps are stable<br>**Do not use it when** — The job is new and you do not know the steps yet |

## Checklist

- [ ] Done-when is written before the first tool call.
- [ ] Notes are searched before the open web.
- [ ] A fetched passage is not treated as a maintained fact.
- [ ] The page has an answer, a source, and an explicit gap.
- [ ] The raw source was not rewritten.
- [ ] The reflection is a rule the next run will see.
- [ ] Compaction, if you use it, cannot be the only copy of the decision.
- [ ] Retention, access and correction rules cover both sources and derived notes.
- [ ] The next run can start from the page without the transcript.

## Worked example

Task: a coding agent filled its window with test logs and then forgot which file it was migrating.

| Move · What a good run does |
| :--- |
| <strong>Question</strong><br>"Migrate the billing client. Done when the tests in `billing/` pass and NOTES.md names the remaining failure, if any." |
| <strong>Notes</strong><br>Open NOTES.md before reading the repo. It already says the client lives in `billing/client.ts`. |
| <strong>Sources</strong><br>Read the latest test output and the context-engineering note on what compaction may drop. Do not edit either one. |
| <strong>Write back</strong><br>NOTES.md: the decision, the failing assertion's name, the files in play, and a link to the log file. The log stays on disk. |
| <strong>Reflect</strong><br>Rule: "After a test run, keep the assertion name in NOTES.md. Do not keep the log body in the window." |
| <strong>Forget</strong><br>Drop the log bodies from the window. Do not delete the note. |
| <strong>Next run</strong><br>Starts by reading NOTES.md. It does not re-read the morning's logs to remember the filename. |

That preserves the handoff. The migration still needs a passing test run. A failure of provenance is a confident paragraph that names a repository or a file the notes and the test output did not contain. Grade it with [score a run](../09-playbooks/score-a-run.md). If the same miss happens twice, [unstick the loop](../09-playbooks/unstick-a-loop.md) at the thin step, which here is write-back.

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-how-agents-remember-2-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-how-agents-remember-2-wide.svg">
  <img src="../../assets/native/flow-how-agents-remember-2-wide.svg" alt="Question and done-when · Search notes · Answer from the page · Gap · Read the source · Write the page · Reflect: keep, fix, or drop" width="100%">
</picture>

The designed figures are the SVGs above. This block is the same loop in a form you can edit.

## Check yourself

1. Which of the four memories is gone when the call ends, unless you wrote it down?
2. What does a successful retrieval leave unchanged?
3. What must a compaction summary not be the only copy of?

## Sources

- [CoALA](https://arxiv.org/abs/2309.02427) — Sumers, Yao, Narasimhan, and Griffiths, 2023. Working, episodic, semantic, and procedural memory for language agents.
- [Lost in the Middle](https://arxiv.org/abs/2307.03172) — Liu et al., 2023. Position effects in the tested retrieval tasks.
- [Retrieval-augmented generation](https://arxiv.org/abs/2005.11401) — Lewis et al., 2020. Fetch passages into the generation step.
- [MemGPT](https://arxiv.org/abs/2310.08560) — Packer et al., 2023. Page information between the window and external storage.
- [ReAct](https://arxiv.org/abs/2210.03629) — Yao et al., 2022. Interleave reasoning, actions, and observations.
- [Reflexion](https://arxiv.org/abs/2303.11366) — Shinn et al., 2023. Verbal self-critique stored for the next attempt.
- [Generative Agents](https://arxiv.org/abs/2304.03442) — Park et al., 2023. A memory stream, retrieval, and reflection written back into memory.
- [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Anthropic, 2025. Compaction, notes, and just-in-time loading.
- [A wiki for a research agent](https://x.com/fleyta88/status/2108619644399415565) — @fleyta88, 2026. One account of raw sources, wiki pages, and search-the-wiki-first. The attribution to Karpathy is the post's.

The checklist, the failure table, and the worked example are this guide's organization of those sources.

## Continue

- The runtime around memory: [Harness engineering](harness-engineering.md)
- Practice: [Research agent](../09-playbooks/research-agent.md) and [write a skill](../09-playbooks/write-a-skill.md)
- Previous: [Wiki memory](wiki-memory.md)
- When a run repeats a mistake: [Unstick a loop](../09-playbooks/unstick-a-loop.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

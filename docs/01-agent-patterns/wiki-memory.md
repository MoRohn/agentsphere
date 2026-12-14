<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/wiki-memory-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/wiki-memory-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/wiki-memory-dark.svg">
  <img src="../../assets/diagrams/wiki-memory-light.svg" alt="Wiki memory: raw sources on the left, maintained pages on the right, and a loop that writes answers back." width="100%">
</picture>
</p>

<p>
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
</p>

# Wiki memory

<p><strong>You are here:</strong> Wiki memory · <a href="../../paths/builder/README.md">Builder</a><br>
<strong>Next:</strong> <a href="how-agents-remember.md">How agents remember</a></p>


Make the agent write something worth remembering. The next question searches that writing first.

A single notes file is enough to feel this. The [Builder guide](../../paths/builder/README.md) stops there on purpose. This page grows that file into raw sources, wiki pages, and rules, so a later run can search what you already decided.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Builder |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 25 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [ReAct and plan-and-execute](react-and-plan-execute.md) |

## What you will be able to do

- Explain raw, wiki, and schema.
- Run the compounding loop on a question of your own.
- Say how this differs from fetching passages into a prompt.

## The problem, as the post tells it

[@fleyta88](https://x.com/fleyta88/status/2108619644399415565) describes a workflow the post attributes to Andrej Karpathy (per post). The loop it wants to retire is:

> search, then answer, then forget, then search again

In that loop the work product is a chat. A hundred questions leave a hundred transcripts. The alternative in the post:

- Raw sources stay raw.
- The agent reads them and turns the useful parts into linked wiki pages.
- The next question searches the wiki first.
- A gap sends the agent back to the sources.
- The answer is written into the wiki.
- The next run starts ahead of this one.

The post's architecture, in its own words, is three pieces: `raw/` as the source of truth, `wiki/` as maintained knowledge, and a schema for how updates happen. Search still matters. It stops being the whole product.

> [!NOTE]
> **Established.** [Karpathy’s own LLM Wiki note](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) describes sources, a maintained wiki and a schema. It is a design note. The particular demonstration retold in the post and the size of any gain remain unverified.

## Three pieces

| Piece · Job · Rule |
| :--- |
| <strong>**raw/**</strong><br>**Job** — Evidence, kept as it arrived<br>**Rule** — Append. Do not quietly rewrite. |
| <strong>**wiki/**</strong><br>**Job** — Pages a later run can open, link, and correct<br>**Rule** — Every non-obvious claim points at a raw source. |
| <strong>**schema**</strong><br>**Job** — The rules of the edit<br>**Rule** — Written down, short enough to follow when you are tired |

A page in the wiki is allowed to hold:

- A claim, with the source.
- Links to neighbor pages.
- An explicit gap ("the post does not name a repo").
- A correction, dated, when a later source disagrees.

## The loop

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-wiki-memory-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-wiki-memory-wide.svg">
  <img src="../../assets/native/flow-wiki-memory-wide.svg" alt="Question arrives · Search the wiki first · Missing or stale? · Answer from the pages · Read raw sources · Write the answer back · Link, note gaps, fix stale claims · Next run checks the revision" width="100%">
</picture>

The SVG at the top of this page is the same loop, drawn with the two stores on either side.

## What this is, next to RAG

**RAG** (retrieval-augmented generation) fetches passages and places them in the context window for this call. That is a strong way to ground one answer. It does not, by itself, leave a maintained conclusion.

The post argues that the wiki pattern is "bigger than just better RAG" (per post). The established distinction you can use without taking the slogan on faith:

| Compare · RAG · Wiki memory |
| :--- |
| <strong>Unit</strong><br>**RAG** — A retrieved passage<br>**Wiki memory** — A page someone, or something, maintains |
| <strong>When it is read</strong><br>**RAG** — At question time<br>**Wiki memory** — At question time, first |
| <strong>What the run leaves</strong><br>**RAG** — A transcript, plus whatever the index already held<br>**Wiki memory** — An updated page |
| <strong>Stale facts</strong><br>**RAG** — Can persist until the index refreshes<br>**Wiki memory** — Corrected in the page, with the new source |
| <strong>Search</strong><br>**RAG** — The product<br>**Wiki memory** — One tool inside the product |

Use retrieval to find the passage. Use the wiki so you do not have to rediscover the conclusion. The [research-agent playbook](../09-playbooks/research-agent.md) turns this table into folders and rules.

## How agentsphere follows it

| Karpathy-style piece, per the post · This repository |
| :--- |
| <strong>raw/</strong><br>The original post, linked from the page and listed in [references](../references.md) |
| <strong>wiki/</strong><br>[`docs/`](../README.md) |
| <strong>schema</strong><br>[CONTRIBUTING](../../CONTRIBUTING.md) |

The picture of that flow is [knowledge-flow-light.svg](../../assets/diagrams/knowledge-flow-light.svg), with a dark twin beside it. The four kinds of memory, retrieval, reflection, and compaction are [how agents remember](how-agents-remember.md). In the harness frame, this wiki is the state and artifact store, and the decision of what to load is the context manager: [harness engineering](harness-engineering.md). Saving a source without updating a page is the forgetful loop, wearing a git commit.

## A page worth writing

After a run, the wiki page should let a stranger answer the same question without the transcript. A reliable shape:

1. The question, in one sentence.
2. The answer, in a few sentences.
3. A claim table: claim, status, source URL.
4. Open gaps.
5. Links to the pages next door.

If you cannot fill the claim table, you are still in the chat.

## A page that passes

This is the shape, filled for a question the guide already answers. Copy the headings, not the conclusion, when the question is yours.

[Open wiki-memory.md to copy the source](../../assets/examples/wiki-memory.md.txt)

<blockquote lang="markdown"><samp># Does the OmniRoute post name a repository?<br>
<br>
## Answer<br>
Not on this page. The post's project link is shortened. This page does not guess the destination.<br>
<br>
## Claims<br>
| Claim | Status | Source |<br>
| --- | --- | --- |<br>
| OmniRoute is described as a local gateway that pools provider limits | per post | https://x.com/Bober_smart/status/2108293657552117850 |<br>
| A confirmed git URL was in the post | gap | the same post; the project link is shortened |<br>
<br>
## Gaps<br>
The repository URL. Do not replace this heading with a search result that merely shares the name.<br>
<br>
## See also<br>
Gateways and routing.</samp></blockquote>

A stranger can answer the question from the page. For this historical question the next run can reuse the dated finding. For a current repository URL, reopen the primary source. See [correction and retention](how-agents-remember.md#decide-what-to-keep).

## Check yourself

1. What are the three pieces, and which one is append-only?
2. A later post contradicts a wiki page. What do you change, and what do you leave?
3. Why can a perfect retrieval index still leave you with a hundred dead chats?

## Sources

- [@fleyta88](https://x.com/fleyta88/status/2108619644399415565) — 2026-10-09. The full pattern above, per post. Related post: [a status by @gippp69](https://twitter.com/gippp69/status/2106744347836153989).
- Established distinction between retrieving passages and maintaining a conclusion. The "bigger than better RAG" phrasing is the post's.

## Continue

- Next: [How agents remember](how-agents-remember.md)
- Then: [Tools and MCP](../02-tools-mcp/tools-and-mcp.md)
- Practice: [Research-agent playbook](../09-playbooks/research-agent.md)
- Case study: [Compounding wiki](../08-case-studies/compounding-wiki.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/wiki-memory-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/wiki-memory-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/wiki-memory-dark.svg">
  <img src="../../assets/diagrams/wiki-memory-light.svg" alt="Wiki memory diagram" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Case study · Compounding wiki

<p><strong>You are here:</strong> Case study · Compounding wiki · <a href="../../paths/power-user/README.md">Power user</a><br>
<strong>Next:</strong> <a href="../09-playbooks/research-agent.md">Research-agent playbook</a></p>


A retelling of a research agent that leaves pages behind, attributed by the poster to Andrej Karpathy.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Power user |
| :--- | :--- |
| <img src="../../assets/native/source.svg" width="17" alt=""> Source | [@fleyta88](https://x.com/fleyta88/status/2108619644399415565) |
| <img src="../../assets/native/posted.svg" width="17" alt=""> Posted | 2026-10-09, @fleyta88 |
| <img src="../../assets/native/concept.svg" width="17" alt=""> Concept | [Wiki memory](../01-agent-patterns/wiki-memory.md) |

## The situation

Research agents that only search and answer build a pile of chats. The post says the fix is to treat memory as files: raw sources untouched, a wiki of linked pages, and rules for the update. The next question hits the wiki first. Gaps go back to the sources. The answer is written back.

## Claims

| Claim · Status |
| :--- |
| <strong>The workflow is Karpathy's, as the poster understands a recent demonstration</strong><br>Per post. The post has no separate primary URL for the demo |
| <strong>raw/ is the source of truth, wiki/ is maintained knowledge, schema is the update rules</strong><br>Per post |
| <strong>The agent reads sources and writes linked pages</strong><br>Per post |
| <strong>The wiki is searched before new source work</strong><br>Per post |
| <strong>A hundred questions can leave a system, rather than a hundred chats</strong><br>Per post, as the poster's contrast |
| <strong>This is "bigger than just better RAG"</strong><br>Per post, as a slogan. The [concept page](../01-agent-patterns/wiki-memory.md) states a narrower, established distinction |

Related post: [a status by @gippp69](https://twitter.com/gippp69/status/2106744347836153989). This guide has not given that second post its own page.

## What to use

The three nouns, and the rule that the run is unfinished until a page exists. agentsphere uses them as the linked post, [`docs/`](../README.md), and [CONTRIBUTING](../../CONTRIBUTING.md).

## What to leave

The assumption that a longer wiki means better answers. [Karpathy’s design note and a correction exercise](../01-agent-patterns/wiki-memory.md) ground the architecture. Compare search alone and a maintained page on a repeat question and a changed answer. Include maintenance time. A cheaper stale answer fails.

## Sources

- [@fleyta88](https://x.com/fleyta88/status/2108619644399415565)

## Continue

- Practice: [Research-agent playbook](../09-playbooks/research-agent.md)
- Next study: [Managed workflows](managed-workflows.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

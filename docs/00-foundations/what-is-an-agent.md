<p align="center">
  <picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/sections/00-foundations-dark.png">
  <img src="../../assets/sections/00-foundations-light.png" alt="Foundations: what an agent is" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/explorer/README.md"><img src="../../assets/badges/level-explorer.svg" alt="Explorer" height="28"></a>
</p>

# What is an agent

<p><strong>You are here:</strong> What is an agent · <a href="../../paths/explorer/README.md">Explorer</a><br>
<strong>Next:</strong> <a href="the-agent-loop.md">The agent loop</a></p>


An **assistant** is a role a product plays for you. A **model** turns input into predictions. In the language-model agents covered here, software delegates some choices about what to do next to the model, acts in an environment and feeds the results back. A chat window can be the front door to any of these systems.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Explorer |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 15 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | Nothing |

## What you will be able to do

- Point at the six parts of an agent in a product you already use.
- Find the decision the model is allowed to make.
- See which part each reference is actually about.

## The six parts

These six are a way to look at a product. A later page, [Harness engineering](../01-agent-patterns/harness-engineering.md), uses a different list of six. That list is what the system around the model does. This list is what you can name while you are still looking at the product.

| Part · What it is · If it is missing |
| :--- |
| <strong>**Model**</strong><br>**What it is** — Proposes an action from the input it receives<br>**If it is missing** — You have a script, which can still be the right tool |
| <strong>**Instructions**</strong><br>**What it is** — The standing rules: role, format, what "done" means<br>**If it is missing** — The goal may be ambiguous |
| <strong>**Tools**</strong><br>**What it is** — Named operations, some of which change state: read, search, write, call an API<br>**If it is missing** — The model can only talk |
| <strong>**Memory**</strong><br>**What it is** — State that survives a step, and the state you mean to survive a session<br>**If it is missing** — The next run may need the same facts again |
| <strong>**Environment**</strong><br>**What it is** — Where the loop runs: a laptop, a CI job, a remote machine, a browser<br>**If it is missing** — You cannot say who can see the files or the keys |
| <strong>**Stop**</strong><br>**What it is** — The condition that ends the loop<br>**If it is missing** — The run continues until the budget does |

## How much choice does the job need?

**Synthesis.** We use the distinction in [Anthropic's engineering guide](https://www.anthropic.com/engineering/building-effective-agents). Usage varies across products.

| Job · Start with · Who chooses the route? |
| :--- |
| <strong>Copy a date from a known field</strong><br>**Start with** — Ordinary software<br>**Who chooses the route?** — The programmer |
| <strong>Extract dates from prose, validate them, then draft a reminder</strong><br>**Start with** — A workflow with one model call<br>**Who chooses the route?** — Code fixes the sequence even if the wording varies |
| <strong>Resolve inconsistent invitations by choosing which record to inspect next</strong><br>**Start with** — An agent with read access<br>**Who chooses the route?** — The model chooses among allowed actions after each observation |

A nightly script that runs tests and opens a pull request is still a workflow. A worker that uses a failure report to decide which test to run next has some **agency**. **Autonomy** is how far you let that choice go without another decision from you. You can delegate investigation and reserve the merge.

With the same inputs a deterministic check gives the same decision. A model may sample different proposals, and the environment can change between reads. Even a fixed workflow can therefore produce different outcomes. One successful repair shows capability. [Reliability](../06-evals/index.md) asks how often the whole system finishes safely across representative attempts.

## A miniature

Goal: "Turn these three posts into one page a teammate can trust."

| Part · In this miniature |
| :--- |
| <strong>Model</strong><br>Chooses whether to read another post or to write |
| <strong>Instructions</strong><br>Cite the URL. Mark unverified claims. One page, not three essays. |
| <strong>Tools</strong><br>Open a post, write a markdown file |
| <strong>Memory</strong><br>The page itself, plus a line in an index |
| <strong>Environment</strong><br>Your repo, on your machine or in a cloud run |
| <strong>Stop</strong><br>The page has sources, and every number is marked |

This repository uses that page layout. The long version is [wiki memory](../01-agent-patterns/wiki-memory.md).

## Where the references push

The ten posts from 8–10 October 2026 each lean on one part. The rest of the guide unpacks them. None of these one-liners are a verdict. They are a table of contents.

| Source · The part it presses on |
| :--- |
| <strong>[@fleyta88](https://x.com/fleyta88/status/2108619644399415565), wiki memory</strong><br>Memory as files, not as a longer transcript |
| <strong>[@ClaudeDevs](https://x.com/ClaudeDevs/status/2108591328732856655), managed workflows</strong><br>One plan across many models |
| <strong>[@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850), OmniRoute</strong><br>Tools and model access behind one local API |
| <strong>[@N01ennn](https://x.com/N01ennn/status/2108182955671580771), motion skills</strong><br>Instructions packaged as skills |
| <strong>[@ryancarson](https://x.com/ryancarson/status/2108286700468191266), cloud agents</strong><br>The environment: a seat on a laptop, or a remote run |
| <strong>[@oliviscusAI](https://x.com/oliviscusAI/status/2108786434991923251), [@thesupermannx](https://x.com/thesupermannx/status/2108098865073410484)</strong><br>The model, made cheap enough to run nearby |
| <strong>[@antigenco](https://x.com/antigenco/status/2108334286978113634), Antigen</strong><br>A loop whose side effects need a human gate |
| <strong>[@himanshubuildss](https://x.com/himanshubuildss/status/2108540618553356666)</strong><br>Libraries a builder's agent can copy from |
| <strong>[@ai_explorer25](https://x.com/ai_explorer25/status/2108746842620014807)</strong><br>People to read. Kept in the [community appendix](../community.md) |

## Check yourself

1. Name the six parts without looking at the table.
2. Take the last AI tool you opened. Which parts does it actually have?
3. Which reference is about memory, and which is about where the run happens?

## Sources

The six-part sketch is **Synthesis**. The rows above are signposts. Their claims are handled on the pages linked above.

## Continue

- Next: [The agent loop](the-agent-loop.md)
- The runtime around those parts: [Harness engineering](../01-agent-patterns/harness-engineering.md)
- Practice: [Your first agent](../09-playbooks/first-agent.md)
- Map: [Foundations](index.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

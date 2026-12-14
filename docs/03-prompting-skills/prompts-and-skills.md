<p align="center">
  <picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/sections/03-skills-dark.png">
  <img src="../../assets/sections/03-skills-light.png" alt="Prompting and skills" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
</p>

# Prompts and skills

<p><strong>You are here:</strong> Prompts and skills · <a href="../../paths/builder/README.md">Builder</a><br>
<strong>Next:</strong> <a href="creative-toolkits.md">Creative toolkits</a></p>


Put stable procedure in a skill, facts in a file, and secrets in a store the prompt cannot casually reprint.

**Why it matters.** A procedure that lives only in a long prompt is hard to review, and important steps can be missed. The [Builder guide](../../paths/builder/README.md) loads one `SKILL.md` into a working agent and leaves today's job in the message. This page is how to split the rest: system prompt, skill, task, and context.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Builder |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 15 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [Memory, tools, and planning](../00-foundations/memory-tools-planning.md) |

## What you will be able to do

- Name the four layers of instruction an agent is actually following.
- Decide what belongs in a skill instead of a longer system prompt.
- Review a third-party skill before it runs.

## Four layers

| Layer · Changes · Holds · Example |
| :--- |
| <strong>**System prompt**</strong><br>**Changes** — Rarely<br>**Holds** — Role, safety rules, definition of done<br>**Example** — "You maintain a wiki. Cite sources. Mark per-post claims." |
| <strong>**Skill**</strong><br>**Changes** — When the job type changes<br>**Holds** — Steps, checks, formats for one kind of work<br>**Example** — "To cite a source, follow this checklist." |
| <strong>**Task**</strong><br>**Changes** — Every run<br>**Holds** — The goal for this run<br>**Example** — "Update the gateway page from a new source." |
| <strong>**Context**</strong><br>**Changes** — Every step<br>**Holds** — Files, tool results, the plan<br>**Example** — The raw post, the current page |

**Synthesis.** Separate the layers so reviewers can change one at a time. Prompts express policy. The runtime must enforce access and consequences independently.

> [!TIP]
> Put stable guidance above the task and keep changing facts in a source you can update and check.

## What a skill contains

A useful skill is short enough to read in one sitting:

- When to use it, and when not to.
- Inputs it expects (paths, URLs, a brief).
- Steps, in order, each ending in something you can see.
- Checks it runs on its own output.
- Tools it is allowed to call.

The motion-design post is a catalog of skills aimed at one job: an agent writes the code, a skill sets timing and camera, an engine renders a video ([@N01ennn](https://x.com/N01ennn/status/2108182955671580771), per post). The catalog itself is the [creative toolkits](creative-toolkits.md) page. The pattern is the point, and it travels: code from the model, constraints from the skill, an artifact from a real renderer.

A plain Markdown procedure works when you explicitly load it. For discovery under the [Agent Skills specification](https://agentskills.io/specification), use a directory with a `SKILL.md` containing YAML front matter. The required `name` matches the directory and `description` helps the host choose when to load it. Hosts differ in resource loading and permission controls. Test a matching task and a near miss. See [Write a skill](../09-playbooks/write-a-skill.md).

## Review a skill before enabling it

A skill file is instructions. Many skill packs also tell the agent to execute setup commands or to import a repository. That is a supply-chain decision, the same family as installing a dependency.

The motion post says to check each repository before you install (per post). Take that sentence, and leave the rest of the hype. The checks are in [gateways and supply chain](../07-security/gateway-and-supply-chain.md) and in the [craft playbook](../09-playbooks/skills-and-craft.md).

## Secrets and standing orders

A prompt is a poor vault. Anything the model can see, a tool result or a later page can echo. Put API keys in the environment or a local secret store, and let a tool use them without returning the secret in the observation. The OmniRoute post claims local encryption of keys ([@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850), per post). Whether a given gateway does that is something you verify, not something you paste into a system prompt as a wish.

## What actually learned?

Close the session, clear the store in a test copy and check which versioned artifact changed. An improved second answer alone does not identify the cause.

| What changes · What persists · When to try it |
| :--- |
| <strong>Examples or feedback in the current call</strong><br>**What persists** — Only what you supply again<br>**When to try it** — Teach a format before changing code |
| <strong>Retrieved facts, saved episodes or a reviewed skill</strong><br>**What persists** — External data or procedure<br>**When to try it** — Frequently revised knowledge or repeated tasks |
| <strong>Prompt, tool or routing policy selected by an optimizer</strong><br>**What persists** — Versioned harness<br>**When to try it** — A recurring failure with a trustworthy score |
| <strong>Supervised fine-tuning on examples or successful trajectories</strong><br>**What persists** — New model parameters or adapters<br>**When to try it** — Stable behavior that prompting still misses across many cases |
| <strong>Reinforcement learning from scored attempts</strong><br>**What persists** — Updated policy weights<br>**When to try it** — Reliable rewards, repeatable environments and resources for training and evaluation |

[Voyager](https://arxiv.org/abs/2305.16291) stored executable skills in a game environment. [GEPA](https://arxiv.org/abs/2507.19457) uses execution feedback to search prompt variants. Neither mechanism requires the deployed base model to update its weights on every task. For harness optimization, propose a small change, test on development cases, review permission changes separately and promote only after a held-out comparison. Keep the grader fixed and protected.

[SWE-Gym](https://arxiv.org/abs/2412.21139) trains agents and verifiers using executable software tasks. [R2E-Gym](https://arxiv.org/abs/2504.07164) synthesizes tasks and tests from commits. Synthetic examples can repeat the generator's mistakes. [Arctic-SWE](https://arxiv.org/abs/2610.24914) shows why training infrastructure and the baseline matter. A [November SWE-Gym audit](https://arxiv.org/abs/2611.30207) reproduced false rejections and found gains from repairing or filtering labels under matched comparisons. Inspect failed rewards before training harder against them.

**Synthesis.** Try a prompt and a deterministic constraint before paying for tuning. Keep changing facts in retrieval. For continual updates, rerun old and new tasks to detect forgetting, track data rights and cost, and retain a rollback version. A system proposing its next prompt is a bounded optimization loop. These experiments leave open whether repeated self-modification yields sustained general gains without new outside evidence.

## Check yourself

1. Which layer should hold "cite the URL," and which should hold today's source?
2. What five headings do you want on a skill before you trust it?
3. Why is "check the repo before you install" a security step and not only a taste step?

## Sources

- The four-layer split and decision rules are **Synthesis**. Research examples above are scoped to their evaluations.
- [@N01ennn](https://x.com/N01ennn/status/2108182955671580771) — 2026-10-08. Skills plus an engine, and the advice to check repos, per post.
- [@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850) — local key encryption, per post, unverified.

## Continue

- Next: [Creative toolkits](creative-toolkits.md)
- Practice: [Write a skill](../09-playbooks/write-a-skill.md)
- Previous: [Gateways and routing](../02-tools-mcp/gateways-and-routing.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

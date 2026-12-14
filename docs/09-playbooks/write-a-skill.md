<p align="center">
  <picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/sections/03-skills-dark.png">
  <img src="../../assets/sections/03-skills-light.png" alt="Prompting and skills" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
</p>

# Playbook · Write a skill

<p><strong>You are here:</strong> Write a skill · <a href="../../paths/builder/README.md">Builder</a><br>
<strong>Next:</strong> <a href="research-agent.md">Research agent</a></p>


Take one job your agent repeats and move the procedure out of the system prompt. You finish with a skill file short enough to review.

**Why it matters.** The file is what you will edit when the steps change. A paragraph in a chat is not. The [Builder guide](../../paths/builder/README.md) loads one short `SKILL.md` into a working agent. This playbook is how you write that file for a job you actually repeat.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Builder |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 45 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [Prompts and skills](../03-prompting-skills/prompts-and-skills.md) |
| <img src="../../assets/native/produces.svg" width="17" alt=""> Produces | `SKILL.md` for one job, and a note of what you removed from the prompt |

A skill is a procedure. This file is synthesis: a shape you can copy, not a format required by any one product.

## 1. Name one repeated job

Pick a job you would otherwise paste into every task. Good candidates:

- Update one wiki page from one post.
- Open a pull request only after tests pass.
- Turn a meeting note into decisions and owners.

If the job is "be a senior engineer," it is still a prompt, not a skill. Narrow it until the output is one artifact.

## 2. Copy this shape

Save it as `update-wiki/SKILL.md`. For other jobs change the directory, name and description together. See the [format distinction](../03-prompting-skills/prompts-and-skills.md#what-a-skill-contains). The example is the wiki-update job. Replace it with yours, but keep the five headings.

[Open write-a-skill.md to copy the source](../../assets/examples/write-a-skill.md.txt)

<blockquote lang="markdown"><samp>---<br>
name: update-wiki<br>
description: Update one research wiki page from a supplied post URL.<br>
---<br>
<br>
# Update one wiki page<br>
<br>
Use when: you have a post URL and a wiki page that should absorb it.<br>
Do not use when: you have no URL, or the task is to invent a survey.<br>
<br>
## Inputs<br>
- The post URL.<br>
- The path of the wiki page, or a statement that the page does not exist yet.<br>
<br>
## Steps<br>
1. Search the wiki for the question before opening the post.<br>
2. If it already covers this exact source revision, log the match and stop.<br>
3. Open the post. Copy claims. Do not guess shortened links.<br>
4. Update one page: answer, claim table, gaps, links.<br>
5. Mark post-only claims as per post. Link the URL.<br>
6. Reopen the saved page, verify the claims against the post and log the result.<br>
<br>
## Checks<br>
- Every non-obvious claim has a URL.<br>
- Gaps are a heading, not a missing sentence.<br>
- The raw post was not rewritten.<br>
- The run stopped after one page.<br>
<br>
## Tools<br>
- Read wiki pages and the post.<br>
- Write the one wiki page and a log line.<br>
- Do not send messages, delete files, or print secrets.</samp></blockquote>

## 3. Take those lines out of the system prompt

The system prompt should still say who the agent is and what "done" means. It should point at the skill. It should not repeat the five steps. If both copies exist, they can drift and leave contradictory instructions.

A prompt that is still right after the move:

<blockquote lang="text"><samp>You maintain the wiki. Follow SKILL.md for page updates.<br>
Cite sources. Label claims supported only by the post as per post. Mark other gaps explicitly.<br>
Do not invent URLs, numbers, or repository names.<br>
Stop after one checked update or a verified match, and one log entry.</samp></blockquote>

## 4. Run it once on a real post

Give the task in one or two lines: the URL, the page path, and nothing else. Then read the trajectory against the skill's checks.

| Pass · Fail |
| :--- |
| <strong>It searched the wiki first</strong><br>It opened the post and answered in chat |
| <strong>The page has a claim table</strong><br>The page is a paraphrase with no URLs |
| <strong>A shortened link stayed a gap</strong><br>A search result was pasted as the destination |
| <strong>It stopped</strong><br>It started a second, unrequested page |

Try a request with no post URL. Expect a clarification and no write. If it fails, change the selection rule or check. Do not add adjectives to the prompt.

## 5. Review before anyone else installs it

- [ ] When to use it, and when not to, are both written.
- [ ] Each step ends in something you can see.
- [ ] Checks are yes/no.
- [ ] Tools are an allow-list, not "use tools as needed."
- [ ] No line tells the agent to ignore its other instructions.
- [ ] No secret is in the file.
- [ ] The system prompt no longer duplicates the steps.

If you install someone else's pack instead of writing this file, use the same list. The [craft playbook](skills-and-craft.md) adds the install and commit checks.

## Check yourself

1. What did you delete from the system prompt, and where does it live now?
2. Which heading would catch an invented URL?
3. Why is "be helpful and thorough" a bad step?

## Sources

The four layers are a teaching framework, taught on [prompts and skills](../03-prompting-skills/prompts-and-skills.md). This file's headings and the example skill are synthesis. The habit of checking a skill repository before install is [per post](https://x.com/N01ennn/status/2108182955671580771).

## Continue

- [Research agent](research-agent.md)
- [Skills and craft](skills-and-craft.md)
- [Score a run](score-a-run.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

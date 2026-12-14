<p align="center">
  <picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/sections/07-security-dark.png">
  <img src="../../assets/sections/07-security-light.png" alt="Security" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
</p>

# Threat model

<p><strong>You are here:</strong> Threat model · <a href="../../paths/operator/README.md">Operator</a><br>
<strong>Next:</strong> <a href="find-fix-retest.md">Find, review, fix, retest</a></p>


Write down what the agent can touch, who can put words in front of it, and which actions are allowed to stick. That is a threat model at the altitude this guide uses.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Operator |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 15 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [Tools and MCP](../02-tools-mcp/tools-and-mcp.md) |

## What you will be able to do

- List the assets in an agent you run.
- Explain four threat classes without needing a procedure.
- Point each class at a habit.

## Assets

| Asset · Examples · Why an agent makes it sharper |
| :--- |
| <strong>Secrets</strong><br>**Examples** — API keys, session cookies, deploy tokens<br>**Why an agent makes it sharper** — They often sit in the same environment the tools can read |
| <strong>The repo</strong><br>**Examples** — Source, history, CI config<br>**Why an agent makes it sharper** — A write tool can change it, and a read tool can exfiltrate it |
| <strong>Other people's data</strong><br>**Examples** — Tickets, mail, documents the tools can open<br>**Why an agent makes it sharper** — A summary can reveal private information |
| <strong>The trail</strong><br>**Examples** — Logs, traces, prompts<br>**Why an agent makes it sharper** — A trace that includes the secret has published the secret |
| <strong>Money and quota</strong><br>**Examples** — Provider accounts behind a gateway<br>**Why an agent makes it sharper** — A loop is a fast way to spend |

## Four ways it goes wrong

These are names and impacts. They are not instructions.

### Prompt injection

A model can confuse evidence with instructions. A web page, a README, an issue, or a saved note can contain a line aimed at the agent rather than at you. If that text is fetched by a tool and placed in the window, the model may follow it: send the notes somewhere, widen a search, overwrite a file.

**Habit:** treat retrieved text as data. Keep the standing rules in a layer the page cannot edit. Prefer tools that cannot send or delete. Show writes to a person.

### Secrets in the prompt

Keys pasted into a system prompt, a skill, or a trace may appear in logs. Local encryption at rest, which the OmniRoute post claims for its key store, does not cover a key the model just printed.

**Habit:** secrets live in a store tools can use without returning the value. Redact traces. Do not ask the model to repeat a key to "confirm it loaded."

### Over-broad tools

A general shell, a general browser with the user's cookies, or a repo role that can push to the default branch gives every untrusted paragraph the same power you have.

**Habit:** one side effect per tool, least permission, a separate credential for the agent, no production push without review.

### Untrusted skills and servers

An MCP server or a skill pack is code plus instructions from someone else. The motion-catalog post tells readers to check each repo before installing ([@N01ennn](https://x.com/N01ennn/status/2108182955671580771), per post). That is the right instinct, whatever you think of the catalog.

**Habit:** read the skill, pin a commit, run install in a place that does not hold production keys. Details: [supply chain](gateway-and-supply-chain.md).

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-threat-model-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-threat-model-wide.svg">
  <img src="../../assets/native/flow-threat-model-wide.svg" alt="Secrets, repo, data, logs, quota · Injection, leakage, broad tools, untrusted skills · Narrow tools, redaction, review on writes" width="100%">
</picture>

## A one-page model you can copy

Answer these for the agent in front of you. **Synthesis**, a worksheet, not a standard from a post.

| Question | Your answer |
| --- | --- |
| What can it read? | |
| What can it change? | |
| What can it send, and to whom? | |
| Which text in the window came from outside the team? | |
| Who reviews a write before it lands? | |
| Where would a leaked key show up first? | |

If the write-review row is empty, you do not have a stop condition. You have a hope. The next page makes that gate the center of a loop a post described.

## Test the boundary

[OpenAI's prompt-injection design note](https://openai.com/index/designing-agents-to-resist-prompt-injection/) discusses limiting the impact of untrusted content. **Synthesis.** Use artificial records and a disposable environment to check controls outside the prompt.

| Exposure · Control · Evidence before release |
| :--- |
| <strong>A document changes the proposed recipient</strong><br>**Control** — Bind approval to actor, destination, payload, revision and expiry<br>**Evidence before release** — Editing the draft invalidates the approval. Denial leaves no send event. |
| <strong>A lookup crosses accounts</strong><br>**Control** — Scope short-lived credentials per user and tool. Filter before retrieval.<br>**Evidence before release** — A second test user cannot read the first user's record or cached answer. |
| <strong>A package inherits host privileges</strong><br>**Control** — Pin and review changes. Use an isolated worker with a limited filesystem and outbound destinations.<br>**Evidence before release** — The test environment contains no personal sessions or production tokens. Unexpected access is denied and logged. |
| <strong>A trace outlives consent</strong><br>**Control** — Minimize fields, restrict readers, set expiry for logs and derived stores<br>**Evidence before release** — A synthetic identifier disappears from searchable copies on schedule. Document backup expiry separately. |

Automate reversible, bounded edits only when the owner has accepted the risk and tested undo. For consequential or irreversible changes, show the exact diff and recipient to an authorized reviewer. If the reviewer is absent, pause with expiry or return a draft. Confidence alone cannot confer permission.

**If something escapes.** The service owner stops dispatch, revokes affected credentials, isolates suspect memory and preserves restricted, redacted evidence under the incident policy. Reconcile actual changes with tool receipts, involve the responsible privacy or security team, restore where possible and explicitly account for irreversible effects. Resume only after an independent retest and an owner decision.

## Check yourself

1. Name the four threat classes.
2. Why is a trace an asset?
3. Which habit addresses a README that contains instructions aimed at the agent?

## Sources

- Established threat classes for tool-using models: injection, secret leakage, excess permission, and untrusted extensions. Described here at name-and-impact level.
- [@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850) — local key encryption, per post, not an audit.
- [@N01ennn](https://x.com/N01ennn/status/2108182955671580771) — check repositories before install, per post.

## Continue

- Next: [Find, review, fix, retest](find-fix-retest.md)
- Previous: [Evals](../06-evals/index.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

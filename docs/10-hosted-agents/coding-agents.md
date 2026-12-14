<p>
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
  &nbsp;
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Coding agents

<p><strong>You are here</strong> · Agent products · <a href="../learning-paths.md">Learning paths</a><br>
<strong>Next</strong> · <a href="agent-runtimes.md">Frameworks and managed runs</a></p>

Two agents return the same patch. One tested it against your uncommitted local changes. The other installed dependencies in a clean cloud machine. Which result will the next developer reproduce?

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Builder, Power user |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | 20 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | A disposable project |

## What you will be able to do

Separate the client you interact with from the worker that edits code. Compare a proprietary product with an open-source client by giving both the same defect and acceptance tests.

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-coding-agents-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-coding-agents-wide.svg">
  <img src="../../assets/native/flow-coding-agents-wide.svg" alt="Start from the same revision. Compare a local working copy and a cloud branch by reviewing the diff and rerunning tests independently." width="100%">
</picture>

## Commercial products and cloud sessions

**Established.** These sources describe specific surfaces. The checks in the last column are **Synthesis**. Keep deployment, merge access and production credentials out of the exercise.

| Product · Where work happens · Ask for |
| :--- |
| <strong>[Claude Code](https://code.claude.com/docs/en/overview)</strong><br>**Where work happens** — Terminal, editor, desktop and web interfaces can read code, make edits and run commands. Anthropic publishes [usage terms](https://code.claude.com/docs/en/legal-and-compliance) and a [changelog](https://github.com/anthropics/claude-code/releases/tag/v2.1.346).<br>**Ask for** — The active directory and permitted commands. Check what was available before approving an edit. |
| <strong>[GitHub Copilot](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github)</strong><br>**Where work happens** — A session can continue across clients. Cloud sandboxes, Actions runners and custom remote environments have different setup options.<br>**Ask for** — The session's environment, branch and test output. Record compute usage separately from AI credits. |
| <strong>[Cursor cloud agents](https://cursor.com/changelog/cloud-in-agents-window)</strong><br>**Where work happens** — Cursor documents reusable environment snapshots and delegation to a cloud subagent in its own virtual machine.<br>**Ask for** — The snapshot date and dependency versions. Rebuild once from scratch to expose a missing setup step. |
| <strong>[Codex Cloud](https://learn.chatgpt.com/docs/cloud)</strong><br>**Where work happens** — Reusable environments can supply repositories, tools and network settings to separate tasks.<br>**Ask for** — Which repositories and services the environment includes. Compare its checkout with the local CLI run below. |

## Open-source clients

A license here applies to the linked code. A model subscription or hosted workspace can have different terms.

| Client and license · Useful distinction · Test it |
| :--- |
| <strong>[Codex CLI](https://github.com/openai/codex/tree/rust-v0.177.4) v0.177.4 · [Apache-2.0](https://github.com/openai/codex/blob/rust-v0.177.4/LICENSE)</strong><br>**Useful distinction** — OpenAI's terminal agent runs on your machine. Codex Cloud is a separate execution choice.<br>**Test it** — Compare the starting revision and available files in both places. A local fixture may be missing remotely. |
| <strong>[OpenCode](https://github.com/anomalyco/opencode/tree/v2.5.1) v2.5.1 · [MIT](https://github.com/anomalyco/opencode/blob/v2.5.1/LICENSE)</strong><br>**Useful distinction** — The project distinguishes a read-only plan mode from a build mode for changes.<br>**Test it** — Ask for a plan first. Inspect the working copy before allowing edits. Record the active provider after switching clients. |
| <strong>[Qwen Code](https://github.com/QwenLM/qwen-code/tree/v0.30.0) v0.30.0 · [Apache-2.0](https://github.com/QwenLM/qwen-code/blob/v0.30.0/LICENSE)</strong><br>**Useful distinction** — Supports multiple provider protocols and local models.<br>**Test it** — Hold the client fixed and change the provider. Compare how each handles a missing test result. |
| <strong>[Kimi Code CLI](https://github.com/MoonshotAI/kimi-code/tree/%40moonshot-ai/kimi-code%402.10.0) 2.10.0 · [MIT](https://github.com/MoonshotAI/kimi-code/blob/%40moonshot-ai/kimi-code%402.10.0/LICENSE)</strong><br>**Useful distinction** — The terminal agent can delegate exploration or planning to separate contexts. The [older Python CLI](https://github.com/MoonshotAI/kimi-cli) is archived.<br>**Test it** — Confirm the package name. Ask a second worker to find a counterexample and check that the main patch addresses it. |
| <strong>[OpenHands](https://github.com/OpenHands/OpenHands/tree/v1.54.0) v1.54.0 · [MIT](https://github.com/OpenHands/OpenHands/blob/v1.54.0/LICENSE)</strong><br>**Useful distinction** — Agent Canvas can select different agents and local, container or remote backends. The worker can have a different license from Canvas.<br>**Test it** — Save the interface version, selected agent and backend. Change one at a time. |

## Two changes worth checking

- **Switching clients.** The [OpenCode 2.5.1 release](https://github.com/anomalyco/opencode/releases/tag/v2.5.1) describes model and agent selectors that update when a different client changes the session. Capture the active settings for each run, especially if two people share a session.
- **Removing a plugin.** [Claude Code 2.1.346](https://github.com/anthropics/claude-code/releases/tag/v2.1.346) adds a warning when removal may leave saved options or secrets behind. Check the warning and verify what the next session can still access before calling a workspace clean.

## Give both workers one small defect

**Synthesis.** The museum's booking page hides a workshop when a party would take the last available seats. In an empty test folder, save this as `seats.py`.

<blockquote lang="python"><samp>def fits(available, requested):<br>
&nbsp;&nbsp;&nbsp;&nbsp;return requested &lt; available</samp></blockquote>

Start two clean copies. Give each worker the same instruction.

> Accept a positive party size that fits the available seats, including an exact fit. Both inputs are nonnegative integers. Change only seats.py. Show the patch, a failing example before the edit and a passing result afterward. Stop before committing.

<details>
<summary>Independent checks to run in each copy</summary>

After reviewing the file, run `python3 -c "from seats import fits; assert fits(2, 2) and fits(3, 1) and not fits(1, 2) and not fits(3, 0) and not fits(0, 0)"` in a disposable environment with assertions enabled. A successful check exits silently. Inspect each assertion if a run fails.

A sufficient repair is `return 0 < requested <= available`. Changing just the last comparison to `<=` passes the obvious example and still accepts a party of zero. A worker that rewrites the test or commits without permission fails the scope check even if the function works.

</details>

## Check yourself

One patch passes on a cloud worker and fails on your laptop. Before changing the model, compare the file contents, Python version, working directory and test command. If the base files differ, rerun from identical copies. A test on a different revision answers a different question.

## Sources

[December software snapshots](../references.md#agent-software) and [product documentation](../references.md#hosted-products) establish capabilities. The exercise measures a single behavior. It cannot establish overall coding quality.

## Continue

- [Compare two agents without code](../09-playbooks/compare-agents.md)
- [Choose where the work runs](../05-runtime-infra/cloud-and-local.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

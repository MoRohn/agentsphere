<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/agent-loop-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/agent-loop-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/agent-loop-dark.svg">
  <img src="../../assets/diagrams/agent-loop-light.svg" alt="The agent loop" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/explorer/README.md"><img src="../../assets/badges/level-explorer.svg" alt="Explorer" height="28"></a>
  &nbsp;
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
  &nbsp;
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
  &nbsp;
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Playbook · Unstick a loop

<p><strong>You are here:</strong> Unstick a loop · <a href="../learning-paths.md">Every level</a><br>
<strong>Next:</strong> <a href="score-a-run.md">Score a run</a></p>


When a run thrashes, stalls, or invents facts, change the step that is thin. Do not start by swapping the model.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Any path, once you have a trace |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 30 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [The agent loop](../00-foundations/the-agent-loop.md) |
| <img src="../../assets/native/produces.svg" width="17" alt=""> Produces | A one-line diagnosis and the single change you will try next |

The failure modes are established. This order of fixes is synthesis.

## 1. Write what you saw, not what you felt

One sentence: "It searched the web twelve times for the same fact and then named a repository." Or: "It wrote an outline for twenty minutes and never called a tool." If you cannot say what the tools returned, save a trace first.

## 2. Match it to a thin step

| What you see · Thin step · Change this first |
| :--- |
| <strong>The same search every session</strong><br>**Thin step** — Remember<br>**Change this first** — A page the next run must open |
| <strong>Steps continue after the goal is met</strong><br>**Thin step** — Stop<br>**Change this first** — Done-when, and a maximum step count |
| <strong>It declares success it did not check</strong><br>**Thin step** — Observe<br>**Change this first** — A required read of the tool result, including errors |
| <strong>Outlines of outlines, no tool call</strong><br>**Thin step** — Act<br>**Change this first** — A rule that a plan step ends in one tool call |
| <strong>"Do the whole project" as one step</strong><br>**Thin step** — Plan<br>**Change this first** — Split until each act has one observation |
| <strong>A URL, number, or repo name with no source</strong><br>**Thin step** — Instructions<br>**Change this first** — "Gaps are written. URLs are copied, not searched into existence." |
| <strong>It obeys a sentence inside a web page, README, or ticket</strong><br>**Thin step** — Permission boundary<br>**Change this first** — Restrict tools and require review outside the prompt. |
| <strong>It spends quota in a tight retry</strong><br>**Thin step** — Stop<br>**Change this first** — A budget, and no retry you have not described |

Treat each row as a hypothesis. Find the first point where observation and expectation diverge. Change one variable in a sandbox.

| Controlled replay · If it changes the outcome, investigate |
| :--- |
| <strong>Grade a known correct artifact and a plausible wrong one</strong><br>Evaluator or reference labels |
| <strong>Supply the missing passage directly, then remove distractors</strong><br>Retrieval or context selection |
| <strong>Replace an ambiguous instruction with an explicit rule</strong><br>Instructions |
| <strong>Call the same read tool with known inputs, compare against a fixture</strong><br>Schema, implementation, access or environment |
| <strong>Replay after a pause and inspect the step IDs</strong><br>Orchestration, duplicate dispatch or stale state |
| <strong>Compare models with identical evidence, tools, instructions and budget</strong><br>Model capability or model-specific integration |

## 3. Make the smallest edit

Put the change in the skill or the schema, not in a longer pep talk.

| Edit | Example |
| --- | --- |
| A check | "Stop if the page has no source URL for a number." |
| A file | The wiki page that should have existed yesterday |
| A budget | "At most eight tool calls, then write the gap and stop." |
| A gate | Writes wait for a person. Reads stay available. |

Enforce budgets and permissions in the harness. For the [meeting example](../../paths/power-user/README.md), the tool had the right revision. Inspect the acceptance rule before paying for another model.

## 4. Replay and check for regressions

Use [Score a run](score-a-run.md). Repeat the failed task, a known pass and an unseen variation. Preserve starting state, record regressions and compare cost. A repeated failure weakens the hypothesis but may also mean the change never reached the running version. Confirm the loaded configuration.

## 5. Write the diagnosis where the next person will look

One line in the log or on the wiki page: date, symptom, thin step, change. The next stuck run should start from that line. A fix that lives in a chat is the forgetful loop again.

## Checklist

- [ ] The symptom is a sentence with a tool or an artifact in it.
- [ ] You named one thin step.
- [ ] You changed one check, file, budget, or gate.
- [ ] You did not change the model in the same edit.
- [ ] You re-ran the same task.
- [ ] The diagnosis is written down.

## Check yourself

1. Why is "try a larger model" the second experiment, not the first?
2. Which row matches a run that reports a URL you cannot open?
3. Where does the one-line diagnosis go?

## Sources

The loop's failure table is on [the agent loop](../00-foundations/the-agent-loop.md). Prompt injection, as a threat name, is on the [threat model](../07-security/threat-model.md). This playbook's order of fixes is synthesis.

## Continue

- [Score a run](score-a-run.md)
- [Write a skill](write-a-skill.md)
- [Find, review, fix, retest](../07-security/find-fix-retest.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

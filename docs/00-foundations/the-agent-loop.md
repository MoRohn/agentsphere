<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/agent-loop-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/agent-loop-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/agent-loop-dark.svg">
  <img src="../../assets/diagrams/agent-loop-light.svg" alt="The agent loop: perceive, plan, act, observe, remember, then stop or continue." width="100%">
</picture>
</p>

<p>
  <a href="../../paths/explorer/README.md"><img src="../../assets/badges/level-explorer.svg" alt="Explorer" height="28"></a>
</p>

# The agent loop

<p><strong>You are here:</strong> The agent loop · <a href="../../paths/explorer/README.md">Explorer</a><br>
<strong>Next:</strong> <a href="memory-tools-planning.md">Memory, tools, and planning</a></p>


The model chooses the next step. The loop is everything around that choice: looking, acting, reading the result, writing down what matters, and knowing when to end.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Explorer |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 15 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [What is an agent](what-is-an-agent.md) |

## What you will be able to do

- Walk a run as six steps.
- Spot a loop that can only spend budget.
- Read the recorded steps behind a result.

## Six steps

| Step · The agent is · A research example |
| :--- |
| <strong>1. Perceive</strong><br>**The agent is** — Reading the goal and the latest context<br>**A research example** — "What does the @fleyta88 post claim about memory?" |
| <strong>2. Plan</strong><br>**The agent is** — Choosing the next step, small enough to check<br>**A research example** — "Open the post before writing the page." |
| <strong>3. Act</strong><br>**The agent is** — Calling a tool or writing an artifact<br>**A research example** — Fetch the post. Append a paragraph. |
| <strong>4. Observe</strong><br>**The agent is** — Reading what came back, including errors<br>**A research example** — The post mentions a wiki and a schema. It does not link a repo. |
| <strong>5. Remember</strong><br>**The agent is** — Writing what the next step, or the next run, will need<br>**A research example** — A page that says "no repo URL in the post." |
| <strong>6. Stop, or loop</strong><br>**The agent is** — Ending, or returning to plan<br>**A research example** — Stop when the page cites the post and marks the gap. |

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-the-agent-loop-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-the-agent-loop-wide.svg">
  <img src="../../assets/native/flow-the-agent-loop-wide.svg" alt="1 Perceive · 2 Plan · 3 Act · 4 Observe · 5 Remember · 6 Stop? · Stop" width="100%">
</picture>

> [!TIP]
> **Synthesis.** This teaching sketch shows up under many names. ReAct stresses the tight cycle of reasoning and action. Plan-and-execute pulls step 2 out so a longer job has a visible plan. Both are still this loop. The patterns page compares them: [ReAct and plan-and-execute](../01-agent-patterns/react-and-plan-execute.md).

## Stop is a decision

Suppose the calendar returns “record unavailable.” That is an observation about access. It says nothing about whether the meeting exists. Ask for the record or stop as blocked. If the service is temporarily busy, a bounded read retry may help. A repeated identical error with no new information is a reason to stop.

Keep separate endings for **verified**, **blocked**, **failed** and **out of budget**. If an action might already have happened, mark its outcome unknown and [reconcile it](../01-agent-patterns/harness-engineering.md#resume-without-repeating-a-write) before doing more. A final message is a proposal to stop.

## Where loops fail

| Failure · What you see · What to add |
| :--- |
| <strong>No stop</strong><br>**What you see** — Steps continue after the goal is met<br>**What to add** — A written definition of done, and a budget |
| <strong>No memory</strong><br>**What you see** — The same search happens every session<br>**What to add** — A page written in step 5 |
| <strong>Action without observation</strong><br>**What you see** — The agent declares success it did not check<br>**What to add** — A required read of the tool result |
| <strong>Planning forever</strong><br>**What you see** — Outlines of outlines, no tool call<br>**What to add** — A rule that a plan step must end in an action |
| <strong>One giant action</strong><br>**What you see** — "Do the whole project" as a single tool call<br>**What to add** — Smaller acts, each with an observation |

The memory failure is the one these posts care about most. A normal research chat can answer a hundred questions and leave a hundred dead transcripts. The alternative, attributed in a post to Andrej Karpathy, is a wiki the next question searches first ([@fleyta88](https://x.com/fleyta88/status/2108619644399415565), per post). That design is [wiki memory](../01-agent-patterns/wiki-memory.md).

## Trajectory

The final answer is one artifact. The **trajectory** is the list of steps that produced it: each plan, each tool call, each observation. When an answer is right for the wrong reason, the trajectory is where you see it. Evals that only score the ending will bless that run. More on this in [evals](../06-evals/index.md).

A useful trace is short enough to read. Store the tool name, the arguments that matter, the result summary, and the decision that followed. Store secrets nowhere in that trace.

## Check yourself

1. Put these in order: observe, act, perceive, remember, plan, stop.
2. You have a run that searched the web twelve times for the same fact. Which step is thin?
3. Why keep the trajectory when the final file looks fine?

## Sources

- The six steps are a teaching model based on [ReAct](../01-agent-patterns/react-and-plan-execute.md).
- [@fleyta88](https://x.com/fleyta88/status/2108619644399415565) — 2026-10-09. The search-answer-forget failure, per post.

## Continue

- Next: [Memory, tools, and planning](memory-tools-planning.md)
- Practice: [Your first agent](../09-playbooks/first-agent.md) writes this loop down for a task you have
- When a run misbehaves: [Unstick a loop](../09-playbooks/unstick-a-loop.md)
- The runtime around this loop: [Harness engineering](../01-agent-patterns/harness-engineering.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

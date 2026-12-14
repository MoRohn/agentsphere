<p align="center">
  <picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/sections/01-patterns-dark.png">
  <img src="../../assets/sections/01-patterns-light.png" alt="Agent patterns" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
</p>

# ReAct and plan-and-execute

<p><strong>You are here:</strong> ReAct and plan-and-execute · <a href="../../paths/builder/README.md">Builder</a><br>
<strong>Next:</strong> <a href="wiki-memory.md">Wiki memory</a></p>


Two established ways to shape the loop. One keeps the plan inside the next action. The other writes the plan down and then works through it.

The loop in the [Builder guide](../../paths/builder/README.md) is the first shape, small enough to run: the model proposes, a tool may act, the result comes back, and a check decides whether the answer counts. `Runner.run_sync` in the OpenAI Agents SDK is one implementation of that cycle. This page is how to choose when the plan should be written down instead.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Builder |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 15 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [The agent loop](../00-foundations/the-agent-loop.md) |

## What you will be able to do

- Describe ReAct as a short cycle of reason, act, and observe.
- Describe plan-and-execute as a plan artifact plus a worker loop.
- Notice the failure mode one post calls search, answer, forget, search again.

## ReAct

**ReAct** (reason + act) is the established pattern of interleaving a little reasoning with a tool call and then reading the observation before the next decision. The model does not write the whole project first. It decides the next concrete action, takes it, and folds the result into the following thought.

Use it when:

- The task is short enough to finish in a handful of tool calls.
- You are exploring, and the next step depends on what the last call returned.
- A separate planning document would be longer than the work.

The risk is local greed. The agent can look busy, each step sensible, and still never write down a conclusion. That is a fine debugging session. It is a poor research practice.

## Plan-and-execute

**Plan-and-execute** splits step 2 of the loop into an artifact:

1. Write the plan: goal, steps, done-when, forbidden actions.
2. Execute one step with a ReAct-sized loop.
3. Observe, and revise the plan if the world disagreed.
4. Stop when the plan's done-when is true.

Use it when:

- The run will outlast your attention.
- More than one agent will share the work.
- A person needs to approve the plan before side effects begin.

The risk is a plan that becomes fan fiction. A plan step that does not end in a tool call or a written artifact is still a wish. Require each step to name its observation.

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-react-and-plan-execute-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-react-and-plan-execute-wide.svg">
  <img src="../../assets/native/flow-react-and-plan-execute-wide.svg" alt="Reason · Act · Observe · Write the plan · Execute one step · Observe and revise · Done-when is true" width="100%">
</picture>

## The failure the posts start from

[@fleyta88](https://x.com/fleyta88/status/2108619644399415565) describes a research loop as search, answer, forget, search again (per post). Both patterns above can fall into it. A ReAct loop can forget if the transcript is its only store. Plan-and-execute forgets when the plan is thrown away with the chat.

The repair is not a more elaborate planner. It is a place the answer is written, and a rule that the next question looks there first. That repair is the next page.

A related report, from [@ClaudeDevs](https://x.com/ClaudeDevs/status/2108591328732856655), says a lead agent writes a plan that runs across many agents in phases and combines the results at the end (per post, public beta). That is plan-and-execute with extra workers. See [orchestration](../04-multi-agent/orchestration.md).

## Spend another attempt where it can change the answer

Start with one draft and a cheap check. If a test pinpoints a bad field, feed that observation back for one bounded repair. If the task is ambiguous, ask for the missing constraint. If there are several plausible solutions and a good verifier, try parallel candidates, test each in isolation and let only the chosen result reach a write tool. A shared faulty source can make every candidate agree and still be wrong.

[Snell et al.](https://arxiv.org/abs/2408.03314) studied search with a verifier and adaptive revision on math problems. Difficulty mattered. That result does not predict how much extra computation a browser task deserves. [Huang et al.](https://arxiv.org/abs/2310.01798) found that unaided self-correction could even degrade reasoning. [Reflexion](https://arxiv.org/abs/2303.11366) uses feedback and stored reflections between trials. A new observation changes the experiment.

Compare one attempt, one retry with test feedback and candidate selection at equal total spend. Count selector mistakes and tail latency. Stop if the next proposal repeats the failed action with the same inputs. Replan from the last verified result when an assumption changes.

## Choosing

| Situation · Lean toward |
| :--- |
| <strong>One sitting, a few tool calls, you are watching</strong><br>ReAct |
| <strong>A goal you can state, work you can split, a definition of done</strong><br>Plan-and-execute |
| <strong>Either, if the same questions will return tomorrow</strong><br>Add [wiki memory](wiki-memory.md) |

## Check yourself

1. In ReAct, when does the model commit to the entire project?
2. What has to be true of every step in a plan-and-execute run?
3. Which failure survives both patterns without durable notes?

## Sources

- [ReAct](https://arxiv.org/abs/2210.03629) demonstrates interleaving. The choice of plan format here is **Synthesis**.
- [@fleyta88](https://x.com/fleyta88/status/2108619644399415565) — 2026-10-09. The forgetful research loop, per post.
- [@ClaudeDevs](https://x.com/ClaudeDevs/status/2108591328732856655) — 2026-10-09. Phased multi-agent plans, per post.

## Continue

- Next: [Wiki memory](wiki-memory.md)
- Previous: [Memory, tools, and planning](../00-foundations/memory-tools-planning.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

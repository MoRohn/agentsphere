<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/power-route-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/power-route-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/power-route-dark.svg">
    <img src="../../assets/diagrams/power-route-light.svg" alt="Change one component: tune the harness, run a lead and a merge, keep a workflow you can repeat, and debug with one change." width="100%">
  </picture>
</p>

<p>
  <a href="README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Power user

<p><strong>You are here:</strong> Power user · <a href="README.md">Power user</a><br>
<strong>Next:</strong> <a href="../../docs/09-playbooks/unstick-a-loop.md">Unstick a loop</a></p>


Start with a failure you can reproduce. Did the agent receive the wrong record, ignore the right one or save a proposal that should have failed review? Pick one explanation and test it. You can practice on the four cases below before touching a real system.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Power user |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | Ongoing. One diagnosis is a sitting. A workflow is longer |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | An [Operator](../operator/README.md) score sheet, a failing trace, or Python 3.11+ for the replay below |

Changing several parts together makes it harder to attribute a gain. Start with a controlled comparison.

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-power-user-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-power-user-wide.svg">
  <img src="../../assets/native/flow-power-user-wide.svg" alt="Tune · Many agents · Workflow · Debug" width="100%">
</picture>

## Prove one improvement

Use this **synthetic replay** if you have no trace. Start with [Builder's helper.py](../builder/README.md). The old gate required only a nonempty source. Your hypothesis is that checking evidence will prevent false accepts without blocking a valid draft. Freeze four labeled proposals. Change only the gate, never write a file during this test, and keep the labels outside both gates.

Save as `compare.py` beside `helper.py` and run `python compare.py`.

[Open compare.py to copy the source](../../assets/examples/compare.py)

<blockquote lang="python"><samp>from helper import CURRENT, verify<br>
<br>
cases = [<br>
&nbsp;&nbsp;&nbsp;&nbsp;(CURRENT, [CURRENT], True),<br>
&nbsp;&nbsp;&nbsp;&nbsp;(CURRENT, [], False),<br>
&nbsp;&nbsp;&nbsp;&nbsp;(dict(CURRENT, room="3"), [CURRENT], False),<br>
&nbsp;&nbsp;&nbsp;&nbsp;(dict(CURRENT, source="M1"), [CURRENT], False),<br>
]<br>
for proposal, receipts, expected in cases:<br>
&nbsp;&nbsp;&nbsp;&nbsp;before = bool(proposal.get("source"))<br>
&nbsp;&nbsp;&nbsp;&nbsp;try:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;verify(proposal, receipts)<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;after = True<br>
&nbsp;&nbsp;&nbsp;&nbsp;except ValueError:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;after = False<br>
&nbsp;&nbsp;&nbsp;&nbsp;print(before, after, expected)</samp></blockquote>

Read each row as old decision, new decision, expected decision. The first is three true values. The other three are `True False False`. False accepts fall from three to zero on these cases, with the one valid draft still accepted. This demonstrates a gate improvement on fixed inputs. It says nothing yet about the model's success rate or the saved file.

Now hold back a new case before further edits, for example two receipts for one proposal. Decide whether that should pass under the one-call rule. Repeat with independent tasks and compare [uncertainty and cost](../../docs/06-evals/index.md#compare-versions-fairly). A stricter gate can raise review load. Keep the old version available for comparison. If the candidate blocks valid work or misses a prohibited action, route to review and investigate before release.

## Who this is for

If you have a trace, mark the first step where the run diverged from what you expected. If you have only a final answer, use [Operator](../operator/README.md) to collect the missing evidence. The worked example above gives you both the proposals and the lookup history.

## What you will be able to do

- Match a task to the harness part it will stress, and write that match down where the next person will find it.
- Design a lead, phases, and a merge for a job you actually have, and say what the logs must show.
- Turn a repeated multi-step job into a workflow: a skill, a schema, and a gate.
- Take one stuck loop from symptom to a single change, then retest the same task.
- Add to this guide without inventing a number, a price, or a feature.

## Further practice

| Order · Open · You can leave when |
| :--- |
| <strong>1</strong><br>**Open** — [Unstick a loop](../../docs/09-playbooks/unstick-a-loop.md)<br>**You can leave when** — A real failure has one diagnosis and one change |
| <strong>2</strong><br>**Open** — [Harness engineering](../../docs/01-agent-patterns/harness-engineering.md)<br>**You can leave when** — You can add a note on that page's terms without inventing a benchmark number |
| <strong>3</strong><br>**Open** — [Orchestration](../../docs/04-multi-agent/orchestration.md)<br>**You can leave when** — A job you have is drawn as a lead, phases, and a merge, with the log lines you require |
| <strong>4</strong><br>**Open** — [Write a skill](../../docs/09-playbooks/write-a-skill.md)<br>**You can leave when** — The workflow's repeated steps live in one file |
| <strong>5</strong><br>**Open** — [Research-agent playbook](../../docs/09-playbooks/research-agent.md)<br>**You can leave when** — The workflow's memory has raw, wiki, and schema |
| <strong>6</strong><br>**Open** — [Hosted agents](../../docs/10-hosted-agents/index.md)<br>**You can leave when** — You have run that page's checklist against one product you actually use |
| <strong>7</strong><br>**Open** — [Score a run](../../docs/09-playbooks/score-a-run.md)<br>**You can leave when** — The same task, after the one change, has a new pass or fail |
| <strong>8</strong><br>**Open** — [Case studies](../../docs/08-case-studies/index.md)<br>**You can leave when** — You have opened at least three of the source posts, and kept their claims marked |
| <strong>9</strong><br>**Open** — [Style guide](../../docs/style-guide.md) and [Contributing](../../CONTRIBUTING.md)<br>**You can leave when** — A page you would add matches the anatomy, and the source is linked |

[Review a gateway](../../docs/09-playbooks/review-a-gateway.md) belongs in this path when the workflow sends prompts through a proxy. The decision is still use, sandbox only, or do not use.

## Tune the harness

Use [the six responsibilities](../../docs/01-agent-patterns/harness-engineering.md) to choose the test. If M2 never reached the model, replay with M2 supplied. If M2 arrived and an unsupported room was still saved, test the check before the write. If bad drafts persist with correct context and tools, compare models under the same budget and grader.

## Many agents, one workflow

[Orchestration](../../docs/04-multi-agent/orchestration.md) gives you three shapes: a pipeline, a fan-out, and a lead with workers. Worker names on the diagram are illustrative. They are not a product's roster. Pick the shape your job actually has.

Document three things so a teammate can repeat the work.

| Piece · Where it lives · Playbook |
| :--- |
| <strong>The steps that repeat</strong><br>**Where it lives** — `SKILL.md`<br>**Playbook** — [Write a skill](../../docs/09-playbooks/write-a-skill.md) |
| <strong>What the next run must already know</strong><br>**Where it lives** — raw, wiki, schema<br>**Playbook** — [Research agent](../../docs/09-playbooks/research-agent.md) |
| <strong>What a person still accepts</strong><br>**Where it lives** — the gate on the score sheet<br>**Playbook** — [Score a run](../../docs/09-playbooks/score-a-run.md) |

If the job is a hosted product, the workflow includes that product's limits. The checklist on [Hosted agents](../../docs/10-hosted-agents/index.md) is synthesis from the official pages. Run it against the product you use.

## Quick wins

1. Write the symptom in one sentence that names a tool and a count. "It searched twelve times for the same fact" is a symptom. "It felt stuck" is not.
2. Circle one row in the [unstick table](../../docs/09-playbooks/unstick-a-loop.md). Close the other rows.
3. Before a multi-agent run, list the three log lines you will require: the phase, the worker's artifact, and the merge.
4. Open one case-study source post before you repeat a claim from the guide's retelling.

## Hands on

### 1. One stuck loop

Do [Unstick a loop](../../docs/09-playbooks/unstick-a-loop.md) on a real failure. Find the first failed step. Make the smallest edit. Run the same task. Record the new trace next to the old one in [Score a run](../../docs/09-playbooks/score-a-run.md). If you changed two things, you do not yet know which one mattered.

### 2. A workflow you can hand over

Pick a job that already has more than one step. Draw it with [orchestration](../../docs/04-multi-agent/orchestration.md): lead, phases, merge, or a simpler pipeline if that is the truth. Put the repeated procedure in a skill. Put the durable notes in the wiki layout. Write the stop rule on the same page as the drawing.

### 3. A page the guide did not have

When the diagnosis is worth keeping, add it where the next person will look. [Contributing](../../CONTRIBUTING.md) is the shape. Link the source. Mark a post's claim as per post. Leave a gap where you did not check.

## Checklist for a real deployment

Use the items that apply to your design. A single worker with no persistent knowledge store can skip the merge and wiki checks.

- [ ] A real failure is one sentence with a tool and a count.
- [ ] I can identify the one component I changed and explain why.
- [ ] The before and after decisions, unchanged controls, regressions, cost and limits of the evidence are recorded.
- [ ] A multi-agent job is drawn as pipeline, fan-out, or lead / worker.
- [ ] The drawing says which log lines I require before I trust the merge.
- [ ] The repeated steps are in a skill file.
- [ ] Memory for that workflow is raw, wiki, and schema, or I have written why one of those is empty.
- [ ] A hosted product I use has been through the hosted-page checklist.
- [ ] Any number I repeat is still attached to the page that published it.

## Check yourself

1. What evidence would justify a model comparison?
2. What three log lines do you want before you trust a merge?
3. Which file will you edit next month when the procedure changes: the prompt, or the skill?

## Next level

There is no fifth persona. The next level is the guide itself: a page edit someone else can use. Start at [Contributing](../../CONTRIBUTING.md), match the [style guide](../../docs/style-guide.md), and link the source on the day you add the claim. The [case studies](../../docs/08-case-studies/index.md) are the pattern for how a post stays a post.

## Sources

This page is a route. The six responsibilities come from Guo, Hao, Wang, and colleagues, [From Question Answering to Task Completion](https://arxiv.org/abs/2606.20683), on [Harness engineering](../../docs/01-agent-patterns/harness-engineering.md). The order of fixes in a stuck loop is synthesis, as [Unstick a loop](../../docs/09-playbooks/unstick-a-loop.md) says. Hosted limits stay on [Hosted agents](../../docs/10-hosted-agents/index.md).

## Continue

- [Run a blind product comparison](../../docs/09-playbooks/compare-agents.md) and include review time in the price.
- [Unstick a loop](../../docs/09-playbooks/unstick-a-loop.md)
- [Orchestration](../../docs/04-multi-agent/orchestration.md)
- [Contributing](../../CONTRIBUTING.md)

---

[Map](../../docs/README.md) | [Paths](../../docs/learning-paths.md) | [Glossary](../../docs/glossary.md) | [References](../../docs/references.md)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/builder-route-dark.svg">
    <img src="../../assets/diagrams/builder-route-light.svg" alt="Five steps: a loop, a tool, notes, a skill, and a check." width="100%">
  </picture>
</p>

<p>
  <a href="README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
</p>

# Builder

<p><strong>You are here:</strong> Builder · <a href="README.md">Builder</a><br>
<strong>Next:</strong> <a href="../operator/README.md">Operator</a></p>

Build a meeting helper that can ask for a record and propose a note. You own the lookup, the file and the decision to save. A line like `Checked: M2` can be made up. By the end you will be able to catch that.

| | |
| --- | --- |
| Path | Builder |
| Time | One sitting |
| You need | A fresh folder and Python 3.11 or newer, or use the manual route. No API key for the rehearsal. |

```mermaid
flowchart LR
  Loop["Loop"] --> Tool["Read update"]
  Tool --> Notes["Inspect note"]
  Notes --> Skill["Apply saved rule"]
  Skill --> Check["Verify and read back"]
  %% route From request to verified note | Loop/autorenew Tool/file-search-outline Notes/notebook-outline Skill/book-open-outline Check/file-check-outline |
```

## What you will be able to do

Watch a tool run, reject an unsupported proposal before it reaches disk and repeat a job without duplicating the note. First rehearse the harness with scripted decisions. Then plug in a model if you have API access.

## No code

Use the two messages in [Explorer](../explorer/README.md). Save the procedure below in a note. Give a chat the procedure and the request “Draft the current planning note. Ask me for M2.” Play the lookup tool yourself. Only hand over M2 when requested. Keep a tick on paper when you do. Compare the proposal with the record, copy one matching line into a new note and reopen it. Repeat without handing over M2. Even a lucky guess fails the evidence check. This is a manual simulation.

## Save the procedure

In an empty, private practice folder save this as `SKILL.md`. This is a plain instruction file loaded explicitly, without automatic skill discovery.

```markdown
# Planning note

Call lookup once for the current planning update.
Return only its JSON object with source, day and room.
Use "unknown" for a missing room. Never copy an older room.
If the current record is missing, stop and ask for it.
```

## Rehearse the loop

In this synthetic exercise M1 said Monday in Room 3. M2 replaces it completely. The trusted fixture is M2. In a real app the effective revision would come from a record owned by the organizer. If every job were this regular, a lookup and a template would solve it. A model becomes interesting when the inputs vary and it must choose whether to ask, read or stop.

Save as `helper.py` beside the skill. The model gets one read tool. Only ordinary Python can create the note.

```python
import json
from pathlib import Path

CURRENT = {"source": "M2", "day": "Tuesday", "room": "unknown"}


def verify(proposal, reads):
    if not isinstance(proposal, dict) or proposal.keys() != CURRENT.keys():
        raise ValueError("wrong fields")
    if not all(isinstance(v, str) and v.strip() for v in proposal.values()):
        raise ValueError("missing value")
    if reads != [CURRENT]:
        raise ValueError("need one current lookup")
    if proposal != reads[0]:
        raise ValueError("unsupported claim")


def run(decide):
    skill = Path("SKILL.md").read_text(encoding="utf-8")
    if not skill.strip():
        raise ValueError("empty skill")
    reads = []

    def lookup() -> str:
        "Read the current planning meeting record."
        reads.append(CURRENT.copy())
        print("lookup", reads[-1]["source"])
        return json.dumps(reads[-1])

    proposal = json.loads(decide(skill, lookup))
    verify(proposal, reads)
    note = Path("meeting.json")
    line = json.dumps(proposal, sort_keys=True) + "\n"
    try:
        with note.open("x", encoding="utf-8") as out:
            out.write(line)
        status = "created"
    except FileExistsError:
        status = "existing"
    if note.read_text(encoding="utf-8") != line:
        raise ValueError("different note on disk")
    print(status, "verified", line.strip())


if __name__ == "__main__":
    run(lambda skill, lookup: lookup())
```

Run `python helper.py` twice from that folder (use `python3` if needed). The last line of code stands in for the model. It always calls the tool and copies the response. This checks the wiring. It cannot tell you whether a model follows the skill.

The two commands should print these lines in order.

```text
lookup M2
created verified {"day": "Tuesday", "room": "unknown", "source": "M2"}
lookup M2
existing verified {"day": "Tuesday", "room": "unknown", "source": "M2"}
```

## Make it fail

Save as `challenge.py` in the same folder and run `python challenge.py`.

```python
import json
from helper import CURRENT, run


def stale(skill, lookup):
    draft = json.loads(lookup())
    draft["room"] = "3"
    return json.dumps(draft)


for decide in [lambda skill, lookup: json.dumps(CURRENT), stale]:
    try:
        run(decide)
    except ValueError as error:
        print("rejected", error)
    else:
        raise RuntimeError("bad proposal passed")
```

Expect `rejected need one current lookup`, then `lookup M2` and `rejected unsupported claim`. Now change Tuesday to Monday in your practice file and run the good helper again. Expect `different note on disk`. Inspect the conflict and move the practice file aside before retrying. Never silently overwrite someone else's version.

| Check | What could still be wrong? |
| --- | --- |
| Parse JSON and check fields | A correctly shaped lie |
| Require a nonempty source | A fabricated ID |
| Match a tool receipt from this run | A real but superseded update |
| Require current revision and matching values | The proposal may never get saved |
| Create once or recognize an existing note | An old or partial file may occupy that name |
| Reopen and compare the entire line | The upstream record itself may be wrong |

This grader assumes one writer, a trusted folder and a fixed answer. It checks observable agreement, not whether the model internally used the source. For changing records check the version again at commit. For shared storage use a conditional write and [reconcile interrupted work](../../docs/01-agent-patterns/harness-engineering.md#resume-without-repeating-a-write).

## Add a model

Optional, billable. From the practice directory create an environment with `python -m venv .venv`. Activate it with `source .venv/bin/activate` on macOS or Linux, or `.venv\Scripts\activate.bat` in Windows Command Prompt. Then install `python -m pip install openai-agents==0.27.0`. Set `OPENAI_API_KEY` through your secret manager and `AGENT_MODEL` to a tool-capable model ID available to your project. Use a test project with usage limits. Only send the synthetic example. Save as `live.py` and run `python live.py` in the practice folder.

```python
import os
from agents import Agent, Runner, RunConfig, function_tool
from helper import run


def decide(skill, lookup):
    agent = Agent(name="Notes", model=os.environ["AGENT_MODEL"],
                  instructions=skill, tools=[function_tool(lookup)])
    result = Runner.run_sync(agent, "Draft the planning note.", max_turns=3,
                             run_config=RunConfig(tracing_disabled=True))
    return result.final_output


if __name__ == "__main__":
    run(decide)
```

The runner can now ask the model again after a tool result. The turn limit bounds model turns, not elapsed time, individual tool calls or total charges. A refusal, extra prose, missing lookup or exhausted budget can stop the run before saving. Inspect the first discrepancy before retrying. Never relax the check to accept a fluent answer.

<details>
<summary>JavaScript version of the model and tool boundary</summary>

Use Node.js 24 or 26 in the same practice folder with the same two environment variables. Run `npm install @openai/agents@0.23.2 zod@4.6.7`. Save as `live.mjs` and run `node live.mjs`. This billable alternative stops at a validated proposal. It never writes a file.

```javascript
import { readFileSync } from "node:fs";
import { Agent, run, tool, setTracingDisabled } from "@openai/agents";
import { z } from "zod";

setTracingDisabled(true);
const current = { source: "M2", day: "Tuesday", room: "unknown" };
const model = process.env.AGENT_MODEL;
const instructions = readFileSync("SKILL.md", "utf8");
if (!model || !instructions.trim()) throw Error("Missing model or skill");
let reads = 0;
const lookup = tool({
  name: "lookup", description: "Read the current planning meeting record.",
  parameters: z.object({}),
  execute: async () => {
    reads++;
    console.log("lookup", current.source);
    return JSON.stringify(current);
  },
});
const agent = new Agent({ name: "Notes", model, instructions, tools: [lookup] });
const result = await run(agent, "Draft the planning note.", { maxTurns: 3 });
const note = z.strictObject({
  source: z.literal(current.source), day: z.literal(current.day),
  room: z.literal(current.room),
}).parse(JSON.parse(result.finalOutput));
if (reads !== 1) throw Error("Need one lookup");
console.log("proposal verified", note);
```

Expect one lookup and `proposal verified` with the three M2 values. A mismatch throws. Check the response shape and call count before spending another run.

</details>

## Check yourself

Can a second person run your helper, show one note after two runs and reproduce both rejections? Can they distinguish a missing tool call from a wrong value and a conflicting file? If so, take the receipts to [Score a run](../../docs/09-playbooks/score-a-run.md). Keep the manual, scripted and model-driven runs separate.

## Sources

**Synthesis.** The fixture and checks are teaching examples. SDK entry points follow the [Python quickstart](https://openai.github.io/openai-agents-python/quickstart/), [JavaScript quickstart](https://openai.github.io/openai-agents-js/guides/quickstart/) and [tool guide](https://openai.github.io/openai-agents-js/guides/tools/). See the [version record](../../docs/references.md#agent-sdks) for what was tested.

## Continue

- [Harness engineering](../../docs/01-agent-patterns/harness-engineering.md)
- [Tools and MCP](../../docs/02-tools-mcp/tools-and-mcp.md)
- [Write a skill](../../docs/09-playbooks/write-a-skill.md)
- [Operator](../operator/README.md)

---

[Map](../../docs/README.md) | [Paths](../../docs/learning-paths.md) | [Glossary](../../docs/glossary.md) | [References](../../docs/references.md)

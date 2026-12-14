<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/builder-route-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/builder-route-wide.svg">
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

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Builder |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | One sitting |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | A fresh folder and Python 3.11 or newer, or use the manual route. No API key for the rehearsal. |

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-builder-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-builder-wide.svg">
  <img src="../../assets/native/flow-builder-wide.svg" alt="Loop · Read update · Inspect note · Apply saved rule · Verify and read back" width="100%">
</picture>

## What you will be able to do

Watch a tool run, reject an unsupported proposal before it reaches disk and repeat a job without duplicating the note. First rehearse the harness with scripted decisions. Then plug in a model if you have API access.

## No code

Use the two messages in [Explorer](../explorer/README.md). Save the procedure below in a note. Give a chat the procedure and the request “Draft the current planning note. Ask me for M2.” Play the lookup tool yourself. Only hand over M2 when requested. Keep a tick on paper when you do. Compare the proposal with the record, copy one matching line into a new note and reopen it. Repeat without handing over M2. Even a lucky guess fails the evidence check. This is a manual simulation.

## Save the procedure

In an empty, private practice folder save this as `SKILL.md`. This is a plain instruction file loaded explicitly, without automatic skill discovery.

[Open SKILL.md to copy the source](../../assets/examples/SKILL.md.txt)

<blockquote lang="markdown"><samp># Planning note<br>
<br>
Call lookup once for the current planning update.<br>
Return only its JSON object with source, day and room.<br>
Use "unknown" for a missing room. Never copy an older room.<br>
If the current record is missing, stop and ask for it.</samp></blockquote>

## Rehearse the loop

In this synthetic exercise M1 said Monday in Room 3. M2 replaces it completely. The trusted fixture is M2. In a real app the effective revision would come from a record owned by the organizer. If every job were this regular, a lookup and a template would solve it. A model becomes interesting when the inputs vary and it must choose whether to ask, read or stop.

Save as `helper.py` beside the skill. The model gets one read tool. Only ordinary Python can create the note.

[Open helper.py to copy the source](../../assets/examples/helper.py)

<blockquote lang="python"><samp>import json<br>
from pathlib import Path<br>
<br>
CURRENT = {"source": "M2", "day": "Tuesday", "room": "unknown"}<br>
<br>
<br>
def verify(proposal, reads):<br>
&nbsp;&nbsp;&nbsp;&nbsp;if not isinstance(proposal, dict) or proposal.keys() != CURRENT.keys():<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;raise ValueError("wrong fields")<br>
&nbsp;&nbsp;&nbsp;&nbsp;if not all(isinstance(v, str) and v.strip() for v in proposal.values()):<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;raise ValueError("missing value")<br>
&nbsp;&nbsp;&nbsp;&nbsp;if reads != [CURRENT]:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;raise ValueError("need one current lookup")<br>
&nbsp;&nbsp;&nbsp;&nbsp;if proposal != reads[0]:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;raise ValueError("unsupported claim")<br>
<br>
<br>
def run(decide):<br>
&nbsp;&nbsp;&nbsp;&nbsp;skill = Path("SKILL.md").read_text(encoding="utf-8")<br>
&nbsp;&nbsp;&nbsp;&nbsp;if not skill.strip():<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;raise ValueError("empty skill")<br>
&nbsp;&nbsp;&nbsp;&nbsp;reads = []<br>
<br>
&nbsp;&nbsp;&nbsp;&nbsp;def lookup() -&gt; str:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"Read the current planning meeting record."<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reads.append(CURRENT.copy())<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print("lookup", reads[-1]["source"])<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return json.dumps(reads[-1])<br>
<br>
&nbsp;&nbsp;&nbsp;&nbsp;proposal = json.loads(decide(skill, lookup))<br>
&nbsp;&nbsp;&nbsp;&nbsp;verify(proposal, reads)<br>
&nbsp;&nbsp;&nbsp;&nbsp;note = Path("meeting.json")<br>
&nbsp;&nbsp;&nbsp;&nbsp;line = json.dumps(proposal, sort_keys=True) + "\n"<br>
&nbsp;&nbsp;&nbsp;&nbsp;try:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;with note.open("x", encoding="utf-8") as out:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;out.write(line)<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;status = "created"<br>
&nbsp;&nbsp;&nbsp;&nbsp;except FileExistsError:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;status = "existing"<br>
&nbsp;&nbsp;&nbsp;&nbsp;if note.read_text(encoding="utf-8") != line:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;raise ValueError("different note on disk")<br>
&nbsp;&nbsp;&nbsp;&nbsp;print(status, "verified", line.strip())<br>
<br>
<br>
if __name__ == "__main__":<br>
&nbsp;&nbsp;&nbsp;&nbsp;run(lambda skill, lookup: lookup())</samp></blockquote>

Run `python helper.py` twice from that folder (use `python3` if needed). The last line of code stands in for the model. It always calls the tool and copies the response. This checks the wiring. It cannot tell you whether a model follows the skill.

The two commands should print these lines in order.

<blockquote lang="text"><samp>lookup M2<br>
created verified {"day": "Tuesday", "room": "unknown", "source": "M2"}<br>
lookup M2<br>
existing verified {"day": "Tuesday", "room": "unknown", "source": "M2"}</samp></blockquote>

## Make it fail

Save as `challenge.py` in the same folder and run `python challenge.py`.

[Open challenge.py to copy the source](../../assets/examples/challenge.py)

<blockquote lang="python"><samp>import json<br>
from helper import CURRENT, run<br>
<br>
<br>
def stale(skill, lookup):<br>
&nbsp;&nbsp;&nbsp;&nbsp;draft = json.loads(lookup())<br>
&nbsp;&nbsp;&nbsp;&nbsp;draft["room"] = "3"<br>
&nbsp;&nbsp;&nbsp;&nbsp;return json.dumps(draft)<br>
<br>
<br>
for decide in [lambda skill, lookup: json.dumps(CURRENT), stale]:<br>
&nbsp;&nbsp;&nbsp;&nbsp;try:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;run(decide)<br>
&nbsp;&nbsp;&nbsp;&nbsp;except ValueError as error:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;print("rejected", error)<br>
&nbsp;&nbsp;&nbsp;&nbsp;else:<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;raise RuntimeError("bad proposal passed")</samp></blockquote>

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

[Open live.py to copy the source](../../assets/examples/live.py)

<blockquote lang="python"><samp>import os<br>
from agents import Agent, Runner, RunConfig, function_tool<br>
from helper import run<br>
<br>
<br>
def decide(skill, lookup):<br>
&nbsp;&nbsp;&nbsp;&nbsp;agent = Agent(name="Notes", model=os.environ["AGENT_MODEL"],<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;instructions=skill, tools=[function_tool(lookup)])<br>
&nbsp;&nbsp;&nbsp;&nbsp;result = Runner.run_sync(agent, "Draft the planning note.", max_turns=3,<br>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;run_config=RunConfig(tracing_disabled=True))<br>
&nbsp;&nbsp;&nbsp;&nbsp;return result.final_output<br>
<br>
<br>
if __name__ == "__main__":<br>
&nbsp;&nbsp;&nbsp;&nbsp;run(decide)</samp></blockquote>

The runner can now ask the model again after a tool result. The turn limit bounds model turns, not elapsed time, individual tool calls or total charges. A refusal, extra prose, missing lookup or exhausted budget can stop the run before saving. Inspect the first discrepancy before retrying. Never relax the check to accept a fluent answer.

<details>
<summary>JavaScript version of the model and tool boundary</summary>

Use Node.js 24 or 26 in the same practice folder with the same two environment variables. Run `npm install @openai/agents@0.23.2 zod@4.6.7`. Save as `live.mjs` and run `node live.mjs`. This billable alternative stops at a validated proposal. It never writes a file.

[Open live.mjs to copy the source](../../assets/examples/live.mjs)

<blockquote lang="javascript"><samp>import { readFileSync } from "node:fs";<br>
import { Agent, run, tool, setTracingDisabled } from "@openai/agents";<br>
import { z } from "zod";<br>
<br>
setTracingDisabled(true);<br>
const current = { source: "M2", day: "Tuesday", room: "unknown" };<br>
const model = process.env.AGENT_MODEL;<br>
const instructions = readFileSync("SKILL.md", "utf8");<br>
if (!model || !instructions.trim()) throw Error("Missing model or skill");<br>
let reads = 0;<br>
const lookup = tool({<br>
&nbsp;&nbsp;name: "lookup", description: "Read the current planning meeting record.",<br>
&nbsp;&nbsp;parameters: z.object({}),<br>
&nbsp;&nbsp;execute: async () =&gt; {<br>
&nbsp;&nbsp;&nbsp;&nbsp;reads++;<br>
&nbsp;&nbsp;&nbsp;&nbsp;console.log("lookup", current.source);<br>
&nbsp;&nbsp;&nbsp;&nbsp;return JSON.stringify(current);<br>
&nbsp;&nbsp;},<br>
});<br>
const agent = new Agent({ name: "Notes", model, instructions, tools: [lookup] });<br>
const result = await run(agent, "Draft the planning note.", { maxTurns: 3 });<br>
const note = z.strictObject({<br>
&nbsp;&nbsp;source: z.literal(current.source), day: z.literal(current.day),<br>
&nbsp;&nbsp;room: z.literal(current.room),<br>
}).parse(JSON.parse(result.finalOutput));<br>
if (reads !== 1) throw Error("Need one lookup");<br>
console.log("proposal verified", note);</samp></blockquote>

Expect one lookup and `proposal verified` with the three M2 values. A mismatch throws. Check the response shape and call count before spending another run.

</details>

## Check yourself

Can a second person run your helper, show one note after two runs and reproduce both rejections? Can they distinguish a missing tool call from a wrong value and a conflicting file? If so, take the receipts to [Score a run](../../docs/09-playbooks/score-a-run.md). Keep the manual, scripted and model-driven runs separate.

## Sources

**Synthesis.** The fixture and checks are teaching examples. SDK entry points follow the [Python quickstart](https://openai.github.io/openai-agents-python/quickstart/), [JavaScript quickstart](https://openai.github.io/openai-agents-js/guides/quickstart/) and [tool guide](https://openai.github.io/openai-agents-js/guides/tools/). See the [version record](../../docs/references.md#agent-sdks) for what was tested.

## Continue

- [Compare coding agents](../../docs/10-hosted-agents/coding-agents.md) on the same small patch.
- [Harness engineering](../../docs/01-agent-patterns/harness-engineering.md)
- [Tools and MCP](../../docs/02-tools-mcp/tools-and-mcp.md)
- [Write a skill](../../docs/09-playbooks/write-a-skill.md)
- [Operator](../operator/README.md)

---

[Map](../../docs/README.md) | [Paths](../../docs/learning-paths.md) | [Glossary](../../docs/glossary.md) | [References](../../docs/references.md)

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

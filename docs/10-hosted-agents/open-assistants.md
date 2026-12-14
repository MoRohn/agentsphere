<p>
  <a href="../../paths/explorer/README.md"><img src="../../assets/badges/level-explorer.svg" alt="Explorer" height="28"></a>
  &nbsp;
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
</p>

# Open-source assistants

<p><strong>You are here</strong> · Agent products · <a href="../learning-paths.md">Learning paths</a><br>
<strong>Next</strong> · <a href="coding-agents.md">Coding agents</a></p>

You install an assistant on a laptop and ask it to check a workshop schedule. The laptop might send the request to a model provider, open a cloud calendar, or do both. Which part actually stayed on the device?

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Explorer, Operator |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | 15 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | A fictional request |

## What you will be able to do

Choose an assistant by the part of the job it handles. Draw the path of one message and identify what can survive a restart.

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-open-assistants-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-open-assistants-wide.svg">
  <img src="../../assets/native/flow-open-assistants-wide.svg" alt="A local gateway can send context to a hosted model. A local model can still reach a remote calendar through a tool." width="100%">
</picture>

## Pick the part you need

**Established.** Each link identifies a project snapshot and the license for that code. The last column is a proposed test, **Synthesis**. Use fictional content and a fresh test profile with no personal accounts.

| Project and license · What you can change · First test |
| :--- |
| <strong>[OpenClaw](https://github.com/openclaw/openclaw/tree/v2026.12.10) v2026.12.10 · [MIT](https://github.com/openclaw/openclaw/blob/v2026.12.10/LICENSE)</strong><br>**What you can change** — The gateway connects channels, tools and sessions. Model and harness plugins can change independently.<br>**First test** — Give a test conversation a unique workshop code. Start a separate conversation. Check the gateway's session mapping before assuming the two are isolated. |
| <strong>[Hermes Agent](https://github.com/NousResearch/hermes-agent/tree/v1.0.3) v1.0.3 · [MIT](https://github.com/NousResearch/hermes-agent/blob/v1.0.3/LICENSE)</strong><br>**What you can change** — The assistant can curate memory and create reusable skills. Terminal work can run locally or on another machine.<br>**First test** — Teach it a draft format with a fictional venue. Inspect saved memory and skills. Change the venue and check a fresh request for stale facts. |
| <strong>[goose](https://github.com/aaif-goose/goose/tree/v1.63.0) v1.63.0 · [Apache-2.0](https://github.com/aaif-goose/goose/blob/v1.63.0/LICENSE)</strong><br>**What you can change** — Use the desktop or command-line agent. Developers can assemble a different agent from the project's oi-kit components.<br>**First test** — Give it a folder of invented schedules. List which tools can read or edit it. Remove edit access and check whether a summary still works. |
| <strong>[Browser Use](https://github.com/browser-use/browser-use/tree/1.0.12) 1.0.12 · [MIT](https://github.com/browser-use/browser-use/blob/1.0.12/LICENSE)</strong><br>**What you can change** — The Python library can drive a local browser or use a cloud browser. The hosted agent is another offering.<br>**First test** — Open a public sample schedule in a clean browser profile. Compare extracted times with the page. Check where any screenshots or recordings ended up. |

An assistant coordinates a job across sessions. A browser library supplies one way to act. If the museum already publishes a reliable schedule feed, read that feed first. Browser control adds value when the page itself is the only usable source.

## Follow a single message

Suppose a visitor sends “Can two of us join pottery on Friday?” Work through this example before connecting a real inbox.

| Hop · Minimum information · Evidence to ask for |
| :--- |
| <strong>Incoming message</strong><br>**Minimum information** — Workshop, date and party size. A personal signature adds nothing.<br>**Evidence to ask for** — Which conversation received the message and which other sessions share its history? |
| <strong>Model request</strong><br>**Minimum information** — The three extracted fields and the instruction to draft only.<br>**Evidence to ask for** — Which provider handled the request? Did the app attach earlier messages or files? |
| <strong>Availability lookup</strong><br>**Minimum information** — Workshop and date. The schedule says one seat remains.<br>**Evidence to ask for** — Is the tool restricted to reading availability? Can you see the source and time of the lookup? |
| <strong>Reply and memory</strong><br>**Minimum information** — A draft saying two seats are unavailable. The count changes too quickly to store as a standing fact.<br>**Evidence to ask for** — Inspect the draft, session history and saved skills separately. Repeat with an updated count. |

**Try a disconnected run.** Use an invented file and a fresh question with network access disabled in a test environment. A failure identifies a dependency to investigate. Success shows this one task could finish offline. Check background sync and queued uploads before making a wider claim about data handling.

## What changes when you fork?

A fork is your own copy of a project that you can develop independently. The [Hermes license file](https://github.com/NousResearch/hermes-agent/blob/v1.0.3/LICENSE) explains the distinction. Its MIT terms cover the software. A redistributed fork needs its own Google OAuth client, the registration used for sign-in. Google approval is a separate step for Connect with Gemini.

That matters even when the code is identical. On 9 December, Google [announced a pilot](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/) through 9 January 2027 for eligible personal AI Ultra accounts in selected tools including Hermes Agent, OpenClaw and OpenCode. It describes a separate monthly allowance. Verify eligibility in the specific client before budgeting for it.

## Check yourself

You swap a remote model for a local one. A draft still appears on another device. Where would you look?

<details>
<summary>Trace the remaining connections</summary>

Inspect the messaging channel, calendar tool and session sync. Then check any remote browser, saved recordings and queued work. Model placement answers only one of those questions.

</details>

## Sources

See [release dates, code and licenses](../references.md#agent-software). The behavior of plugins, hosting plans and model providers requires separate review. The museum example is fictional.

## Continue

- [Compare with a hosted assistant](index.md)
- [Decide what an agent should remember](../01-agent-patterns/how-agents-remember.md)
- [Review the gateway](../09-playbooks/review-a-gateway.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

<p>
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
  &nbsp;
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
</p>

# Frameworks and managed runs

<p><strong>You are here</strong> · Agent products · <a href="../learning-paths.md">Learning paths</a><br>
<strong>Next</strong> · <a href="../09-playbooks/compare-agents.md">Compare two agents</a></p>

The museum now wants to hold a seat after a staff member approves it. The booking service accepts the hold, then the connection drops. The agent only sees a timeout. What would keep it from reserving a second seat?

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Builder, Operator |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | 20 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [The agent loop](../00-foundations/the-agent-loop.md) |

## What you will be able to do

Choose who runs the loop, who operates the machine and who can prove that a reservation exists. These can be three different teams.

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-agent-runtimes-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-agent-runtimes-wide.svg">
  <img src="../../assets/native/flow-agent-runtimes-wide.svg" alt="An application can own the decision loop or delegate execution to a service. Both need durable evidence of a write before retrying." width="100%">
</picture>

## Choose the part you want to own

**Established.** The first three options are open-source Python packages. The other three are managed services. You can combine layers, for example by hosting a LangGraph application on AgentCore. The proposed checks are **Synthesis**.

| Option · What it supplies · What to verify yourself |
| :--- |
| <strong>[OpenAI Agents SDK](https://github.com/openai/openai-agents-python/tree/v0.27.0) v0.27.0 · [MIT](https://github.com/openai/openai-agents-python/blob/v0.27.0/LICENSE)</strong><br>**What it supplies** — Function tools, handoffs between agents and tracing. [Builder](../../paths/builder/README.md) demonstrates a checked tool result.<br>**What to verify yourself** — Can only the approved tool create a hold? Can you correlate the trace with a booking ID? |
| <strong>[Google ADK for Python](https://github.com/google/adk-python/tree/v2.16.1) v2.16.1 · [Apache-2.0](https://github.com/google/adk-python/blob/v2.16.1/LICENSE)</strong><br>**What it supplies** — A graph of steps with human input and nested workflows.<br>**What to verify yourself** — When a person approves after an hour, does the workflow check current inventory again? |
| <strong>[LangGraph](https://github.com/langchain-ai/langgraph/tree/1.3.3) 1.3.3 · [MIT](https://github.com/langchain-ai/langgraph/blob/1.3.3/LICENSE)</strong><br>**What it supplies** — Stateful orchestration with durable execution and interruption points.<br>**What to verify yourself** — Configure persistent checkpoints. Restart the process after a tool call and see which steps replay. |
| <strong>[Amazon Bedrock AgentCore Runtime](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agents-tools-runtime.html)</strong><br>**What it supplies** — A host for custom agent code or frameworks, with session isolation.<br>**What to verify yourself** — Which receipts are still available after the worker ends? An external database can be shared across isolated sessions. |
| <strong>[Claude Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview)</strong><br>**What it supplies** — A configurable harness and execution environment. The documentation identifies a beta API. [Workflow runs](../08-case-studies/managed-workflows.md) expose background progress.<br>**What to verify yourself** — Disconnect the client. Reconcile the final run event with the booking record before accepting success. |
| <strong>[Gemini API managed agents](https://ai.google.dev/gemini-api/docs)</strong><br>**What it supplies** — The Antigravity agent can run code and produce files in a hosted sandbox. Google's [launch example](https://blog.google/innovation-and-ai/technology/developers-tools/managed-agents-gemini-api/) reuses an environment.<br>**What to verify yourself** — Retrieve the artifact and check its contents before the environment expires. Check the current agent ID and tool configuration. |

**Start smaller when you can.** If staff already supply a validated workshop ID, party size and approval, ordinary application code can reserve a seat. Add a model when you need to interpret ambiguous messages. Keep the final inventory check and reservation together in the booking service.

## What to retest after an upgrade

Turn a release note into a failure you can reproduce on your own system.

| Release · Documented change · Regression test |
| :--- |
| <strong>[LangGraph 1.3.3](https://github.com/langchain-ai/langgraph/releases/tag/1.3.3)</strong><br>**Documented change** — A fix stops an asynchronous run after a save fails.<br>**Regression test** — Make the test store reject a checkpoint before a booking step. Confirm that a later step cannot silently create a hold. |
| <strong>[Google ADK 2.16.1](https://github.com/google/adk-python/releases/tag/v2.16.1)</strong><br>**Documented change** — Google API tools can reload certain certificates and service account tokens.<br>**Regression test** — Rotate the test credential while a job waits for approval. Verify the identity on the resumed lookup and the behavior when renewal fails. |
| <strong>[OpenAI Agents SDK 0.27.0](https://github.com/openai/openai-agents-python/releases/tag/v0.27.0)</strong><br>**Documented change** — Realtime tool start and end events include the call ID.<br>**Regression test** — Start two lookups and finish them in reverse order. Match results by call ID before using either answer. |

## Rehearse a lost receipt

Use a fake booking ledger. Give the approved request the stable key `H17`. The ledger accepts at most one hold for that key, rejects a different request with the same key and supports a lookup by key. Those are design requirements for this exercise.

| Moment · Worker sees · Ledger shows |
| :--- |
| <strong>1 · Before booking</strong><br>**Worker sees** — Approval for one seat, key H17.<br>**Ledger shows** — No hold. |
| <strong>2 · Reply lost</strong><br>**Worker sees** — Timeout. Last saved state still says approved.<br>**Ledger shows** — H17 succeeded and produced receipt R84. |
| <strong>3 · Worker restarts</strong><br>**Worker sees** — Approval again. Read H17 before attempting another write.<br>**Ledger shows** — R84, with the expected workshop and party size. |
| <strong>4 · Reconcile</strong><br>**Worker sees** — Save R84 against H17 and finish.<br>**Ledger shows** — One hold after two worker attempts. |

Try a second run with the lookup unavailable. The right outcome is **unresolved**. Stop and ask a person to reconcile the ledger. A new key could create a duplicate. If the service offers neither reliable lookup nor duplicate protection, keep automatic retries off for that action.

## Check yourself

The dashboard reports a completed job, the checkpoint says approved and the ledger shows a different workshop. Which evidence wins?

<details>
<summary>See the review decision</summary>

Treat this as a mismatch. Preserve the approval, run ID and actual ledger entry. Stop further writes and escalate. A completed job can produce the wrong business outcome.

</details>

## Sources

The linked [software releases](../references.md#agent-software) and [service documentation](../references.md#hosted-products) establish the interfaces. H17 and R84 are invented. For a deeper treatment see [resuming after a write](../01-agent-patterns/harness-engineering.md#resume-without-repeating-a-write).

## Continue

- [Measure what a completed job costs](../09-playbooks/score-a-run.md)
- [Design a controlled product comparison](../09-playbooks/compare-agents.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

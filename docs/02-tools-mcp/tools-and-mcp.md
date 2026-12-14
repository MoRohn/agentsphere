<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/mcp-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/mcp-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/mcp-dark.svg">
  <img src="../../assets/diagrams/mcp-light.svg" alt="The model proposes a call. The host checks it and uses an MCP client to contact a server." width="100%">
</picture>
</p>

<p>
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
</p>

# Tools and MCP

<p><strong>You are here:</strong> Tools and MCP · <a href="../../paths/builder/README.md">Builder</a><br>
<strong>Next:</strong> <a href="gateways-and-routing.md">Gateways and routing</a></p>


The model proposes. The host checks. A tool acts. A protocol is the agreement that lets many tools plug into many hosts without a custom integration each time.

**Why it matters.** Without a tool, the agent can only talk. MCP matters when that tool should plug into more than one host. The smallest version is one function in the [Builder guide](../../paths/builder/README.md): the model asks, your code runs, the text comes back. This page is the contract around that function. One action per tool. A tool that both reads and sends hides the send.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Builder |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 20 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [Memory, tools, and planning](../00-foundations/memory-tools-planning.md) |

## What you will be able to do

- Write a tool contract a teammate can review.
- Explain MCP as the connection between a host and tool servers.
- Place agent-to-agent handoff next to tool calls, and mark what is only a post's claim.

## The contract, again, with teeth

From foundations, a tool has a name, a schema, a side effect, a permission, and a result. A few rules make that contract survivable:

| Rule · Why it is here |
| :--- |
| <strong>One side effect per tool</strong><br>"Search and also email the result" hides the email inside a read |
| <strong>The result includes failure</strong><br>The observe step needs the error, not a cheerful summary |
| <strong>Arguments are data</strong><br>File paths and URLs are inputs. Instructions hiding in those inputs are a threat, covered in [security](../07-security/threat-model.md) |
| <strong>The smallest permission</strong><br>A docs agent that can rewrite production is a bug you have not met yet |
| <strong>A person sees writes</strong><br>Limit reads by actor and purpose. Writes, sends, and deletes get a review or a very small allow-list |

## From proposal to receipt

**Synthesis.** Start with a direct function or API when one application owns both ends. Suppose the model requests `read_invite` with `{"id":"M2"}`. A schema can require a string and reject unknown keys. Even perfectly structured arguments might name another team's meeting. Resolve the caller from the session, verify access, validate the result and return an explicit status and revision. Treat text inside the result as data.

| Result · Next decision |
| :--- |
| <strong>Wrong type or missing field</strong><br>Reject before dispatch and return a narrow correction |
| <strong>Denied or expired access</strong><br>Stop for authorization. Never widen scope by switching tools. |
| <strong>Read timed out</strong><br>Retry within the deadline with a bounded delay if transient |
| <strong>Write timed out</strong><br>Outcome unknown. [Reconcile by operation ID](../01-agent-patterns/harness-engineering.md#resume-without-repeating-a-write). |
| <strong>Success response</strong><br>Compare the authoritative state with the requested change |

If the only interface is a browser, constrain the account and destinations, reobserve after navigation and verify the record by identifier. A click on “Save” is weak evidence. Prefer an API when it exposes explicit failure codes and a way to confirm the effect.

## MCP

**Established for [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).** A host can use an MCP client to discover capabilities on a server. Servers can expose tools, resources and prompts. A host decides which of those to show the model and when to invoke them.

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-tools-and-mcp-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-tools-and-mcp-wide.svg">
  <img src="../../assets/native/flow-tools-and-mcp-wide.svg" alt="Model · Host and MCP client · MCP server" width="100%">
</picture>

The [revision notes](https://modelcontextprotocol.io/specification/2026-07-28/changelog) remove the old initialization handshake and protocol sessions. Requests carry version and client capabilities in `_meta`. Servers must implement `server/discover`. Clients can use it for version selection. If a job needs state across calls, pass an explicit scoped handle. Do not mix these assumptions with an older SDK that expects `initialize`.

For a server advertising tools, follow pagination on [`tools/list` and invoke with `tools/call`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools). Restrict discovery by identity and narrow the visible list for the task. Refresh after changes. Test unknown names, schema changes and an `isError` result inside a successful protocol response. A request for more input is still pending. The [authorization profile](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) is optional and targets HTTP. A local stdio process needs its own restricted environment. Enforce object permissions in the service either way.

> [!NOTE]
> **Per post.** [@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850) says the OmniRoute gateway has "full support" for MCP and for an agent-to-agent architecture, used for automated model-pool management. That is a product claim. It is not a statement that every MCP host routes models, and it does not name a protocol version. The gateway's other claims are on the [next page](gateways-and-routing.md).

## Agent-to-agent, beside tools

A tool returns data or a side effect. An **agent-to-agent** handoff gives another agent a goal and a boundary, and takes back a result. Use a handoff when the subtask needs its own loop. Use a tool when you want one action and one observation.

The [A2A specification v1.0.1](https://a2a-protocol.org/v1.0.1/specification/) describes an **Agent Card** advertising interfaces and skills. Select a compatible binding and protocol version (such as `1.0`). A sent message may return a direct message or a task with status and artifacts. Record the task ID, handle an input request, and check terminal status and returned evidence before accepting work. Authenticate the remote service separately. A card describes capability, not trust.

A local function can wrap an agent. An MCP tool can front a long job. A2A is useful when another service owns the task lifecycle. For a helper in your own process a plain function or queue may suffice. A [skill file](../03-prompting-skills/prompts-and-skills.md) supplies procedure. It does not transport calls. Pin both endpoints and run discovery, allowed and denied calls, interruption and cancellation in staging before claiming compatibility.

The orchestration page is what a handoff looks like when a lead agent plans the phases: [orchestration](../04-multi-agent/orchestration.md).

## A gateway is not the protocol

MCP attaches tools and data to the host. A **gateway** attaches the host's model calls to providers, often through one OpenAI-compatible endpoint. They sit on different arrows in the diagram. Products may bundle them. The bundle is a product choice. OmniRoute's post claims both.

## Check yourself

1. Which five clauses belong on a tool you would let an agent call unattended?
2. In the diagram, what sits between the host and a file server?
3. Which OmniRoute capability is per post, and which idea (MCP as a protocol) is established?

## Sources

- Protocol rules follow the linked specifications. The contract and failure table are **Synthesis**.
- [@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850) — 2026-10-08. MCP and agent-to-agent claims, per post.

## Continue

- Next: [Gateways and routing](gateways-and-routing.md)
- Previous: [Wiki memory](../01-agent-patterns/wiki-memory.md)
- The runtime these tools sit in: [Harness engineering](../01-agent-patterns/harness-engineering.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

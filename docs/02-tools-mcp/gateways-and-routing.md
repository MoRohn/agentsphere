<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/gateway-routing-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/gateway-routing-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/gateway-routing-dark.svg">
  <img src="../../assets/diagrams/gateway-routing-light.svg" alt="Clients call one local OpenAI-compatible gateway, which routes to many providers and can fall back." width="100%">
</picture>
</p>

<p>
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
  &nbsp;
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
</p>

# Gateways and routing

<p><strong>You are here:</strong> Gateways and routing · <a href="../../paths/builder/README.md">Builder</a> · <a href="../../paths/operator/README.md">Operator</a><br>
<strong>Next:</strong> <a href="../09-playbooks/review-a-gateway.md">Review a gateway</a></p>


One client API in front. Many models behind it. A gateway is a routing layer, and it is also a place keys, logs, and provider terms collect.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Builder, then Operator |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 20 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [Tools and MCP](tools-and-mcp.md) |

## What you will be able to do

- Explain an OpenAI-compatible gateway in one diagram.
- Read the OmniRoute post as a claim sheet.
- Decide what you would verify before pointing an IDE at any such proxy.

## Why a gateway exists

Agent hosts already know how to call a chat API. Many of them let you set a base URL. A **gateway** listens on that URL and forwards the request to a provider you chose, or to the next provider in a chain. The host stays put. The model supply can move.

That idea is established. Which software does it well, under which terms, is a separate question. The post in this section is about one project.

## What the OmniRoute post claims

[@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850) describes OmniRoute as a local, high-performance AI gateway that pools free limits from many providers into one stream (per post). The post also points at a video on the status and [an earlier status by the same author](https://twitter.com/bober_smart/status/2103462864870686848). The project URL in the post is shortened. This guide does not guess the repository.

| Claim in the post · Status in this guide |
| :--- |
| <strong>A single OpenAI-compatible endpoint</strong><br>Per post |
| <strong>Model fallback and context compression</strong><br>Per post. Verify actual routes and fidelity. |
| <strong>Local key encryption and no telemetry</strong><br>Per post. Check the built version and logs. |
| <strong>MCP and agent handoffs</strong><br>Per post. No negotiated versions shown. |

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-gateways-and-routing-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-gateways-and-routing-wide.svg">
  <img src="../../assets/native/flow-gateways-and-routing-wide.svg" alt="Clients · Model gateway · Router and fallback · Provider pool · Local key store" width="100%">
</picture>

## When routing is worth it

**Synthesis.** Keep one provider until measured quality, availability or cost calls for another. Try a cheap model on low-risk extraction with a deterministic validator. Escalate ambiguous records to a stronger model or reviewer only within the data policy. An upstream refusal or permission denial is a stop. A provider timeout is a different event.

Record the actual provider, model revision, route reason, attempts and bill. Compare the routed policy against one model on the same cases. Include extra latency when both run. Test tool arguments, streamed errors, structured results and cancellation for each route. Accepting the same request shape does not guarantee the same behavior. If no approved route remains, return a partial draft with a gap and queue review.

> [!WARNING]
> **Check this before you route traffic.** Confirm the real repository yourself, read how keys are stored, see where requests go, and read the provider terms for the accounts you attach. The review checklist is the [gateway playbook](../09-playbooks/review-a-gateway.md). Threats specific to proxies and installable skills are in [gateways and supply chain](../07-security/gateway-and-supply-chain.md).

## What compression is doing, without the brand names

Shortening a prompt before it is sent is an established idea: drop repeated logs, fold boilerplate, keep the decision and the error. Measure the before and after on your own traces. Compression that drops the one line the model needed is a silent bug. If you turn it on, put it in the trajectory so you can see what was removed.

## Check yourself

1. What does "OpenAI-compatible" let a client avoid rewriting?
2. Which cells in the claim table have been audited by this guide?
3. Why is a shortened project link left as a shortened link?

## Sources

- [@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850) — 2026-10-08. All product rows in the table, per post.
- Established background: HTTP 429, the idea of an OpenAI-compatible base URL, and AES-256-GCM as a cipher mode. None of that confirms the product.

## Continue

- Practice: [Review a gateway](../09-playbooks/review-a-gateway.md)
- Case study: [Local gateway](../08-case-studies/local-gateway.md)
- Previous: [Tools and MCP](tools-and-mcp.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

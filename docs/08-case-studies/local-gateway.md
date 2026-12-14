<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/gateway-routing-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/gateway-routing-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/gateway-routing-dark.svg">
  <img src="../../assets/diagrams/gateway-routing-light.svg" alt="Gateway routing diagram" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Case study · Local gateway

<p><strong>You are here:</strong> Case study · Local gateway · <a href="../../paths/power-user/README.md">Power user</a><br>
<strong>Next:</strong> <a href="motion-and-web-stacks.md">Motion and web stacks</a></p>


OmniRoute, as one post describes it: a local OpenAI-compatible router in front of a large pool of providers.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Power user |
| :--- | :--- |
| <img src="../../assets/native/source.svg" width="17" alt=""> Source | [@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850) |
| <img src="../../assets/native/posted.svg" width="17" alt=""> Posted | 2026-10-08, @Bober_smart |
| <img src="../../assets/native/concept.svg" width="17" alt=""> Concept | [Gateways and routing](../02-tools-mcp/gateways-and-routing.md) |

## The situation

The post says a local gateway pools free limits from many providers, speaks one API that coding agents already use, falls back when a provider returns 429 or runs out of quota, compresses context, stores keys locally, and speaks MCP plus an agent-to-agent setup. It also leads with a leak and a huge free-token number.

## Claims

The [concept page](../02-tools-mcp/gateways-and-routing.md) keeps the product claims **Per post**. Neither scale nor telemetry assurances establish suitability. A useful test is a permitted primary route with no authorized fallback. On a simulated outage the request must stop. An answer from another provider would be a policy failure even if correct.

The project link in the post was not resolved. An earlier status by the same author: [twitter.com/bober_smart/status/2103462864870686848](https://twitter.com/bober_smart/status/2103462864870686848).

## What to use

The picture: many hosts, one local endpoint, explicit fallback, keys that do not have to sit in a third-party proxy. Then verify it with the [review playbook](../09-playbooks/review-a-gateway.md).

## What to leave

The leak framing. Any plan to aggregate accounts you do not control. Any percentage you have not measured.

## Sources

- [@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850)

## Continue

- Next study: [Motion and web stacks](motion-and-web-stacks.md)
- Security: [Gateways and supply chain](../07-security/gateway-and-supply-chain.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/gateway-routing-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/gateway-routing-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/gateway-routing-dark.svg">
  <img src="../../assets/diagrams/gateway-routing-light.svg" alt="A local gateway between clients and providers" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
</p>

# Gateways and supply chain

<p><strong>You are here:</strong> Gateways and supply chain · <a href="../../paths/operator/README.md">Operator</a><br>
<strong>Next:</strong> <a href="../09-playbooks/review-a-gateway.md">Review a gateway</a></p>


A proxy may see prompts and keys. A skill can influence an agent and may include executable code. Review both the package and the permissions it receives.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Operator |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 15 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [Gateways and routing](../02-tools-mcp/gateways-and-routing.md) and [threat model](threat-model.md) |

## What you will be able to do

- Review a gateway with eight questions.
- Review a skill or MCP server with six questions.
- Keep provider terms in the picture next to the architecture.

## Gateways

The OmniRoute post claims a local-first design, AES-256-GCM for keys, zero telemetry, and requests that go to providers rather than through an extra cloud ([@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850), per post). Those are the right topics for a review. They are not the review.

| Question · Why you ask it |
| :--- |
| <strong>Can you read the source of the build you are running?</strong><br>A name in a post is not a commit you have |
| <strong>Where do keys sit at rest, and who can read that store?</strong><br>"Encrypted locally" still needs a look at the code path |
| <strong>Does any request go anywhere besides the provider you chose?</strong><br>Telemetry, updates, and "anonymous" stats are easy to miss |
| <strong>What is logged, and is the log redacted?</strong><br>The proxy sees the prompt |
| <strong>What happens on a 429?</strong><br>Fallback is a feature and also a way to spray a prompt across accounts |
| <strong>Whose accounts are attached?</strong><br>Keys you issued, on terms you accept |
| <strong>Does pooling free tiers match those terms?</strong><br>A routing trick can still be a terms breach |
| <strong>Can you point only a test repo at it first?</strong><br>Limit the blast radius while you watch a day of traces |

> [!WARNING]
> **Free tokens and "leaked" builds.** The post frames a leak and a very large free-token number as the news. Do not hunt leaked credentials. Do not treat a giveaway figure as capacity you own. If the software is legitimate, you can find a repository, build it, and use accounts you control.

The hands-on list is the [gateway playbook](../09-playbooks/review-a-gateway.md).

## Skills, MCP servers, and design packs

The motion post's useful security line is to check each repository before you install ([@N01ennn](https://x.com/N01ennn/status/2108182955671580771), per post). The website-library post invites you to paste prompts and source into an agent ([@himanshubuildss](https://x.com/himanshubuildss/status/2108540618553356666), per post). Pasted text can still influence a tool-using agent.

| Question · A careful answer |
| :--- |
| <strong>What does install run?</strong><br>You can say, because you read it |
| <strong>Which commit?</strong><br>Pinned, not a floating default branch |
| <strong>What tools does the skill tell the agent to use?</strong><br>Listed, and narrower than your personal shell |
| <strong>Does the skill ask to be trusted over other instructions?</strong><br>You reject packs that tell the agent to ignore its standing rules |
| <strong>Where does it phone home?</strong><br>You looked |
| <strong>Can it see production keys?</strong><br>Not in the environment where you try it |

## Compression and traces

Record source revision, transformation version and redacted checks before and after compression. Prefer a synthetic reproducer over retaining raw prompts. If evidence vanishes in the smaller input, disable compression for that task.

## Check yourself

1. Why is "0 telemetry" a claim to test rather than a feature to repeat?
2. What is wrong with attaching a free-tier account you do not control?
3. Which sentence in the motion post is the supply-chain rule?

## Sources

- [@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850) — gateway security claims, per post.
- [@N01ennn](https://x.com/N01ennn/status/2108182955671580771) — check repos before install, per post.
- [@himanshubuildss](https://x.com/himanshubuildss/status/2108540618553356666) — paste prompts and source into an agent, per post.
- The question lists are synthesis.

## Continue

- Practice: [Review a gateway](../09-playbooks/review-a-gateway.md)
- Previous: [Find, review, fix, retest](find-fix-retest.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

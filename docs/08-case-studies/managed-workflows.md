<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/orchestration-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/orchestration-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/orchestration-dark.svg">
  <img src="../../assets/diagrams/orchestration-light.svg" alt="Lead agent orchestration diagram" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Case study · Managed workflows

<p><strong>You are here:</strong> Case study · Managed workflows · <a href="../../paths/power-user/README.md">Power user</a><br>
<strong>Next:</strong> <a href="local-gateway.md">Local gateway</a></p>


A public-beta announcement of a lead agent that plans in phases and combines the results.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Power user |
| :--- | :--- |
| <img src="../../assets/native/source.svg" width="17" alt=""> Source | [@ClaudeDevs](https://x.com/ClaudeDevs/status/2108591328732856655) |
| <img src="../../assets/native/posted.svg" width="17" alt=""> Posted | 2026-10-09, @ClaudeDevs |
| <img src="../../assets/native/concept.svg" width="17" alt=""> Concept | [Orchestration](../04-multi-agent/orchestration.md) |

## The situation

[@ClaudeDevs](https://x.com/ClaudeDevs/status/2108591328732856655) said Claude Managed Agents dynamic workflows were in public beta. The entire mechanism in the text is: a lead agent writes a plan, the plan runs across many agents in phases, and the results are combined at the end.

## Claims

| Claim · Status |
| :--- |
| <strong>The feature is in public beta</strong><br>Per post, as of 2026-10-09. Check current docs before you depend on it |
| <strong>It is multi-agent orchestration for ambitious workloads</strong><br>Per post, marketing scope included |
| <strong>A lead writes a phased plan and combines results</strong><br>Per post |
| <strong>Anything about pricing, limits, models, or phase types</strong><br>Not in the post. Not invented here |

The post includes a video URL on the status and a shortened link. The shortened link stays unresolved.

## What the service documents

**Established as documented behavior.** [Anthropic's workflow runs](https://platform.claude.com/docs/en/managed-agents/workflow-runs) describes background execution, phase events and pauses when a budget is reached. The agent can start more work after a run. In a test, pause a run and confirm that the consumer waits for completion and checks the merged artifact. Compare the same task with a single worker before paying for fan-out.

## What to use

The visibility questions on the concept page: if you cannot read the plan, the phase artifacts, and the merge, you cannot operate the system. The worker boxes in the diagram are illustrations of that shape, not a screenshot of the product.

## What to leave

A phase ending does not mean the task is complete. The announcement alone cannot establish a reliability gain.

## Sources

- [@ClaudeDevs](https://x.com/ClaudeDevs/status/2108591328732856655)

## Continue

- Next study: [Local gateway](local-gateway.md)
- Previous: [Compounding wiki](compounding-wiki.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

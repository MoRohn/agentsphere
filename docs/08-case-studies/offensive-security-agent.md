<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/security-loop-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/security-loop-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/security-loop-dark.svg">
  <img src="../../assets/diagrams/security-loop-light.svg" alt="Security review loop" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Case study · Offensive security agent

<p><strong>You are here:</strong> Case study · Offensive security agent · <a href="../../paths/power-user/README.md">Power user</a><br>
<strong>Next:</strong> <a href="../09-playbooks/index.md">Playbooks</a></p>


Antigen, as announced: an agent that maps a surface, probes it, ships fixes for review, and tests again.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Power user |
| :--- | :--- |
| <img src="../../assets/native/source.svg" width="17" alt=""> Source | [@antigenco](https://x.com/antigenco/status/2108334286978113634) |
| <img src="../../assets/native/posted.svg" width="17" alt=""> Posted | 2026-10-08, @antigenco |
| <img src="../../assets/native/concept.svg" width="17" alt=""> Concept | [Find, review, fix, retest](../07-security/find-fix-retest.md) |

## The situation

The post is a product introduction. The verbs are map, exploit, secure, probe, ship fixes for the team's review, and test again. The post does not include a resolved documentation URL.

## Claims

| Claim | Status |
| --- | --- |
| Antigen is an offensive security agent | Per post |
| It maps and probes an attack surface, then proposes fixes | Per post |
| Fixes are shipped for a team's review | Per post. This is the part the concept page treats as the gate |
| A retest checks that the issues were patched | Per post |
| How probing or exploitation is done | Not taught. Out of scope for this guide |

## What to use

The loop with a person on the merge, and a retest that does not trust the agent's summary of itself. Record findings as pages so the next run sees status, not a fresh scan with no memory.

**Synthesis.** For a review drill use a fictional finding with a proposed change and no retest record. Leave it open. Closure requires a reviewer, a matching version and independent evidence of the outcome. Keep sensitive details in a restricted record.

## What to leave

Any request to expand "exploit" into steps. Any use against a system you are not allowed to test. The [security index](../07-security/index.md) states that boundary for later sources too.

## Sources

- [@antigenco](https://x.com/antigenco/status/2108334286978113634)

## Continue

- [Playbooks](../09-playbooks/index.md)
- Previous: [Local inference](local-inference.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

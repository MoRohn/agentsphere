<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/gateway-routing-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/gateway-routing-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/gateway-routing-dark.svg">
  <img src="../../assets/diagrams/gateway-routing-light.svg" alt="Gateway routing" width="100%">
</picture>
</p>

<p>
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Playbook · Review a gateway

<p><strong>You are here:</strong> Review a gateway · <a href="../../paths/power-user/README.md">Power user</a><br>
<strong>Next:</strong> <a href="research-agent.md">Research agent</a></p>


Decide whether a local model gateway is allowed to see your prompts. The worked example is the OmniRoute post. The checklist fits the next gateway someone sends you.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Power user |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About an hour, longer if you read the code |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [Gateways and routing](../02-tools-mcp/gateways-and-routing.md) and [supply chain](../07-security/gateway-and-supply-chain.md) |
| <img src="../../assets/native/produces.svg" width="17" alt=""> Produces | A note with a decision: use, use only on a sandbox repo, or do not use |

## 1. Start from the claim sheet

Write the claims you are being sold. For OmniRoute, copy them from the [concept page](../02-tools-mcp/gateways-and-routing.md) and mark each one unverified until you have looked. If the link you were given is a shortened URL, open the post yourself. Do not install from a name you searched and hoped was the same project.

## 2. Answer the eight questions

| # · Question · Your note |
| :--- |
| <strong>1</strong><br>**Question** — Which commit or image are you reviewing?<br>**Your note** — ____ |
| <strong>2</strong><br>**Question** — Where are keys stored, and can the process print them?<br>**Your note** — ____ |
| <strong>3</strong><br>**Question** — List every host the process talks to, besides the provider.<br>**Your note** — ____ |
| <strong>4</strong><br>**Question** — What is written to logs? Paste a redacted sample.<br>**Your note** — ____ |
| <strong>5</strong><br>**Question** — On a 429, what exactly is retried, and to which account?<br>**Your note** — ____ |
| <strong>6</strong><br>**Question** — Whose keys are configured? Did you create them?<br>**Your note** — ____ |
| <strong>7</strong><br>**Question** — Do the provider terms allow this routing?<br>**Your note** — ____ |
| <strong>8</strong><br>**Question** — What is the blast radius if the proxy is malicious or buggy?<br>**Your note** — ____ |

A "0 telemetry" sentence in a post does not answer question 3. An AES-256-GCM mention does not answer question 2 until you see the call.

## 3. Watch one real request

Point a scratch project at the gateway. Send a prompt that contains a canary phrase you can search for, not a secret. Then look:

| Look at | You are checking |
| --- | --- |
| The provider dashboard | The request arrived where you thought |
| The proxy log | The canary is stored the way you accept |
| The fallback, if you can trigger a failure safely | The retry did not fan out to an account you did not intend |

Use a simulated error on an approved test route. Verify each configured branch separately, including refusal when no allowed destination remains. A dashboard entry alone cannot rule out additional recipients.

## 4. Decide

| Decision · When it is honest |
| :--- |
| <strong>Use</strong><br>Verified permitted routes, credentials, logging, redaction and terms for this build |
| <strong>Sandbox only</strong><br>The code looks fine and you have not finished the log and terms checks |
| <strong>Do not use</strong><br>You cannot find the source, the keys are not yours, or the terms say no |

Write the decision in your team wiki, with the date and the commit. That is the memory pattern. The next person should not have to trust the chat where you said "seems legit."

## 5. If you also turn on compression

Use synthetic prompts with a known required line. Compare answers before and after compression, including the missing-line case. If a real trace is needed, minimize and redact it before storage and apply an approved expiry.

## Check yourself

1. Which question does "local-first" fail to answer by itself?
2. What do you send instead of a real secret when you want to see a log?
3. Where does the decision get written?

## Sources

- [@Bober_smart](https://x.com/Bober_smart/status/2108293657552117850) — the claims under review, per post.
- The eight questions and the decision table are synthesis.

## Continue

- [Research agent](research-agent.md)
- [Local gateway case study](../08-case-studies/local-gateway.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

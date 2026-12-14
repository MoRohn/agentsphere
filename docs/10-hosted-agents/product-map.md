<p>
  <a href="../../paths/explorer/README.md"><img src="../../assets/badges/level-explorer.svg" alt="Explorer" height="28"></a>
  &nbsp;
  <a href="../../paths/builder/README.md"><img src="../../assets/badges/level-builder.svg" alt="Builder" height="28"></a>
  &nbsp;
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
  &nbsp;
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Choose an agent product

<p><strong>You are here</strong> · Agent products · <a href="../learning-paths.md">Learning paths</a><br>
<strong>Next</strong> · <a href="index.md">Hosted agents</a></p>

A museum has one seat left in a workshop. A visitor asks for two. A chat can draft a polite reply. A booking agent can check inventory. A refund agent can move money. Which job are you delegating?

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Explorer, Builder, Operator, Power user |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | 10 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | One task you can describe |

## What you will be able to do

Choose a starting point for a real task, name the parts someone else operates and set one condition that would rule the product out.

## What do you want to hand off?

**Synthesis.** Open the question closest to your job. Each route ends with something you can check.

<details>
<summary><strong>I want help with my inbox or a shared queue.</strong></summary>

Start with [hosted agents](index.md). Compare Cowork, Dots, Muse and Grok Bot for individual work. For a shared queue, compare [Gemini minis, Copilot Studio and Salesforce Service Assistant](index.md#who-owns-a-shared-task). Ask whose account opens the customer record. If you only need wording, paste invented facts into a chat and leave the inbox disconnected.

</details>

<details>
<summary><strong>I want an assistant I can run and change.</strong></summary>

Compare [OpenClaw, Hermes Agent, goose and Browser Use](open-assistants.md). Pick by the part you need to control, from incoming messages to saved skills. Trace one request all the way to the model and the tool. Reject a setup that sends restricted content to an unapproved destination.

</details>

<details>
<summary><strong>I need a patch I can review.</strong></summary>

Compare [coding agents](coding-agents.md). Start with a local copy for a supervised edit. Choose a separate worker when you need background work and can reproduce the build elsewhere. Ask for the exact starting revision, patch and failing test.

</details>

<details>
<summary><strong>I need a repeatable process that survives a crash.</strong></summary>

Compare [frameworks and managed runs](agent-runtimes.md). If every decision fits a short rule, try a script first. For uncertain inputs, put the model in charge of extracting the request and keep the booking rule in code. Test what happens when the reply from the booking system goes missing.

</details>

## What does open mean here?

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-agent-layers-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-agent-layers-wide.svg">
  <img src="../../assets/native/flow-agent-layers-wide.svg" alt="A user starts a task in an app. The harness requests a model decision, then a tool acts under a specific identity and leaves evidence." width="100%">
</picture>

**Established.** The [Open Source Definition](https://opensource.org/osd) covers rights including modification and redistribution. A public repository alone proves very little. Name the component and read its license. These examples use the [December release record](../references.md#agent-software).

| Layer · Question · Example |
| :--- |
| <strong>Product</strong><br>**Question** — Can I run my own copy of the interface and decision loop?<br>**Example** — [Claude Code](https://code.claude.com/docs/en/legal-and-compliance) is distributed under product terms. [Codex CLI](https://github.com/openai/codex/blob/rust-v0.177.4/LICENSE) has an Apache-2.0 license. Both can start in a terminal. |
| <strong>Model</strong><br>**Question** — Do I call a provider or have permission and hardware to run the model myself?<br>**Example** — [Qwen Code](coding-agents.md#open-source-clients) supports different providers. Downloadable model parameters, often called open weights, have their own terms. |
| <strong>Execution</strong><br>**Question** — Where do files, browser sessions and commands live?<br>**Example** — [OpenHands](coding-agents.md#open-source-clients) can use several backends. A local window can control a remote worker. |
| <strong>Identity</strong><br>**Question** — Who can authorize a connection?<br>**Example** — [Hermes Agent](open-assistants.md#what-changes-when-you-fork) separates permission to modify code from access to a registered sign-in client. |

**Closed-source and hosted describe different things.** Closed-source software can execute on your laptop. An open-source app can call a paid, proprietary model. For a hosted product, record what the service exposes and mark the internal parts you cannot inspect as unknown.

## What changed in December 2026?

| Date · Change · Decision to revisit |
| :--- |
| <strong>2 December</strong><br>**Change** — [Salesforce changed where new Service Assistant agents are created](index.md#who-owns-a-shared-task).<br>**Decision to revisit** — Identify the active version before comparing an existing service plan with a new one. |
| <strong>7 December</strong><br>**Change** — [Meta announced Muse in the EU](index.md#access-and-cost).<br>**Decision to revisit** — Recheck region, device and subscription assumptions from US launch coverage. |
| <strong>9 December</strong><br>**Change** — Google announced [team minis](index.md#who-owns-a-shared-task) in preview and a separate [model access pilot](open-assistants.md#what-changes-when-you-fork) for eligible tools.<br>**Decision to revisit** — Check the worker account and the billing account independently. |
| <strong>10–13 December</strong><br>**Change** — New [software tags](../references.md#agent-software) include Kimi Code CLI, OpenClaw, Hermes Agent and Qwen Code.<br>**Decision to revisit** — Record the exact package, version and provider before repeating an old comparison. |

## Check yourself

The museum wants a reply only. Which product needs booking privileges?

<details>
<summary>Reveal the smallest useful setup</summary>

None. Supply the current availability and ask for a draft. To check live inventory, add a read-only lookup. A reservation would be a new job with a different approval and a receipt.

</details>

## Sources

The [software record](../references.md#agent-software) and [hosted product record](../references.md#hosted-products) cover releases and vendor statements through 13 December 2026. Living pages were checked on 14 December. The questions and museum examples are **Synthesis**. This is a selection of products with different operating choices, with no ranking by performance.

## Continue

- [Compare two agents on the same four requests](../09-playbooks/compare-agents.md)
- [Trace a decision through the harness](../01-agent-patterns/harness-engineering.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

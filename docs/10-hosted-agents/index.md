<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/sections/10-hosted-agents-dark.png">
    <img src="../../assets/sections/10-hosted-agents-light.png" alt="Hosted agents: products you can rent" width="100%">
  </picture>
</p>

<p>
  <a href="../../paths/operator/README.md"><img src="../../assets/badges/level-operator.svg" alt="Operator" height="28"></a>
  &nbsp;
  <a href="../../paths/power-user/README.md"><img src="../../assets/badges/level-power.svg" alt="Power user" height="28"></a>
</p>

# Hosted agents

<p><strong>You are here:</strong> Hosted agents · <a href="../../paths/operator/README.md">Operator</a> · <a href="../../paths/power-user/README.md">Power user</a><br>
<strong>Next:</strong> <a href="open-assistants.md">Open-source assistants</a></p>


A hosted agent delegates part of the work to a service. You can use a finished app or configure a worker for your team. The product decides what it can see, what it may change, what it keeps, and when it must ask you. This guide calls that surrounding system the harness.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Operator, then Power user |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 25 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | [Harness engineering](../01-agent-patterns/harness-engineering.md) |

**Research cutoff 13 December 2026.** The examples below describe vendor documentation, not an account test. An announcement shows what was offered at launch. A living help page may have changed since the cutoff. Verify your seat, region, administrator settings, retention and billing screen before connecting data.

<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/hosted-agents-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/hosted-agents-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/hosted-agents-dark.svg">
    <img src="../../assets/diagrams/hosted-agents-light.svg" alt="Grok Bot, Muse and Dots use cloud computers. Cowork offers remote sessions and desktop access. Copilot Studio can use an assigned machine." width="100%">
  </picture>
</p>

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-10-hosted-agents-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-10-hosted-agents-wide.svg">
  <img src="../../assets/native/flow-10-hosted-agents-wide.svg" alt="Execution · Cloud · Grok Bot · shared · Muse · dedicated VM · Dots · Cowork · Device access · Copilot Studio · assigned machine" width="100%">
</picture>

## What you will be able to do

Choose a place for a job, identify the authority it needs and verify the cost unit. Start by separating the machine where a task runs from the account it uses. A cloud session may still depend on your desktop for one step.

## Compare the same task

Suppose you want to review meeting changes overnight and leave a draft. **Established** here means the linked source documents the behavior. The last column is **Synthesis**.

| Product and source · Documented boundary · What to test with invented invitations |
| :--- |
| <strong>[Grok Bot](https://docs.grok.com/grok-bot/overview)</strong><br>**Documented boundary** — Bots can hand off work and share a persistent cloud computer with files, browser and terminal.<br>**What to test with invented invitations** — Check what the second bot can see. A different name gives no assurance of isolation. |
| <strong>[Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) by Meta</strong><br>**Documented boundary** — A dedicated virtual machine with a browser continues work after the app closes. [Approval guidance](https://www.meta.com/help/superintelligence/1385290430137537/) covers sensitive actions.<br>**What to test with invented invitations** — Inspect connected accounts, memory and activity. Use a read-only source and keep sending unavailable. |
| <strong>[Dots](https://openai.com/index/introducing-dots/) by OpenAI</strong><br>**Documented boundary** — A cloud computer and plugins support ongoing work. The November update describes more than one underlying model.<br>**What to test with invented invitations** — Check scheduled work and plugin scopes. Compare the result with a fresh conversation and log the product settings available to you. |
| <strong>[Claude Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) by Anthropic</strong><br>**Documented boundary** — Remote sessions and scheduled work are distinct from [desktop computer use](https://claude.com/resources/articles/dispatch-and-computer-use).<br>**What to test with invented invitations** — Compare a connected source with a local-only file. Close the desktop and check which part still completes. |
| <strong>[Copilot Studio computer use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use) by Microsoft</strong><br>**Documented boundary** — A tool in an agent operates a configured machine. Shared agents can act with maker credentials.<br>**What to test with invented invitations** — Use a dedicated test identity. Check access as a second user and require an independent read of the draft. |

## Who owns a shared task?

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-workplace-agents-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-workplace-agents-wide.svg">
  <img src="../../assets/native/flow-workplace-agents-wide.svg" alt="Compare a personal request and a team-owned automation by checking who can read, who can write and who reviews the result." width="100%">
</picture>

A museum visitor asks to move a booking. An employee can read the request, a team assistant can prepare a plan and a booking service can change inventory. Find the account behind each step. The examples below describe different parts of that workflow.

| Product · Documented behavior · Try in a test workspace |
| :--- |
| <strong>[Gemini agent for business](https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/)</strong><br>**Documented behavior** — On 9 December Google announced broader Workspace access and previewed specialized personal and team agents called minis. Team minis have Workspace accounts of their own.<br>**Try in a test workspace** — Share an invented roster with a staff member alone. Then check the team mini's access separately. Which identity appears in activity records? |
| <strong>[Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use)</strong><br>**Documented behavior** — Computer use can operate under the maker's credentials even when another person starts the agent.<br>**Try in a test workspace** — Compare the initiating user's rights with the machine account. Keep the booking screen read-only in both accounts. |
| <strong>[Salesforce Service Assistant](https://help.salesforce.com/s/articleView?id=release-notes.rn_sra_builder.htm&language=en_US&release=264&type=5)</strong><br>**Documented behavior** — Starting 2 December, new Service Assistant agents use Agentforce Builder. Agent Script supports conditions and variables. Existing legacy agents can keep running during migration.<br>**Try in a test workspace** — Give both versions a case missing the booking number. Compare the proposed next step and confirm which version is active before attributing a difference to the model. |

**Synthesis.** Ask the team to remove one person's access and repeat the lookup. A shared worker with a separate account may retain its own access. Review that account, queued tasks and shared outputs during offboarding.

## Access and cost

These are billing and availability examples for specific offers. Never infer a universal price from a plan name.

- **Grok Bot.** The [FAQ](https://docs.grok.com/grok-bot/faq) separates new X subscriptions from legacy plans. It lists Premium, Super and Ultra for new customers, with shared weekly usage and prepaid overage. Check legacy on-demand settings separately.
- **Muse.** Meta's [7 December EU announcement](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/) describes access for adults on iOS, Android and web, free use and optional subscriptions for more usage. The original US rollout does not bound later availability.
- **Dots.** [Setup and eligibility](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot) distinguishes native mobile apps from mobile web. It lists eligible Business Standard and Premium seats and workspace controls for Enterprise, Edu and Healthcare. On Plus, check account eligibility and limits for work started in other tools. Older desktop-only setup advice is unreliable.
- **Cowork.** The linked help page lists paid plans and owner controls on Enterprise. The desktop article lists Pro, Max and Ultra for computer use on macOS and Windows. Check the app setting before promising unattended screen work.
- **Copilot Studio.** Microsoft's 4 December documentation lists 5 Copilot Credits per standard step and 15 per premium step. A step may include multiple low-level actions. Multiply by actual billed steps and check your contract for currency conversion and machine costs.

## When to build instead

Compare [open-source assistants](open-assistants.md) if you need to control saved context, or [frameworks and managed runs](agent-runtimes.md) if you need to decide exactly what happens after a failed write.

Need to enforce an exact receipt before a write? Try a small [SDK loop](../../paths/builder/README.md). [Hugging Face smolagents](https://huggingface.co/docs/smolagents/main/reference/agents) exposes model, tools, step limits and callbacks. For recovery across interruptions compare [checkpointed execution](../01-agent-patterns/harness-engineering.md#resume-without-repeating-a-write). For background delegation inspect [managed workflow events](../08-case-studies/managed-workflows.md). In each case budget for hosting, access controls and maintenance you still own.

## Power-user checklist

Map the six [harness responsibilities](../01-agent-patterns/harness-engineering.md) onto a trial. Record visible inputs, selected context, schedule and stop rule, permitted actions, retained state and evidence of success. Test a missing update, revoke access, cancel a queued job and inspect retained artifacts. Compare completion, unauthorized actions, human review minutes and total cost with a manual draft. If a required audit event is invisible, withhold unattended access.

## Check yourself

Which account owns the screen session? What happens if the laptop sleeps? Where could you confirm both the finished draft and the lack of a send? If any answer depends on a setting you cannot inspect, keep the job supervised.

## Sources

The product links above are primary documentation. See [dates and limitations](../references.md#hosted-products).

## Continue

- [Choose an agent product](product-map.md)
- [Test two products on four requests](../09-playbooks/compare-agents.md)
- The six parts, without a vendor: [Harness engineering](../01-agent-patterns/harness-engineering.md)
- Where a run should live: [Cloud and local](../05-runtime-infra/cloud-and-local.md)
- Map: [Guide](../README.md)

---

[Map](../README.md) | [Paths](../learning-paths.md) | [Glossary](../glossary.md) | [References](../references.md)

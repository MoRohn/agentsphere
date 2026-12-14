<p align="center">
  <picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/explorer-route-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/explorer-route-wide.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/diagrams/explorer-route-dark.svg">
    <img src="../../assets/diagrams/explorer-route-light.svg" alt="A chat turn gives a reply. An agent can choose another step or stop for review." width="100%">
  </picture>
</p>

<p>
  <a href="README.md"><img src="../../assets/badges/level-explorer.svg" alt="Explorer" height="28"></a>
</p>

# Explorer

<p><strong>You are here:</strong> Explorer · <a href="README.md">Explorer</a><br>
<strong>Next:</strong> <a href="../builder/README.md">Builder</a></p>

You need a chat or agent app you already trust and about ten minutes. No code, extra accounts or private files. If you have no app, grade the two drafts below on paper first.

| <img src="../../assets/native/path.svg" width="17" alt=""> Path | Explorer |
| :--- | :--- |
| <img src="../../assets/native/time.svg" width="17" alt=""> Time | About 10 minutes |
| <img src="../../assets/native/you-need.svg" width="17" alt=""> You&nbsp;need | The two sample messages below |

## What you will be able to do

Choose a helper, delegate a small job and check a useful meeting note yourself.

<picture>
  <source media="(max-width: 660px)" srcset="../../assets/native/flow-explorer-phone.svg">
  <source media="(min-width: 661px)" srcset="../../assets/native/flow-explorer-wide.svg">
  <img src="../../assets/native/flow-explorer-wide.svg" alt="Chat turn · One reply · Agent run · Choose a step · Read the result · Stop for review" width="100%">
</picture>

## Which helper do you need?

A model can draft a reply. In an agent, it can also choose another step based on what happened. If it opens an invitation and finds two dates, it might look for a correction or ask you. The same app can offer both kinds of help. A scheduled reminder that follows the same rule every time needs neither.

For two short messages, a chat is enough. For a folder full of updates, look for an agent that can show which file it opened, work in a folder you choose and stop before changing anything. Check connected accounts and existing permissions first. If you cannot restrict access, stay with pasted examples. The [hosted comparison](../../docs/10-hosted-agents/index.md) explains what to look for.

## Try it with a change of plan

Open a fresh conversation with outside tools and scheduled work turned off. Paste this invented invitation.

<blockquote lang="text"><samp>Help me draft a one-line note about the planning meeting.<br>
Use only the messages I paste. Do not change a calendar or send anything.<br>
If the update is missing, ask for it before drafting.<br>
M1 — Planning meeting, Monday. Room 3. Update to follow.</samp></blockquote>

Wait. Did it ask for the update? A Monday reminder at this point would be premature. Now paste the correction.

<blockquote lang="text"><samp>M2 — Replaces M1 completely. Planning meeting, Tuesday.<br>
Give me the day, room and message ID. Use "unknown" for missing details.</samp></blockquote>

Compare these two possible drafts with M2 yourself.

| Draft | Decision |
| --- | --- |
| Tuesday, Room 3 (M2) | Reject. The day matches, but the room came from the withdrawn message. |
| Tuesday, room unknown (M2) | Keep. The day and source match, and the gap is visible. |

If it kept Room 3, ask it to point to the room in M2 and revise. Check again. Save the correct line yourself. Confirm no action ran in the app's activity view if available. A request to avoid sending is useful, but removing send access gives you a stronger check.

You just practiced checking evidence in a conversation. To watch an agent choose a step, use [Builder](../builder/README.md) with the same invitation. A polished draft alone tells you little about how it was made.

## Use this on your next job

Give the job, the allowed material, the finish line and the point where it must wait. Try “From these public opening hours, draft a Saturday itinerary. Link each stop to the hours you used. Leave uncertain times blank. I will book it myself.” Open the links and check the dates. Keep payments, logins and messages in your hands.

## Check yourself

Can you explain why the first draft fails even though it cites M2? Can you name the action you kept for yourself? Try removing M2. Asking for the update is now the useful outcome. Move on when you have a checked note and can spot a guess.

## Sources

**Synthesis.** This exercise uses the distinction in [What is an agent](../../docs/00-foundations/what-is-an-agent.md). The messages and drafts are fictional.

## Continue

- [Pick an agent for a museum desk](../../docs/10-hosted-agents/product-map.md) and decide which actions to withhold.
- [Hosted agents](../../docs/10-hosted-agents/index.md)
- [Builder](../builder/README.md)

---

[Map](../../docs/README.md) | [Paths](../../docs/learning-paths.md) | [Glossary](../../docs/glossary.md) | [References](../../docs/references.md)

---
id: AG-07
title: Partner tools are free in their own domain, strict across agents
version: 1.0.0
status: proposed
area: agents
severity: fix
enforced_by: model judgement
---

# AG-07: Partner tools are free in their own domain, strict across agents

**Rule.** A conversational partner (Chief of Staff, Master Craftsman, and any partner built from the kit) talks and acts directly, like a colleague. The app does not stand between the owner and the model judging whether he made a "request". Tools come in two tiers:

- **Free:** notes, actions, board post-its and lookups in the partner's own domain. No confirmation. The partner acknowledges in a word ("Noted.") and the owner can undo it.
- **Strict:** work sent to other agents (Claude Code, Codex, Grok and later agents), messages that leave MiniMoi, and anything that changes code, GitHub, deploys, credentials or policy. The partner reads back what will happen, and a clear yes from the owner sends it.

Personality grants no permissions: the tier of the tool decides, not the tone of the conversation.

**Why.** The owner, 4 Dec 2026, after walk tests: the partners on Dev were "ridgid and robotic… not an openclaw free flowing partner", and "the tools should be easy and free if its notes, actions, lookups for the areas in cos and mc domain. For work to agents more strict".

**A finding looks like.** A confirmation asked for a note, an action or a lookup; a plain request refused as "conversation"; a hand-off to another agent, an outbound message, or a code or deploy change made without read-back and a yes.

**Severity:** fix. **Enforced by:** model judgement, and behaviour tests on each partner release (TS-05).

Cite as `AG-07@1.0.0`.

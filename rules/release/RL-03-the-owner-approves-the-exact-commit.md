---
id: RL-03
title: The owner approves the exact commit
version: 1.0.0
status: proposed
area: release
severity: fix
enforced_by: process
---

# RL-03: The owner approves the exact commit

**Rule.** Production needs the owner's recorded approval naming the commit (or release ticket). Approval is used once and does not carry over to the next change.

**Why.** The approval gate is the owner's review of what actually ships.

**A finding looks like.** A production deploy with no recorded owner approval for that commit.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `RL-03@1.0.0`.

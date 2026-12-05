---
id: RL-05
title: Every release has a way back
version: 1.0.0
status: proposed
area: release
severity: fix
enforced_by: process
---

# RL-05: Every release has a way back

**Rule.** The way back is known before the release: revert and redeploy by default; pinned images, persona pins or switches where they exist.

**Why.** Recovery time, not failure rate, decides how bad an incident is.

**A finding looks like.** A release ticket with no rollback line.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `RL-05@1.0.0`.

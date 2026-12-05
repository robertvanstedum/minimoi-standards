---
id: RL-06
title: One production deploy at a time
version: 1.0.0
status: proposed
area: release
severity: fix
enforced_by: ci
---

# RL-06: One production deploy at a time

**Rule.** Production deploys are serialised; later pushes queue.

**Why.** Concurrent deploys caused the 12 Nov 2026 incident.

**A finding looks like.** Two overlapping production deploy runs.

**Severity:** fix. **Enforced by:** CI check.

Cite as `RL-06@1.0.0`.

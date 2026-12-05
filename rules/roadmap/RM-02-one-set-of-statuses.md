---
id: RM-02
title: One set of statuses
version: 1.0.0
status: proposed
area: roadmap
severity: fix
enforced_by: ci
---

# RM-02: One set of statuses

**Rule.** Initiatives and build items use: idea, backlog, design, spec ready, in build, done, deferred, cancelled, superseded. Done means the outcome is confirmed in production.

**Why.** Shared statuses let any agent read any record the same way.

**A finding looks like.** A status outside the list, or done without production evidence.

**Severity:** fix. **Enforced by:** CI check.

Cite as `RM-02@1.0.0`.

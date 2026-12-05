---
id: OP-02
title: Clean up safely and say what was removed
version: 1.0.0
status: proposed
area: operations
severity: fix
enforced_by: process
---

# OP-02: Clean up safely and say what was removed

**Rule.** Cleanup removes only what can be rebuilt or is verifiably merged and unused, after looking at it. What was removed and what was left (and why) is reported. The owner's data is the owner's call.

**Why.** Cleanup is a common way to lose work.

**A finding looks like.** A deletion of unmerged work, or a cleanup with no report.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `OP-02@1.0.0`.

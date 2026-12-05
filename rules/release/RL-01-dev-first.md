---
id: RL-01
title: Dev first
version: 1.0.0
status: proposed
area: release
severity: fix
enforced_by: process
---

# RL-01: Dev first

**Rule.** Every change is developed on a branch, reviewed, and verified on the Dev host before production.

**Why.** Production is not a test environment.

**A finding looks like.** A production deploy of a commit never run on Dev.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `RL-01@1.0.0`.

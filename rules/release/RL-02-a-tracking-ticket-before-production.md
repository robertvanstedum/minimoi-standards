---
id: RL-02
title: A tracking ticket before production
version: 1.0.0
status: proposed
area: release
severity: fix
enforced_by: process
---

# RL-02: A tracking ticket before production

**Rule.** A production release has an issue labelled release that names the commits or pull requests it carries, linked from each merged pull request.

**Why.** One place answers what went out, when, and on whose approval.

**A finding looks like.** A production deploy with no release-labelled issue naming it.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `RL-02@1.0.0`.

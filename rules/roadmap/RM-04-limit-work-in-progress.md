---
id: RM-04
title: Limit work in progress
version: 1.0.0
status: proposed
area: roadmap
severity: consider
enforced_by: process
---

# RM-04: Limit work in progress

**Rule.** No more parallel build lanes than can be reviewed and tested at the same time. A new lane starts when one finishes or is parked, not because an agent is free.

**Why.** Review and testing capacity, not build capacity, is the bottleneck. Unreviewed work in parallel is risk, not progress.

**A finding looks like.** More open build pull requests than reviewers can clear in a day.

**Severity:** consider. **Enforced by:** process (recorded evidence).

Cite as `RM-04@1.0.0`.

---
id: TS-07
title: A failing main is everyone's first problem
version: 1.0.0
status: proposed
area: testing
severity: fix
enforced_by: ci
---

# TS-07: A failing main is everyone's first problem

**Rule.** When the nightly or main pipeline fails, it is reported once, owned, and fixed before unrelated work merges.

**Why.** Every merge onto a red main hides new failures under old ones.

**A finding looks like.** Merges to main while the latest main run is red and unowned.

**Severity:** fix. **Enforced by:** CI check.

Cite as `TS-07@1.0.0`.

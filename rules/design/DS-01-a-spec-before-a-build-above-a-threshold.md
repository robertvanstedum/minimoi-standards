---
id: DS-01
title: A spec before a build, above a threshold
version: 1.0.0
status: proposed
area: design
severity: fix
enforced_by: process
---

# DS-01: A spec before a build, above a threshold

**Rule.** A change needs a spec when it adds a capability, changes how partners behave, touches more than one service, changes data or security, or will take more than a day. A small bounded fix needs only an issue with acceptance criteria.

**Why.** Design mistakes are cheapest on paper. Small fixes don't need ceremony.

**A finding looks like.** A pull request of that kind with no spec linked.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `DS-01@1.0.0`.

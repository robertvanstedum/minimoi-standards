---
id: RV-07
title: Unverified claims are marked
version: 1.0.0
status: proposed
area: review
severity: fix
enforced_by: model
---

# RV-07: Unverified claims are marked

**Rule.** A reviewer distinguishes what they verified (read the code, ran the test, saw the log) from what they were told. Deployment and runtime claims need runtime evidence.

**Why.** Confident restatement of an unverified claim is how wrong facts spread between agents.

**A finding looks like.** A review asserting production behaviour with only source code as evidence.

**Severity:** fix. **Enforced by:** model judgement.

Cite as `RV-07@1.0.0`.

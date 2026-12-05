---
id: TS-04
title: Regression after every deploy
version: 1.0.0
status: proposed
area: testing
severity: fix
enforced_by: ci
---

# TS-04: Regression after every deploy

**Rule.** After each Dev and production deploy, a short fixed check runs: pages answer, each service's health, the deployed commit is the expected one. Failure is reported at once.

**Why.** A deploy is not done until the running system is checked.

**A finding looks like.** A deploy with no post-deploy check result.

**Severity:** fix. **Enforced by:** CI check.

Cite as `TS-04@1.0.0`.

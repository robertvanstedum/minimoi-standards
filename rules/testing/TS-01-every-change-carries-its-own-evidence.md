---
id: TS-01
title: Every change carries its own evidence
version: 1.0.0
status: proposed
area: testing
severity: fix
enforced_by: ci
---

# TS-01: Every change carries its own evidence

**Rule.** A pull request has a test run on its exact head commit. New behaviour has a test; a fix has a test that fails without it.

**Why.** Evidence over claims: the author's statement that it works is not a test result.

**A finding looks like.** A pull request whose head commit has no test run.

**Severity:** fix. **Enforced by:** CI check.

Cite as `TS-01@1.0.0`.

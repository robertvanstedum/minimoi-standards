---
id: TS-03
title: End-to-end on Dev before production
version: 1.0.0
status: proposed
area: testing
severity: fix
enforced_by: process
---

# TS-03: End-to-end on Dev before production

**Rule.** A change that users or partners see is exercised end to end on the Dev host, with synthetic data, and the result recorded, before the owner is asked to approve production.

**Why.** Unit tests prove parts; only an end-to-end run proves the journey.

**A finding looks like.** A production approval request with no Dev end-to-end record.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `TS-03@1.0.0`.

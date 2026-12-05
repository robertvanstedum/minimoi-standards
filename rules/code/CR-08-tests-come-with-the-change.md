---
id: CR-08
title: Tests come with the change
version: 1.0.0
status: proposed
area: code
severity: fix
enforced_by: model+ci
---

# CR-08: Tests come with the change

**Rule.** New behaviour has a test; a bug fix has a test that fails without the fix. See TS-01.

**Why.** Untested code is a claim, not evidence.

**A finding looks like.** A behaviour change with no test change.

**Severity:** fix. **Enforced by:** model judgement plus a CI check.

Cite as `CR-08@1.0.0`.

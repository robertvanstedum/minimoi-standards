---
id: CR-10
title: Follow the existing pattern
version: 1.0.0
status: proposed
area: code
severity: consider
enforced_by: model
---

# CR-10: Follow the existing pattern

**Rule.** A change follows how the surrounding module and repository already do things. A new pattern, library or service needs a reason in the pull request. Where an existing pattern breaks CR-01 to CR-09, those rules win.

**Why.** Consistency lowers the cost of every later read and change.

**A finding looks like.** A new library or pattern with no stated reason.

**Severity:** consider. **Enforced by:** model judgement.

Cite as `CR-10@1.0.0`.

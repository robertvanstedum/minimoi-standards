---
id: CR-07
title: Errors are handled or raised, never swallowed
version: 1.0.0
status: proposed
area: code
severity: fix
enforced_by: model+pattern
---

# CR-07: Errors are handled or raised, never swallowed

**Rule.** No bare except-pass. A failure is logged with enough context to act on, or raised to the caller. A step that cannot verify something reports "not verified", never success.

**Why.** Swallowed errors become silent wrong results, the hardest class of defect to find.

**A finding looks like.** A broad except with no log or re-raise; a success message on an unverified path.

**Severity:** fix. **Enforced by:** model judgement plus a pattern scan.

Cite as `CR-07@1.0.0`.

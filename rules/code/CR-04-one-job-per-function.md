---
id: CR-04
title: One job per function
version: 1.0.0
status: proposed
area: code
severity: consider
enforced_by: model
---

# CR-04: One job per function

**Rule.** A function does one thing and is short enough to read at once. A name that needs "and" is two functions.

**Why.** Small single-purpose functions are testable and reusable.

**A finding looks like.** A new function doing several unrelated steps.

**Severity:** consider. **Enforced by:** model judgement.

Cite as `CR-04@1.0.0`.

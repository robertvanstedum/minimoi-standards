---
id: CR-06
title: No unexplained values
version: 1.0.0
status: proposed
area: code
severity: consider
enforced_by: model
---

# CR-06: No unexplained values

**Rule.** Numbers, paths, hosts and limits are named constants or configuration, not literals buried in code.

**Why.** A buried value can't be found, reviewed or changed safely.

**A finding looks like.** A magic number or hard-coded host in logic.

**Severity:** consider. **Enforced by:** model judgement.

Cite as `CR-06@1.0.0`.

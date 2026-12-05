---
id: CR-01
title: Reuse before writing
version: 1.0.0
status: proposed
area: code
severity: fix
enforced_by: model
---

# CR-01: Reuse before writing

**Rule.** Code that does the same job in two places becomes one shared function or module. A new helper that duplicates an existing one is a finding.

**Why.** Duplicated logic drifts; one fix lands in one copy only.

**A finding looks like.** The review names the existing function the new code duplicates.

**Severity:** fix. **Enforced by:** model judgement.

Cite as `CR-01@1.0.0`.

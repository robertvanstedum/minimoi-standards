---
id: CR-11
title: No dead code
version: 1.0.0
status: proposed
area: code
severity: fix
enforced_by: linter
---

# CR-11: No dead code

**Rule.** No commented-out code, unused imports, functions or files left behind.

**Why.** Dead code misleads readers and agents into thinking it matters.

**A finding looks like.** Linter findings for unused code in changed files.

**Severity:** fix. **Enforced by:** linter (config/ruff.toml).

Cite as `CR-11@1.0.0`.

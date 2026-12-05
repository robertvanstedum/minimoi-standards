---
id: CR-09
title: No secrets, personal or career material
version: 1.0.0
status: proposed
area: code
severity: fix
enforced_by: pattern+model
---

# CR-09: No secrets, personal or career material

**Rule.** No credentials, personal data or career material in code, comments, tests, fixtures or commit messages. See SP-01 and SP-03.

**Why.** Public repositories are copied and indexed; removal does not undo exposure.

**A finding looks like.** The leak scan or a reviewer finds a secret or personal detail.

**Severity:** fix. **Enforced by:** pattern scan plus model judgement.

Cite as `CR-09@1.0.0`.

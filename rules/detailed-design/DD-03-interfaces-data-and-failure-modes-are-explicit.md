---
id: DD-03
title: Interfaces, data and failure modes are explicit
version: 1.0.0
status: proposed
area: detailed-design
severity: fix
enforced_by: model
---

# DD-03: Interfaces, data and failure modes are explicit

**Rule.** Inputs, outputs, data stored and where, error and timeout behaviour, retries and idempotency, and what happens on partial failure.

**Why.** Most production defects in agent systems are unhandled partial failures and lost responses.

**A finding looks like.** A design note with no failure section.

**Severity:** fix. **Enforced by:** model judgement.

Cite as `DD-03@1.0.0`.

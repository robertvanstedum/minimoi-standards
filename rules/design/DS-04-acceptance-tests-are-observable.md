---
id: DS-04
title: Acceptance tests are observable
version: 1.0.0
status: proposed
area: design
severity: fix
enforced_by: model
---

# DS-04: Acceptance tests are observable

**Rule.** Each acceptance test states an action and a result anyone can observe (a page, a receipt, a log line, a test), not an intention.

**Why.** "Works well" can't be signed off; "returns X when Y" can.

**A finding looks like.** An acceptance row that cannot be checked by someone other than its author.

**Severity:** fix. **Enforced by:** model judgement.

Cite as `DS-04@1.0.0`.

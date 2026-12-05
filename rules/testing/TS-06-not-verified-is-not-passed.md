---
id: TS-06
title: Not verified is not passed
version: 1.0.0
status: proposed
area: testing
severity: fix
enforced_by: model
---

# TS-06: Not verified is not passed

**Rule.** A check that could not run, or ran without evidence, is reported as not verified. It never counts as a pass in a review, report or release note.

**Why.** Silent skips are the most common way a broken change ships.

**A finding looks like.** A report counting a skipped or errored check as passed.

**Severity:** fix. **Enforced by:** model judgement.

Cite as `TS-06@1.0.0`.

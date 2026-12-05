---
id: RV-01
title: No one approves their own work
version: 1.0.0
status: proposed
area: review
severity: fix
enforced_by: process
---

# RV-01: No one approves their own work

**Rule.** The author of a spec, design or change never signs it off. A spec is reviewed by at least two agents other than its author before it is final. Code gets an independent review of the actual diff, before merge for risky changes (RV-08) and asynchronously or in a later audit for the rest.

**Why.** Separation of duties; the author is the worst judge of their own blind spots.

**A finding looks like.** A sign-off by the author, or a risky change merged with no independent read of the diff.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `RV-01@1.0.0`.

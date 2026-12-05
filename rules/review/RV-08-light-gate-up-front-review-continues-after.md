---
id: RV-08
title: Light gate up front, review continues after
version: 1.0.0
status: proposed
area: review
severity: fix
enforced_by: process
---

# RV-08: Light gate up front, review continues after

**Rule.** Before merge, every change passes the automatic checks (tests on the head commit, linter, leak scan) and states its author and risk. An independent human or agent review before merge is required only for risky changes: security, credentials, data or migrations, deploy and release machinery, persona and agent policy, or anything the author marks risky. All other changes are reviewed asynchronously after merge or in a retrospective audit.

**Why.** Heavy review up front slows everything and still misses things; continuous review after the fact catches more at lower cost, as long as authorship is known and findings go back to the author.

**A finding looks like.** A risky change merged without a pre-merge review, or an ordinary change left with no review of any kind after a week.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `RV-08@1.0.0`.

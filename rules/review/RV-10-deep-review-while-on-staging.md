---
id: RV-10
title: Deep review while the change is on staging
version: 1.0.0
status: proposed
area: review
severity: fix
enforced_by: process
---

# RV-10: Deep review while the change is on staging

**Rule.** While a change sits on Dev (staging) waiting for the owner's acceptance, an agent runs a deep review of the whole change against the final spec and these rules: correctness, reuse, security, failure handling and tests. It is machine time, so it runs on every change that reaches staging, not only risky ones. Its report is linked from the release ticket. Before production, every `fix` finding is resolved or waived by the owner; `consider` and `note` findings become issues for later and do not hold the release.

**Why.** The owner's direction (4 Dec 2026): a deep review on staging is fine because it costs machine time, not the owner's time, so it can be a criterion for production. It must not overburden the work, and it must not be the only review either: review after merge and audits continue (RV-09).

**A finding looks like.** A release ticket with no deep-review report; a `fix` finding open at production with no waiver; a deep review treated as the last look, with no review after merge.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `RV-10@1.0.0`.

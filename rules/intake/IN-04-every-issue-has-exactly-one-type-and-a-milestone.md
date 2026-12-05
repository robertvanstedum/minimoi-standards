---
id: IN-04
title: Every issue has exactly one type and a milestone
version: 1.0.0
status: proposed
area: intake
severity: fix
enforced_by: ci
---

# IN-04: Every issue has exactly one type and a milestone

**Rule.** Each open issue carries exactly one of bug, enhancement or documentation, and a milestone or an explicit parked status. Defects and features are reported separately.

**Why.** Untyped issues can't be counted, prioritised or reported. This was 104 issues on 3 Dec 2026.

**A finding looks like.** An open issue with zero or several type labels, or no milestone and no parked status.

**Severity:** fix. **Enforced by:** CI check.

Cite as `IN-04@1.0.0`.

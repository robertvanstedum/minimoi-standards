---
id: TS-02
title: Three test levels, never less for a bigger change
version: 1.0.0
status: proposed
area: testing
severity: fix
enforced_by: ci
---

# TS-02: Three test levels, never less for a bigger change

**Rule.** Focused (tests touching the changed files, the default), full suite (on the owner's request or before a release candidate), nightly (whole suite on main, always). A larger release never runs fewer tests than a focused one would.

**Why.** On 3 Dec 2026 the largest release class ran the smallest test set.

**A finding looks like.** A release classed full that skipped the focused tests for its changed files.

**Severity:** fix. **Enforced by:** CI check.

Cite as `TS-02@1.0.0`.

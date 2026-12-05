---
id: DS-03
title: Specs are versioned, never overwritten
version: 1.0.0
status: proposed
area: design
severity: fix
enforced_by: ci
---

# DS-03: Specs are versioned, never overwritten

**Rule.** Each version is a new file named <KIND>_<SLUG>_v<N>_<YYYY-MM-DD>.md (or the repository's established form) with a change list at the top. Earlier versions stay.

**Why.** Reviews cite a version; overwriting breaks every citation.

**A finding looks like.** A spec edited in place after review began.

**Severity:** fix. **Enforced by:** CI check.

Cite as `DS-03@1.0.0`.

---
id: OP-01
title: Health is watched, not assumed
version: 1.0.0
status: proposed
area: operations
severity: fix
enforced_by: ci
---

# OP-01: Health is watched, not assumed

**Rule.** Every host is checked on a schedule for containers, disk, memory and service health; disk alerts at 80%. Workstations running agents are watched too.

**Why.** Full disks and dead containers fail quietly until something important breaks.

**A finding looks like.** A host or workstation with no scheduled health check.

**Severity:** fix. **Enforced by:** CI check.

Cite as `OP-01@1.0.0`.

---
id: OP-05
title: Backups are proven by restore
version: 1.0.0
status: proposed
area: operations
severity: fix
enforced_by: process
---

# OP-05: Backups are proven by restore

**Rule.** A backup counts once a restore from it has been done and recorded, and is re-proven on a schedule.

**Why.** An untested backup is a hope.

**A finding looks like.** A backup with no recorded restore.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `OP-05@1.0.0`.

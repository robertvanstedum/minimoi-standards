---
id: OP-03
title: Every scheduled job is registered
version: 1.0.0
status: proposed
area: operations
severity: fix
enforced_by: ci
---

# OP-03: Every scheduled job is registered

**Rule.** Every scheduled job on any host is in the job registry and watched for failed, missed or stuck runs.

**Why.** Unregistered jobs fail silently.

**A finding looks like.** A cron or launchd job not in the registry.

**Severity:** fix. **Enforced by:** CI check.

Cite as `OP-03@1.0.0`.

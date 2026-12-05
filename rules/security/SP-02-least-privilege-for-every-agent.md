---
id: SP-02
title: Least privilege for every agent
version: 1.0.0
status: proposed
area: security
severity: fix
enforced_by: process
---

# SP-02: Least privilege for every agent

**Rule.** Each agent holds only the credentials and tools its role needs, scoped as narrowly as possible. Agents do not use the owner's personal login once their own identity exists.

**Why.** A compromised or confused agent can only do what its credentials allow.

**A finding looks like.** An agent credential broader than its documented role.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `SP-02@1.0.0`.

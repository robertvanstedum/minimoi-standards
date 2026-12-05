---
id: AG-06
title: Every change carries its author's stamp
version: 1.0.0
status: proposed
area: agents
severity: fix
enforced_by: ci
---

# AG-06: Every change carries its author's stamp

**Rule.** Every commit names the agent or person who made it, in trailers: `Agent: <name>` and, where available, `Model: <model id>` and `Session: <id or link>`, plus the tool's own Co-Authored-By line. Pull requests state the same. The stamp is in version control (commit and pull request), not in code comments, so git history answers who wrote each line.

**Why.** When a defect or audit finding turns up later, the stamp says who to go back to, and lets findings be measured per agent.

**A finding looks like.** A commit on main with no Agent trailer.

**Severity:** fix. **Enforced by:** CI check.

Cite as `AG-06@1.0.0`.

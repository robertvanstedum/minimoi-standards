---
id: TS-05
title: Agent behaviour is tested like code
version: 1.0.0
status: proposed
area: testing
severity: fix
enforced_by: ci
---

# TS-05: Agent behaviour is tested like code

**Rule.** Prompts, personas and agent policies have their own test cases (including attempts to talk the agent past a rule), run on every change to them and on a schedule against production on each model provider.

**Why.** Model updates change behaviour without any change to the text. Text checks alone miss this.

**A finding looks like.** A persona or prompt change with no evaluation run.

**Severity:** fix. **Enforced by:** CI check.

Cite as `TS-05@1.0.0`.

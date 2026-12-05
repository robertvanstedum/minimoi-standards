---
id: SP-01
title: No secrets in code or chat
version: 1.0.0
status: proposed
area: security
severity: fix
enforced_by: pattern
---

# SP-01: No secrets in code or chat

**Rule.** Credentials live in the keychain, the secrets store or deployment configuration, never in code, logs, documents or messages.

**Why.** Secrets in text get copied, indexed and leaked.

**A finding looks like.** The leak scan finds a credential.

**Severity:** fix. **Enforced by:** pattern scan.

Cite as `SP-01@1.0.0`.

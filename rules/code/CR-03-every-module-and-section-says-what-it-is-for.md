---
id: CR-03
title: Every module and section says what it is for
version: 1.0.0
status: proposed
area: code
severity: fix
enforced_by: model
---

# CR-03: Every module and section says what it is for

**Rule.** Each module opens with a comment or docstring stating its purpose; each major section (a group of related functions, a class) has a commented heading stating its purpose.

**Why.** A reader, human or agent, can navigate a file without reading all of it.

**A finding looks like.** A new module without a purpose docstring, or a long file without section headings.

**Severity:** fix. **Enforced by:** model judgement.

Cite as `CR-03@1.0.0`.

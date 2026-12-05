---
id: DD-01
title: Detailed design follows a final spec
version: 1.0.0
status: proposed
area: detailed-design
severity: fix
enforced_by: process
---

# DD-01: Detailed design follows a final spec

**Rule.** When the spec is final and the change is larger than a bounded fix, the builder writes a detailed design (or a design note) before code. Use templates/DETAILED_DESIGN_TEMPLATE.md.

**Why.** The spec says what and why; the detailed design says how, where it can still be cheaply corrected.

**A finding looks like.** A multi-module build with no design note.

**Severity:** fix. **Enforced by:** process (recorded evidence).

Cite as `DD-01@1.0.0`.

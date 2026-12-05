# MiniMoi standards — read this first

This repository is the **single authority** for how work is done in MiniMoi: from an idea arriving to a change running in production and staying healthy. It applies to every person and every agent (Chief of Staff, Master Craftsman, Claude Code, Codex, Claude Chat, Grok, and any agent added later).

**Status: v1.0.0 proposed.** Under cross-agent review. Nothing here is binding until the owner approves v1.0.0 and it is tagged. Until then, findings that cite these rules say "proposed rule".

## When in doubt, consult this repository

If a rule here and a copy elsewhere (a project's AGENTS.md, a spec, a memory note) disagree, **this repository wins**. Report the difference so the copy can be fixed (rule [AG-05](rules/agents/AG-05-when-in-doubt-consult-this-repository.md), [DC-05](rules/documentation/DC-05-one-source-per-fact.md)).

Precedence: this repository → the project's own AGENTS.md → the specs of a given piece of work.

## Map

| Read | For |
|---|---|
| [LIFECYCLE.md](LIFECYCLE.md) | The whole path, stage by stage, with the gate at each step and who owns it |
| [rules/INDEX.md](rules/INDEX.md) | All 78 rules in 12 areas, each with id, severity and how it is enforced |
| [templates/](templates/) | Spec, detailed design, review, sign-off, release ticket, incident record, pull request |
| [skills/code-review/SKILL.md](skills/code-review/SKILL.md) | The code review procedure as a reusable Agent Skill |
| [config/ruff.toml](config/ruff.toml) | The mechanical code rules as linter configuration |
| [DESIGN_NOTES.md](DESIGN_NOTES.md) | Why the standards are shaped this way, and the open questions |

Areas: Intake (IN) · Roadmap and planning (RM) · Design specifications (DS) · Detailed design (DD) · Cross-agent review and sign-off (RV) · Code (CR) · Testing (TS) · Release and change control (RL) · Operations (OP) · Security and privacy (SP) · Documentation (DC) · Agent conduct (AG).

## How to use a rule

- **Cite by id and version**, for example `CR-07@1.0.0`, in reviews, findings, specs and pull requests.
- **Severity** is `fix` (clearly breaks the rule; must be resolved or explicitly waived by the owner), `consider` (judgement call; resolve or explain), or `note`.
- **Enforced by** says who checks it: a linter, a CI check, a pattern scan, recorded process evidence, or model judgement. Machines check what they can; models judge only what needs judgement.
- A finding that cannot name a rule (or a spec section) is a question, not a block.

## How rules change

A rule changes through a pull request to this repository, reviewed under [RV-01](rules/review/RV-01-no-one-approves-their-own-work.md) to [RV-05](rules/review/RV-05-final-means-every-reviewer-signed-off-the-same-version.md) and approved by the owner (CODEOWNERS). Releases are tagged with semantic versions and listed in [CHANGELOG.md](CHANGELOG.md): a new or stricter rule is a minor version; removing or loosening one is a major version; wording is a patch.

## Using these standards in a project

A project's own AGENTS.md carries a short "Standards" section naming the pinned version of this repository, for example `minimoi-standards@1.0.0`, and linking here. Project-specific rules (protected files, local commands) stay in the project's AGENTS.md and may add to these rules but not loosen them.

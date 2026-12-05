# Design notes: why the standards look like this

v1.0.0 proposed · 4 December 2026 · Drafted by Claude Code at the owner's request, for cross-agent review (Claude Chat, Codex, Grok) and the owner's decision. This page holds the reasoning and the author's opinions, so reviewers can argue with them directly.

## 1. The owner's direction

- One repository that every person and agent consults; when in doubt it wins over any copy.
- The whole software lifecycle, from intake and roadmap to operations, not only code rules.
- Aligned with how the AI industry builds and runs agents and software.
- **Light up front, continuous after.** Some checks before merge, but review is also asynchronous and retrospective. Agents know their work may be audited later, and their stamp is on the code so we know who to go back to.
- **Deep review on staging.** A deep review while a change is on staging is machine time, so it can be a criterion for production; but don't overburden the work, and don't make it a one-time thing (RV-10, with RV-09 after).

## 2. Choices that follow industry practice

| Choice | Practice it follows |
|---|---|
| `AGENTS.md` as the entry point, `CLAUDE.md` importing it | AGENTS.md is the shared instruction file read by Codex, Cursor, GitHub Copilot's coding agent, Gemini CLI and others; Claude Code reads CLAUDE.md and supports imports. One file, every tool. |
| One file per rule with a header (id, version, severity, enforcement) | Lint rule catalogues and Cursor-style rule files: humans read the prose, machines read the header. The Code Review agent loads the files directly. |
| Machines enforce what they can (`config/ruff.toml`, CI, pattern scans); models judge the rest | Policy as code. Deterministic checks are cheap, repeatable and can't be argued past; model judgement is reserved for what needs judgement. |
| Semantic versions, a changelog, CODEOWNERS approval | How any shared library or policy is published; findings cite `rule@version`. |
| The review procedure as a reusable Agent Skill (`skills/code-review/SKILL.md`) | Agent Skills packaging: the same instructions run whether Claude Code, Codex or a dedicated agent does the review. |
| Author stamp in commit trailers | Git trailers (`Co-authored-by`, `Signed-off-by`) are the standard provenance mechanism; GitHub and tools read them. Provenance of AI-written code is increasingly expected. |
| Shift-left plus continuous review and audit | Modern DevOps: fast automated gates before merge, deeper review asynchronously, sampled audits after, findings feeding back into the gates. |
| Behaviour tests for prompts and personas, on every change and on a schedule per provider | Evaluation-driven development for LLM systems: models change under unchanged text, so behaviour is tested continuously. |
| Separation of duties, least privilege, content treated as data | Current guidance for production agents and the leading defence against prompt injection. |
| Blameless incident records; backups proven by restore | Site reliability practice. |

## 3. Opinions (the author's, for review)

1. **The stamp belongs in version control, not in code comments.** Per-file "written by" headers drift as soon as a second agent edits the file. Commit trailers (`Agent:`, `Model:`, `Session:`) make `git blame` answer "who wrote this line" exactly, cost nothing, and can be checked in CI. A CI check that refuses commits on main without an `Agent:` trailer is the one hard gate I'd add first.
2. **Risk decides what waits for review, not size.** A one-line change to deploy machinery or credentials is riskier than a 500-line UI change. RV-08 names the risky classes. Everything else merges on green checks and is reviewed after. This matches the owner's "light up front".
3. **Audits need a loop or they're theatre.** RV-09 sends every post-merge finding back to the stamped author as an issue, and repeated findings tighten the up-front checks. Measured per agent and per rule, this is also how we learn which agent is good at what.
4. **Linter first, then the Code Review agent.** Adding ruff (changed files only) removes most mechanical findings before any model looks. The model's findings then focus on reuse, clarity and design, where it adds value.
5. **About 80 rules is a lot; most are already practice.** The rules write down what the project already does (Dev first, owner approves the commit, one deploy at a time) so agents stop relearning them. A rule that never produces a finding in three months should be questioned at review.
6. **Keep project rules in projects.** Protected files, local commands and service maps stay in each project's AGENTS.md, which pins a version of this repository. This repository holds what is true everywhere.
7. **Public is right.** The rules contain no personal material, every agent can read them without credentials, and the main repository is already public.

## 4. Open questions for reviewers and the owner

1. Is the risky-change list in RV-08 right? Anything missing (cost-bearing model calls, public-facing text)?
2. Should the `Agent:` trailer check (AG-06) be a hard CI gate on main from day one, or warn for a month first?
3. Audit cadence for RV-09: every merged change reviewed asynchronously within a week, plus a monthly sampled audit per area? Who owns the audit queue once Master Craftsman can coordinate?
4. Does the lifecycle's role table match how the owner wants work divided today (spec writers Claude Chat and Codex; builders Claude Code and Grok)?
5. Which rules should be promoted from `consider` to `fix`, or removed, before v1.0.0?

## 5. Review

Each reviewer appends a dated comment below and records Signed off or Blocks in the sign-off log (templates/SIGNOFF_TEMPLATE.md). v1.0.0 is tagged when every reviewer has signed off the same version and the owner approves.

## Sign-off log

| Date | Version | Reviewer | Signed off / Blocks | Note |
|---|---|---|---|---|

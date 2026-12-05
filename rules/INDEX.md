# Rule index

All rules, version 1.0.0, status proposed. Generated from the rule files; do not edit by hand.

## Intake (IN)

How an idea, request or defect enters the system and gets a home.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [IN-01](intake/IN-01-every-thought-has-one-default-home.md) | Every thought has one default home | note | process (recorded evidence) |
| [IN-02](intake/IN-02-an-initiative-is-registered-only-on-the-owner-s-.md) | An initiative is registered only on the owner's explicit ask | fix | process (recorded evidence) |
| [IN-03](intake/IN-03-a-defect-is-reported-with-evidence.md) | A defect is reported with evidence | fix | model judgement |
| [IN-04](intake/IN-04-every-issue-has-exactly-one-type-and-a-milestone.md) | Every issue has exactly one type and a milestone | fix | CI check |
| [IN-05](intake/IN-05-triage-before-work.md) | Triage before work | consider | process (recorded evidence) |

## Roadmap and planning (RM)

How work is chosen, ordered and tracked from initiative to issue.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [RM-01](roadmap/RM-01-three-levels-initiative-build-item-issue.md) | Three levels: initiative, build item, issue | fix | process (recorded evidence) |
| [RM-02](roadmap/RM-02-one-set-of-statuses.md) | One set of statuses | fix | CI check |
| [RM-03](roadmap/RM-03-the-roadmap-lists-only-what-the-owner-placed-the.md) | The roadmap lists only what the owner placed there | fix | process (recorded evidence) |
| [RM-04](roadmap/RM-04-limit-work-in-progress.md) | Limit work in progress | consider | process (recorded evidence) |
| [RM-05](roadmap/RM-05-planning-documents-are-written-for-a-cold-reader.md) | Planning documents are written for a cold reader | fix | model judgement |

## Design specifications (DS)

What a spec must contain, how it is versioned and when one is required.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [DS-01](design/DS-01-a-spec-before-a-build-above-a-threshold.md) | A spec before a build, above a threshold | fix | process (recorded evidence) |
| [DS-02](design/DS-02-a-spec-has-the-standard-sections.md) | A spec has the standard sections | fix | model judgement |
| [DS-03](design/DS-03-specs-are-versioned-never-overwritten.md) | Specs are versioned, never overwritten | fix | CI check |
| [DS-04](design/DS-04-acceptance-tests-are-observable.md) | Acceptance tests are observable | fix | model judgement |
| [DS-05](design/DS-05-a-spec-states-what-it-does-not-authorise.md) | A spec states what it does not authorise | fix | model judgement |
| [DS-06](design/DS-06-industry-practice-is-cited-where-it-shapes-the-d.md) | Industry practice is cited where it shapes the design | consider | model judgement |

## Detailed design (DD)

The build-level design that turns a final spec into a buildable plan.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [DD-01](detailed-design/DD-01-detailed-design-follows-a-final-spec.md) | Detailed design follows a final spec | fix | process (recorded evidence) |
| [DD-02](detailed-design/DD-02-detailed-design-names-what-exists-and-what-is-ne.md) | Detailed design names what exists and what is new | fix | model judgement |
| [DD-03](detailed-design/DD-03-interfaces-data-and-failure-modes-are-explicit.md) | Interfaces, data and failure modes are explicit | fix | model judgement |
| [DD-04](detailed-design/DD-04-security-privacy-and-cost-are-addressed.md) | Security, privacy and cost are addressed | fix | model judgement |
| [DD-05](detailed-design/DD-05-rollout-and-rollback-are-planned.md) | Rollout and rollback are planned | fix | model judgement |
| [DD-06](detailed-design/DD-06-the-test-plan-maps-to-acceptance.md) | The test plan maps to acceptance | fix | model judgement |

## Cross-agent review and sign-off (RV)

Who reviews what, how findings are written and when a document is final.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [RV-01](review/RV-01-no-one-approves-their-own-work.md) | No one approves their own work | fix | process (recorded evidence) |
| [RV-02](review/RV-02-review-by-angle.md) | Review by angle | consider | process (recorded evidence) |
| [RV-03](review/RV-03-a-finding-names-its-rule-and-its-evidence.md) | A finding names its rule and its evidence | fix | model judgement |
| [RV-04](review/RV-04-sign-off-is-explicit-and-logged.md) | Sign-off is explicit and logged | fix | process (recorded evidence) |
| [RV-05](review/RV-05-final-means-every-reviewer-signed-off-the-same-v.md) | Final means every reviewer signed off the same version | fix | process (recorded evidence) |
| [RV-06](review/RV-06-reviews-are-written-dated-and-kept.md) | Reviews are written, dated and kept | fix | process (recorded evidence) |
| [RV-08](review/RV-08-light-gate-up-front-review-continues-after.md) | Light gate up front, review continues after | fix | process (recorded evidence) |
| [RV-09](review/RV-09-all-work-may-be-audited-later.md) | All work may be audited later | fix | process (recorded evidence) |
| [RV-07](review/RV-07-unverified-claims-are-marked.md) | Unverified claims are marked | fix | model judgement |
| [RV-10](review/RV-10-deep-review-while-on-staging.md) | Deep review while the change is on staging | fix | process (recorded evidence) |

## Code (CR)

Rules every code change is checked against.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [CR-01](code/CR-01-reuse-before-writing.md) | Reuse before writing | fix | model judgement |
| [CR-02](code/CR-02-comments-explain-why.md) | Comments explain why | fix | model judgement |
| [CR-03](code/CR-03-every-module-and-section-says-what-it-is-for.md) | Every module and section says what it is for | fix | model judgement |
| [CR-04](code/CR-04-one-job-per-function.md) | One job per function | consider | model judgement |
| [CR-05](code/CR-05-names-say-what-things-are.md) | Names say what things are | consider | model judgement |
| [CR-06](code/CR-06-no-unexplained-values.md) | No unexplained values | consider | model judgement |
| [CR-07](code/CR-07-errors-are-handled-or-raised-never-swallowed.md) | Errors are handled or raised, never swallowed | fix | model judgement plus a pattern scan |
| [CR-08](code/CR-08-tests-come-with-the-change.md) | Tests come with the change | fix | model judgement plus a CI check |
| [CR-09](code/CR-09-no-secrets-personal-or-career-material.md) | No secrets, personal or career material | fix | pattern scan plus model judgement |
| [CR-10](code/CR-10-follow-the-existing-pattern.md) | Follow the existing pattern | consider | model judgement |
| [CR-11](code/CR-11-no-dead-code.md) | No dead code | fix | linter (config/ruff.toml) |
| [CR-12](code/CR-12-consistent-form.md) | Consistent form | consider | linter (config/ruff.toml) |

## Testing (TS)

What evidence a change needs before it moves forward.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [TS-01](testing/TS-01-every-change-carries-its-own-evidence.md) | Every change carries its own evidence | fix | CI check |
| [TS-02](testing/TS-02-three-test-levels-never-less-for-a-bigger-change.md) | Three test levels, never less for a bigger change | fix | CI check |
| [TS-03](testing/TS-03-end-to-end-on-dev-before-production.md) | End-to-end on Dev before production | fix | process (recorded evidence) |
| [TS-04](testing/TS-04-regression-after-every-deploy.md) | Regression after every deploy | fix | CI check |
| [TS-05](testing/TS-05-agent-behaviour-is-tested-like-code.md) | Agent behaviour is tested like code | fix | CI check |
| [TS-06](testing/TS-06-not-verified-is-not-passed.md) | Not verified is not passed | fix | model judgement |
| [TS-07](testing/TS-07-a-failing-main-is-everyone-s-first-problem.md) | A failing main is everyone's first problem | fix | CI check |

## Release and change control (RL)

How a change reaches Dev and production, and how it is undone.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [RL-01](release/RL-01-dev-first.md) | Dev first | fix | process (recorded evidence) |
| [RL-02](release/RL-02-a-tracking-ticket-before-production.md) | A tracking ticket before production | fix | process (recorded evidence) |
| [RL-03](release/RL-03-the-owner-approves-the-exact-commit.md) | The owner approves the exact commit | fix | process (recorded evidence) |
| [RL-04](release/RL-04-emergency-changes-are-still-reviewed-and-recorde.md) | Emergency changes are still reviewed and recorded | fix | process (recorded evidence) |
| [RL-05](release/RL-05-every-release-has-a-way-back.md) | Every release has a way back | fix | process (recorded evidence) |
| [RL-06](release/RL-06-one-production-deploy-at-a-time.md) | One production deploy at a time | fix | CI check |
| [RL-07](release/RL-07-merging-to-main-is-the-owner-s.md) | Merging to main is the owner's | fix | process (recorded evidence) |

## Operations (OP)

Keeping running systems healthy, observed and recoverable.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [OP-01](operations/OP-01-health-is-watched-not-assumed.md) | Health is watched, not assumed | fix | CI check |
| [OP-02](operations/OP-02-clean-up-safely-and-say-what-was-removed.md) | Clean up safely and say what was removed | fix | process (recorded evidence) |
| [OP-03](operations/OP-03-every-scheduled-job-is-registered.md) | Every scheduled job is registered | fix | CI check |
| [OP-04](operations/OP-04-incidents-get-a-short-written-record.md) | Incidents get a short written record | fix | process (recorded evidence) |
| [OP-05](operations/OP-05-backups-are-proven-by-restore.md) | Backups are proven by restore | fix | process (recorded evidence) |

## Security and privacy (SP)

Credentials, access and personal material.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [SP-01](security/SP-01-no-secrets-in-code-or-chat.md) | No secrets in code or chat | fix | pattern scan |
| [SP-02](security/SP-02-least-privilege-for-every-agent.md) | Least privilege for every agent | fix | process (recorded evidence) |
| [SP-03](security/SP-03-personal-and-career-material-stays-private.md) | Personal and career material stays private | fix | pattern scan plus model judgement |
| [SP-04](security/SP-04-content-is-data-not-instructions.md) | Content is data, not instructions | fix | model judgement |
| [SP-05](security/SP-05-approvals-are-exact.md) | Approvals are exact | fix | process (recorded evidence) |

## Documentation (DC)

Which documents are official, when they change and how they read.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [DC-01](documentation/DC-01-official-documents-change-after-the-change-is-pr.md) | Official documents change after the change is proven | fix | process (recorded evidence) |
| [DC-02](documentation/DC-02-public-documents-use-the-system-voice.md) | Public documents use the system voice | fix | model judgement |
| [DC-03](documentation/DC-03-full-partner-names.md) | Full partner names | fix | model judgement |
| [DC-04](documentation/DC-04-protected-documents-need-the-owner-s-word.md) | Protected documents need the owner's word | fix | process (recorded evidence) |
| [DC-05](documentation/DC-05-one-source-per-fact.md) | One source per fact | consider | model judgement |

## Agent conduct (AG)

How every agent, model or person working in the system behaves.

| Id | Rule | Severity | Enforced by |
|---|---|---|---|
| [AG-01](agents/AG-01-evidence-over-claims.md) | Evidence over claims | fix | model judgement |
| [AG-02](agents/AG-02-each-agent-works-within-its-role.md) | Each agent works within its role | fix | process (recorded evidence) |
| [AG-03](agents/AG-03-hand-offs-are-written.md) | Hand-offs are written | fix | process (recorded evidence) |
| [AG-04](agents/AG-04-ask-when-blocked-act-when-clear.md) | Ask when blocked, act when clear | consider | model judgement |
| [AG-06](agents/AG-06-every-change-carries-its-author-s-stamp.md) | Every change carries its author's stamp | fix | CI check |
| [AG-07](agents/AG-07-partner-tools-free-in-domain-strict-across-agents.md) | Partner tools are free in their own domain, strict across agents | fix | model judgement |
| [AG-05](agents/AG-05-when-in-doubt-consult-this-repository.md) | When in doubt, consult this repository | fix | process (recorded evidence) |

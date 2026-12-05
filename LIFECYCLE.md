# The lifecycle, idea to production

One path for all work. Each stage has an output, a gate that must be true before the next stage starts, and an owner. The roles are those in [AG-02](rules/agents/AG-02-each-agent-works-within-its-role.md).

## Roles

| Role | Who |
|---|---|
| Decision owner: direction, approvals, production | The owner |
| Spec authors and spec reviewers | Claude Chat, Codex |
| Builders: build, test, deploy, regression, fix, redeploy, operations hygiene | Claude Code, Grok |
| Diff review against the final spec | Codex (and the builder who did not write the change) |
| Backlog steward and coordinator (once demonstrated) | Master Craftsman |
| Thinking partner, intake and personal domains | Chief of Staff |

## Stages

| # | Stage | Output | Gate to move on | Owner | Rules |
|---|---|---|---|---|---|
| 1 | **Intake** | A note in the notebook or inbox; or a triaged issue | Has a home; a defect has evidence | Anyone; partners capture | IN-01 to IN-05 |
| 2 | **Register** | An initiative (INIT number) or a build item under one | The owner asked for it | The owner | IN-02, RM-01, RM-02 |
| 3 | **Plan** | Roadmap authority and order | The owner placed it; WIP has room | The owner | RM-03, RM-04 |
| 4 | **Spec** | A versioned spec with acceptance tests | Standard sections present; authority line | Claude Chat, Codex | DS-01 to DS-06 |
| 5 | **Cross-review** | Dated reviews by angle; sign-off log | Every reviewer signed off the same version | Reviewers; the author answers | RV-01 to RV-07 |
| 6 | **Approve for build** | The owner's approval of the final spec | Recorded, naming the version | The owner | DS-05, SP-05 |
| 7 | **Detailed design** | Design note: reuse, interfaces, failures, security, cost, rollout, test plan | Maps every acceptance test | Builder | DD-01 to DD-06 |
| 8 | **Build** | Branch and pull request with tests | Code rules; tests on the head commit | Builder | CR-01 to CR-12, TS-01 |
| 9 | **Light gate** | Automatic checks pass; author stamp and risk stated; pre-merge review only for risky changes | Tests, linter, leak scan green; risky changes reviewed | Builder; Codex for risky diffs | RV-08, AG-06, RV-01 |
| 10 | **Dev** | Deployed to the Dev host; end-to-end run recorded; post-deploy check; deep review of the whole change by an agent | E2E and regression pass, or failures stated; deep-review `fix` findings resolved or waived | Builder; Code Review agent or Codex for the deep review | RL-01, TS-03, TS-04, RV-10 |
| 11 | **Owner acceptance** | The owner's check on Dev; release ticket | Release ticket names the commits; approval names the commit | The owner | RL-02, RL-03 |
| 12 | **Production** | Merge and pipeline deploy; post-deploy check | One deploy at a time; check passes | The owner merges; pipeline deploys | RL-05 to RL-07, TS-04 |
| 13 | **Operate** | Health watched; incidents recorded; cleanup reported | Alerts owned | Builders, Master Craftsman | OP-01 to OP-05 |
| 13a | **Review after merge and audit** | Asynchronous review of every merged change (Code Review agent, Codex); periodic sampled audits | Each finding is an issue assigned to the stamped author, citing the rule | Code Review agent, Codex; authors fix | RV-08, RV-09, AG-06 |
| 14 | **Document and close** | Official documents updated; item marked done | Outcome confirmed in production | Builder drafts; the owner approves protected docs | DC-01 to DC-05, RM-02 |

## Light up front, continuous after

The owner's direction (4 Dec 2026): no heavy process up front. Every change passes quick automatic checks and states its author; only risky changes wait for a review before merge. While a change is on staging an agent reviews it in depth (machine time, so every change) and its `fix` findings must be settled before production ([RV-10](rules/review/RV-10-deep-review-while-on-staging.md)). Review continues after merge and in retrospective audits, and every agent knows its work may be audited later. The author's stamp on each commit ([AG-06](rules/agents/AG-06-every-change-carries-its-author-s-stamp.md)) says who to go back to.

## Small changes

A bounded fix (one issue, clear acceptance, no new capability) skips stages 2 to 7: issue → build → diff review → Dev → owner → production. Everything from stage 8 on still applies.

## Emergencies

[RL-04](rules/release/RL-04-emergency-changes-are-still-reviewed-and-recorded.md): on the owner's explicit word for one change, it may reach the hosts ahead of the pipeline. Review, merge and the release ticket still happen, afterwards.

## Throughout

Security and privacy (SP) and agent conduct (AG) apply at every stage.

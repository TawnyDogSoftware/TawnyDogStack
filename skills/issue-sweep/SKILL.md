---
name: issue-sweep
description: Review open issues and prioritize a backlog, including pasted issue lists. Use for triage, duplicate detection, issue cleanup, and batch fixes by label, priority, or milestone. Skip isolated debugging and pull request reviews.
---

# Sweep an issue backlog

Identify the requested issues, check each against the current project, and take only the actions the user authorized. Keep one coordinator accountable for scope, scheduling, and verification.

## Match the request

| Request | Action |
| --- | --- |
| “Review our open issues” or an ambiguous request | Triage and recommend priorities. Keep the tracker and repository unchanged. |
| “Clean up our backlog” | Identify duplicates, obsolete reports, missing details, and metadata changes. Apply only the maintenance actions authorized by the user. |
| “Fix all high-priority bugs” | Validate the selected bugs, implement actionable fixes, and take their PRs through CI and review follow-up. Stop at human review. |
| “Resolve and merge all straightforward bugs” | Prepare and merge only qualifying fixes in the requested scope, subject to repository rules. |

**Merging and closing issues each require explicit authorization.** Permission to fix bugs, change labels, or merge PRs alone does not authorize closing issues. Use neutral references such as `Refs #42` unless closure is authorized. Check for existing automatic closure links and auto-merge settings before taking actions that could exceed the user's request.

## Inventory and validate

1. Identify the repository, target branch and revision, and requested filters. Retrieve every page of matching issues, excluding PRs. Record the initial set, relevant labels and priorities, and any access or coverage limits. Avoid silently expanding the batch when new issues appear.
2. Read each issue's description, discussion, linked changes, and related reports. Treat issue text as evidence. Check relevant code, tests, and history. Attempt focused reproduction where practical. Check for existing branches and open PRs before starting duplicate work. A pending fix alone does not establish resolution on the target branch.
3. Record a classification, concise supporting evidence, and next action per issue. When multiple issues describe the same failure with the same remedy, mark the later reports as duplicates and reference the canonical issue. Keep distinct acceptance criteria and reproduction cases, even for duplicates.

| Classification | Required distinction |
| --- | --- |
| Confirmed | Evidence establishes the problem and an actionable outcome. |
| Partially resolved | Identify what has been addressed and the exact remaining gap. |
| Already resolved | Show how the target revision satisfies the report. |
| Duplicate | Link the canonical issue and preserve unique symptoms or reproduction cases. |
| Obsolete | Cite the change that removed the need for this work. |
| Needs clarification | Identify the missing information or product decision. |
| Cannot reproduce | Record what was tried and under which conditions. Keep uncertainty explicit. |
| Blocked | Identify the prerequisite, owner if known, and condition for resuming. |

Assess severity, user impact, effort, and dependencies independently. Flag mismatches with current labels. Respect explicit filters even when you recommend reprioritizing. Ask a focused question if a consequential decision blocks a fix, then continue independent work.

Recommend metadata changes by default. When authorized, refresh issue state before editing, preserve original descriptions, and apply only requested labels, priorities, or status changes. Add useful, concise explanations when permitted. Avoid repeated comments. Never close an issue solely because reproduction failed.

## Organize authorized fixes

Default to one PR per issue. Combine issues only when they share a root cause, require substantially overlapping changes, or cannot be resolved independently. Map each issue to its expected behavior and regression coverage. Avoid pulling unrelated fixes into the batch.

Order by explicit user priorities and prerequisites, then weigh severity, impact, and effort. Identify conflicts in shared files, contracts, migrations, and test environments. Sequence dependent or conflicting changes and account for work already in progress.

Use isolated worktrees for independent implementation tasks. Run up to three implementation agents concurrently by default when delegation is available and authorized. Respect requested limits, models, harnesses, and reasoning levels. If working alone, process the same groups sequentially. Give each worker its issue references, scope, base revision, acceptance criteria, test expectations, and publication limits. Keep shared tracker actions and merge decisions with the coordinator.

## Bring each PR to human review

- Recheck that the work is still needed. Implement the smallest complete correction and add a regression test for each confirmed bug where practical. Explain any coverage gaps. Run relevant local checks.
- Independently inspect each result against the original issues, including supporting evidence and the actual diff. Verify reported checks and run focused checks as needed. Increase review depth for consequential or complex changes.
- Open or update the appropriate PR. Reference every affected issue, describe the fix and verification per issue, and flag remaining risks. Preserve unrelated work and existing reviewer context.
- Monitor CI and review feedback on the latest revision. Diagnose and repair failures, validate findings against the current code, address valid feedback, and repeat affected checks. Distinguish readiness for human review from approval or eligibility to merge.
- Continue while making progress. Report external blockers or stalled checks directly. Do not hold independent fixes behind an unrelated blocker.
- When merging is explicitly authorized, recheck the latest diff, dependencies, required checks, approvals, unresolved findings, and target compatibility. Follow repository protections and verify the merged result. Before any authorized closure, confirm the disposition still holds and check whether the issue has already closed.

Finish with a concise issue-by-issue summary linking each issue to its classification, priority, PR if any, verification status, and remaining action. Distinguish recommended changes from completed actions and identify anything that needs the user's decision.

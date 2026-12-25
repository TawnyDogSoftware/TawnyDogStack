---
name: merge-queue
description: Coordinates multiple pull requests, stacked branches, and merge order. Use to assess a queue, prepare open PRs for integration, or merge eligible changes and verify the target branch. Skip isolated code reviews, CI diagnosis alone, and requests solely about configuring a forge's merge queue.
---

# Coordinate a merge queue

Keep one coordinator responsible for ordering and merging. Track the reviewed revisions, blockers, and outcome for each PR. Use the repository's normal review and integration process.

## Match authority to intent

| Request | Scope |
| --- | --- |
| “What order should we merge these in?” | Inspect and recommend an order. Leave branches, reviews, and queue state unchanged. |
| “Get these PRs ready to merge.” | Review, resolve straightforward conflicts and findings, fix CI, and verify the updated PRs. Stop before merging. |
| “Take care of my open PRs.” | For ambiguous requests, prepare the PRs and ask for approval of the ready set before merging. |
| “Merge all safe PRs.” | Prepare and merge eligible PRs in scope without asking again. Monitor the results. |

Honor narrower instructions. Identify the requested repository, targets, and PRs. For “my PRs,” check authorship. Record the initial set so a later arrival or newly discovered prerequisite doesn't silently expand the task. Ask if ambiguity would put the wrong changes in scope.

Treat enabling auto-merge or submitting to a queue that can land code as a merge action. In preparation mode, check for existing auto-merge or queue entries before pushing a change that could trigger a merge. If necessary, prepare the fix locally and ask how to proceed.

## Map dependencies and order the queue

Inspect each PR's actual head and base, changed files, review state, CI, and merge constraints. Trace dependencies through stacked branches, shared contracts, schema migrations, generated files, and assumptions about rollout order. Check for overlapping or superseded changes. A clean textual merge can still break behavior.

Choose the next PR using these priorities, in order.

1. The user's explicit order. If it conflicts with a prerequisite or protection, explain the conflict and ask before deviating.
2. Dependencies and stack order. Identify blocked descendants, cycles, and prerequisites outside the authorized set.
3. Critical security fixes and production regressions.
4. Foundational changes that simplify subsequent merges.
5. Remaining changes ordered to minimize conflicts, rebases, and duplicate CI work.

For example, land a compatible API extension before its consumers. If two PRs only work when combined, hold the pair until there is a safe integration path. Continue independent work around blockers.

## Assess and prepare each PR

Independently review the effective diff against its intended base. Focus on significant correctness, security, and integration problems. Investigate further when risk, complexity, or conflicting evidence warrants it. Verify existing review findings against current code. Check interactions with previously landed changes, especially at boundaries between otherwise passing PRs.

When fixes are authorized, handle straightforward issues, valid review findings, conflicts, and CI failures. Preserve the intent of both sides of a conflict. Test the affected behavior, push only intended fixes to the correct branch, and refresh review and CI status. Avoid overwriting contributor work. Escalate substantial refactoring, architectural choices, or ambiguous behavior with a short recommendation.

Mark a PR **ready** only when all applicable checks below hold.

- The PR is open, out of draft, and free of merge conflicts and other blocking conditions.
- Dependencies are satisfied, and the combined result is compatible with the latest target revision.
- The focused review found no outstanding material problem. No actionable review findings or outstanding requests for changes remain.
- Required approvals are valid for the current changes, and required checks have passed for the relevant revision. Respect any additional checks enforced by the host's merge queue.

Distinguish waiting for evidence from a confirmed blocker. If no automated checks are configured, identify the verification performed and any residual uncertainty. Hold changes when significant risk remains unverified. Never bypass protections, dismiss a required review, or mark an unresolved problem fixed to move the queue along.

## Integrate and re-evaluate

For preparation requests, present the ready set in order with blockers and ask for merge approval if appropriate. When authorized, coordinate merges sequentially. Use the host's required merge queue where applicable. Track queued, merged, and verified states separately.

Immediately before each merge or submission, reload the PR and target state. If the head changed, review the new changes and recheck eligibility. If the base changed, reassess integration and run the relevant checks. Use a head revision precondition when supported.

Follow repository conventions, protection rules, and stack requirements. When no preference is established and the stack permits it, squash merge with a meaningful title and description covering the complete PR. After a parent lands, verify each child's base and remaining diff. Watch for inherited changes reappearing after a squash or rebase. Preserve child-only commits and revalidate any adjusted branch.

After every confirmed merge, record the resulting target revision and recompute the remaining order. Confirm whether the host already merged, refreshed, or removed an entry before retrying any operation.

## Monitor and recover

- Track target-branch checks for each landed revision. Wait for post-merge CI after significant or interdependent changes. Independent low-risk changes may proceed while earlier checks run. Keep monitoring outstanding results through the host's supported mechanisms.
- If CI fails, pause affected merges. Compare the failing revision with earlier results and logs. Distinguish a new regression from infrastructure trouble, pre-existing defects, and flaky tests. When the cause could affect the entire batch, pause that target until the risk is understood.
- For a straightforward regression, open a corrective PR with focused regression coverage and verify it. Apply normal review and merge requirements. Check authorization before merging a newly created corrective PR. **Ask for explicit approval before reverting a merged change or making a consequential fix.**
- Resume affected merges once recovery is verified and the remaining PRs are reassessed. Report stalled checks, missing access, or unresolved failures directly to the user. State which changes are still at risk and what would unblock them.

Finish with a concise linked result for each PR, including actual merge order, material fixes, blockers, and target-branch verification. If post-merge checks are unavailable or pending, say so explicitly.

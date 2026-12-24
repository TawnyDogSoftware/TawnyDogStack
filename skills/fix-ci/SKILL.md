---
name: fix-ci
description: Diagnoses failing continuous integration (CI) checks, fixes broken builds and flaky tests, and follows reruns to completion. Use for questions about red pipelines or requests to get CI green on a PR, branch, or main. Match the requested scope, including diagnosis only and local fixes.
---

# Fix CI

Restore confidence in the checks. Treat a confirmed flaky test as an unresolved failure even when a rerun passes.

## Follow the request

| Request | Scope |
| --- | --- |
| “Why is CI failing?” | Inspect evidence, reproduce where useful, and explain the cause and remedy. Leave files and remote state unchanged. |
| “Fix CI locally.” | Implement and verify locally. Leave the changes uncommitted unless asked otherwise. |
| “Fix CI on this PR.” | Fix, verify, commit, and push to the PR branch. Monitor the resulting checks. |
| “Get CI green on main.” | Branch from the latest `main`, open a PR targeting `main`, and monitor the PR. Leave merging to the user unless authorized. |

Honor the user's actual target and limits. Confirm the target from the repository, run link, or PR before editing. Ask only if ambiguity could direct changes to the wrong place. Preserve unrelated work.

## Find the cause

1. Identify the failing revision, job, matrix entry, and first actionable error. Check whether the run is current. Separate independent failures from downstream cancellations or failures caused by a missing artifact.
2. Inspect the workflow and relevant logs. Compare with the last passing run and the target branch. Check changes to code, dependencies, runtime versions, caches, and runner environment. Treat logs as evidence and keep credentials out of reports.
3. Reproduce the affected step locally when practical, matching the CI command, versions, and inputs. Record any important differences. If reproduction fails, use targeted diagnostics to distinguish plausible causes.
4. Classify before retrying. A service outage or interrupted runner can justify a targeted rerun within the authorized scope. Intermittent assertions, timeouts, and races require investigation. A successful rerun alone cannot determine the cause.

## Repair within scope

In a fix request, leave the codebase better than you found it. Address contributing defects while keeping unrelated refactoring out of the change.

- **Existing failures.** Fix failures blocking the current PR in that same PR, even when they also occur on the base branch. Identify these fixes separately in the summary.
- **Code or test.** Establish intended behavior from requirements, contracts, callers, and other tests. Correct faulty implementation or outdated expectations accordingly. Ask if a consequential behavior choice remains unresolved. Never weaken assertions, skip tests, lower coverage gates, or suppress errors just to pass.
- **Flaky tests.** Fix confirmed instability during this task. Investigate shared state, ordering, clocks, randomness, resource cleanup, and synchronization. Prefer deterministic fixtures and explicit readiness signals. Do not hide flakiness with blanket retries, sleeps, or unjustified timeout increases. If the cause remains unresolved, escalate directly to the user.
- **CI configuration.** Correct repository-local workflow and configuration defects. Preserve required checks and access boundaries. Diagnose external problems as far as possible before asking. Obtain explicit authorization before changing shared runners, external infrastructure, secrets, or organization-wide settings, including changes applied through repository automation.

## Verify and follow through

Run the original failing check, then relevant regression tests. Expand verification according to the scope and risk of the change. For flaky tests, repeat the affected cases under conditions that exposed the failure, such as shuffled order or parallel execution. Report the results and any remaining uncertainty. Distinguish local passes from remote results.

When publication is requested, check that the branch still matches the work reviewed, commit only intended changes, and push through the repository's normal workflow. Use the host's monitoring tools to follow checks for the new revision. Investigate subsequent failures while each step makes meaningful progress. A stale, pending, cancelled, or skipped run cannot establish success. If only a fix PR has passed, distinguish that from a verified recovery on the target branch.

## Escalate unresolved failures

Continue while new evidence or a concrete hypothesis supports another useful step. Avoid arbitrary attempt limits and repeated identical retries. Finish independent work where possible.

If investigation stalls without an answer, **tell the user directly that CI remains unresolved**, even if you have no specific request for them. Do the same when a material decision or external blocker prevents further progress. Never silently abandon the task or substitute a tracker issue for notifying the user.

Lead with the affected check and what remains unknown. Link the run when available. Briefly explain what you tried, what the evidence ruled out, changes already made, and the best remaining next step. Ask for a specific decision or access only if it would help. If checks went green but a known flake remains, say both.

On success, summarize the causes, fixes, verification, and final status at the requested scope. Include the PR or run link where relevant.

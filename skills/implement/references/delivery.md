# Implement and verify the agreed scope

## Track progress separately

Keep a persistent implementation record beside the plan. Follow repository conventions or use `<plan-stem>.implementation.md`, such as `plans/012-tags.implementation.md` for `plans/012-tags.md`. For a conversation-only plan, use the project's planning directory or `plans/<feature>.implementation.md` and include the agreed scope there. Reuse a matching record. Never overwrite an unrelated document.

Adapt the [implementation record template](../assets/implementation-record.md) to the task. The coordinator owns updates. Record each meaningful checkpoint, decision, verification result, review resolution, and blocker as work proceeds. Associate evidence with the revision or worktree tested. Retain failed checks and distinguish unverified work from completed work. Avoid secrets and raw logs. Record final remote results locally without repeatedly pushing bookkeeping changes that restart CI.

## Divide the work

- Map each acceptance criterion to a work package and its tests. Define dependencies, ownership, and integration points. Present the sequence briefly.
- Keep cohesive changes together. Use separate PRs for independently deliverable features and stacked PRs for substantial dependent phases. Choose logical boundaries by reviewability and testability. Identify each intended base and plan reference before branching.
- Work on a suitable feature branch or isolated worktree. Reuse the correct branch for ongoing work. Check shared contracts, migrations, generated files, and test environments before scheduling concurrent work.
- Delegate substantial independent packages when available and authorized, with at most **three implementation agents at once** by default. Honor the user's concurrency, model, harness, and reasoning preferences. Sequence overlapping edits. Handle straightforward changes directly. If delegation is unavailable, implement sequentially and disclose any review limitations.
- Give each worker its requirements, scope, base, affected interfaces, test expectations, and prerequisites. Ask for the actual changes, test evidence, and unresolved concerns. Keep integration and publication under the primary agent's control.

## Build test-first

For each behavior, write or extend a test, run it, and confirm it fails for the intended reason. Correct setup failures before proceeding. Implement the smallest correct change, run the test to green, then refactor while keeping it green. Use the same process for regressions discovered in review.

Document exceptions where a failing test would provide little value. Verify documentation through examples and link checks, styling through rendered comparisons and interaction checks, and appropriate infrastructure changes through validation or a safe preview. Never weaken assertions, coverage, or repository gates to pass.

## Review and integrate

1. Have a reviewer independent of the implementer inspect each substantial package. Group trivial changes. Provide the original requirements, actual diff, relevant context, and verification results. Ask for evidence of missed behavior, defects, integration failures, and inadequate tests.
2. Assess each finding against the code. Fix valid problems and repeat affected checks and independent review after substantive changes. Explain rejected findings. Record remaining concerns and ask about consequential trade-offs.
3. Integrate the work and exercise cross-package boundaries. Run the project's required checks, including applicable formatting, lint, type checks, tests, and builds. Verify each deliverable against its intended base and the combined result.
4. Obtain a fresh, comprehensive independent review of the integrated work against **every acceptance criterion and integration point**. Supply evidence for each outcome. Use Jackrabbit for the final code review when explicitly requested and available. Check plan completeness separately. Revisit affected conclusions after material fixes. Reuse review evidence for identical outgoing changes.
5. If independent review cannot be obtained, explain the gap and ask how to proceed before publishing. Never present a self-review as independent verification.

## Publish and follow through

- Unless the user limited delivery, use `create-pr` when available or inspect the full outgoing diff, commit only intended work, push normally, and open or update the appropriate PR. Recheck branch, base, and PR state before publishing. Preserve other contributors' work. Link the plan and dependencies, describe the outcome, and report actual tests and limitations.
- Monitor the latest revision of each PR through the host's supported tools. Use `fix-ci` and `review-feedback` when available. Diagnose and fix CI failures, validate new feedback, and verify changes before pushing. Reply with evidence and resolve addressed threads. Track valid deferrals and leave unresolved blockers visible. Revalidate affected stacked PRs when their bases change.
- Check required CI, expected automated reviews, and actionable feedback for the current head. Follow the standalone PR review rule of three consecutive clean observations two minutes apart. Restart after new feedback, changed code, or an incomplete or failing observation. Use only supported wake-ups. Start persistent background monitoring only when requested. If observation is unavailable, report exactly what remains unconfirmed.
- If progress stalls, explain the blocker, what was tried, the affected criteria, and the next useful step. Continue independent work where possible. Never label an incomplete or unverified result ready.

Finish with the implemented scope, important deviations, verification and review outcomes, links to the record and each PR, and any remaining human checks. Distinguish implementation, readiness for review, and merge status.

---
name: implement
description: Use when asked to implement a plan by number, name or path, build an agreed feature, or finish substantial implementation work. Test first, review independently, and follow PRs through CI. Honor local-only delivery. Skip isolated edits, routine bug fixes, planning, and audits.
---

# Implement a plan or feature

Default to a verified implementation and clean PRs ready for human review. Respect narrower requests such as one phase, local changes only, or no push. Merging and deployment require separate authorization. Companion skills are optional. Apply the procedures below even when installed alone.

## Decide whether execution is possible

Look at the tools offered in this session **once**, before editing. For code that changes behavior, choose exactly one path.

- **No test runner.** If you only have file and search tools, read the requested plan and project test instructions, then reply in chat. State that execution is blocked, provide the first failing test to try and its exact command, and ask for the observed result. **End the turn here.** Do not search the filesystem for more tools, edit files, or claim implementation. Permission to skip review does not waive test execution.
- **Runner available.** Use the project's test command directly, without pipes, redirects, or unrelated commands. A shell, IDE test integration, or authorized project runner can supply evidence. If execution is denied, stop and report the blocked check before writing production code. A predicted failure cannot substitute for a run.
- **Non-behavioral work.** For documentation, purely visual styling, or configuration where a failing test adds little, document the exception and verify the result with appropriate checks.

## Establish what to build

1. Read project guidance, including any implementation notes, test commands, branch conventions, and PR template. Inspect the checkout, worktrees, local edits, and relevant open PRs. Preserve unrelated work.
2. Resolve a plan by path, number, name, or conversation context. Read the applicable master plan, requested phases, prerequisites, designs, and acceptance criteria. Exclude implementation records from plan matches. Ask a focused question if multiple targets plausibly fit.
3. For a substantial request without a written plan, inspect the existing behavior and turn the agreed scope into a concise execution plan with dependencies, expected outcomes, and checks. Use `write-plan` when useful. Establish shared understanding before consequential work. When requirements are clear, proceed without a redundant approval round.
4. Preserve the original plan. Treat its requirements and intended outcomes as authoritative, subject to the user's latest decisions. Resolve minor or reversible implementation differences independently. Record meaningful deviations and why. Ask before deviating from agreed product behavior, architecture, data ownership, or other consequential commitments. Continue unaffected work.
5. If resuming, reconcile the record with actual code, tests, branches, commits, PRs, and review state. Identify the first unverified gap. Preserve in-progress edits and avoid redoing verified work or creating duplicate PRs. If the goal is already met, report the evidence and stop.

## Execute

Read [the delivery procedure](references/delivery.md) before making changes. Follow it through the requested endpoint. Keep the plan intact, use a separate progress record, and obtain failing test evidence before implementing each behavior. Verify the fix, review the integrated diff independently, and report actual PR and CI status.

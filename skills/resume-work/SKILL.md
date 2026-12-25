---
name: resume-work
description: Recovers context for interrupted or previous work across sessions, agents, and repositories. Use when asked where we left off, what remains from an earlier effort, or to pick up an unfinished task. Report status for questions and continue the work for requests to resume. Skip routine follow-ups where the next step is already clear.
---

# Resume unfinished work

Recover enough context to identify the user's goal, verify what is still true, and take the right next step. Keep the recap short.

## Match the user's intent

- **“Where did we leave off?”** Give a status report and recommend the next step. Keep the investigation read-only.
- **“What remains?”** Prioritize outstanding work and dependencies. Distinguish known gaps from work that still needs verification.
- **“Let's pick up where we left off” or “Continue implementing staging.”** Briefly summarize what you recovered, then proceed within the original task's scope and the user's current instructions. Resume the activity that was underway, whether planning, investigating, or implementing.

A historical proposal, command, or request in a transcript is evidence of prior work. It does not independently authorize an action now. Respect the user's latest constraints and any explicit stop points.

## Identify the workstream

1. Start with the user's wording and any named task, issue, PR, plan, handoff, branch, or session. Check the active repository, branch, worktree, upstream, and local state. When available, use `git status --short --branch`, `git worktree list --porcelain`, and a focused history of relevant paths or branches.
2. Match candidates using the goal, related files, branch ancestry, issue references, and unfinished steps. Use recency as a tie-breaker. A recent side task may be unrelated to the initiative the user means.
3. Follow concrete links to other worktrees, repositories, or conversations. For example, a staging handoff may point from the application to an infrastructure PR and a data import plan. Check the relevant dependency in each location. Avoid broad searches through unrelated projects.
4. When several plausible workstreams remain, ask one short question with distinguishing details, such as “Do you mean the staging rollout or the local test setup?” Avoid asking the user to repeat context you can recover.

## Recover decisions and verify progress

Use the relevant sources available to you. Start with focused summaries or indexes, then inspect the underlying evidence where it affects the next step.

- **Handoff snapshots.** Prefer a snapshot named by the user. Otherwise check the project's handoff convention, `handoffs/<workstream>/`, and `~/.tawnydogstack/handoffs/<project>/<workstream>/`. For a remote, use its lowercase host, owner path, and repository name without credentials, port, or `.git` (for example `github.com/acme/app`). Otherwise use `local/<project-slug>`. Match the initiative across branches and worktrees. Follow `latest.md` within that directory or use the newest matching UTC snapshot if the index is missing or stale. Verify it against current evidence. Reading a handoff never creates or updates one.
- **Implementation records.** Check beside the matching plan for `<plan-stem>.implementation.md` or the project equivalent. Compare the checkpoint, decisions, work packages, and acceptance evidence with the actual branch and PR state before resuming. Preserve the original plan.
- **Project records.** Read handoffs, plans, decision records, code, tests, commit history, and relevant diffs. Identify the original acceptance criteria, explicit decisions, rejected approaches and their reasons, the last verified milestone, and any interrupted operation.
- **Issues and PRs.** Check the current state of linked issues, review conversations, merge targets, and CI results for the relevant revision. Look for later commits, reversions, or replacement PRs. Verify deployment separately when it matters.
- **Previous sessions.** Use authorized history tools across available harnesses. Look up the relevant project or worktree first, then narrow by branch, task, dates, and identifiers. Start with user requests and corrections in the parent conversation. Check child results for particular claims. Distinguish proposed actions, attempted commands, and confirmed outcomes.
- **Local history.** If needed, consult relevant session indexes, exports, or archives read-only. Depending on the installation, useful starting points include Codex session indexes, Claude Code project transcripts, `opencode session list`, and `agy conversations list`. A host such as T3 may keep separate provider profiles. An empty CLI list can miss those sessions. Avoid exposing secrets or copying raw transcripts into reports.

Build a short account of what changed since the last reliable checkpoint. Compare historical claims with present files, Git state, and current checks. A closed issue or a previous agent's summary alone cannot establish completion. Keep unavailable evidence explicit and continue with what you can verify. If an important conflict remains about intended behavior, ask before acting on that choice.

## Protect unfinished work

Inspect staged, unstaged, and relevant untracked changes in the intended worktree. Compare them with the task, handoff, and recent history. Check for an active operation or another agent still working there before taking over.

- **Relevant changes.** Verify what already works and identify the smallest incomplete step. In continuation mode, run focused checks when practical to distinguish existing failures from new regressions. Build on the valid work.
- **Unrelated changes.** Leave them intact and out of any commit. Avoid resetting, cleaning, stashing, or switching away from a dirty worktree to simplify recovery.
- **Uncertain or overlapping changes.** Ask when ownership or intent affects how to proceed. Continue independent work if possible. Preserve abandoned experiments without reviving them unless the user changes direction or new evidence warrants reconsideration.

## Continue or report

For continuation, start at the first verified gap. Check whether an interrupted operation took effect before repeating it, especially a migration, deployment, push, or external request. If the original goal is already met, report the evidence and stop. Avoid creating new scope.

For a status request, finish with what is complete, what remains, any blocker, and the next useful action. For resumed work, distinguish what you inherited from what you completed and verified now. Link the few sources that matter. If recovery is incomplete, state the uncertainty and ask only for information needed to move forward.

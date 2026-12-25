---
name: handoff
description: Writes a self-contained project handoff and continuation prompt for a human or fresh agent. Use only when the user requests a handoff, asks for transfer notes, or says to write up the work so someone else can take over. Skip ordinary status questions, resumption, and routine session endings.
---

# Write a handoff

Create a handoff only on request. “Write this up so another agent can take over” is sufficient. Never offer or save one just because work pauses, the user switches agents, or context is running low. A request to prepare a handoff does not authorize sending it, launching another agent, or continuing the underlying work.

## Verify the checkpoint

1. Identify the workstream from the user's goal, current task, and related issue, plan, or PR. Use an existing handoff for that same initiative if available. Separate unrelated work, even on the same branch. Ask a brief question if several plausible targets remain.
2. Inspect the relevant repository guidance, current revision, branch, worktree, staged and unstaged diffs, and untracked files. For multi-repository work, check each relevant checkout. Preserve local changes and distinguish work that exists only on this machine from committed or published changes.
3. Check relevant PRs, CI results, review discussions, and deployment records where accessible. Match verification results to the revision they cover. Identify what changed afterward, which operations may still be running, and what the next operator should check before retrying them.
4. Reconcile conversation history with the current evidence. Separate confirmed facts, user decisions, proposals, and unknowns. If a source is unavailable, describe the gap and the next useful check. Never claim a test ran or a deployment succeeded from intent alone.

Remove secrets, credentials, private infrastructure details, personal data, and sensitive log excerpts. Use sanitized references and logical names. Avoid copying raw conversations or embedding credentials from remote URLs. For shared documents, replace machine-specific paths with portable references where possible.

## Write for a human and a fresh agent

Lead with a short summary of the objective, last verified milestone, and next action or blocker. Include the following details where relevant. Keep the newest snapshot self-contained so the reader can start without reading older versions.

- **Objective and progress.** Explain why the work matters, the intended outcome, what's complete, what's partial, and what remains.
- **Decisions.** Capture the rationale, rejected approaches, and any constraints or stop points to preserve. Distinguish an abandoned experiment from work worth resuming.
- **Working environment.** Identify repositories, branches, revisions, worktrees, PRs, and important local edits. Flag any unpushed changes or other prerequisites the recipient cannot access from a fresh checkout.
- **Verification.** Record relevant checks, results, known failures, and unverified claims. Explain how to verify the current state safely.
- **Blockers and next steps.** List open decisions, external dependencies, and prioritized actions. State the first concrete step and how to recognize success.
- **References.** Link the few plans, files, issues, and PRs that make the work reproducible. Use links the intended reader can access.
- **Continuation prompt.** End with a copyable prompt naming the goal, the exact snapshot, the first check or action, and any important limits. Preserve the requested scope. Do not imply permission to merge, deploy, or perform other external actions from an earlier conversation.

## Save a workstream snapshot

Honor a requested destination or chat-only response. Otherwise use these defaults.

- **Local.** Use `~/.tawnydogstack/handoffs/<project>/<workstream>/` outside the repository, shared by harnesses on this machine. Use a private directory. For a Git remote, use its lowercase host, owner path, and repository name without credentials, port, or `.git`, such as `github.com/acme/app`. Without a remote, use `local/<project-slug>`, checking for name collisions.
- **Shared or durable.** Only on explicit request, use the project's tracked documentation convention or `handoffs/<workstream>/` in the repository. Keep the files suitable for version control. Follow the user's instructions about committing, pushing, and sharing.
- **Workstream.** Reuse the existing stable slug for the initiative, such as `staging-rollout`, across sessions, branches, and worktrees. Use safe path components and never derive a filesystem path directly from unchecked user input or a remote URL.

Write a new UTC snapshot with a sortable name such as `2026-12-25T143012Z.md`. If occupied, use the next available timestamp. Never overwrite earlier snapshots. After verifying the saved document, update a small `latest.md` index in the same directory with a relative link to the newest snapshot, its date, and a one-line summary. Keep links scoped to that workstream.

Check that the index resolves and the prompt points to the specific snapshot. Return its location and the copyable continuation prompt. If the recipient is on a different machine, flag any local-only dependencies. If saving fails, provide the sanitized handoff in chat and disclose the failure.

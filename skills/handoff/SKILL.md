---
name: handoff
description: Writes a self-contained project handoff and continuation prompt for a human or fresh agent. Use only when the user requests a handoff, asks for transfer notes, or says to write up the work so someone else can take over. Skip ordinary status questions, resumption, and routine session endings.
---

# Write a handoff

Create a handoff only on request. “Write this up so another agent can take over” is sufficient. Never offer or save one just because work pauses, the user switches agents, or context is running low. A request to prepare a handoff does not authorize sending it, launching another agent, or continuing the underlying work.

## Decide the destination before writing

- **Private by default.** “Save locally” means outside the repository. Use only the bundled [private writer](scripts/save_private.py) with the original home directory. No manual file writes, temporary paths, repository fallback, or permission probes.
- **Chat only.** If the user requests chat, the task is confined to the checkout, or the environment lacks a permitted Python 3 shell and private home access, give the complete sanitized handoff and continuation prompt in chat. State that nothing was saved. Do not attempt any writes. A file-editing tool alone is insufficient for private storage.
- **Shared or durable.** Only when explicitly asked for a shared, durable, or in-project document, use the requested directory, the repository's documentation convention, or `handoffs/<workstream>/`. Leave it uncommitted unless instructed otherwise.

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

## Save and confirm

Reuse a stable workstream slug such as `staging-rollout` across related worktrees. Use the lowercase remote host, owner path, and repository name without credentials, port, or `.git` as the project, such as `github.com/acme/app`. Without a remote, use `local/<project-slug>` and check for collisions.

**Private save.** Run the bundled writer once from the project, supplying sanitized Markdown on standard input. Substitute the installed script path and safe identifiers. Put the literal `{{snapshot}}` in the continuation prompt so the writer inserts the exact path.

```sh
python3 -I "<skill-directory>/scripts/save_private.py" local/finch search "Search progress" <<'HANDOFF'
# Search
...verified handoff...
## Continuation prompt
Read {{snapshot}} and verify the current branch before continuing the search task.
HANDOFF
```

The writer creates an owner-only UTC snapshot under `~/.tawnydogstack/handoffs/<project>/<workstream>/`, verifies it, and atomically updates `latest.md`. Only report success after exit zero with a confirmed path. On refusal, error, or missing confirmation, stop all writes. Explain the failure and return the sanitized handoff in chat with a self-contained continuation prompt. Never switch destinations or write an index separately.

**Shared save.** Create a new UTC snapshot such as `2026-12-25T143012Z.md`. Preserve previous versions. Read it back and check the prompt references that snapshot before updating the workstream's `latest.md` with a relative link, date, and summary. Verify the link. On failure, preserve the previous index and provide the handoff in chat.

Return the verified location and copyable continuation prompt. Flag dependencies unavailable to someone working on another machine.

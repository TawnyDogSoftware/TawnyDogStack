---
name: yeet
description: Reviews, commits, and pushes task changes and opens or updates a pull request. Use for “yeet it”, requests to publish a branch for review, and requests to create a PR from an already pushed branch. Respect explicit commit-only, push-only, and PR-only scope. Skip merging, managing review feedback, and requests solely to review code.
---

# Yeet

By default, take the intended changes through review, verification, commit, push, and PR creation or update. Stop at the PR unless the user requests further work.

## Match the request

| Request | Action |
| --- | --- |
| “Yeet it” | Complete the default workflow, including the PR. |
| “Commit these changes” | Commit only. Honor staged-only requests. |
| “Push this branch” | Review and push existing commits only. |
| “Commit and push directly to main” | Follow the explicit destination. Skip the feature branch and PR. |
| “I've already pushed. Create a PR” | Use the published head. Leave local files, staging, commits, and remote branches unchanged. |
| “Write a PR title and description” | Draft text in the conversation only. |

Honor narrower instructions throughout. A request to open a PR for an existing branch does not authorize publishing extra local changes. If the branch is missing remotely, explain what still needs pushing before proceeding with a PR-only request.

## Establish the branch and scope

1. Inspect repository guidance, `git status --short --branch`, staged and unstaged diffs, untracked files, recent commit conventions, remotes, and tracking state. Identify the correct repository and remote, including forks. Determine the default branch from the remote. Respect a specified target, existing PR base, or established stack parent.
2. Look up an open PR for the source repository and branch against the intended target. Reuse it. Clarify competing targets or PRs when the choice is ambiguous.
3. For a default yeet on the repository's default branch, create a descriptively named feature branch following local conventions before committing. Preserve existing edits and intended local commits. Inspect any divergence from the remote base before publishing. Never reset the user's branch or rewrite history to clean it up.
4. Include changes belonging to the task regardless of authorship. Inspect existing staging before adding anything. Select paths or individual hunks when files contain mixed work. Preserve unrelated staged and unstaged changes, including unrelated hunks in the same file. If separation is uncertain, ask one focused question. Exclude secrets and unintended generated artifacts.
5. Account for already committed work that would travel with the branch. If unrelated commits would be published, isolate the intended changes safely or clarify scope before pushing. A clean working tree can still have outgoing commits or need a PR.

## Review and verify

Always inspect the full outgoing change, including previously unpushed commits and proposed staged content. Compare with the destination branch's published head, or the intended PR base for a new branch. Check individual outgoing commits for sensitive content even when later commits removed it. For PR-only work, inspect the published branch diff without changing it.

Run checks proportionate to the affected behavior, following repository conventions. Ensure the results correspond to the intended change set. Disclose any interference from unrelated edits, checks that failed, or checks that could not run.

- **Trivial changes.** The primary agent's inspection and relevant checks suffice for low-risk edits such as a typo.
- **Ordinary changes.** Before pushing, obtain a focused independent review of the outgoing diff. Supply the goal, scope, applicable repository guidance, and verification results.
- **High-risk changes.** Recommend a comprehensive review for consequential changes such as migrations, authorization, and data handling. Explain the reason and honor the user's reviewer preferences. Retain at least the focused independent review unless the user directs otherwise.

If independent review is unavailable, disclose that and ask how to proceed before pushing. Verify findings against the code, fix actionable issues within scope, and repeat affected checks and review after substantive edits. Avoid redundant reviews when the only change is committing the exact reviewed content.

## Commit and push

Default to one coherent commit. Split independently meaningful changes when that materially helps review or selective rollback. Inspect the exact staged content of each commit. Skip empty commits.

Follow repository conventions, falling back to Conventional Commits. Use a concise outcome-specific title and explain the reasoning in the body when useful. Avoid generic wording such as “harden” or “improve code.” Never add AI attribution or agent co-author trailers.

If acting as a PR-loop worker, honor its ownership checks. When the loop supplies `pr_review_loop_validate_worker`, validate the PR and worker token immediately before committing and again before pushing. Stop on failed validation.

Before pushing, confirm the outgoing content still matches the reviewed changes, including any edits made by hooks. Verify the remote destination and use a normal push. Inspect unexpected divergence instead of forcing a push. Confirm the remote contains the intended head. If any step fails, preserve completed work and report exactly what remains.

## Open or update the PR

Recheck for an existing PR immediately before creating one. Compare the **entire published branch** with the intended base, including previously pushed commits. Verify there is a meaningful diff. For PR-only work, exclude unpushed changes from the description and verification claims.

- Follow the repository's PR template. Write a concise title describing the outcome. Explain why the change was needed, what changed, and which checks actually ran. Include material limitations, migrations, screenshots, or rollout steps when relevant.
- Reference associated issues without automatic closure unless authorized. Avoid boilerplate, promotional language, and AI attribution.
- For an existing PR, preserve human-written content, updating inaccurate or stale information in place. Check for concurrent edits before writing. Preserve its draft or ready status unless explicitly asked to change it.
- For a new PR, mark it ready for review when the intended work is complete and applicable verification passed. Use a draft for intentional incompleteness, blocked verification, or significant remaining concerns. Honor an explicit status request. If drafts are unavailable, ask before publishing incomplete work as ready.

Confirm the resulting PR's URL, head, base, and status. Report the branch, commits, PR link, verification outcome, and any limitations concisely. Distinguish local verification from pending remote checks. Do not merge or start an ongoing review loop unless requested.

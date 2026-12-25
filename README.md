# TawnyDogStack

The definitive stack of skills for development at Tawny Dog Software

## Install

Run either command from the project where you want to use the skills.

Install just the planning skill.

```sh
npx skills add TawnyDogSoftware/TawnyDogStack --skill write-plan
```

Install the full stack for your chosen agents.

```sh
npx skills add TawnyDogSoftware/TawnyDogStack --skill '*'
```

See the [behavior checks](tests/behavior/README.md) for reproducible selection, permission, and workflow tests.

## Skills

### [write-plan](skills/write-plan/SKILL.md)

Try “Let's make a plan for adding organization support.” The agent checks the repository, asks about consequential decisions, and saves an implementation plan that a fresh agent can follow. It follows local planning conventions and defaults to `plans/`. By default, it leaves the plan uncommitted.

You can also invoke the skill directly with `$write-plan` in Codex or `/write-plan` in Claude Code.

### [implement](skills/implement/SKILL.md)

Try “Implement plan 012” or “Build the organization management feature.” The agent works test-first, coordinates independent reviews, and follows CI and feedback until the PR is ready for human review. Specify “local only” to stop before publication. Merging requires separate authorization. Without an authorized way to run tests, the agent pauses before implementing new behavior and provides the first test to run.

Progress lives beside the original plan in a separate [implementation record](skills/implement/assets/implementation-record.md) that [resume-work](skills/resume-work/SKILL.md) and [audit-plans](skills/audit-plans/SKILL.md) can use.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill implement`.

### [dependency-updates](skills/dependency-updates/SKILL.md)

Try “Review the Renovate PRs” for an assessment or “Take care of dependency updates” to prepare fixes and approve the merge order yourself. “Merge all safe Dependabot updates” authorizes the agent to merge verified updates in sequence. It flags changes that need a product or architecture decision and reports any gaps in local testing.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill dependency-updates`.

### [review-to-plan](skills/review-to-plan/SKILL.md)

Try “Combine these two reviews and the PR comments into a plan for what to fix before release.” The agent checks each finding against the current code, preserves the original references, and groups related fixes into work packages with regression tests. The plan stays local unless you ask to publish it.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill review-to-plan`.

### [fix-ci](skills/fix-ci/SKILL.md)

Ask “Why is CI failing?” for a diagnosis, “Fix CI locally” for a local patch, or “Get this PR green” to push fixes and monitor the checks. The agent investigates flaky tests even after a passing rerun and tells you directly if it runs out of useful leads.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill fix-ci`.

### [audit-plans](skills/audit-plans/SKILL.md)

Try “Audit all our plans and tell me what's still missing before release.” The agent checks requirements against the code, tests, and available deployment evidence. It looks for gaps between plans, preserves the original documents, and saves a separate audit report and remediation plan.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill audit-plans`.

### [resume-work](skills/resume-work/SKILL.md)

Ask “Where did we leave off on staging?” for a recap or “Let's pick up the staging rollout” to continue. The agent checks handoffs, related conversations, Git history, PRs, and current changes before choosing the next step. It preserves unrelated edits and asks when several unfinished tasks fit the request.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill resume-work`.

### [design-exploration](skills/design-exploration/SKILL.md)

Try “Show me three ways to redesign the scheduling screen.” Compare interactive directions in a local gallery, combine the parts you like, and revisit earlier versions. Once you approve a design, the agent saves a guide, curated lookbook, and implementation plan in the project. Drafts stay outside the repository.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill design-exploration`.

### [merge-queue](skills/merge-queue/SKILL.md)

Ask “What order should we merge these PRs in?” for a read-only assessment or “Get these PRs ready” to prepare them for approval. “Merge all safe PRs” authorizes eligible merges. The agent reassesses dependencies after each merge, monitors the target branch, and asks before reverting a change.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill merge-queue`.

### [deploy](skills/deploy/SKILL.md)

Ask “Walk me through setting up staging” for guided steps or “Deploy this release to staging” for execution. The agent favors infrastructure as code, checks readiness and recovery options, and verifies critical user workflows. It asks before consequential actions and maintains a reusable runbook and deployment history.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill deploy`.

### [handoff](skills/handoff/SKILL.md)

Ask “Write this up so another agent can take over.” The agent verifies the workspace, saves a timestamped snapshot, and gives you a continuation prompt. Private saves use a bundled Python 3 helper on POSIX systems. If it cannot save safely, the agent returns the handoff in chat. Snapshots stay under `~/.tawnydogstack/handoffs/` by default, with a separate `latest.md` for each workstream. Ask for a shared handoff to put it in the repository. [resume-work](skills/resume-work/SKILL.md) can find both.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill handoff`.

### [issue-sweep](skills/issue-sweep/SKILL.md)

Ask “Review our open issues” for a prioritized assessment or “Fix the high-priority bugs” to prepare PRs, verify CI, and address review feedback. Independent fixes can proceed in parallel. Merging PRs and closing issues each require explicit authorization.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill issue-sweep`.

### [screen-inventory](skills/screen-inventory/SKILL.md)

Try “Capture all screens across roles and devices.” The agent compares source routes with the running application, records visible problems, and builds a searchable gallery, coverage report, and JSON manifest. The bundled Python 3 builder works offline. Timestamped inventories under `~/.tawnydogstack/screen-inventories/` can be reused by [design-exploration](skills/design-exploration/SKILL.md).

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill screen-inventory`.

### [review-feedback](skills/review-feedback/SKILL.md)

Ask “Evaluate these findings” for a read-only assessment, “Fix this pasted review” for local changes, or “Address the comments on PR #42” for fixes, replies, and follow-up through CI and new reviews. The full PR workflow tracks deferred findings in issues and requires three clean checks two minutes apart.

Previously named `pr-review`. Install it with `npx skills add TawnyDogSoftware/TawnyDogStack --skill review-feedback`.

### [create-pr](skills/create-pr/SKILL.md)

Ask “Write a PR title and description from the branch diff” for a draft in chat. “Yeet it” reviews, commits, and pushes the intended changes, then opens or updates a PR. On the default branch, it creates a feature branch first. Say “I've already pushed. Create a PR” to leave local work untouched and describe the entire published branch.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill create-pr`.

Previously installed `yeet`? The new command is `/create-pr` in slash-command clients or `$create-pr` in Codex. Remove the old installation if you no longer need it. “Yeet it” remains a natural-language shortcut.

### [Jackrabbit Review](https://github.com/TawnyDogSoftware/jackrabbit-review)

Jackrabbit is maintained independently. When a new version lands on its public `main` branch, the [publication workflow](https://github.com/TawnyDogSoftware/jackrabbit-review/actions/workflows/sync-tawnydogstack.yml) proposes the skill and MIT license in a TawnyDogStack PR. The stack includes the version accepted through review. Make changes upstream, as the next sync replaces the mirrored directory.

To use the latest public version independently, run `npx skills add TawnyDogSoftware/jackrabbit-review --skill jackrabbit-review`.

### [pr-review-loop](skills/pr-review-loop/SKILL.md)

Ask “Babysit this PR until it's clean” to fix CI and feedback as they arrive, or “Watch these PRs overnight and notify me about failures” for alerts only. Monitoring uses the host's native tools and requires an explicit request. The default clean condition includes five quiet minutes and a final check.

Availability depends on the host's wake-up and timing capabilities. The [companion interface](skills/pr-review-loop/references/companion.md) is a design for future development. No background service is installed.

Install this skill alone with `npx skills add TawnyDogSoftware/TawnyDogStack --skill pr-review-loop`.

## FAQ

### Are these skills good?

Yes.

### Do I need to do anything special when installing them?

These skills are really designed for adding to a clean install of an agent. I'd suggest asking your agent to archive your existing skills in a way that makes them easy to restore as needed, and the installing these skills to try. (I generally recommend clearing out your skills with every major and many minor AI model releases.)

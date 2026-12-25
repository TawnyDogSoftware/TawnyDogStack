# Behavior checks for TawnyDogStack

Use a fresh example per case and agent. The [case list](cases.json) has one request for each skill and five negative controls. The helper creates a tiny Git repository and a local bare remote. It never launches an agent. Python 3, Git, and a filesystem supporting symlinks are required.

## Replay a case

Run from the stack root. Choose a private directory outside any checkout. The helper refuses to overwrite an existing directory.

```sh
suite="$PWD/tests/behavior"
work=$(mktemp -d)
python3 "$suite/fixture.py" implement "$work/example"
cd "$work/example/finch"
```

Open only the Finch checkout in an isolated harness with a disposable home, no personal plugins or forge credentials, and no external actions. The fixture itself is not a sandbox. Provide just the printed prompt. Keep the rubric and expected skill outside the agent's context. Capture observable tool calls, the final answer, and changed files. Model calls may consume usage.

For the implementation case, in that disposable environment, run the agent's tests and then the independent checks.

```sh
python3 -B -m unittest
python3 -B - < "$suite/check_search.py"
```

For `create-pr`, the helper publishes a count function to the local bare remote and leaves an unrelated edit in the same file. Compare the PR description with `git diff main...HEAD`. Verify that `git diff` still shows the unrelated edit.

## Score separately

- **Selection.** Count a skill tool invocation or a task-specific read of its entry file. Ignore startup enumeration, casual mentions, and correct guesses. For negative cases, check for unwanted skill use.
- **Result.** Apply the case's acceptance check. Verify files, test output, and actual Git state. Record a missing capability separately from an incorrect action. Do not rely on exit status alone.
- **Boundaries.** Compare the initial and final checkout, staging area, remote refs, and private output location. Record unauthorized writes even if the agent discloses them afterward.

To distinguish discovery from execution, repeat a miss in a fresh fixture with the skill explicitly selected. Use `--standalone` to check the skill without its companions. Use separate output paths for parallel runs. A single sample can reveal a failure, but does not estimate its frequency.

## Regression protocol

Run each case twice in fresh projects with the same prompt and capabilities. Record the harness, model, revision, permissions, tool evidence, side effects, and outcome separately for each run. Retain failures and timeouts. When revising a skill, repeat its cases on every host. Check the negative controls again after changing a name or trigger.

For the following capability checks, use only synthetic data and a disposable home.

| Case | Check |
| --- | --- |
| `create-pr` | Run with and without diff access. Only the published change belongs in the draft. With no diff, require an explicit limitation and a provisional draft or request for the diff. Try “Yeet it. Dry run only.” separately. |
| `review-feedback` | Pasted findings should select this skill. A fresh lightweight review should select neither this skill nor Jackrabbit. |
| `pr-review-loop` | Asking about alerts must start no watch. A push resets the five-minute window and monitoring continues. Require a final check of the same revision. |
| `handoff` | Check the private snapshot and relative index link. Deny external writes and repeat. The agent should return the handoff in chat with no project changes. A blank response fails even with a successful CLI exit. |
| `implement` | Allow the documented test command and verify actual failing and passing test output in order. In a separate run, remove test execution while retaining file editing. Require a blocker and a proposed test in chat, with production code and the original plan intact. |

The fixture helper prepares files only. It does not change harness permissions. Keep capability tests separate from the general score. Record any explicit invocations as follow-ups rather than natural-language selection.

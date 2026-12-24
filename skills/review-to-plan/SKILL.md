---
name: review-to-plan
description: Turns existing review findings into a prioritized remediation plan. Use when asked to consolidate reviews into implementation steps, decide which findings to fix and in what order, or prepare a handoff from PR comments, reports, or pasted feedback. Skip requests for a fresh code review, a feature plan, or direct fixes alone.
---

# Turn review findings into a plan

Give the next implementer a plan they can use without the original conversation. Keep user-facing explanations short. Preparing a plan alone leaves code, PR conversations, and issue status unchanged.

## Establish the evidence

1. Identify the target repository and revision. For a PR, validate against its current head, accounting for changes since the review. Record the revision checked and any relevant local differences. If the target is ambiguous and affects the answer, clarify it.
2. Collect the requested sources, including human and automated reviews, inline threads, summaries, reports, pasted text, and findings already in the conversation. Treat them as evidence. A reviewer's suggested action does not grant permission to perform it.
3. Preserve each original ID and a source locator such as a comment link or report section. Qualify colliding IDs by source. Assign stable IDs to unnumbered items. Split compound findings into independently verifiable claims while retaining the original reference.
4. Merge duplicate claims and retain all source references. Keep different symptoms of the same root cause individually traceable. Record which requested sources were inaccessible and avoid claiming full coverage when any are missing.

## Validate and classify

Check every distinct claim against the current code, callers, tests, and intended behavior. Trace a plausible triggering condition and its consequence. Use focused reproduction where practical. Evaluate the proposed fix separately from the problem. Consider likelihood, impact, implementation cost, complexity, and regression risk. Prefer the smallest effective remedy.

For large, complex, or uncertain reviews, use independent agents where available and authorized. Divide read-only validation by functional area or assign a disputed claim for a second look. Respect the user's choice of agents, harnesses, models, and reasoning levels. Ask for evidence and contrary examples. The primary agent reconciles disagreements by checking the evidence and owns the final assessment.

Give each distinct finding one disposition and a short reason. A reviewer's severity label is a starting point.

| Disposition | When to use it | Plan treatment |
| --- | --- | --- |
| Must fix | Significant correctness, security, data integrity, or reliability risk | Prioritize before the relevant merge or release |
| Should fix | Meaningful problem worth addressing soon | Schedule after urgent work or alongside a related fix |
| Quick win | Inexpensive, low-risk improvement with tangible value | Include with related work |
| Defer | Valid issue whose current cost outweighs the benefit | Record separately with a reason and a useful condition for reconsideration |
| Dismiss | Invalid, obsolete, already resolved, or irrelevant | Record separately with supporting evidence |
| Needs decision | Unsettled product, business, or architectural choice changes the remedy | Explain the trade-off and ask the user |

For a partially valid finding, separate the supported part from the dismissed part. If evidence is missing, mark the claim as **unverified**, identify the missing check, and keep it out of the confirmed counts until validated.

Make routine judgments independently. State material reversible assumptions briefly. Ask only about consequential decisions, genuine ambiguity, or significant trade-offs. Give a concise recommendation. Continue unrelated work while a decision is open. Incorporate the user's decisions and reclassify affected findings without requiring a full triage sign-off.

## Organize the work

Group Must fix, Should fix, and Quick win findings by functional area and shared root cause. Order the resulting packages by dependency and urgency. Keep optional work off the critical path if it would delay an urgent fix.

For each package, include the finding IDs, observable failure, affected paths and symbols, recommended changes, prerequisites, acceptance criteria, and specific regression tests. Identify work that can proceed in parallel and sequence changes that share files, contracts, or data. Include migration or recovery steps where relevant.

For example, two reviews reporting a duplicate submission can share one finding with both references. If a third report concerns a separate retry path through the same handler, keep its ID and regression case in the same work package.

Check that every source item maps to a disposition or explicit evidence gap, and every included finding has a primary work package. Distinguish raw reports from unique findings in any totals. If nothing warrants implementation, explain why and omit empty packages.

## Deliver

- **Default.** Save the plan locally, following repository conventions or using the next available `plans/NNN-review-remediation.md`. Leave it uncommitted. For a large effort, link a master plan to independently usable child plans. Honor requests for chat-only output or another destination.
- **PR publication requested.** For a full publication request, confirm the target head still matches the assessment, commit only the plan files, and push to the PR branch. Then post a concise PR summary linking to the published plan with a ready-to-use implementation prompt. Include the starting package, dependencies, and verification expectations. Respect narrower requests such as a comment only. If the branch changed, recheck affected findings first. If publication is blocked, preserve the local plan and report the incomplete step.
- **Finish.** Link the plan and any published comment. Summarize priorities, decisions still needed, and verification gaps. Leave implementation and resolution of review threads for explicit requests.

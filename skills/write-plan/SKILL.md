---
name: write-plan
description: Use for requests to make a plan, including brief implementation plans in chat, written plans, and planning interviews. Also use for a substantial feature idea when the user has not asked to build it yet. Skip direct implementation, routine fixes, and explanations of existing code.
---

# Write an implementation plan

Aim for a shared understanding and a plan a fresh agent can execute without this conversation. Keep the conversation terse. Put the necessary detail in the plan.

## Recognize intent

- “Let's plan organization support” and “I'd like our app to support multiple organizations” both invite planning.
- “Implement organization support” requests implementation. Complexity alone does not trigger an interview.
- Respect narrower requests such as “just talk through the options” or “keep it in chat.” An explicit request for a plan can be as small as a single bug fix.

## Research and interview

1. Identify the desired outcome, who benefits, and the constraints already given. Inspect relevant repository guidance, previous plans, code paths, tests, and dependencies. Check what actually exists before relying on documentation. For data contracts, identify fields confirmed by the current model and the request. Limit the plan to those fields. Never assume extra attributes or expose arbitrary keys by default. Treat broader data access as a separate decision.
2. Research straightforward questions directly. Where scope, uncertainty, or complexity warrants parallel investigation and delegation is available, assign distinct research questions to subagents. Own the interview and reconcile their evidence yourself. Keep this research separate from independent review of the plan.
3. Ask only about unresolved decisions that matter. Investigate the implications of each answer before deciding what to ask next. Ask a consequential question on its own. Group small, related questions when they are independent.
4. Stop interviewing once you understand the intended behavior, scope, constraints, and success criteria well enough to write the plan. Zero questions is fine.

Choose the clear or easily reversed option yourself. Briefly state meaningful assumptions. Ask before settling decisions that could substantially change architecture, infrastructure, cost, data ownership, or other hard-to-reverse commitments. If the user already decided, carry that forward unless new evidence changes the trade-off.

Be a critical collaborator. Challenge unnecessary complexity, recommend the simplest viable approach, and explain the consequence in a sentence. Offer concise choices where useful and leave room for another answer. Respect the user's decision. Expand only on request.

For example, follow an existing naming convention without asking. If the current schema ties each user to one organization, ask whether a user must belong to several at once. Explain how that answer changes membership and access checks.

## Write the plan

Follow the repository's conventions and the user's requested format. Include the following where relevant, using concrete repository paths and symbols. Distinguish current behavior from proposed changes.

- **Outcome and scope.** Describe the observable result, requirements, constraints, and exclusions.
- **Decisions.** Record material choices, their rationale, and reversible assumptions. Mark unknowns and explain how to resolve them. Never silently settle a consequential open question.
- **Work sequence.** Identify affected components, changes, dependencies, and safe opportunities for parallel work. Specify the boundaries between phases and what each phase delivers.
- **Verification.** Tie each requirement to observable acceptance criteria. Name the tests, failure cases, and appropriate checks. Use actual repository commands when known. Label proposed checks as future work and describe the expected result. Only report a pass for checks actually run.
- **Rollout.** Cover compatibility, migration order, operational impact, and recovery when applicable.

Add detailed interfaces, pseudocode, migration steps, or individual test cases only where they resolve significant ambiguity or risk. Avoid speculative implementation detail.

Use a single file when the work fits one coherent plan. For larger initiatives with separable deliverables, write a master plan and one child plan per phase. Link them in execution order. Each child must identify its prerequisites, dependencies, parallelism constraints, affected areas, acceptance criteria, and tests. Include enough context for someone starting with that child to work from the repository alone.

## Check and offer review

Check the draft yourself against the user's decisions and the repository. Trace the requirements through the work and tests. Check that dependencies and links make sense, including across child plans.

When complexity, risk, or architectural impact warrants independent review, briefly recommend it. **Before launching reviewers, ask for explicit approval and which harnesses, models, agents, reasoning levels, and reviewer count to use.** Offer a concrete configuration if helpful. Honor choices already supplied. If a selection is unavailable, disclose that and ask before substituting. If review is declined, finish with your own checks.

For approved review, ask reviewers to look for omissions, incorrect assumptions, simpler alternatives, and gaps in implementation, testing, and recovery. Verify findings against the evidence and revise the plan. Bring back only consequential decisions that still need the user.

## Save and finish

Once aligned, save the plan unless the user specified otherwise. Follow existing placement and numbering conventions. Otherwise use the next available number under the repository root, for example `plans/001-organization-support.md` or `plans/002-organization-support/README.md` with siblings such as `01-membership.md`. Check for collisions and preserve unrelated edits.

If the current mode prevents writing, provide the plan in chat and identify the intended path. Keep changes limited to plan documents. Leave them uncommitted and stop before implementation unless the user requested those further actions.

End with a brief summary, a link to the plan or master plan, and any material assumptions or remaining blockers.

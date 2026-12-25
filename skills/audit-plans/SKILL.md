---
name: audit-plans
description: Audits implementation plans against code, tests, and operational evidence. Use to check whether one or more plans were completed, find forgotten requirements, verify integration across phases, or determine what remains before release. Produces an audit report and a separate remediation plan. Skip requests solely to critique a proposed design, implement a plan, or review unrelated code.
---

# Audit implementation plans

Make it possible to trace every completion claim and proposed fix back to a requirement and evidence. Preserve the original plans. Keep the audit separate from implementation.

## Inventory the commitments

1. Use the requested revision and environment. Otherwise inspect the current checkout, recording the commit and relevant uncommitted differences. Identify any environment for which the user wants a readiness assessment. Keep local changes distinct from merged or deployed work.
2. For named plans, follow the dependencies needed to assess them. For a repository-wide audit, first inventory plans across the repository using its documentation, indexes, and conventions. Include master plans, child plans, amendments, and relevant historical decisions. Distinguish prior audit reports from actual commitments. Record exclusions and inaccessible sources.
3. Split each plan into independently checkable requirements, including acceptance criteria, rollout steps, and promises in prose. Preserve source IDs and section links, assigning stable IDs where missing. Consolidate duplicates with all references. Map prerequisites, overlapping responsibilities, and interfaces between plans.
4. Check apparent deviations against later plans, architectural decisions, Git history, PRs, and documentation. Cite the decision that retired or replaced a requirement and link to its successor. Audit the replacement. A newer file, a checked box, or different code alone does not establish intentional supersession.

Ask a short question when conflicting or incomplete evidence leaves a consequential choice about intended behavior. Give a recommendation and continue unaffected work. Keep unresolved choices visible.

Check companion `<plan-stem>.implementation.md` records for decisions, deviations, verification results, and PRs. Treat them as supporting evidence. Verify their claims against the requested revision and exclude them from the count of original plans.

## Verify the work

Group related plans by feature and dependency. When parallel work would help and delegation is available and authorized, assign independent groups to subagents. Give each the same target revision, relevant IDs, and evidence expectations. Ask them to return findings and verification results without editing plans or implementing fixes. Respect any specified agent, model, or harness preferences.

For every active requirement, inspect the relevant paths and assess each applicable dimension.

| Dimension | Evidence to seek |
| --- | --- |
| Implementation | Reachable code, callers, wiring, configuration, and data flow |
| Correctness | Behavior against acceptance criteria, including failure paths and edge cases |
| Testing | What tests actually assert, which ran, and their results |
| Documentation | Accurate user instructions, API contracts, and operator guidance where needed |
| Deployment | Evidence connecting the change to a named target, including migrations and feature flags |
| Operational readiness | Applicable health checks, monitoring, recovery procedures, and dependencies |

Use **met**, **partial**, **unmet**, **unverified**, or **not applicable** per dimension. Distinguish evidence of missing behavior from missing evidence. Record why a dimension is inapplicable when that could be unclear. Do not label an item complete while an applicable requirement remains unverified.

Run relevant tests and exercise real behavior where practical. Focus deeper checks on high-impact, ambiguous, and cross-plan paths. Record inspection, test execution, runtime observations, and deployment evidence separately. Name the commands, results, limitations, and next useful check. Distinguish tests found from tests run. Require separate evidence of deployment. Use safe test environments. Avoid live changes, deployments, and destructive checks during an audit.

The primary agent reconciles conflicting evidence and checks integration across groups. Trace a representative workflow through producers, consumers, permissions, configuration, and rollout order. For example, a new API and a matching UI can each pass their own tests while the deployed UI still calls the old endpoint. Verify the connection.

Record **inferred requirements** separately. Include only omissions necessary for correctness, security, or operational readiness of the planned behavior. Explain the concrete consequence and supporting evidence. Keep speculative improvements and unrelated review findings out of scope.

## Deliver two linked documents

Follow project conventions or use a new `plans/audits/NNN-topic/` directory with `report.md` and `remediation.md`. Choose a nonconflicting number. Save locally and leave uncommitted unless instructed otherwise. Honor narrower output requests.

1. **Audit report.** Identify the target, scope, plan inventory, and limits. Summarize what is implemented, what was verified, and what is ready for use. Include a compact requirement matrix with IDs, source references, dimension results, evidence, and gaps. Link shared evidence once. Separate superseded commitments, inferred requirements, and open decisions. Keep them distinct in any totals.
2. **Remediation plan.** Apply the following conventions so the plan stands alone. Group confirmed gaps by functional area and root cause. Prioritize Must fix, Should fix, and Quick win work by urgency and dependencies. For each package give requirement IDs, affected paths, proposed changes, prerequisites, safe parallelism, acceptance criteria, and regression checks. Include rollout and recovery steps when relevant. Document deferred or dismissed items with reasons. Separate verification tasks and unresolved decisions from confirmed fixes. If no work remains, say so briefly without inventing tasks.

Reconcile the inventory against the report and trace every gap to a package, verification task, decision, or justified deferral. Check links and avoid counting shared requirements twice. Finish with both document links, the most consequential gap or readiness conclusion, and material limits on confidence.

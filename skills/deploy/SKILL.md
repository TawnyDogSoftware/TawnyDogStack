---
name: deploy
description: Plans, guides, executes, verifies, and recovers application and infrastructure deployments. Use for provisioning an environment, shipping a release, resuming a rollout, or coordinating deployment migrations, DNS, certificates, monitoring, and rollback. Match the requested environment and level of execution. Skip unrelated code changes and general architecture questions.
---

# Deploy and verify a release

Protect service availability and data integrity. Scale the work to the requested change, from a first installation on a single host to a production rollout across services.

## Establish intent and target

- **Planning or readiness.** Inspect the current state and explain the proposed change, blockers, and recovery path. Keep the environment unchanged. A request for advice alone leaves repository files unchanged too.
- **Guided deployment.** Give the next scoped command or action, expected result, and stop condition. Verify the user's sanitized result before advancing. Use this approach for steps only the user can perform, then resume authorized work directly.
- **Execution.** Perform routine, reversible steps within the user's request. Obtain explicit approval before production cutovers, destructive migrations, significant spending, irreversible infrastructure changes, or other consequential actions. Honor approval already given for the specific action and target. If the impact changes materially, surface the change before proceeding.

Identify the environment, account, region, cluster or host, service, and intended release as applicable. Compare the actual tool context and deployment destination with the request. Resolve consequential ambiguity before making changes. Check whether a push, merge, or configuration update would itself trigger a deployment or cutover.

## Prefer infrastructure as code

Read repository instructions, runbooks, configuration, release history, and deployment workflows. Use the project's established infrastructure as code (IaC) and delivery process. Respect approval gates and the system that owns each resource.

For unmanaged infrastructure, proactively recommend a reproducible, version-controlled approach. Prefer creating or adopting an IaC definition before provisioning when in scope. Inspect the proposed changes for unintended replacements or deletions. Discuss significant tooling or ownership changes with the user. For necessary manual bootstrap or emergency interventions, record the intervention and reconcile it with IaC afterward. If reconciliation is blocked, document the exact remaining task.

## Preflight and recovery plan

Perform applicable checks before changing the environment. Report material risks and blockers concisely.

- Compare the current and desired versions, live health, configuration drift, pending changes, and in-progress operations. On resumption, verify what already took effect before repeating a step.
- Check access, permissions, required configuration, dependencies, available capacity, and applicable quotas. Confirm the requested artifact or revision and its build and test status. Verify secret availability without exposing values.
- Inspect schema and data changes, compatibility between old and new versions, migration ordering, and the effects of mixed versions during rollout. Check backup freshness, restore feasibility, and possible loss of new writes before risking data.
- Estimate changes in cost, downtime, customer impact, and affected services. Flag important unknowns. Check DNS, certificate, network, and monitoring prerequisites where relevant.
- Define the rollout sequence, observable success criteria, failure signals, safe stopping points, and recovery steps. Identify the last known working release and the conditions under which rollback would remain safe. For a first deployment, identify which new resources can safely be isolated or disabled.

If a missing safeguard makes a step unsafe, hold that step. Explain the specific risk, the recommended remedy, and the decision or access needed. Continue independent preparation where useful.

## Roll out and verify

Apply changes in dependency order using the smallest useful stages. Check that the target and planned changes still match before applying. Observe each stage before expanding traffic or advancing a dependent step. Record the revision actually running and any divergence from the plan.

Verify the outcome from the intended user's perspective as well as the operator's. Select checks appropriate to the change.

- Verify expected versions, healthy instances, readiness, service connectivity, logs, error rates, latency, and alerting against the preflight baseline.
- Check DNS resolution, TLS identity and validity, routing, and reachability from the intended network. Distinguish internal health from user-facing availability.
- Check database connectivity, migration state, and relevant queues, workers, or scheduled jobs. Exercise critical user flows with authorized test data and avoid customer-visible side effects.
- Observe the release long enough to assess the identified risks. Report the evidence and any checks that remain pending, inaccessible, or untested. A completed deployment command alone cannot establish application readiness.

## Recover from failure

Pause affected rollout steps. Inspect the actual state, preserve sanitized evidence, and prioritize restoring service. Apply straightforward, low-risk corrections when authorized. Check the outcome of an interrupted operation before retrying it.

Automatically roll back only in execution mode when the rollback is known to be safe, reversible, and within scope. Recheck whether schema changes, data written since deployment, or external side effects invalidate the recovery plan. For example, an older application may no longer read the migrated schema. Ask before any potentially destructive recovery, including a restore that could discard writes.

Verify recovery against the same health and user-facing checks. If recovery is uncertain or progress stalls, notify the user directly with the impact, actions taken, current state, and safest next step. Distinguish restored service from a successfully shipped release.

## Maintain two records

Follow repository conventions. Otherwise use `docs/deployment/runbook.md` and `docs/deployment/history.md`. Keep credentials, secrets, sensitive infrastructure details, private identifiers, and raw logs out of both documents. Use logical environment names, placeholders, and sanitized evidence. Leave documentation uncommitted unless instructed otherwise.

- **Runbook.** Keep the reusable procedure current. Include prerequisites, how to select and verify the target, rollout steps, expected results, approval points, verification, failure signals, rollback limits, and recovery instructions.
- **Deployment history.** Append a dated entry for each actual deployment attempt, including partial, failed, and rolled-back attempts. Record the time zone, environment, previous and intended versions, actual deployed versions, changes, verification results and gaps, problems, recovery actions, and outstanding work. Preserve prior entries. Identify the last confirmed checkpoint and next safe action so another agent can resume.

For planning alone, avoid recording a deployment that never happened. If repository writes are unavailable, provide sanitized documentation for the user to save. Finish with the outcome, current service state, unresolved risks, and links to the records.

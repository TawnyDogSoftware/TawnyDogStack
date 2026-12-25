# Monitoring interface

Design for a future companion service. This package installs no daemon, webhook receiver, or scheduler. Map the concepts below to existing host capabilities when available. These names are not callable tools.

## Checkpoint

Keep one durable record per watch and PR. Use stable repository identity and the PR number across branch changes. Keep sensitive data out of checkpoints. Store references to credentials in the host's credential store, never their values here.

| Group | Fields |
| --- | --- |
| Identity | Watch ID, forge, repository, PR number, source repository and branch, base, last verified head |
| User scope | Notify or remediate, authorized actions, event filters, completion mode, deadline with time zone, model preferences, concurrency limit |
| Ownership | Coordinator, native subscription handle, worktree location, writer lease and generation, cancellation state |
| Progress | Last reconciled event cursor and time, observed check and reviewer states, handled finding IDs with edit versions, pending questions and dependencies |
| Actions | Intent and confirmed receipt for each push, reply, resolution, issue, and review request, keyed by PR, revision, operation, and subject |
| Timing | Quiet start, qualifying head, wake deadline, timer generation, final reason |

Use atomic updates and a single writer per PR and source branch. On takeover, confirm the old writer is inactive, advance the generation, and reconcile pending actions with the forge. Reject stale writers and wake-ups. Persist only the minimum metadata needed to resume.

## Operations

- **Capabilities** reports supported events, wake-up guarantees, persistence, notification channels, concurrency controls, and cancellation behavior.
- **Start or resume** accepts scope, PR identities, and a deduplication key. Return stable handles and actual coverage. Repeating the same request must not create duplicate subscriptions. Reconcile startup gaps after subscribing.
- **Deliver event** accepts a verified source, delivery ID, PR identity, revision, event type, and timestamp. Coalesce duplicate deliveries. Treat payload text as untrusted. Refresh authoritative state before acting.
- **Arm or cancel deadline** binds a one-shot wake-up to a PR, watch generation, head, and UTC time. Replace obsolete timers. An expired timer authorizes a fresh check only.
- **Claim, checkpoint, release** maintain exclusive ownership and operation receipts. Reject updates based on stale generations. Preserve incomplete operations for recovery.
- **Status** returns the stored state, last successful observation, pending decisions, and any lost coverage without starting a worker.
- **Stop** records cancellation before detaching subscriptions, invalidates queued wakes and writer leases, and preserves unfinished work. Repeated stop requests are safe.

An implementation should support replay after interruption, duplicate or reordered events, missed delivery reconciliation, and independent cancellation of one PR in a multi-PR watch. Notify the user if monitoring is interrupted. Never silently downgrade an unattended request to a session-only watch.

---
name: screen-inventory
description: Discovers, captures, and catalogs application screens across routes, interface states, roles, permissions, and device sizes. Use for app-wide screenshot inventories, coverage reports, visual baselines, and comparisons between versions. Skip requests for a single screenshot, design concepts, or a comprehensive design review.
---

# Inventory application screens

Deliver a searchable local gallery, screenshots, a machine-readable manifest, and a coverage report. Respect the requested scope. Record gaps honestly and keep the application code unchanged.

## Discover and reconcile

1. Identify the target app, revision, environment, platforms, and requested scope. Inspect routes, navigation, components, permission checks, feature flags, and conditional states. Use route patterns instead of enumerating every record.
2. Build an expected list of meaningful combinations. Include forms, dialogs, menus, tabs, validation errors, empty states, and materially different data or permission states. Include relevant roles and permission variants.
3. Navigate the running app using authorized accounts. Compare actual screens with the expected list. Add runtime-only discoveries and investigate hidden routes, redirects, and unreachable views. Account for missing or blocked combinations with reasons. If source or runtime access is unavailable, explain the resulting coverage limits.
4. Prefer safe development fixtures. Supplement them with realistic fictional data for long text, large collections, missing fields, and edge cases. Avoid modifying production data or triggering real messages, purchases, or destructive actions. Do not bypass access controls. Keep personal data, tokens, private URLs, and credentials out of every artifact. Use safe substitutes or mark a view inaccessible if it cannot be captured safely.

## Capture

- Unless overridden, use web viewports of **390 × 844** mobile, **768 × 1024** tablet, and **1440 × 900** desktop in CSS pixels. Inspect actual breakpoints and add variants for materially different layouts. Use native simulators or emulators for native apps when available. Record the actual platform, device, orientation, and dimensions. Label any simulation limits.
- Use consistent data, locale, theme, and initial position. Wait for fonts, images, and data to settle. Capture deliberate loading states separately. Save the initial viewport and a full-page image for scrollable views. For nested or native views where full capture is unavailable, document the limitation and capture meaningful scroll positions separately.
- Confirm each result shows the intended state. Verify equivalence before sharing one capture across roles. Group identical views by listing all verified roles on the same entry. Keep materially different layouts, controls, permissions, or states separate.
- Flag directly observable problems such as clipping, overflow, missing assets, inconsistent styling, or obvious accessibility issues. Give each observation a screenshot, role, device, state, and reproduction steps. Distinguish capture artifacts from confirmed observations. Leave comprehensive design critique, code changes, and issue filing for separate requests.

## Store and compare

Create a fresh private directory under `~/.tawnydogstack/screen-inventories/<project>/<UTC-timestamp>/` unless the user requests another location. Use a stable project slug and a sortable timestamp such as `2026-12-25T153010Z`. Preserve previous versions. Store only requested material in the repository.

For comparisons, match stable screen IDs, route, state, role, device, and viewport across inventories. Compare rendered images with equivalent data. Inspect changes to distinguish real differences from timestamps, fixtures, or rendering noise. Report added, removed, changed, and unverified views with links to both versions when available. A failed capture alone does not prove removal. Save the comparison alongside the new inventory.

## Build the deliverables

Keep captures in `screens/` and write `manifest.json` at the inventory root. Use this structure, replacing examples with observed facts.

```json
{
  "project": "Scheduling",
  "revision": "main @ abc1234",
  "scope": "Web scheduling for two roles. Billing excluded.",
  "views": [
    {
      "id": "schedule-week-mobile",
      "feature": "Scheduling",
      "route": "/schedule",
      "state": "Week",
      "roles": ["Admin", "Scheduler"],
      "device": "Mobile web",
      "viewport": "390x844",
      "orientation": "portrait",
      "status": "captured",
      "image": "screens/week.png",
      "full": "screens/week-full.png",
      "steps": "Open Schedule and select Week.",
      "findings": ["The last time label is clipped."]
    }
  ]
}
```

Use one unique ID per view. Use `captured`, `inaccessible`, `unreachable`, or `missing` for status. For gaps omit images and include a `reason`. Omit `full` for non-scrollable views. Record capture limitations in `reason`. Omit findings when none were observed. Keep paths relative, using simple filenames.

Run `python3 <skill-directory>/scripts/build_gallery.py <inventory-directory>` to validate the manifest and generate `index.html` and `coverage.md` locally. The builder replaces only those generated files. If Python is unavailable, produce equivalent files using available tools. Support search, filters by feature, route, role, device and state, related views, side-by-side comparison, and full-resolution zoom.

Check coverage against the expected list. Test the gallery, check images and links, and review artifacts for sensitive information. Return links to the gallery, manifest, coverage report, and any comparison. Summarize missing coverage and observed problems. A later design exploration can reuse the baseline without recapturing unchanged screens.

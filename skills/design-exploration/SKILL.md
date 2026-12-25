---
name: design-exploration
description: Explores and refines competing visual designs for new or existing apps, features, components, landing pages, design systems, and brand identities. Use when users want to see redesign options, compare interactive prototypes, or try different looks and interactions. Skip requests solely to inventory screens, design software architecture, or implement an already chosen design.
---

# Explore design directions

Help the user choose by trying real alternatives. Scale the exercise to the decision. A sidebar can be compared within one representative screen. An app redesign needs enough connected screens to reveal how each approach handles the same core tasks.

## Establish the baseline

- Identify the audience, task, platform, constraints, and what the user wants to improve. Use existing context first. Ask brief questions only when an answer would materially change the options.
- For an existing product, inspect its UI, navigation, components, and design guidance. Check for a matching screen inventory in the supplied location or `~/.tawnydogstack/screen-inventories/<project>/`. Verify the manifest revision, scope, roles, and states before reusing captures. Capture missing or outdated views where practical. Distinguish an observed baseline from a reconstruction and disclose any gaps. For a new product, establish the target workflow and content.
- Compare user references, relevant products, industry conventions, and specialized resources such as Mobbin when available. Link useful sources and explain which patterns fit the task. Develop original designs. Keep private screenshots and product data local unless sharing is authorized.
- Pick a representative task and a shared set of realistic, fictional examples. Include a demanding case such as long labels, a full schedule, or a narrow screen when it will expose trade-offs.

## Keep exploration separate

Use a persistent local workspace outside the project repository for the gallery, drafts, raw screenshots, fixtures, and iteration history. Reuse a known workspace when continuing an exploration. Otherwise choose a unique project-specific directory outside disposable temporary storage. Tell the user where it is. Retain the files and earlier versions until the user asks for cleanup.

Prefer a standalone gallery. If the prototype needs real components, routing, or application behavior, use an isolated worktree outside the primary checkout when available. Keep exploration changes off the production branch. Use local state or safe fixtures for actions such as sending invitations or deleting records.

## Build alternatives

Default to three directions unless the user specifies another scope.

| Direction | Design question |
| --- | --- |
| Evolutionary | How far can the existing approach or a familiar convention go with better hierarchy and interactions? |
| Alternative | Would a different layout, navigation model, or task sequence make the work easier? |
| Experimental | Which assumption could we challenge to unlock a substantially different experience? |

Give each direction a descriptive name and a short rationale with its main trade-off. Vary structure, emphasis, and behavior beyond palette and typography. For example, compare scheduling through a calendar, a queue of unassigned visits, and a map with a route timeline. Let users schedule the same visit in each.

Make each UI direction interactive whenever feasible. Wire the controls needed to complete the comparison task, including meaningful state changes and ways to recover or go back. Label simulated behavior and unfinished areas. For branding, illustrations, or other static assets, show distinct visual concepts in realistic uses and at relevant sizes. If interactivity is impractical, state the limitation and show the best available alternative.

## Present and test the gallery

- Offer side-by-side comparisons with the existing design where available, plus a full-screen view for each prototype. On narrow screens provide a quick switch between equivalent views. Keep comparison controls separate from the design under evaluation.
- Support desktop, tablet, and mobile previews where relevant. Make the layouts respond to the actual preview width. Use consistent sample data and offer a way to reset each demo to the same starting point.
- Exercise the primary task in every direction. Check the gallery controls, navigation, keyboard access, focus, contrast, clipping, scrolling, and responsive behavior. Check relevant empty, loading, and error states. Report which interactions and sizes you actually verified.
- Give the user a working local entry point or the host's supported preview, with brief reopening instructions if needed. Avoid public hosting or network exposure unless requested. Recommend a direction and ask for focused feedback on the most consequential difference.

## Refine without losing prior work

Let the user select one direction, combine specific elements, or revisit an earlier version. Save each meaningful revision separately, record what changed, and keep earlier versions accessible for comparison. Explain any usability, accessibility, or consistency problems in requested combinations and suggest a concrete improvement. Retest the affected flows.

A preference for one element is feedback. Wait for approval of the overall direction before producing the final project documents. If approval is unclear, identify the exact revision and ask briefly.

## Hand off the approved design

Follow repository conventions. Save three linked deliverables in the project, scaled to the approved scope.

1. **Design guide.** Record the approved decisions, reusable values and rules for typography, colors, spacing, components, interactions, accessibility, and responsive behavior. Include identity and asset usage where relevant.
2. **Curated lookbook.** Show representative approved views, states, and sizes with short captions explaining what to preserve. Include only selected, sanitized visuals needed by future contributors. Use portable relative links and check that the lookbook works without the exploration workspace.
3. **Implementation plan.** Map the design to affected components, screens, assets, and shared styles. Specify dependencies, rollout order, acceptance criteria, and visual, functional, and accessibility checks. Identify the approved revision and link to the guide and lookbook.

If the project has no conventions, use `docs/design/<topic>/` for the guide and lookbook and the next available `plans/NNN-<topic>-design.md` for the plan. If there is no target repository, keep the approved materials together in the workspace and ask where to transfer them. Preserve unrelated files and keep exploratory material outside the repository.

Link the approved artifacts and retained gallery. Approval authorizes the design handoff. Begin production implementation only when explicitly requested.

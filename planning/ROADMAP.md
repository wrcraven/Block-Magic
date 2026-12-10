# Development roadmap — ordered gates

Use small testable tasks; complete one milestone before large scope expansion. Each milestone must end with a working build and honest STATUS evidence. Do not run simultaneous feature branches that edit the same domain contracts. Proposed dependency order; no estimated completion dates.

| Milestone | Deliverable | Exit gate |
|---|---|---|
| M0 Foundation | Repo/bootstrap, validated data, pure math and grid/command primitives, local persistence skeleton, WebGL2 capability check, original starter scene, input prototype | build/tests pass, scene renders on desktop and mobile emulation, exact starter fixtures validate, save/reload works; architecture decisions recorded |
| M1 Integrated repair | Actual avatar and camera, bridge quest, adaptive variants, 12-cell guided construction, free plot, NPC route, local save | end-to-end first repair on two readiness settings, same reward, wrong answer/help/reload, touch/keyboard; no placeholder bridge outcome |
| M2 First complete chapter | wheel allocation, first turn-based stabilization encounter, moss carrier, habitat, journal/finale, polish | all VERTICAL_SLICE acceptance journeys pass; first private progress panel, no duplicate rewards; actual device observations or explicit remaining gate |
| M3 First arc & learning depth | 5 chapters, more plans and functional tests, validated skill graph, graduated instruction and spaced review, parent evidence panel, curated nearby regions | narrative continuity, learning review, transfer and retention tests, usability pilot, performance budget; fix blockers before broad expansion |
| M4 Expanded adventure | additional arcs/regions in order, more tactical abilities, companions, equipment, furniture, building tools, full reviewed K–6 curriculum, local save import/export | complete content coverage audit and independent math review; protected geography; sustained usability and device benchmarks; release safety review |
| M5 Optional online | only after explicit approval: accounts, parent authorization, security and privacy, cross-device sync, permitted co-op and moderated private sharing | threat model, legal review, independent security/accessibility testing and abuse controls; core remains offline solo capable |
| M6 Long-term universe | remaining narrative arcs, creator workflows, optional media production, later extensions | canon ledger, rights clearance, production quality, no required cross-media purchase |

## M0 ordered tasks
1. Inspect repo and existing files; do not initialize over unrelated work. Select compatible stable dependency versions and document why. Create application skeleton, lockfile and named scripts in TECHNICAL_ARCHITECTURE. No backend or accounts.
2. Establish pure state/command model, seeded RNG, injectable clock, content validation and test fixtures. Implement starter skills and exact response parsing; verify graph and equations. Implement grid occupancy, permissions, coordinate transforms and blueprint validation tests.
3. Render a small original woodland scene with an actual movable avatar, stream, bridge gap and designated plot. Implement camera and input map; verify touch and keyboard controls. Implement capability check and cleanup.
4. Wire a minimal world edit command to actual mesh, collision and persistence. Save a block, reload and see it. Test invalid edit. Commit domain decisions to STATUS/DECISIONS (not git commit without approval).
5. Run quality checks, record commands and results, inspect screenshots. Stop at first milestone gate; propose M1 next.

## M1 ordered tasks
Bridge story beats and journal; adaptive question request and evidence; exact blueprint preview and placements; link completion transaction, reward, route and dialogue; basic free materials/undo; E2E journeys and mobile quality. The player can go back and forth between project and free plot. Don't build a whole chapter before one complete repair works.

## M2 ordered tasks
Water wheel source/conservation model; turn-based encounter plus recovery; companion and habitat; chapter completion and repeatable creative play; private progress view; final polish and usability. Test all eight beats and save boundaries. Use the slice contract; do not add second region early.

## Feature backlog (later)
Guided architecture catalog, original regional material palettes, advanced editing/area tools, creative template capture, gardens and services, bigger settlement plots, meaningful resident routines, companion growth/strategy, skill review/transfer, equipment and economy, original media, optional approved sharing. Full public marketplace, unrestricted excavation, unlimited world, online multiplayer, advanced physics and monetization are deliberately deferred; none is a condition of first playable release.

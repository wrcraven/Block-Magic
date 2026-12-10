# Project instructions — original woodland adventure

## Mission
Create an extraordinary browser-first 3D fantasy adventure for children K–6: mathematics is how natural magic works; adventure reveals the world's mysteries; construction is how the player leaves a lasting mark. One world, one avatar, one save, one coherent experience. Quality and durable learning outrank feature count.

## Non-negotiable rules
- Read `GAME_SPECIFICATION.md` and `planning/STATUS.md` before substantive work. Follow the relevant linked design contracts; do not load every reference on every task.
- `WORLD_BIBLE.md` is the preserved creative canon/framework. Respect its ten magic laws, characters, regions, history and eight arcs. `design/NARRATIVE.md` contains proposed additions; do not promote them to established canon without recording the decision. Never copy recognizable third-party IP, art, code, maps, dialogue, branding or building plans.
- The unified specification supersedes conflicting gameplay proposals in `reference/ORIGINAL_RPG_SPECIFICATION.md`; retain compatible requirements. If conflicts remain, document them in `planning/DECISIONS.md` rather than quietly resolving them.
- Actual 3D, not a 2D approximation. Shared world coordinates and state across roaming, guided building, free building, quests, and encounters. No independent minigame world or loading a separate village simulator.
- Academic readiness and game capability are separate. Equivalent narrative outcomes, energy and rewards at different readiness levels. No speed-based progression, penalties for needing help, grade locks, public academic data, or loss of essential progress.
- Mathematics must be mathematically necessary or meaningful in most required challenges. Never quiz for every block. Free building is genuinely free; guided community works integrate planning, math, construction and visible consequences. Basic materials are unlimited in owned build areas; quest materials and magic have explicit rules.
- Use accurate deterministic question generation and validation. Hints, diagrams and answers derive from the same data. Track independent/assisted/revealed evidence separately; never award mastery for a revealed answer.
- Child safety: no ads, tracking SDKs, paid power, randomized purchases, streak punishment, open chat, public profiles or networking in the first release. No personal data required. No graphic violence. Do not deploy or transmit data without explicit authorization.
- Mobile is first-class: responsive DOM math UI, large touch controls, no mandatory pointer lock or hover, reduced motion, keyboard equivalents, readable text. Pause tactical threats while reasoning. Test both orientations and real devices before claiming compatibility.
- Build a complete vertical slice, not dozens of placeholder systems. Follow `planning/ROADMAP.md`; do not claim features exist unless executable and tested. Prefer small coherent changes, simple libraries, explicit types, validated content, deterministic domain logic, versioned saves and atomic/idempotent rewards.

## Engineering workflow
1. Inspect current repo, git status, instructions and milestone acceptance criteria. Preserve existing work; never reset or overwrite unrelated files.
2. Identify affected requirements and write a concise implementation/test plan. For a blank repository, use the bootstrap prompt and start milestone M0.
3. Write failing tests when practical; implement the smallest end-to-end improvement. Keep domain logic independent of rendering and UI. Do not add infrastructure prematurely.
4. Run relevant tests, typecheck, lint, content validation, production build and browser smoke tests; inspect rendered gameplay at desktop and mobile sizes. Fix regressions. Report exactly what ran and what did not.
5. Update `planning/STATUS.md` with evidence, known issues, next task and decisions. Keep this file short; use `planning/DECISIONS.md` for enduring tradeoffs. Never mark a milestone done with failing required gates. Do not commit/push/deploy without user approval.

## Read on demand
| Work | Required reading |
|---|---|
| Overall mechanics | `GAME_SPECIFICATION.md` |
| Story/quest/canon | `WORLD_BIBLE.md`, `design/NARRATIVE.md`, `design/TRANSMEDIA.md` |
| Learning/question generation | `design/LEARNING_ENGINE.md`, `content/STARTER_SKILLS.json` |
| Construction/world | `design/CONSTRUCTION.md`, `design/TECHNICAL_ARCHITECTURE.md` |
| Encounter/companions/economy | `GAME_SPECIFICATION.md`, relevant original RPG sections |
| First playable chapter | `design/VERTICAL_SLICE.md`, `content/SLICE_CONTRACT.json` |
| Art/UI/mobile | `design/EXPERIENCE.md` |
| Testing/privacy/release | `design/QUALITY_AND_SAFETY.md` |
| Milestone order | `planning/ROADMAP.md`, `planning/STATUS.md` |

## Reusable workflows
Project skills: `/implement-milestone`, `/author-quest`, `/review-learning`, `/review-release` (where supported). Instructions inside each also work manually. Use strong reasoning for architecture, mathematical review and integration; do not confuse parallel activity with progress. No broad permissions, secret access, or destructive operations needed.

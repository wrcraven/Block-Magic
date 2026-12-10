---
name: implement-milestone
description: Implement the next task of the current roadmap milestone (M0, M1, M2...) as one small, tested, end-to-end increment, then update planning/STATUS.md with exact evidence. Use when asked to continue building the game, start M0, or work on a milestone task.
argument-hint: "[milestone or task, e.g. M0 task 2] (optional; defaults to the next task in planning/STATUS.md)"
---

# Implement a milestone task

Goal: one coherent, verified improvement toward the current milestone gate, not a broad sweep of placeholder systems. Target: $ARGUMENTS (if empty, use the "Next task" in `planning/STATUS.md`).

## 1. Orient (read, do not skim past)
1. `planning/STATUS.md` for current milestone, next task, known issues.
2. `planning/ROADMAP.md` for the milestone's ordered tasks and exit gate. Do not skip ahead to a later milestone or task.
3. `GAME_SPECIFICATION.md` sections relevant to the task, plus only the design contracts the task touches (use the "Read on demand" table in `CLAUDE.md`). For the first chapter, `design/VERTICAL_SLICE.md` and `content/SLICE_CONTRACT.json` are the numeric source of truth.
4. `planning/DECISIONS.md` for accepted or proposed defaults that constrain the work.
5. Inspect the repository: `git status`, existing source, scripts in `package.json`, tests. Preserve existing and unrelated work. Never reset, force or overwrite files you did not create for this task.

## 2. Plan briefly
Write a short plan before editing:
- The task and which acceptance criteria / exit-gate lines it advances.
- Files and modules you expect to touch (respect the boundaries in `design/TECHNICAL_ARCHITECTURE.md`: domain logic is plain serializable TypeScript with no rendering or browser dependency; renderer and UI consume state and send intents).
- The tests you will add first and the commands that will prove the result.
- Material risks or open decisions. If a decision conflicts with a hard constraint, the world bible or an existing decision, stop and record it in `planning/DECISIONS.md` rather than resolving it quietly.

## 3. Implement test-first, smallest end-to-end slice
- Write a failing test when practical, then the minimum code to pass it.
- Deterministic domain logic: inject RNG, clock and storage; exact integer/rational math; no `eval`, no floating equality for rational answers.
- Commands are validated and atomic; rewards and capability tokens are idempotent and single-use; no direct `awardXP`/`correct=true` path from UI.
- Saves are versioned; pending challenges and encounters resume with the same seed.
- Mobile is first-class: touch and keyboard equivalents, no hover or pointer-lock requirement, no timers on reasoning.
- No ads, analytics, tracking, network calls, accounts, external fonts/assets or runtime model calls.
- New dependencies: check current stable versions and licenses, keep the set lean, pin and commit the lockfile, and note why in `planning/DECISIONS.md`.
- Use original assets or clearly tagged prototype primitives only.

## 4. Verify for real
Run every applicable check that exists, and report each one honestly:
`npm run typecheck`, `npm run lint`, `npm run test`, `npm run validate:content`, `npm run build`, `npm run test:e2e`, and `python3 validate_package.py` for the design fixtures.
- For rendered work, open the game in a browser and inspect it at desktop size and at 390×844 and 844×390 CSS pixels. Look at the screenshots yourself; a passing test is not a visual check.
- Fix regressions you introduced. If a check cannot run (missing tool, permission, environment), say exactly which and why; never imply it passed.
- Emulation is not a real-device test. Do not claim device compatibility.

## 5. Record
Replace the current section of `planning/STATUS.md` using its update template: date, milestone/task, files delivered, commands run with results (including failures), visual observations and conditions, remaining gaps, decision IDs, next smallest verified task. Keep it short; put enduring tradeoffs in `planning/DECISIONS.md` with date and status (proposed/approved/replaced).

Never mark a milestone done while a required gate fails. Do not commit, push or deploy without the user's approval. At a milestone gate, stop and summarize: what can actually be played, what passed, what remains unverified, and the proposed next task.

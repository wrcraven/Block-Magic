---
name: review-release
description: Run the release/milestone-gate review covering product, correctness, world, transactions, experience, performance, safety and evidence, and classify blockers. Use before declaring a milestone done, before any demo or release, or when asked whether something is ready to ship.
argument-hint: "[milestone or release candidate] (optional; defaults to the current milestone in planning/STATUS.md)"
disable-model-invocation: true
---

# Release and milestone-gate review

Target: $ARGUMENTS (if empty, the current milestone in `planning/STATUS.md`). This is a review: report; do not deploy, push, or change production anything.

## 1. Gather
- `planning/STATUS.md`, `planning/DECISIONS.md`, the milestone's exit gate in `planning/ROADMAP.md`.
- `design/QUALITY_AND_SAFETY.md` (gate checklist and release review process) and, for the first chapter, the acceptance matrix in `design/VERTICAL_SLICE.md`.
- `git status` and the diff since the last reviewed point. Known bug ledger, if any.

## 2. Run the checks yourself
`npm run typecheck`, `npm run lint`, `npm run test`, `npm run validate:content`, `npm run build`, `npm run test:e2e`, `python3 validate_package.py`. Record each command and its result. A check that cannot run is an open gate, not a pass.

Play the actual journey in a browser where tools allow: fresh start, the milestone's required beats, save and reload at the boundaries listed in the acceptance matrix, and both a lower and a higher readiness setting. Take and inspect screenshots at desktop and at 390×844 and 844×390 CSS pixels. Use keyboard only once and touch emulation once. Note reduced-motion behavior.

## 3. Walk the gate checklist
For each heading in `design/QUALITY_AND_SAFETY.md` (Product, Correctness, World, Transaction, Experience, Performance, Safety, Evidence) write pass / fail / not verified with the evidence. Specifically confirm:
- The feature is really playable on screen; no mock presented as done.
- Same XP, flags and world outcome across readiness levels; no duplicated or lost rewards on retry, reload or repeated callbacks.
- Saves migrate and validate; pending challenges resume with the same seed; storage errors are surfaced.
- No outbound network requests (check the network log), no analytics, ads, accounts, chat, public profiles or personal data in logs and screenshots.
- Dependencies are locked and licenses compatible; every asset is original or licensed with metadata.
- Performance figures are measured, with device and conditions; emulator results are not device claims.

## 4. Classify and decide
**Blockers** (stop the release): incorrect math, save corruption, softlock, public child data, nonconsensual tracking, rewards unequal by academic readiness, unsafe permissions, inaccessible critical controls, a failing required gate. **Major** and **minor** follow. Give reproduction steps for each and propose a regression test.

## 5. Report
Lead with the verdict (ready / not ready, and why), then the gate table, findings by severity, what remains unverified with an owner and next action, and real-device observations or their absence. Update `planning/STATUS.md` with the review evidence only if the user asks. Never mark a milestone done with a failing gate. Never claim legal compliance, learning efficacy, accessibility completeness or device performance from specifications alone. Deployment and any network launch need explicit user approval and, for networked features, the M5 privacy and safety review.

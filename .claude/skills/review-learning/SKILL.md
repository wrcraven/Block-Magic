---
name: review-learning
description: Review math content, question generators, answer validation, hints, evidence tracking and adaptation for mathematical correctness and fairness across readiness levels. Use before merging learning-engine or quest-math changes, or when asked to audit the math.
argument-hint: "[files, skill IDs, templates or quest to review] (optional; defaults to the current diff)"
---

# Review learning and math

Scope: $ARGUMENTS (if empty, review the current uncommitted diff and the content it touches). This is a review: report findings first; change code only if asked.

## Read
`design/LEARNING_ENGINE.md` (the contract), `content/STARTER_SKILLS.json`, `content/SLICE_CONTRACT.json` when the first chapter is involved, and the relevant quest data. Check `planning/DECISIONS.md` for D04 (math calibrates energy) and D08 (deterministic mastery heuristic).

## Check
**Exactness**
- Answers are computed from one immutable parameter object; prompt words, diagram counts, units, hints, explanation and accepted answers all agree with it.
- Integer or exact rational arithmetic (normalized sign, positive denominator, bounded cross-products or BigInt). No floating equality, `eval`, or executing strings.
- Parsing: trims whitespace; rejects NaN, Infinity, exponents and ambiguous separators; decimals parse as rationals; equivalent fractions accepted unless simplest form was explicitly requested; units handled outside the input.
- Multiple choice: no equivalent duplicates; deterministic shuffle. Placement checks compare sets/counts, not pixels.
- Ranges respect the template; no zero denominators, ambiguous rounding, or negative values where the skill forbids them.

**Independent oracle**
- Run or write tests that enumerate finite operand ranges or seed thousands of items per template and compare against an independent calculation. Include boundaries, zero and negatives where valid.
- Run `python3 validate_package.py` and the project's `npm run test` / `npm run validate:content`. Report what actually ran.

**Evidence and adaptation**
- First response recorded separately from resolution. Hint before answering makes it assisted. Revealed answers never count as independent or mastery evidence. Abandoned is unknown, not wrong. Duplicate submissions de-duplicated by ID.
- Adaptation thresholds match the versioned config; no placement change after one error; reading/motor errors not conflated with math.
- Mastery candidate and review intervals follow the contract and are tested with an injected clock.

**Fairness and integration**
- Every readiness variant gives the same world outcome, energy and reward. Changing readiness mid-quest does not change blueprint or reward.
- Math is necessary to the world action (or explicitly optional fluency). Magic conserves energy.
- No timers, speed scoring, grade locks, penalties for help, or public academic data.
- Capability tokens are single-use and context-bound; there is no path to set `correct=true` or award XP directly.

**Instructional quality**
Short clear text, appropriate reading load, a concrete or visual model where useful, misconception-specific feedback, neutral tone, no blind retry loop. Grade hints are labeled as unreviewed proposals.

## Report
List findings by severity: **blocker** (incorrect math, unequal reward by readiness, mastery from revealed answers, evidence loss), **major**, **minor**. For each: file and line, the concrete failing example (inputs, expected, actual), and a suggested fix or test. State what you could not verify. Note that automated checks do not replace review by a curriculum expert.

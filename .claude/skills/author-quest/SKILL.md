---
name: author-quest
description: Author or revise a quest as validated structured data that follows the quest authoring contract, respects world-bible canon, and ties required math to a real world action. Use when designing a new quest, chapter beat, NPC errand or story challenge.
argument-hint: "[quest idea, chapter or location]"
---

# Author a quest

Quest to author: $ARGUMENTS

## 1. Read the canon and contracts
- `WORLD_BIBLE.md`: the ten magic laws, characters, regions, history and eight arcs. It is preserved canon; never edit it.
- `design/NARRATIVE.md`: emotional engine, story delivery rules, first-arc beats, eight-arc mapping and the **Quest authoring contract**. Its additions are proposed, not established canon.
- `design/TRANSMEDIA.md` for shared-canon and independence rules.
- `design/LEARNING_ENGINE.md` (cross-readiness example, integration interface) and `content/STARTER_SKILLS.json` for valid skill IDs.
- `design/CONSTRUCTION.md` if the quest builds or changes structures; `design/VERTICAL_SLICE.md` and `content/SLICE_CONTRACT.json` if it is part of the first chapter.
- `planning/DECISIONS.md` and any existing quest data so IDs, flags and locations stay consistent.

## 2. Check placement before writing
- Which arc and chapter? Do not reveal anything past that arc's reveal boundary (for example, no ancient device or principal researcher in chapter 1).
- Use role labels (beaver inventor, turtle mentor, ...) for characters without approved names. Do not invent final names, titles or permanent geography as canon.
- Write one sentence on **why the child cares**. If you cannot, redesign.

## 3. Fill every field of the contract
Stable ID; canonical location; arc/chapter; prerequisite flags; character motivation (mundane desire, private fear); 3–7 beats following familiar activity → anomaly → investigation → complication → experiment → action → consequence; observation clues including nonverbal cues, flagged known/unknown/interpretation and rumor vs evidence for the journal; math context and **variant set across readiness levels with identical world outcome, energy and reward**; required real action; optional alternative; recovery path; world consequences; NPC dialogue variants (1–3 sentences per turn, skippable, no moralizing, never ridicule the player's math); reward receipt ID; replay policy; transmedia status; tests.

## 4. Apply the math test
- If the math task can be removed without changing the world action, redesign it or label it explicitly as optional fluency.
- Magic obeys conservation and limitation: math calibrates or allocates energy from a source; it never creates energy from nothing.
- Every variant's answer must be exact and deterministic, and the hint, diagram and answer must derive from the same parameters. No grade locks, timers, speed scoring, or smaller reward for needing help.
- Required tasks never depend on outside media.

## 5. Safety and originality
Non-graphic conflict, recoverable failure, no harm to sentient creatures (regulate devices, rescue creatures), no collectible sapient residents, no personal-information prompts, no third-party IP, names, maps, dialogue or building plans.

## 6. Deliver
- Write the quest as structured data (JSON or typed definition) next to existing content, plus any schema/reference validation and tests that cover: references resolve, each variant's answer is correct, all readiness variants yield the same flags and reward, reward receipt is idempotent, reload resumes mid-quest.
- If the quest adds or changes canon, add a proposed entry to the continuity ledger and `planning/DECISIONS.md`; do not promote it to established canon without the user's approval.
- Run content validation and tests, and report exactly what ran.

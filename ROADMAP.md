# Roadmap to Stable 1.0

## Definition of Stable 1.0

An offline-first Texas All Lines Adjuster study desk with original, traceable study content; a reliable 150-question exam simulation; accessible desktop/mobile use; and a repeatable release process. It is a study aid, not an official course or a pass guarantee.

## Phase 0 — Source and release baseline

- Keep third-party outlines, commercial course files, imported flashcards, and raw exports out of Git. The repository `.gitignore` defines the default quarantine paths.
- Record every published fact with its primary public source, the review date, and the content owner/permission status.
- Retain the MIT attribution and upstream record for the flashcard engine.
- Add a release checklist: provenance review, dependency/license review, content regeneration, tests, and a clean-clone smoke test.

**Exit gate:** a clean clone works without private files; every shipped study item is original or has an explicit redistribution right.

## Phase 1 — Exam-aligned content

- Reconcile the current outline against the latest official Pearson VUE/TDI material and create a topic-by-topic coverage matrix.
- Expand the original question bank to a reviewed 150-question mock exam, preserving the official domain weighting rather than inventing subtopic weights.
- Add item-level provenance, source URL, review date, and confidence/reviewer fields; make stale items visible to editors.
- Have a Texas-licensed subject-matter reviewer validate licensing, claims-handling, and workers-compensation content.

**Exit gate:** all required outline topics have coverage, and each scored item has a current, primary-source citation and reviewer sign-off.

## Phase 2 — Product hardening

- Add deterministic unit tests for scoring, import validation, backups, scheduling, and 150-question simulation composition.
- Add browser smoke tests for the study flow, keyboard navigation, export/restore, and offline file-mode launch.
- Complete accessibility work: focus order, contrast, semantic labels, reduced motion, and responsive layouts.
- Add content-version migration notes so existing learners do not lose progress when the starter bank changes.

**Exit gate:** automated checks pass on a clean clone; supported-browser and accessibility smoke tests pass.

## Phase 3 — Beta and stabilization

- Recruit a small consented beta group and collect only voluntary, non-identifying feedback.
- Track confusion, broken links, timing realism, completion rate, and missed-topic reports; do not claim predictive pass rates.
- Triage feedback weekly, fix high-severity issues, and freeze the content/schema before release-candidate testing.
- Publish a privacy note, content disclaimer, attribution page, versioned changelog, and issue templates.

**Exit gate:** no open critical defects, release checklist complete, and beta feedback shows the core study and recovery flows are understandable.

## Stable 1.0 release

- Tag `v1.0.0` only after the previous gates pass.
- Publish the portable offline package and source build, with source/provenance policy and known limitations.
- Set a scheduled legal/content review cadence because insurance requirements and exam outlines can change.

## Immediate next milestone

Complete Phase 0, then build the official-outline coverage matrix before writing more questions. Content completeness and source traceability are the two highest-risk release constraints.

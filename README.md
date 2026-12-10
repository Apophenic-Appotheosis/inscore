# Fieldnotes - Texas All Lines Adjuster

A compact local browser study desk adapted from [Michael-Hawkins/FlashCards](https://github.com/Michael-Hawkins/FlashCards) (MIT). The original app engine supplies deck editing, spaced review, quizzes, CSV/TSV imports, and review scheduling. Texas-specific content, the guide, the visual interface, weighted practice, validated question imports, and full backups were added here. The upstream LICENSE is retained.

## Open it

Double-click **Fieldnotes.html**. No account, install, server, or internet connection is needed for the study features. Keep `downloads/` alongside it to open the included original PDF guides. External statute links need internet access.

`index.html` is the editable multi-file version. It also works by double-clicking. A local server is optional: `python -m http.server 8765 --bind 127.0.0.1`, then open `http://127.0.0.1:8765`.

Progress belongs to the browser and origin used to open the app. File mode and server mode can have separate progress. Export a backup before changing devices, browsers, or locations. The app makes no cloud requests during study and does not sync progress.

## Included

- A 17-section study guide, with 124 flashcards and 72 multiple-choice prompts.
- A 14-page PDF guide and a two-page cheat sheet in `downloads/`.
- Three flashcard decks and three domain practice tests.
- A 50-question outline mix: 20 products, 20 concepts, 10 Texas law, sampled without repeats. Timed mode uses 50 minutes; practice mode gives immediate explanations. This is a starter bank, not a full 150-item mock exam.
- Review scheduling, starred cards, category/search filters, missed-question retries, manual editing, and local progress.
- JSON question imports, CSV/TSV flashcard imports, and full library/progress backups.

## Source and scope

The study topics were aligned against an All Lines Adjuster outline effective September 1, 2026. That third-party source file is deliberately not distributed in this repository. Consult current Pearson VUE and Texas Department of Insurance materials before relying on this study aid.

The outline lists 150 scoreable questions and domain weights of 40%, 40%, and 20%. The corresponding 60/60/30 counts are calculated from those weights. It does **not** supply separate counts for homeowners, PAP, CGL, or workers compensation. CGL comparison is supplemental context; workers compensation belongs to the Texas domain here.

Some printed workers compensation references are ambiguous: the benefits range `408.081-.08` is incomplete, and `408.004` appears under Medical. The reference map preserves the source text and flags it. Do not use the source's typographical issues as substantive rules.

Questions are original educational prompts. No public Quizlet/Brainscape exports were provided or copied. Statutory deadlines and selected licensing/benefits facts were checked against Texas sources on October 28, 2026. Generic policy notes describe common form concepts and are not promises about any particular policy or form edition. This starter guide does not cover every detail of every statute in the official reference map and is not an official exam course or pass prediction.

The guide's source list links TDI, OPIC, Texas statutes, and a non-linked outline reference used only to establish topic scope; it does not imply Pearson authored the practice questions.

## Add multiple-choice questions

1. Open **Add content** and download `data/question-template.json`.
2. Give every question a stable, unique `id` and one domain: `products`, `concepts`, or `texas`.
3. Supply four distinct `options`, a zero-based `correctIndex`, and a `ruleRef`. Add an explanation, source URL, and review date when available.
4. Paste or choose the JSON file, select **Preview & validate**, then **Add to library**.

Validation is atomic: one invalid question blocks the whole file. Existing question IDs are skipped, including IDs from the starter bank. Successful imports create matching flashcards and update the domain test and the outline-mix pool. The imported material does not automatically rewrite the curated study guide. `data/question.schema.json` documents the format. A legacy category such as `Texas Statutes & Rules` can be mapped automatically; explicitly setting `domain` is preferred.

To revise a question already imported, use the library editor. To update it in a source bank, change its entry and regenerate content; an existing browser seed is intentionally not overwritten on reload.

## Add raw flashcard exports

Use **Flashcards & quizzes → Import** for CSV, TSV, or the app's JSON export. A `Front,Back,Category` header is recommended. A public deck is not automatically licensed for reuse; import material you own or have permission to use, and keep its source. The CSV Help view contains examples and downloadable templates. **Append CSV** adds to an existing deck with duplicate detection.

Raw definitions become flashcards. They do not automatically produce plausible multiple-choice distractors or verified law. Add reviewed multiple-choice questions through the JSON importer.

## Back up and restore

**Add content → Export library & progress** creates `texas-adjuster-backup.json`, preserving deck/test IDs, references, weighting, test stats, flashcard review history, reading progress, and study streak data. Import this file from the library to replace the current library with the saved state. A previous-state recovery snapshot is retained locally under `tx.previousRestore.v1` before restoration. Normal deck/test JSON exports import as additional collections.

## Extend the bundled guide and bank

`build_content.py` is the source of the content. Its `section(...)` blocks contain an introduction, references, sources, and card rows. A row uses `front | back`; an optional third field supplies three semicolon-separated distractors. That field creates a multiple-choice item with the correct answer plus those distractors. The app randomizes displayed option positions.

Run `py build_content.py` to regenerate `bank.js`, `data/study-content.json`, `data/question-bank.json`, `data/flashcards.json`, and `data/flashcards.tsv`. Regenerate PDFs with `py -m pip install -r requirements-pdf.txt` followed by `py create_pdfs.py` (requires the Windows Segoe UI/Georgia fonts). Run `node package.cjs` to refresh `Fieldnotes.html`.

The one-time browser seed deliberately leaves existing edits alone. New bundled content requires an explicit JSON import for an existing browser library. The curated guide refreshes from the bundle automatically.

## Verification

Run `node test-study.cjs`. It checks 100 weighted samples, uniqueness and domain counts, import failures, backup field preservation, local links, and DOM references. Browser checks cover guide search, card reveal/grading, the outline mix, explanations, results, and JSON preview/import. PDF pages were rendered and visually inspected.

## Files

`app.js` and `styles.css` are the adapted upstream engine; `tx-core.js` contains import/weighting validation; `tx.js` integrates the guide and content; `tx.css` styles the study desk. No build dependencies are needed to run the app. The portable HTML embeds those assets; the PDF downloads and source excerpt remain adjacent files.

## Additional study materials

The study plan and sectioned reading files are in [STUDY_PLAN.md](STUDY_PLAN.md) and [reading/](reading/). The question bank is in `data/questions.csv`; its rewriting and source checks are documented in [reports/sanitization.md](reports/sanitization.md). The vocabulary and formulas are in [INDEX.md](INDEX.md) and [CALCULATORS.md](CALCULATORS.md), with the linked HTML vocabulary index in [term-index.html](term-index.html).

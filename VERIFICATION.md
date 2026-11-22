# Verification

- Bank: 124 unique flashcards, 72 unique question IDs, 17 guide sections.
- Weighted sampler: 100 draws; every draw contained 50 unique IDs with products/concepts/Texas counts of 20/20/10.
- Browser: completed a 50-item practice session with one deliberately wrong answer. Result was 49/50 (98%), with that question in the missed review list. Observed distribution was 20/20/10.
- Browser: revealed a flashcard and graded it; review advanced and scheduled the graded card.
- Browser: guide search for 542.056 returned the relevant section and its matching rules.
- Browser: duplicate answer options were rejected before import; a valid template question imported; reimport preview skipped the existing ID.
- Browser: exported a clean library, then restored it after testing. Card counts returned to 124, reviewed cards to zero, and outline-mix score to unattempted.
- Browser: portable HTML served successfully; timed mode displayed a 50-minute clock and withheld immediate answer feedback.
- PDFs: 14-page guide and two-page cheat sheet rendered; all pages were inspected for layout, with larger checks of dense pages and the source map.
- Static checks: JavaScript syntax, unique HTML IDs, referenced controls, required local assets, import error cases, and backup field preservation passed.

The app was tested in the desktop preview at a local HTTP address. The browser tool blocks file-protocol navigation, so direct file opening was not tested through that tool. The HTML embeds its CSS, content, and scripts and uses no fetch requests for the study functions. Responsive CSS is included; a physical phone was not tested. The quiz and content checks validate functionality, not completeness as an official exam course.

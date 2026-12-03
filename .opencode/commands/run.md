---
description: Runs the first path, title to keyword check to check sheet, and stops before the designer decides
---

Run my system on this input: $ARGUMENTS

1. Check that `sources/design.png`, `sources/reference.png`, `sources/reference-link.md`, `sources/image-text.md`, and `sources/trademark-keywords.md` exist. If any is missing, stop. Tell me which one, and recommend what to do next.
2. Use the @title-writer subagent. It saves `drafts/title.md`.
3. Use the @keyword-checker subagent. It saves `drafts/keyword-check.md`.
4. Compare the `Title checked:` line in `drafts/keyword-check.md` with the title in `drafts/title.md`. If they are not the same, stop. Tell me: "The title changed after the Title Writer wrote it." Don't build the sheet.
5. If `drafts/keyword-check.md` says `Next: title-writer`, go back to step 2 once. If it still has a title match after that, stop and show me the matched words.
6. Use the @sheet-builder subagent. It saves `outputs/check-sheet.md`.
7. Stop. Tell me the check sheet is ready for the designer to fill in approve or drop. Don't fill it in, and don't copy or post anything.

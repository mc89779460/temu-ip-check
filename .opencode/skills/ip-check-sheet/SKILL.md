---
name: ip-check-sheet
description: Layout rules for the one-page IP check sheet the designer uses to approve or drop an image
---

# IP Check Sheet

Used by: sheet-builder

1. Put the reference photo and the new image side by side at the top. Use exactly `../sources/reference.png` and `../sources/design.png` as the Markdown image paths. These are relative to outputs/check-sheet.md.
2. Under them, show the title, the keyword check result, and the spec check result.
3. Put any flagged risk on its own line so it's easy to see.
4. Leave the approve or drop field blank. Never fill it in. Keep the decision on its own paragraph, separated from the risk list by a blank line.
5. If spec-check.md isn't there, write `Spec check: Missing, not run yet`. Never leave it blank or call it a pass.

Where the know-how came from: Rule 1 comes from research log #5 and standard 3: the designer decides by eye, so they need both images together. Rules 2 and 3 come from Part 5 of my Milestone 1 Final: the sheet shows any risks flagged. Rule 4 comes from research log #3 and Part 7: one bad image can freeze the whole store, so a person decides.

Template:

```markdown
# IP Check Sheet: [package label]

| Reference photo | New image |
| --- | --- |
| ![reference](../sources/reference.png) | ![new](../sources/design.png) |

**Title (Draft):** ...

**Keyword check:** Pass / matched words

**Spec check:** ...

**Flagged risks:**

- ...

**Designer decision (approve or drop):** ________
```

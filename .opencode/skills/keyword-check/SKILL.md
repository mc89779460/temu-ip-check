---
name: keyword-check
description: Steps for catching trademark words in the title and the image text before TEMU does
---

# Keyword Check

Used by: keyword-checker

1. Read the title and image-text.md. If image-text.md is missing, mark the image text Missing. Don't call it a pass.
2. Compare every word to `sources/trademark-keywords.md`.
3. Any match fails. List the word and where it was.
4. Never say if an image is "too close." Only report matches.
5. Write `drafts/keyword-check.md` in exactly this shape. Line 1 is the Next line. Line 2 is the Title checked line, copied word for word from `drafts/title.md`.

```
Next: sheet-builder
Title checked: <the title, copied exactly>
Image text checked: <the image text, or Missing>

Result: Pass (or the list of matched words and where each one was)
```

Where the know-how came from: Rules 1 to 3 come from standard 2 and research log #2. Rule 4 comes from research log #5: the designer judges "too close" by eye and there's no written rule.

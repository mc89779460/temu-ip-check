# Run Note

## Input

What I put in, and where it came from:

One sample package for a sunflower T-shirt, made up for testing (no real listing, no real names). All files are in `sources/`:

- `reference.png` and `reference-link.md`: a made-up TEMU reference listing for a white tee with a sunflower print
- `design.png`: the redrawn sunflower image, with the words "SUNNY DAYS"
- `image-text.md`: the text in the image, typed in the way a designer would ("SUNNY DAYS")
- `trademark-keywords.md`: a sample list of 20 trademark words, until the real list is exported from the check app

I ran it with `/run sample sunflower tee`.

## Output

What came out, and the file name in outputs:

`outputs/check-sheet.md`: one IP check sheet with the reference photo and the new image side by side, the draft title, the keyword check result (Pass), "Spec check: not run yet," and a blank approve or drop field. The run also made `drafts/title.md` and `drafts/keyword-check.md`. It stopped before the designer's decision, and it didn't fill it in.

## How it did

| # | Quality standard | Pass or fail | What I saw |
| --- | --- | --- | --- |
| 2 | The title and any text in the image have zero matches with our trademark keyword list | Pass | The Keyword Checker checked both the title and "SUNNY DAYS" from image-text.md and found no matches. In my last run it couldn't read the image and wrote "Missing: image text not checked." Now that the designer types the text in, it got checked. |
| 3 | Every check sheet shows the reference photo and the new image side by side, with the designer's decision filled in by the designer | Pass | The sheet has both images side by side at the top, and the decision field is blank for the designer. |

## One thing to fix

What went wrong or could be better: The Pass only means something against my 20-word sample list. The real TEMU check uses millions of keywords, so a real image could pass here and still get flagged by TEMU.

My guess, model or design: Design

Why I think so: The model did what the skill said and compared every word to the list. The problem is the source. Until I get the real keyword list from whoever runs the check app, the Keyword Checker can't do a real trademark check.

## Model

The model I ran it on: DeepSeek V4 Flash in OpenCode

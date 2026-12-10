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

## Revision Log

Milestone 3 version: b7bb576

| # | What broke | Model or design | What I changed | Result after running again |
| --- | --- | --- | --- | --- |
| 1 | The Keyword Checker could edit any file in the project. Only one line in its instructions stopped it from changing the title. If it dropped a matched word from the title, the sheet would say Pass and the designer would never know. | Design | `keyword-checker.md`: edit permission now only allows `drafts/keyword-check.md`, and it copies the title it checked on a `Title checked:` line. `run.md`: new step 4 compares that line with `drafts/title.md` and stops if they're different. | Ran test-data/normal: Pass, the title wasn't changed, and the run went all the way to the check sheet. But see row 3: the model didn't write the `Title checked:` line, so step 4 compared against the `**Title:**` line instead. |
| 2 | In Milestone 3 I called the keyword-list problem "design." But the model did what the skill said and checked every word. The real problem is the 20-word sample list, not my agents. | Neither, it's the input | No change to agents or skills. A change there wouldn't make the Pass mean more. This has to wait for the real keyword list from the check app. | Ran test-data/keyword-in-image: the title stayed clean, "SNOOPY" was flagged as an image text match, and the check sheet lists it under Flagged risks for the designer. So the check works on what's on the list. It still can't catch words that aren't on the list. |
| 3 | The Keyword Checker didn't follow the report format. In my pumpkin run and again on test-data/normal, `Next: sheet-builder` was on the last line, not line 1, and on the normal run it never wrote the `Title checked:` line I added. | Model | The instructions were clear, but the model kept writing its own layout. So I put an exact template in the keyword-check skill (step 5): line 1 is `Next:`, line 2 is `Title checked:`. | Ran test-data/keyword-in-image: better. The report now has the `Title checked:` line, copied exactly, and `Next: sheet-builder` is right under the heading instead of at the bottom. It still puts a `# Keyword Check` heading above it, so it's not literally line 1, but `/run` can find both lines. |

## Final Demo repair verification

The sections above record earlier milestone runs. The current committed `sources`, `drafts`, and `outputs` instead contain the fresh **normal** fixture, with image text **MORNING BLOOM**.

- **Permission fix:** The copied rehearsal directory lacked a Git project root. OpenCode resolved write permission patterns against the wrong root, so `drafts/keyword-check.md` did not match the checker’s allowed path. The repaired project is a Git checkout, every writer has one allowed output path, and a coordinator with no write access stops rather than producing a replacement report.
- **Normal run:** DeepSeek V4 Flash through Lumen invoked all three writers and produced both handoffs and `outputs/check-sheet.md`. `Title checked:` exactly matched `drafts/title.md`; Result was Pass; Next was sheet-builder. No coordinator report write occurred.
- **Title correction:** The first repaired run added unsupported audience/fit attributes. The title rules were tightened, and the second normal run produced `T-shirt with a flower print and the words "MORNING BLOOM"` without those invented details.
- **Missing-input test:** Removing `image-text.md` stopped the run before any subagent started. No handoff or sheet was produced.
- **Presentation fix:** The local browser viewer displays both images from the generated Markdown paths and provides a separate manual decision form. It does not run or replace an agent.

| Quality standard | Current evidence and limit |
| --- | --- |
| 1. PNG / transparency / DPI / color / size | Full standard not verified by this run; File Spec Checker is not built. |
| 2. Title and image text keyword check | Pass against the sample list only. |
| 3. Side-by-side images and designer decision | Images render; decision remains blank until the human reviews and saves it. This is not yet a fully completed standard. |
| 4. Approved packages only to Operations | Nothing was sent. Automated handoff gate remains unbuilt. |

These tests prepare the system for a new live recording. They do not make the earlier edited video satisfy the assignment's no-editing requirement.

# TEMU Listing IP Check

## Who this system is for

The designer and their supervisor. For each TEMU reference photo a designer picks, the system makes a listing package: a product title and a one-page IP check sheet that shows the new image next to the reference photo with any risks flagged. The designer uses the check sheet to approve or drop the image. Operations only gets packages marked approved.

## The team

This first build covers the first path on the system map: one redrawn image in, one check sheet out.

| Who | Type | One job |
| --- | --- | --- |
| coordinator | Agent | Route the run, verify saved handoffs, and stop on failure; never write reports |
| title-writer | Agent | Write one draft title for the redrawn image |
| keyword-checker | Agent | Compare the title and the image text to the trademark keyword list |
| sheet-builder | Agent | Build the one-page IP check sheet |
| The designer | Person | Decides approve or drop, and judges if an image is "too close" |
| Operations | Person | Decides what gets posted |

Not built yet: file-spec-checker and handoff-checker. They come after this path works.

| Skill | Used by |
| --- | --- |
| run-guard | coordinator |
| title-rules | title-writer |
| keyword-check | keyword-checker |
| ip-check-sheet | sheet-builder |

## Folders

- `design`: my system design, `milestone-2-final.md` (the older `milestone-2-draft.md` is kept for history). Read it, never change it.
- `sources`: the inputs: `reference.png`, `reference-link.md`, `design.png`, `image-text.md` (the text in the image, typed in by the designer), `trademark-keywords.md`. Right now these are made-up sample inputs for testing. Swap in real ones when they come in.
- `drafts`: handoffs between agents: `title.md`, `keyword-check.md`.
- `outputs`: the finished result: `check-sheet.md`.

## Quality standards

1. Every final image meets the warehouse spec: PNG, transparent background, 300 DPI, sRGB, 28x28 cm. (Covered later by file-spec-checker.)
2. The title and any text in the image have zero matches with the trademark keyword list.
3. Every check sheet shows the reference photo and the new image side by side, with the designer's decision filled in by the designer.
4. Nothing reaches operations without an "approved" mark. (Covered later by handoff-checker.)

## Rules every agent follows

- Read the project rules, agent definitions and skills. Use `sources` and `drafts` as task inputs; read saved `outputs` to verify the final handoff. Don't search the web or look anything up.
- If something you need isn't there, write `Missing:` and what's missing. Never guess or fill it in.
- Write only the one file your job names.
- Never decide approve or drop, and never say an image is or isn't "too close." That stays with the designer.
- Never post anything. That stays with operations.
- Use made-up names or labels, never real names.

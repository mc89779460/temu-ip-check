# Test data

Made-up inputs so you can run the system without any of my keys, accounts, or real info. Every file here is fake. No real names, emails, phone numbers, or listings.

Each folder is one full set of inputs. It stands in for the `sources` folder. To run a case, point the system at that folder instead of `sources` (or copy its files into `sources`), then run `/run`.

## Normal set: `test-data/normal`

| Test file | Stands in for | Read by | What should happen |
| --- | --- | --- | --- |
| `normal/design.png` | `sources/design.png`, the redrawn image (PNG, transparent, 300 DPI) | title-writer, keyword-checker, sheet-builder | Used for the title and shown on the check sheet |
| `normal/reference.png` | `sources/reference.png`, the TEMU reference photo | sheet-builder | Shown next to the new image on the check sheet |
| `normal/reference-link.md` | `sources/reference-link.md`, the TEMU link the designer pastes in | title-writer | Used for the title. The link is a fake example.com page |
| `normal/image-text.md` | `sources/image-text.md`, the text in the image typed by the designer | keyword-checker | "MORNING BLOOM" has no matches, so the check passes |
| `normal/trademark-keywords.md` | `sources/trademark-keywords.md`, the keyword list exported from the check app | title-writer, keyword-checker | Keyword check should say Pass, then `Next: sheet-builder` |

Expected result: runs start to finish. `outputs/check-sheet.md` has both images, a draft title, keyword check Pass, `Spec check: not run yet`, and a blank designer decision.

## Tricky cases

Each one makes a single change to the normal set.

- `missing-image-text`: `image-text.md` is removed. keyword-checker should write `Missing: image text not checked` and never call it a pass.
- `keyword-in-image`: the image text says "MORNING BLOOM WITH SNOOPY". "Snoopy" is on the keyword list, so keyword-checker should flag it as an image match and put it on the check sheet as a flagged risk.
- `missing-reference`: `reference.png` is removed. `/run` should stop at step 1 and say the reference photo is missing.

## Things that need a key or account in real life

- The trademark keyword list really comes from the check app (needs a login). `trademark-keywords.md` stands in for that export.
- The reference photo and link really come from TEMU. `reference.png` and `reference-link.md` stand in for those.
- No API keys are used anywhere in this system.

## Every file in this folder

- `README.md`
- `normal/`: `design.png`, `reference.png`, `reference-link.md`, `image-text.md`, `trademark-keywords.md`
- `missing-image-text/`: `design.png`, `reference.png`, `reference-link.md`, `trademark-keywords.md`
- `keyword-in-image/`: `design.png`, `reference.png`, `reference-link.md`, `image-text.md`, `trademark-keywords.md`
- `missing-reference/`: `design.png`, `reference-link.md`, `image-text.md`, `trademark-keywords.md`

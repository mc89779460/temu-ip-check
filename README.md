# TEMU Listing IP Check

For each TEMU reference photo a designer picks, the system makes a listing package: a product title and a one-page IP check sheet that shows the new image next to the reference photo with any risks flagged.

Operations should only receive packages marked approved by the designer. This build stops before Operations; its automated approval gate and file-spec checker are not built.

## Record a fresh demo

On this Mac, double-click `Start-Demo.command`. It creates a disposable Git checkout, loads `test-data/normal`, archives generated reports, and opens the local file viewer. Press Enter in its terminal only after finishing the slides, then enter `/run` in OpenCode. It uses the existing `lumen/deepseek-v4-flash` configuration; no credentials are included in this repository.

The viewer reads the actual files written by the agents. Its tabs show project rules, agent definitions, inputs, both handoffs, and the review sheet. Refresh after each handoff. Both images render in the browser; the designer can save an approve/drop decision and reason into the Markdown sheet.

To prepare manually from a Git checkout:

```sh
python3 scripts/demo.py prepare normal
python3 scripts/demo.py serve
```

Open the printed localhost URL. In another terminal in the same checkout, run `OPENCODE_DISABLE_MODELS_FETCH=1 opencode --model lumen/deepseek-v4-flash`, then `/run`.

`prepare` moves earlier sources and generated files into `.demo-archive/` before loading a fixture. It supports `normal`, `keyword-in-image`, `missing-image-text`, and `missing-reference`. Do not record a previously generated result as a fresh run.

## Permission boundaries

Run inside a Git checkout so OpenCode resolves project-relative file permissions correctly. Each writer may edit only its own report. The coordinator can read and delegate but cannot write or silently replace a failed report. A missing input, stale report, failed write, or changed title stops the run.

The committed output is a **test example**, with the decision intentionally blank. The launcher resets it before a live demo. A keyword Pass applies only to the supplied sample list and does not establish overall IP safety or file-spec compliance.

## Local checks

```sh
bash scripts/check-agent-files.sh
python3 -m unittest discover -s tests -v
```

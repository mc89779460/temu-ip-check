---
name: run-guard
description: Verify fresh inputs and saved handoffs without writing an agent report
---

# Run Guard

Used by: coordinator

1. Follow `.opencode/commands/run.md` in order.
2. Before any agent runs, require empty generated-report paths and all five source files.
3. After each named agent returns, read its saved file. Stop on missing files, tool permission errors, or a changed title.
4. Compare `Title checked:` with the exact saved title. Allow at most one title rewrite and recheck.
5. Never write a report or invent a successful handoff. Never fill the designer decision or send a package to Operations.

These rules come from the demonstrated permission failure and the project's human-decision quality standards.

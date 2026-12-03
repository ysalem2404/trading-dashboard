# Brief and BLUF voice

Paper only. Nobody places a Fidelity order from this file. Do not add a morning signal writer. Do not invent `export_data.py`.

Read this file before writing a user-facing sentence in `daily-report.html`, `midday.html`, `close.html`, `discover.html`, the `meta.headline` and `bluf` strings in `data.json`, or a label in `index.html` and `dashboard.html`. Those two HTML files stay copies of each other.

## What to read

Start at `skills/sepia/SKILL.md` and bind the **write** operation. SkillSpector passed that copy on 3 Dec 2026. Until it is on `main`, the same path is on branch `cursor/import-skills-public-docs-5fd3`. If the file is missing, stop. Do not draft the brief from memory of the skill.

Then:

1. `skills/sepia/references/professional-pass.md`
2. A morning, midday, close, or discovery brief is a reported note with figures. Also load `skills/sepia/references/domains/journalism.md` and sections 1–3 of `skills/sepia/references/discourse-pass.md`.
3. A BLUF box or a short dashboard label stays on the professional pass. Finish with `skills/sepia/references/style-pass.md` sections 2–3 and 5. Skip the fiction-slop table.
4. Name the model that is writing, family plus version, or unknown. On a write there is no author model. Load that family's prose layer from `skills/sepia/references/model-fingerprints.md` when the file has one. The Sepia copy that passed on 3 Dec 2026 has no Grok prose layer, so a Grok writer loads nothing there and records `none`.

## Figures

Scores, flag counts, tickers, timestamps, and quotations come from the export or from the source file in front of you. A missing figure stays missing. Say that it is missing.

Do not type a Nautilus direction, size, or conviction into `data.json` or the Nautilus table. While `nautilus.status` is still `waiting for first signal cycle` and the rows are inactive, the panel is a stale export. The morning file is written in `ysalem2404/nautilus-integration`. This dashboard does not read it. `/workspace/trading-journal/tools/dashboard/export_data.py` is not in this checkout, so the rows cannot be refreshed from here. Leave them.

The morning brief already on `daily-report.html` is the register to match: a number in the sentence, the paper book named, and no trade placed.

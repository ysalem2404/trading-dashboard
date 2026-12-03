# Skills

Copied folders only. Nothing here is installed for an agent, and nothing here places an order. Paper trading and research only. Agents do not trade through Fidelity and have no brokerage order path.

SkillSpector v2.13.8 ran on this machine with `skillspector scan <folder> --no-llm --format json --fail-on-incomplete`. The scanner program is not a file in this repository. A skill is approved only when that scan finished, coverage was complete, and the recommendation was `SAFE`. `CAUTION` and `DO_NOT_INSTALL` are not approvals.

## Sepia

De-AI writing skills from [Nanako0129/sepia](https://github.com/Nanako0129/sepia) at commit `2768ddc16dddc3ace1ea2f98b1682f6a464a9906`.

- `sepia` is the main skill. The scan was partial and the recommendation was `CAUTION` (score 48). Not approved.
- `sepia-write`, `sepia-review`, `sepia-refactor`, `sepia-recreate`, and `sepia-hemingway` each scanned complete with recommendation `SAFE` (score 0). Those five folders passed. They still tell the agent to load `../sepia/SKILL.md`, which did not pass.

License: MIT. Copyright (c) 2026 Nanako Tsai. See `licenses/sepia-MIT-LICENSE`.

## SkillSpector / skill-inspector

`skill-inspector` was copied from [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector/tree/e71ddcfc6b28bbf56d79f0cf11f8da31f1168823/skills/skill-inspector) at commit `e71ddcfc6b28bbf56d79f0cf11f8da31f1168823`, then removed. SkillSpector v2.13.8 returned `DO_NOT_INSTALL` (score 60, coverage partial). That folder does not stay.

The scanner program itself was not copied into this repository. License text for the removed skill remains at `licenses/NVIDIA-SkillSpector-LICENSE` (Apache License 2.0, Copyright 2026 NVIDIA Corporation).

## Visualization and diagram skills

- `visualization-strategy-and-critique` from [openai/plugins](https://github.com/openai/plugins) `plugins/build-web-data-visualization/skills/visualization-strategy-and-critique` at `981b02c0c44058b595f3b4180002c3ae3c806d40`. Scan complete, recommendation `SAFE` (score 0). Passed.
- `data-visualization` from [NTCoding/claude-skillz](https://github.com/NTCoding/claude-skillz) `data-visualization` at `21c61010e6081ced1eac8e45e3f788b2c4358bcf`. Scan complete, recommendation `SAFE` (score 0). Passed.
- `excalidraw-diagram` from the root of [coleam00/excalidraw-diagram-skill](https://github.com/coleam00/excalidraw-diagram-skill) at `8646fcc9f74f38539c6cdb4c969723336a96ddcd`. Scan complete, recommendation `CAUTION` (score 34). Not approved. The renderer is not a brokerage path.

`d3-visualization` from `nexu-io/open-design` was not copied. The folder is a stub that tells an agent to clone `jiannanya/snow-d3` with no pin. `frontend-design`, `canvas-design`, and `algorithmic-art` are not directories in `travisvn/awesome-claude-skills`.

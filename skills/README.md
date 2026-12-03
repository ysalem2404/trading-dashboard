# Skills

Copied folders only. Nothing here is installed for an agent, and nothing here places an order. Paper trading and research only. Agents do not trade through Fidelity and have no brokerage order path.

SkillSpector did not run. The NVIDIA scanner program is not in this repository, and `skillspector` is not installed here. A missing scanner is not a pass. Do not install these folders for an agent until a real scan is recorded.

## Sepia

De-AI writing skills from [Nanako0129/sepia](https://github.com/Nanako0129/sepia) at commit `2768ddc16dddc3ace1ea2f98b1682f6a464a9906`.

- `sepia` is the main skill.
- `sepia-write`, `sepia-review`, `sepia-refactor`, `sepia-recreate`, and `sepia-hemingway` are the other skill folders in that repo.

License: MIT. Copyright (c) 2026 Nanako Tsai. See `licenses/sepia-MIT-LICENSE`.

## SkillSpector / skill-inspector

`skill-inspector` is the skill folder from [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector/tree/e71ddcfc6b28bbf56d79f0cf11f8da31f1168823/skills/skill-inspector) at commit `e71ddcfc6b28bbf56d79f0cf11f8da31f1168823`.

The scanner program in that repository is not copied. This folder is the skill text only.

License: Apache License 2.0. Copyright 2026 NVIDIA Corporation. See `licenses/NVIDIA-SkillSpector-LICENSE`.

## Visualization and diagram skills

Copied after a text review. None of these passed SkillSpector, because the scanner did not run.

- `visualization-strategy-and-critique` from [openai/plugins](https://github.com/openai/plugins) `plugins/build-web-data-visualization/skills/visualization-strategy-and-critique` at `981b02c0c44058b595f3b4180002c3ae3c806d40`.
- `data-visualization` from [NTCoding/claude-skillz](https://github.com/NTCoding/claude-skillz) `data-visualization` at `21c61010e6081ced1eac8e45e3f788b2c4358bcf`.
- `excalidraw-diagram` from the root of [coleam00/excalidraw-diagram-skill](https://github.com/coleam00/excalidraw-diagram-skill) at `8646fcc9f74f38539c6cdb4c969723336a96ddcd`. Its renderer loads an unpinned package from `esm.sh` and can install Playwright. That is not a brokerage path. It is not approved.

`d3-visualization` from `nexu-io/open-design` was not copied. The folder is a stub that tells an agent to clone `jiannanya/snow-d3` with no pin. `frontend-design`, `canvas-design`, and `algorithmic-art` are not directories in `travisvn/awesome-claude-skills`.

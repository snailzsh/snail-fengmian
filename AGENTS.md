# AGENTS.md

This repository is an agent skill: **snail-fengmian** (all-in-one cover generator for video and editorial/social posts).

If your agent does not load skills automatically, do this whenever the user asks for a video cover, article cover, social cover, thumbnail, or 封面:

1. Read `SKILL.md` in this directory and follow it step by step.
2. Mode templates, platform ratios, and the 24 quick styles live in `references/`. The 31 on-demand editorial style atoms live in `references/editorial-styles/` (read `catalog.md` first, then only the chosen style's `META.md` and `STYLE.md`). Helper scripts live in `scripts/`. Resolve every path relative to this directory.
3. For image generation, use your own image tool if you have one; otherwise run `scripts/generate.sh` (needs the Codex CLI).
4. Before delivering, run `scripts/check.py <cover.png> <generation_ratio>` and proofread every character yourself.

Reply to the user in their language. The prompt templates are in Chinese on purpose; keep them that way unless the user requests English or bilingual output.

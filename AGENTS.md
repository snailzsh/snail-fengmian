# AGENTS.md

This repository is an agent skill: **snail-fengmian** (all-in-one cover generator for video, editorial/social posts, and photos).

If your agent does not load skills automatically, do this whenever the user asks for a video cover, article cover, photo cover, magazine cover, social cover, thumbnail, or 封面:

1. Read `SKILL.md` in this directory and follow it step by step.
2. Mode templates, platform ratios, and the 24 quick styles live in `references/`. The 31 on-demand editorial style atoms live in `references/editorial-styles/` (read `catalog.md` first, then only the chosen style's `META.md` and `STYLE.md`). The 99 numbered photo/magazine styles and 11 preview grids live in `references/photo-styles/` (read `catalog.md` first, then load only the needed `previews/*.jpg`). Helper scripts live in `scripts/`. Resolve every path relative to this directory.
3. Before calling any external image generator (your own image tool or `scripts/generate.sh` with Codex CLI), follow Section 4 of `SKILL.md`: confirm the provider, the exact authorized reference files to upload, and the estimated image count/cost with the user first. If the tool is unavailable or the user declines external upload/cost, deliver the compiled `prompt.txt` only without calling any generator.
4. Before delivering, run `scripts/check.py <cover.png> <generation_ratio>` and proofread every character yourself.

Reply to the user in their language. The prompt templates are in Chinese on purpose; keep them that way unless the user requests English or bilingual output.

<div align="center">

# snail-fengmian

**视频与图文全场景 AI 封面 Skill**  
4 种模式 · 55 种风格 · 多平台比例独立构图 · 逐字与缩略图验收

![Modes](https://img.shields.io/badge/Modes-4-111111?style=flat-square)
![Styles](https://img.shields.io/badge/Styles-55_(24_Video_%2B_31_Editorial)-0F766E?style=flat-square)
![Agent Skills](https://img.shields.io/badge/Agent_Skills-Compatible-2563EB?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-16A34A?style=flat-square)

[核心特点](#核心特点) · [风格墙](#风格墙) · [快速安装](#快速安装) · [怎么用](#怎么用) · [四种模式](#四种模式) · [来源与许可](#来源与许可)

</div>

---

**一句话**：视频封面从片子里长出来，文章封面从核心隐喻里长出来。  
一次生成字图一体的完整封面，兼容 Claude Code、Codex CLI、Gemini CLI、Cursor 等所有支持 [Agent Skills](https://agentskills.io) 或 Shell 的 AI Agent。

## 核心特点

- **双轨 55 种风格，按需加载**：24 种视频实测快选风格 + 31 套概念海报风格原子（选中哪套才读哪套，不占默认上下文）。
- **真从内容里长出来**：视频模式自动抽帧取材（真实画面 + 实体道具 + 证据卡）；文章模式只提炼标题层级与单一视觉隐喻，不把正文糊进画面。
- **全平台比例独立构图，不裁切**：视频默认 `3:4 / 4:3 / 16:9` 各自重排；公众号 `2.35:1`、X Article `5:2`、Instagram `4:5` 自动映射最接近支持比例并提前说明。
- **工程化防翻车**：内置防人物压字、视频信息流右上角留空防角标、自适应构图规则，以及 `check.py` 比例测量 + 25% 缩略图生成与逐字目视验收。

## 风格墙

### 1. 概念海报风格（31 套 · 适合公众号 / X / 小红书干货 / 纯概念视频）

统一题目「**打样到大货 / AI 落地的真正分水岭**」、`21:9`（除第 18 号 OSB 为 `3:4`），Codex 生图、无后期修改。风格目录见 [`references/editorial-styles/catalog.md`](references/editorial-styles/catalog.md)。

![概念海报风格墙](examples/editorial-wall.jpg)

<!-- editorial:start -->
<details>
<summary><b>展开查看全部 31 套概念海报高清单图</b></summary>

| **01. 巨型透视中文标题** | **02. 超大标题图文穿插** | **03. 黑红剪影** |
|---|---|---|
| <img src="examples/editorial/giant-perspective-chinese-title.jpg" width="280"> | <img src="examples/editorial/interleaved-title-editorial-poster.jpg" width="280"> | <img src="examples/editorial/black-red-silhouette.jpg" width="280"> |
| **04. 复古手撕拼贴** | **05. 彩色新构成主义巨构海报** | **06. 复古日本科幻动画** |
| <img src="examples/editorial/retro-torn-collage.jpg" width="280"> | <img src="examples/editorial/color-neo-constructivist-megastructure-poster.jpg" width="280"> | <img src="examples/editorial/retro-japanese-sci-fi-anime-cover.jpg" width="280"> |
| **07. 商业杂志头版** | **08. 咨询报告视觉** | **09. 极简视觉隐喻风** |
| <img src="examples/editorial/business-magazine-front-page.jpg" width="280"> | <img src="examples/editorial/consulting-report-visual.jpg" width="280"> | <img src="examples/editorial/minimal-visual-metaphor.jpg" width="280"> |
| **10. Anthropic Research 风格** | **11. Kimi 档案桌风格** | **12. 品牌协同连接** |
| <img src="examples/editorial/anthropic-research-style.jpg" width="280"> | <img src="examples/editorial/kimi-stlye.jpg" width="280"> | <img src="examples/editorial/brand-collaboration-connection.jpg" width="280"> |
| **13. 科研期刊概念** | **14. 复古时代错位编辑封面** | **15. 复古油墨点阵隐喻** |
| <img src="examples/editorial/research-journal-concept.jpg" width="280"> | <img src="examples/editorial/midcentury-surreal-editorial-cover.jpg" width="280"> | <img src="examples/editorial/retro-ink-dot-matrix-metaphor.jpg" width="280"> |
| **16. 立体纸雕概念海报** | **17. 纸面击凸压凹封面** | **18. OSB 工业蓝线条隐喻（3:4）** |
| <img src="examples/editorial/layered-paper-cut-concept-poster.jpg" width="280"> | <img src="examples/editorial/paper-emboss-deboss-cover.jpg" width="280"> | <img src="examples/editorial/osb-industrial-blue-line-metaphor.jpg" width="160"> |
| **19. 银色锡纸蓝字** | **20. 黑色复古现代主义封面** | **21. 黑白极简概念** |
| <img src="examples/editorial/silver-foil-blue-minimal.jpg" width="280"> | <img src="examples/editorial/black-midcentury-modernist-cover.jpg" width="280"> | <img src="examples/editorial/black-white-minimal-concept.jpg" width="280"> |
| **22. 黑白复古蚀刻版画封面** | **23. 语义转译极简** | **24. 法式极简墨线海报** |
| <img src="examples/editorial/black-white-etching-editorial-cover.jpg" width="280"> | <img src="examples/editorial/semantic-minimal-translation.jpg" width="280"> | <img src="examples/editorial/french-minimal-ink-poster.jpg" width="280"> |
| **25. 黑白灰先锋几何** | **26. 极简公共空间摄影** | **27. 复古弥散渐变** |
| <img src="examples/editorial/black-white-gray-avant-geometry.jpg" width="280"> | <img src="examples/editorial/minimal-public-space-photography.jpg" width="280"> | <img src="examples/editorial/retro-diffuse-gradient.jpg" width="280"> |
| **28. 先锋复古建筑海报** | **29. Godot 2D 像素隐喻海报** | **30. 方块世界** |
| <img src="examples/editorial/avant-retro-architecture-poster.jpg" width="280"> | <img src="examples/editorial/godot-2d-pixel-metaphor-poster.jpg" width="280"> | <img src="examples/editorial/block-world.jpg" width="280"> |
| **31. 积木世界** | | |
| <img src="examples/editorial/brick-world.jpg" width="280"> | | |

</details>
<!-- editorial:end -->

### 2. 视频快选风格（24 种 · 适合抖音 / 视频号 / 小红书 / B 站 / YouTube）

1–23 号统一题目「**原子弹＝家庭作业？**」、同一张作者照片，`3:4` 实跑无后期；24 号为 AI 教程合集示例。风格卡见 [`references/styles.md`](references/styles.md)。

![视频风格墙](examples/styles-wall.jpg)

<!-- styles:start -->
<details>
<summary><b>展开查看全部 24 种视频快选风格高清单图</b></summary>

| **1. 暗调实物（默认）** | **2. 深色渐变大字** | **3. 海报拼贴** | **4. 正面对视夹字** |
|---|---|---|---|
| <img src="examples/styles/s01.jpg" width="200"> | <img src="examples/styles/s02.jpg" width="200"> | <img src="examples/styles/s03.jpg" width="200"> | <img src="examples/styles/s04.jpg" width="200"> |
| **5. 背景大字** | **6. 大字覆盖** | **7. 霓虹撞色 Y2K** | **8. 对比卡片** |
| <img src="examples/styles/s05.jpg" width="200"> | <img src="examples/styles/s06.jpg" width="200"> | <img src="examples/styles/s07.jpg" width="200"> | <img src="examples/styles/s08.jpg" width="200"> |
| **9. 清爽科技杂志** | **10. 轻 3D 屏幕** | **11. 结构图纸** | **12. 产品主视觉** |
| <img src="examples/styles/s09.jpg" width="200"> | <img src="examples/styles/s10.jpg" width="200"> | <img src="examples/styles/s11.jpg" width="200"> | <img src="examples/styles/s12.jpg" width="200"> |
| **13. 局部出镜** | **14. 极简留白** | **15. 人物侧置留白** | **16. 多层杂志排版** |
| <img src="examples/styles/s13.jpg" width="200"> | <img src="examples/styles/s14.jpg" width="200"> | <img src="examples/styles/s15.jpg" width="200"> | <img src="examples/styles/s16.jpg" width="200"> |
| **17. 纯文字强排** | **18. 思考提问手写** | **19. 马克笔圈画** | **20. 贴纸活力** |
| <img src="examples/styles/s17.jpg" width="200"> | <img src="examples/styles/s18.jpg" width="200"> | <img src="examples/styles/s19.jpg" width="200"> | <img src="examples/styles/s20.jpg" width="200"> |
| **21. 书房知性** | **22. 户外手写竖排** | **23. 背影构图** | **24. 深蓝底黄色立体字** |
| <img src="examples/styles/s21.jpg" width="200"> | <img src="examples/styles/s22.jpg" width="200"> | <img src="examples/styles/s23.jpg" width="200"> | <img src="examples/styles/s24.jpg" width="200"> |

</details>
<!-- styles:end -->

<details>
<summary><b>展开查看无人·实物 / 无人·拼贴视频样张</b></summary>

| 无人·实物 16:9 | 无人·拼贴 16:9 |
|---|---|
| ![](examples/faceless-object_16x9.jpg) | ![](examples/faceless-collage_16x9.jpg) |

无人版换风格：对比卡片 [faceless-compare_3x4](examples/faceless-compare_3x4.jpg)、霓虹撞色 [faceless-neon_3x4](examples/faceless-neon_3x4.jpg)。

</details>

## 快速安装

**方式 1：直接发给你的 AI Agent（最省事）**

```text
请帮我安装这个封面 Skill：https://github.com/snailzsh/snail-fengmian
```

**方式 2：使用 Skill CLI 一行安装**

```bash
npx skills add snailzsh/snail-fengmian
```

<details>
<summary><b>方式 3：手动克隆并软链到各 Agent 目录</b></summary>

```bash
git clone https://github.com/snailzsh/snail-fengmian.git
ln -s "$PWD/snail-fengmian" ~/.claude/skills/snail-fengmian
```

| Agent | 放置路径 |
|---|---|
| Claude Code | `~/.claude/skills/snail-fengmian`（或项目内 `.claude/skills/`） |
| Codex CLI | `~/.codex/skills/snail-fengmian` |
| 通用目录（多 Agent 共用） | `~/.agents/skills/snail-fengmian` |
| Gemini CLI | `~/.gemini/skills/snail-fengmian`（或直接让它读 `SKILL.md`） |
| Cursor / 其他 | 放进项目目录，支持 `AGENTS.md` 的 Agent 会自动读取 |

</details>

## 怎么用

安装后直接用自然语言调用即可，不需要记参数：

```text
# 1. 给视频做三比例封面（自动抽帧取材）
用 snail-fengmian 给这条视频做封面，视频在 ./video.mp4，字幕在 ./video.srt

# 2. 给公众号 / X 文章做概念海报封面
用 snail-fengmian 给这篇文章做一张微信公众号首图，先推荐 3 个风格给我选：
（粘贴文章或大纲）

# 3. 指定风格与画幅
用 snail-fengmian 的「立体纸雕概念海报」风格，做一张 16:9 的 YouTube 封面，主题是……
```

## 四种模式

| 模式 | 适用场景 | 配套风格库 | 默认比例 |
|---|---|---|---|
| **1. 出镜·实物** | 本人讲解、复盘、口播视频 | [`references/styles.md`](references/styles.md)（24 种） | `3:4` + `4:3` + `16:9` |
| **2. 无人·拼贴** | 科普、新闻解读，素材多、要冲击力 | [`references/styles.md`](references/styles.md)（24 种） | `3:4` + `4:3` + `16:9` |
| **3. 无人·实物** | 科普、讲史，有能演出来的实体比喻 | [`references/styles.md`](references/styles.md)（24 种） | `3:4` + `4:3` + `16:9` |
| **4. 无人·概念海报** | 公众号、X、小红书无真人干货、纯概念视频 | [`references/editorial-styles/`](references/editorial-styles/catalog.md)（31 套） | 按平台单张（详见 [`platforms.md`](references/platforms.md)） |

## 依赖与目录

- **运行依赖**：Python 3 + Pillow；视频抽帧需要 `ffmpeg`。
- **生图方式**：优先使用 Agent 自带生图工具；没有的话用内置 `scripts/generate.sh` 调 [Codex CLI](https://github.com/openai/codex)（`codex login` 后即可，支持 `FENGMIAN_CODEX_MODEL`、`FENGMIAN_CODEX_EFFORT`）。
- **出镜头像**（仅模式 1 需要）：放入 `assets/avatar.png`（已加入 `.gitignore`），或通过 `FENGMIAN_AVATAR=/path/to/avatar.png` 指定。

<details>
<summary><b>展开查看完整目录结构</b></summary>

```text
SKILL.md                   主流程：定模式与风格 → 取材/抽帧 → 标题 → 编译提示词 → 出图 → 验收 → 导出
AGENTS.md                  给不自动加载 skill 的 agent
references/
  mode-oncam-object.md     模式 1：出镜·实物
  mode-faceless-collage.md 模式 2：无人·拼贴
  mode-faceless-object.md  模式 3：无人·实物
  mode-editorial-poster.md 模式 4：无人·概念海报（蓝图编译）
  styles.md                24 种视频快选风格
  building-blocks.md       姿态库、证据卡、标题处理
  platforms.md             多平台画幅与最接近比例映射表
  adaptive.md              三种自适应构图段
  editorial-styles/        31 套概念海报风格原子（catalog.md + NOTICE.md + LICENSE）
scripts/
  extract_frames.sh        全片抽帧网格 / 取单帧
  generate.sh              Codex CLI 生图（可选）
  check.py                 量任意比例、出 25% 缩略图、拼对比图
  export.py                转 JPG
examples/                  风格墙与 55 张实测样张
```

</details>

## 来源与许可

本仓库采用 **MIT License**（见 [LICENSE](LICENSE)），融合自五个 MIT 许可来源：

- [trustfuture/simon-skills](https://github.com/trustfuture/simon-skills)：MIT，Copyright (c) 2026 trustfuture
- [pyang5166/gbro-cover-design](https://github.com/pyang5166/gbro-cover-design)：MIT，Copyright (c) 2026 狗哥笔记
- [adrianpunk/Punk-Skill (`v1.0.0-mit`)](https://github.com/adrianpunk/Punk-Skill)：MIT，Copyright (c) 2026 adrianpunk（仅收录历史 MIT 标签 `v1.0.0-mit` 的 31 套封面/海报风格，不含 `v2.0.0+` 专有内容，详见 [`NOTICE.md`](references/editorial-styles/NOTICE.md)）
- 参考：[oil-oil/oil-cover](https://github.com/oil-oil/oil-cover)、[Vivixiao980/xhs-cover-skill](https://github.com/Vivixiao980/xhs-cover-skill)

示例图中的出镜人物为仓库作者本人，经本人同意公开，请勿用于其他用途；1945 年 Trinity 核试验照片属美国政府公有领域作品。

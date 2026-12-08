<div align="center">

# snail-fengmian

**视频、图文与照片全场景 AI 封面 Skill**  
5 种模式 · 154 种风格 · 多平台比例独立构图 · 局部返修与逐字验收

![Modes](https://img.shields.io/badge/Modes-5-111111?style=flat-square)
![Styles](https://img.shields.io/badge/Styles-154_(24_Video_%2B_31_Editorial_%2B_99_Photo)-0F766E?style=flat-square)
![Agent Skills](https://img.shields.io/badge/Agent_Skills-Compatible-2563EB?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-16A34A?style=flat-square)

[核心特点](#核心特点) · [风格墙](#风格墙) · [快速安装](#快速安装) · [怎么用](#怎么用) · [五种模式](#五种模式) · [来源与许可](#来源与许可)

</div>

---

**一句话**：视频封面从片子里长出来，文章封面从核心隐喻里长出来，照片封面把现成照片直接做成杂志画册。  
一次生成字图一体（或纯画册无字）的完整封面，兼容 Claude Code、Codex CLI、Gemini CLI、Cursor 等所有支持 [Agent Skills](https://agentskills.io) 或 Shell 的 AI Agent。

## 核心特点

- **三轨 154 种风格，按需加载**：24 种视频实测快选风格 + 31 套概念海报风格原子 + 99 种编号照片杂志画册图鉴（选中哪套才读哪套，不占默认上下文）。
- **内容与主体都不跑偏**：视频自动抽帧取材；文章提炼标题层级与单一视觉隐喻；照片保真人物/宠物/风景/产品特征，支持无字、细衬线与竖排等自由排版。
- **全平台比例独立构图 + 局部返修**：视频默认 `3:4 / 4:3 / 16:9` 各自重排；公众号 `2.35:1`、X Article `5:2` 自动映射 `21:9`；不满意时可基于成图参考微调局部，不必抽卡重画。
- **工程化防翻车**：内置防人物压字、视频信息流右上角留空防角标、授权根目录路径隔离，以及 `check.py` 比例测量 + 25% 缩略图逐字验收。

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

### 3. 照片·杂志画册图鉴（99 种编号 · 适合人物 / 风景 / 宠物 / 产品 / 生活照片）

每张九宫格按从左到右、从上到下对应 1–9 格编号，制作时直接上传你的照片并报编号即可（或让 AI 按照片主体推荐 3 个）。完整 99 号文字目录见 [`references/photo-styles/catalog.md`](references/photo-styles/catalog.md)。

| **01–09** | **19–27** |
|---|---|
| <img src="references/photo-styles/previews/01-09.jpg" width="380"> | <img src="references/photo-styles/previews/19-27.jpg" width="380"> |

<!-- photo:start -->
<details>
<summary><b>展开查看其余 9 张九宫格图鉴（10–18、28–99）</b></summary>

| **10–18** | **28–36** | **37–45** |
|---|---|---|
| <img src="references/photo-styles/previews/10-18.jpg" width="260"> | <img src="references/photo-styles/previews/28-36.jpg" width="260"> | <img src="references/photo-styles/previews/37-45.jpg" width="260"> |
| **46–54** | **55–63** | **64–72** |
| <img src="references/photo-styles/previews/46-54.jpg" width="260"> | <img src="references/photo-styles/previews/55-63.jpg" width="260"> | <img src="references/photo-styles/previews/64-72.jpg" width="260"> |
| **73–81** | **82–90** | **91–99** |
| <img src="references/photo-styles/previews/73-81.jpg" width="260"> | <img src="references/photo-styles/previews/82-90.jpg" width="260"> | <img src="references/photo-styles/previews/91-99.jpg" width="260"> |

</details>
<!-- photo:end -->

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

# 3. 照片变杂志画册封面（按编号或让 AI 推荐，支持无字）
用 snail-fengmian 的 7 号风格把这张海边照片做成 3:4 杂志封面，标题写「去海边走走」

# 4. 指定风格与画幅
用 snail-fengmian 的「立体纸雕概念海报」风格，做一张 16:9 的 YouTube 封面，主题是……
```

## 五种模式

| 模式 | 适用场景 | 配套风格库 | 默认比例 |
|---|---|---|---|
| **1. 出镜·实物** | 本人讲解、复盘、口播视频 | [`references/styles.md`](references/styles.md)（24 种） | `3:4` + `4:3` + `16:9` |
| **2. 无人·拼贴** | 科普、新闻解读，素材多、要冲击力 | [`references/styles.md`](references/styles.md)（24 种） | `3:4` + `4:3` + `16:9` |
| **3. 无人·实物** | 科普、讲史，有能演出来的实体比喻 | [`references/styles.md`](references/styles.md)（24 种） | `3:4` + `4:3` + `16:9` |
| **4. 无人·概念海报** | 公众号、X、小红书无真人干货、纯概念视频 | [`references/editorial-styles/`](references/editorial-styles/catalog.md)（31 套） | 按平台单张（详见 [`platforms.md`](references/platforms.md)） |
| **5. 照片·杂志画册** | 人物/风景/宠物/建筑/美食/产品照片变杂志画册 | [`references/photo-styles/`](references/photo-styles/catalog.md)（99 种编号） | 默认单张 `3:4`（可指定任意比例） |

## 依赖、安全边界与目录

- **运行依赖**：Python 3 + Pillow；视频抽帧需要 `ffmpeg`（脚本预检自包含容器魔数、锁定 `-protocol_whitelist file` 并禁用外部引用）。
- **生图方式与授权**：优先使用宿主 Agent 自带生图工具；也可通过 `scripts/generate.sh` 在 `0700` 独立临时沙箱目录（仅含本次已授权的 `prompt.txt` 与参考图）以精简环境调官方 [Codex CLI](https://github.com/openai/codex)（`codex login` 后可用，支持 `FENGMIAN_CODEX_MODEL`、`FENGMIAN_CODEX_EFFORT`）。调用外部生图前会先确认处理方、本次发送的参考素材、预计张数与消耗；工具不可用或未获授权时直接交付完整 `prompt.txt`，不执行外部调用。
- **路径隔离与日志脱敏**：全部脚本均通过 `scripts/_pathguard.py` 校验授权根目录（`FENGMIAN_WORK_ROOT` 或当前工作目录），拒绝符号链接越界与网络媒体协议，独占创建输出不覆盖已有文件；`generate.sh` 原始日志仅留在临时沙箱内（退出自动销毁），仅当脱敏与二次复检通过后才独占保存 `0600` 脱敏日志，失败时仅输出通用诊断。
- **出镜头像**（仅模式 1 需要）：对话时明确提供，或放入 `assets/avatar.png`（已加入 `.gitignore`）/ 通过 `FENGMIAN_AVATAR` 指定，发送前须经用户确认。

<details>
<summary><b>展开查看完整目录结构</b></summary>

```text
SKILL.md                   主流程：定模式与风格 → 取材/抽帧 → 标题 → 编译提示词 → 授权出图 → 验收 → 导出
AGENTS.md                  给不自动加载 skill 的 agent
references/
  mode-oncam-object.md     模式 1：出镜·实物
  mode-faceless-collage.md 模式 2：无人·拼贴
  mode-faceless-object.md  模式 3：无人·实物
  mode-editorial-poster.md 模式 4：无人·概念海报（蓝图编译）
  mode-photo-editorial.md  模式 5：照片·杂志画册（百变封面迁移）
  styles.md                24 种视频快选风格
  building-blocks.md       姿态库、证据卡、标题处理
  platforms.md             多平台画幅与最接近比例映射表
  adaptive.md              四种自适应构图段
  editorial-styles/        31 套概念海报风格原子（catalog.md + NOTICE.md + LICENSE）
  photo-styles/            99 种编号照片杂志风格（catalog.md + 11 张 JPG 图鉴 + NOTICE.md + LICENSE）
scripts/
  _pathguard.py            授权根目录校验、拒绝链接越界与网络协议、独占写与日志脱敏
  extract_frames.sh        本地视频抽帧网格 / 取单帧（独占输出）
  generate.sh              Codex CLI 生图（独占归档、脱敏日志、可选）
  check.py                 量任意比例、独占出 25% 缩略图与对比图
  export.py                独占转 JPG
examples/                  风格墙与实测样张
```

</details>

## 来源与许可

本仓库采用 **MIT License**（见 [LICENSE](LICENSE)），明确区分**改编来源**与**参考来源**：

**改编来源（直接改编了模板、规则或风格原子，均遵循 MIT 许可）**：
- [trustfuture/simon-skills](https://github.com/trustfuture/simon-skills)：MIT，Copyright (c) 2026 trustfuture（改编调查封面骨架与验收流程）
- [pyang5166/gbro-cover-design](https://github.com/pyang5166/gbro-cover-design)：MIT，Copyright (c) 2026 狗哥笔记；其上游含 `oh-my-cover-design`（Copyright (c) 2026 feitangyuan，MIT）（改编 10 种构图与三层海报拼贴）
- [adrianpunk/Punk-Skill (`v1.0.0-mit`)](https://github.com/adrianpunk/Punk-Skill)：MIT，Copyright (c) 2026 adrianpunk（仅收录历史 MIT 标签 `v1.0.0-mit`、commit `0380629c81b4cc6870722cb99fb6fe0ee416b56f` 的 31 套封面/海报风格原子与蓝图思路，不含 `v2.0.0+` 专有内容，详见 [`NOTICE.md`](references/editorial-styles/NOTICE.md)）
- [VaneAi888/vane-gpt-image-skills (`skills/versatile-cover-designer`)](https://github.com/VaneAi888/vane-gpt-image-skills)：MIT，Copyright (c) 2026 VaneAi888（收录 99 种编号照片杂志封面目录与 11 张九宫格风格图鉴，已优化压缩为 JPG 并移除自建九宫格指令，详见 [`photo-styles/NOTICE.md`](references/photo-styles/NOTICE.md)）

**参考来源（仅借鉴风格分类与版式思路，未拷贝上游代码、脚本或第三方商标图标，均遵循 MIT 许可）**：
- [oil-oil/oil-cover](https://github.com/oil-oil/oil-cover)：MIT，Copyright (c) 2026 oil 欧呦（`oil-oil`）（参考科技杂志风与证据卡思路，未引入其产品 Logo 商标资产）
- [Vivixiao980/xhs-cover-skill](https://github.com/Vivixiao980/xhs-cover-skill)：MIT，Copyright (c) 2026 Vivi（见其 `package.json` 与 `README.md`；参考小红书风格与人物姿态分类思路）

示例图中的出镜人物为仓库作者本人，经本人同意公开，请勿用于其他用途；1945 年 Trinity 核试验照片属美国政府公有领域作品。

---
name: snail-fengmian
description: All-in-one cover generator for video, editorial posts, and photos (YouTube, Bilibili, Douyin, WeChat Video/Articles, Xiaohongshu, X/Twitter). Combines 5 modes (on-camera + prop, faceless collage, faceless prop, editorial/concept poster, photo editorial/magazine), 24 video-tested quick styles + 31 on-demand editorial style atoms + 99 numbered photo cover styles, nearest-ratio platform resolution, independent multi-ratio composition, localized repair, and strict character-by-character + thumbnail QA. Works with any shell-capable agent using native image tools or the bundled Codex CLI script. 视频、图文与照片全场景封面 skill：5 种模式（出镜·实物 / 无人·拼贴 / 无人·实物 / 无人·概念海报 / 照片·杂志画册）、154 种风格（24 视频 + 31 概念海报 + 99 百变照片图鉴）、多平台比例自动映射、参考图局部返修与逐字缩略图验收。Use when the user asks for a video cover, article cover, photo cover, magazine cover, social cover, thumbnail, poster, 封面 / 视频封面 / 文章封面 / 照片变封面 / 杂志封面 / 公众号封面 / X封面 / 小红书封面 / 出镜封面 / 无人封面 / snail-fengmian.
license: MIT
---

# snail-fengmian：视频、图文与照片全场景封面

一句话：**视频封面从片子里长出来，文章封面从核心隐喻里长出来，照片封面把你的照片原汁原味做成杂志画册**。一次生成完整封面（字图一体或纯画册无字），按平台比例独立构图、不裁切，支持局部返修与逐字缩略图双重验收。

> 本文件不依赖特定 agent。凡是能跑 shell 的 agent（Claude Code、Codex、Gemini CLI、Cursor、OpenClaw 等）都能照着走。下文路径都相对于本 skill 目录（下称 `$SKILL`）。

## 总原则：自适应构图（每份提示词都要带）

模板末尾必须带入 `references/adaptive.md` 里对应的自适应段：
- `{ADAPTIVE_ONCAM}`：出镜模式（按人物姿态、服装颜色、视线方向和背景空间自适应）
- `{ADAPTIVE_FACELESS}`：无人视频模式（按视频素材主体位置、主色调、运动方向和留白自适应）
- `{ADAPTIVE_EDITORIAL}`：无人概念海报 / 文章封面模式（按隐喻结构、画幅比例、标题字数和风格材质呼吸感自适应）
- `{ADAPTIVE_PHOTO}`：照片·杂志画册模式（按用户照片主体位置、朝向、光影色调与风格格位排版气质自适应）

## 0. 先定模式、风格和平台比例

用户没说清时，先给建议再问，**未定前不写提示词、不出图**（所在项目有固定封面规则时按项目规则走；用户明确说「你定 / 自动」则直接按首推执行；若用户只要求「看百变封面图鉴 / 选编号」，只展示对应图鉴与目录，不生图）。

**模式管结构（5 种，三轨按需加载）**：

| 模式 | 适用场景 | 模板 | 配套风格库 |
|---|---|---|---|
| **1. 出镜·实物** | 本人出镜讲解、复盘、口播视频 | `references/mode-oncam-object.md` | `references/styles.md`（24 种快选） |
| **2. 无人·拼贴** | 科普、新闻解读，素材多、要信息流冲击力 | `references/mode-faceless-collage.md` | `references/styles.md`（24 种快选） |
| **3. 无人·实物** | 科普、讲史，有一个能演出来的实体比喻 | `references/mode-faceless-object.md` | `references/styles.md`（24 种快选） |
| **4. 无人·概念海报** | 公众号文章、X 推文/长文、小红书无真人干货、纯概念视频 | `references/mode-editorial-poster.md` | `references/editorial-styles/catalog.md`（31 套原子） |
| **5. 照片·杂志画册** | 人物/风景/宠物/建筑/美食/产品照片变杂志、专辑或画册封面 | `references/mode-photo-editorial.md` | `references/photo-styles/catalog.md`（99 种编号 + 11 张图鉴） |

**三轨风格库（共 154 种，始终只推 3 个给用户挑）**：
- **视频实拍 / 出镜 / 拼贴（模式 1–3）**：看 `references/styles.md` 顶部的「片型/平台 → 推荐风格」表，按片型挑 **3 个**给用户选（不指定风格时，三种模式用模板自带默认风格）。通用部件（姿态库、证据卡、标题处理）见 `references/building-blocks.md`。
- **文章 / 社媒 / 概念海报（模式 4）**：只读 `references/editorial-styles/catalog.md` 挑 **3 个**并附一句推荐理由给用户选（不要一次展开全部 31 套，也不要预读全部风格文件）。用户选定后，**只读取该风格的 `references/editorial-styles/<style-id>/META.md` 和 `STYLE.md`**。
- **照片变杂志画册（模式 5）**：只读 `references/photo-styles/catalog.md` 的场景快选表挑 **3 个编号**并按需展示对应的 `references/photo-styles/previews/<区间>.jpg`（不要一次全刷 11 张，除非用户要求看全部）。用户若已直接指定编号（如「11 号」），跳过推荐直接进入提示词编译。

**平台与比例（详见 `references/platforms.md`）**：
- **视频封面（模式 1–3）**：用户没指定平台时，默认出三张：`3:4`（小红书/竖版信息流）、`4:3`（公众号视频/B 站）、`16:9`（横屏播放器/YouTube）。
- **文章 / 概念海报 / 照片画册（模式 4–5）**：默认只出 **1 张**（模式 4 按目标平台，模式 5 未指定时默认 `3:4` 竖版）。遇到生图工具不精确支持的比例（如公众号首图 `2.35:1`、X Article `5:2`、Instagram `4:5`），**自动映射为最接近的支持比例**（如 `21:9`、`3:4`），并在出图前明确说明，不反问重选。
- **每个目标比例必须独立写提示词、重新排版，绝不拿一张去裁、拉、补边，也不拼网格或九宫格。**

## 1. 取材（按场景分流）

### A. 视频封面（模式 1–3，必须从片子里取材）
1. 读片子的台本、事实核查、发布文案，找到**一句钩子**（封面标题）和**一个比喻或物件**。
2. 抽帧看全片：`bash $SKILL/scripts/extract_frames.sh <video.mp4> <out_dir> [间隔秒=6]` 生成 `contact.jpg` 网格；挑 2–4 张关键帧，用 `bash $SKILL/scripts/extract_frames.sh <video.mp4> <out_dir> -t 30 36` 取全分辨率单帧。
3. 素材分三类，提示词里写清每张参考图是什么：
   - **主体**：最有冲击的真实画面，占画面 ≥35%；夹在物件上的照片，主体至少占整幅画面 15%，否则缩略图看不出来。
   - **证据**：截图、数据、曲线，做成卡片，不承担可读性。
   - **纹理**：代码、地图、档案，模糊铺底。
4. 真实公开素材照用，注意授权；概念道具（作业本、账本）可以 AI 造，但**不伪造真实文件、单据、证照、读数**。

### B. 文章 / 概念海报封面（模式 4，只用派生字段）
1. 从全文、大纲或想法中提炼派生字段：原标题/话题、1–2 句主题摘要、单一视觉主体、核心视觉隐喻、受众与情绪、禁用元素。
2. **禁止**把长文正文直接粘进提示词、画面小字或元数据；封面要做到「第一眼认主题，第二眼看隐喻」。
3. 语言模式默认跟用户输入一致（中文 / English / 中英双语），保留用户原词和专有名词，未经要求不擅自翻译标题。

### C. 照片·杂志画册封面（模式 5，保留主体特征）
1. 识别用户照片的主体（人物/多人/宠物/风景/建筑/美食/产品）、关键识别特征、光线与画面朝向；若未上传照片，简短请用户提供。
2. 人物保持五官神态与身份，宠物保持花纹毛色，风景保留地貌与主要空间关系，产品保留外形细节；默认保真调整色调、裁切与留白，绝不擅自换掉主体。
3. 严禁虚构用户身份、成就、杂志刊号或不存在的日期水印。

## 2. 标题规则

- **视频短钩子（模式 1–3）**：两行，每行 ≤5 个汉字（英文 ≤3 个词），主标题只出现一次；副标题或标签 ≤10 字（可用实体标签）。
- **文章 / 概念海报（模式 4）**：短标题直接作为视觉主标题；原标题较长时拆成三层——**A 层**短冲击主标题 + **B 层**完整标题含义 + **C 层**可选极简副标/标签，保证完整达意又不挤爆画面。
- **照片·杂志画册（模式 5）**：完全遵循用户指定文字与语言（支持**无字封面**、纯中文、纯英文、双语）；未指定时可配 1–4 字极短气氛刊名或留白，字体气质跟随所选图鉴编号（细衬线、竖排、手写、弧线等），不要强行套成大粗黑体。
- **事实口径**：不超出事实边界，没证实的事加问号或用「宣布 / 声称」。

## 3. 写提示词

存成 `<cover_dir>/<mode>_<ratio>/prompt.txt`（例：`faceless-object_3x4/prompt.txt`、`editorial-poster_21x9/prompt.txt`、`photo_07_3x4/prompt.txt`）。第一行统一固定为：
`只生成一次图片，保存为当前目录下的 cover.png，然后回报原始文件路径和像素尺寸。不要生成多张。`

- **模式 1–3**：套用对应模式模板；选了风格就用 `styles.md` 的「风格段」替换模板里的「视觉语言」和颜色描述；姿态、证据卡、标题处理按需从 `building-blocks.md` 拼入。
  - 出镜模式：参考图 1 是作者头像，第二行写 `必须是附带参考照片里的同一个人，不要换脸`。头像来源优先级：用户本次明确提供的图 → 环境变量 `FENGMIAN_AVATAR` → `$SKILL/assets/avatar.png`（均须位于本次授权范围内，且在发送给外部生图服务前须取得用户明确同意；若用户不同意发送头像或未提供，改走无人模式或仅交付提示词）。表情默认**轻微惊讶**（眉毛轻扬、嘴微张、眼睛不瞪大）。
- **模式 4**：读取选定风格的 `META.md` 与 `STYLE.md`，按 `references/mode-editorial-poster.md` 蓝图编译成一份自然、完整、无占位符的封面提示词。把风格锚点、构图、图文关系、材质与负向约束融为一体，不把原始 `STYLE.md` 硬拼在后面，不混搭多套风格，不在提示词里写作者名或无关品牌名。
- **模式 5**：套用 `references/mode-photo-editorial.md`，把**图 1 设为「用户照片（编辑目标）」**、**图 2 设为对应图鉴 `references/photo-styles/previews/<区间>.jpg`（风格参考）**，并精确写明参考其中的「第几行第几格（`#NN`）」；明令禁止把九宫格边框、编号或示例图里的主体带入成图。
- **局部返修（所有模式）**：用户对已有成图不满意时，直接将刚生成的 `cover.png` 作为编辑参考图交给生图工具，只改用户指出的局部并明确保留未改部分，不从零抽卡重画。
- 用户给了喜欢的参考封面时，照 `styles.md` 末尾格式提炼成新风格卡（只学配色、字体和版式逻辑，不照抄版面）。

**硬规则（踩坑沉淀，全模式遵守）**：
- **字形完整**：人物、主体、卡片不能遮挡标题关键笔画，每个字都必须完整可认（大字在人物身后的 2、4、5、6 号风格，明确写「人物头顶与标题间留明显空隙，不与任何标题字重叠」；仅「超大标题图文穿插」等风格允许克制的前后景穿插，但仍以一眼可认为底线）。
- **右上角角标留白（按平台启用）**：发抖音 / 视频号 / B 站信息流时，右上角约 22%×12% 不放物件和文字，并写明「背景自然延续，不要画任何色块、方框或占位标记」；发公众号 / X / 独立文章海报时，不强行挖空，按风格自身构图与负空间排版。
- **克制杂物**：英文长文卡只当质感；要能读的信息放大成 ≤8 字中文或数字；装饰元素 ≤5 个，避开 PPT 感、网课感、营销号味。

## 4. 出图（发送前先确认；两条路选一条，未授权则改交提示词）

**发送前必须向用户明确说明并确认**：
1. **处理方与数据去向**：
   - **A 路（宿主自带生图工具）**：由当前宿主 AI Agent 配置的图像生成服务处理（按宿主账号隐私与计费条款执行）。
   - **B 路（`scripts/generate.sh` 调官方 Codex CLI）**：脚本会创建 `0700` 独立临时沙箱目录，仅拷贝本次确认的 `prompt.txt` 与参考图并以 `env -i` 精简环境变量调用本地官方 OpenAI Codex CLI（`@openai/codex`；Codex 进程仍需读取用户 `HOME` 下其自身的登录态配置），仅将沙箱内已授权素材发往用户已登录的 OpenAI / Codex 服务端。
2. **本次允许发送的素材清单**：逐项列出本次要附带的参考图（真人头像、视频关键帧等），仅发送用户确认的素材。
3. **预计消耗**：说明本次预计生成张数（如 1 张或三比例共 3 张）与耗时（单张约 1–2 分钟），按所选宿主或 Codex 账号规则消耗对应额度/费用；新增张数或重跑需另行确认。
4. **本地保存与日志脱敏**：全部脚本通过 `scripts/_pathguard.py` 强制核验本次授权根目录（`FENGMIAN_WORK_ROOT` 或当前工作目录），拒绝链接越界和网络媒体协议，抽帧仅接受自包含本地视频容器并禁用外部文件引用，独占创建输出文件不覆盖已有文件。B 路脚本的原始日志仅留在临时沙箱内（退出自动销毁），**仅当脱敏与二次复检全部通过后**才以 `0600` 权限独占保存脱敏日志；脱敏复检不通过则自动丢弃不保存；失败时仅输出通用诊断，不回显原始日志。

**降级交付（工具不可用或未获授权时）**：若宿主无可用生图工具、本机未安装/未登录 Codex CLI，或用户未授权外发头像/参考帧、未确认费用消耗，**不调用任何生图工具或脚本**，直接把编译好的 `prompt.txt` 路径与完整正文交付给用户自行生图。

确认授权后任选一条执行：
- **A. agent 自带生图工具**（如 Codex 的 `image_gen`、Gemini 图像模型、ChatGPT 图像等）：仅把已确认的 `prompt.txt` 原文和参考图交给它，结果独占保存为任务目录里的 `cover.png`。
- **B. 用脚本**：`bash $SKILL/scripts/generate.sh <task_dir> [参考图...]`（所有路径须位于本次授权根目录内），后台调用官方 [Codex CLI](https://github.com/openai/codex)（`npm i -g @openai/codex && codex login`）。
  - 可选环境变量：`FENGMIAN_WORK_ROOT` 指定本次授权根目录（默认当前工作目录），`FENGMIAN_CODEX_MODEL` 指定模型，`FENGMIAN_CODEX_EFFORT` 指定推理强度（默认 low）。
  - 多张按顺序跑，不要并发（容易撞额度）；已有 `cover.png` 会独占归档为 `cover-vN.png`，不覆盖历史版本。

## 5. 验收（全部做完才交付）

`python3 $SKILL/scripts/check.py <cover.png> <生成比例>`（如 `3:4`、`4:3`、`16:9`、`21:9`、`9:16`、`1:1`）：量实际宽高比（允许 ≤3% 误差），生成 25% 缩略图 `cover_thumb.png`。然后：
- **逐字目视核对**标题、标签和所有文字（OCR 只能辅助）。有错字、漏字，或字被遮得认不出来，就改提示词重出。
- **看缩略图**：标题和主体 / 视觉隐喻在手机小图里一眼能认出来。
- **核对事实口径与风格忠实度**：不跑偏、不伪造、不出现多余水印或无关 Logo。
- 多张时拼对比图：`python3 $SKILL/scripts/check.py --sheet <out.jpg> <img1> <label1> <img2> <label2> …`

## 6. 交付

- 转 JPG：`python3 $SKILL/scripts/export.py <cover.png> <dest.jpg>`。建议命名 `封面_<比例>_<名字>.jpg`。
- 用当前 agent 能用的方式把文件交给用户（文件卡片、路径、附件都行）。
- 不替用户发布；封面和发布文案保持同一版本。

## 依赖

ffmpeg（视频抽帧用）、Python 3 + Pillow；走 B 路要装 Codex CLI。脚本在 macOS 和 Linux 上都能跑；Windows 用 WSL 或 Git Bash。

## 来源与许可

本仓库采用 **MIT License**（见根目录 `LICENSE`），明确区分改编来源与参考来源：

**改编来源（均遵循 MIT 许可）**：
- [trustfuture/simon-skills](https://github.com/trustfuture/simon-skills)：MIT，Copyright (c) 2026 trustfuture（改编调查封面骨架与验收流程）
- [pyang5166/gbro-cover-design](https://github.com/pyang5166/gbro-cover-design)：MIT，Copyright (c) 2026 狗哥笔记；上游含 `oh-my-cover-design`，Copyright (c) 2026 feitangyuan，MIT（改编 10 种构图与三层海报拼贴）
- [adrianpunk/Punk-Skill (`v1.0.0-mit`, commit `0380629c81b4cc6870722cb99fb6fe0ee416b56f`)](https://github.com/adrianpunk/Punk-Skill)：MIT，Copyright (c) 2026 adrianpunk（收录历史 MIT 标签的 31 套概念海报风格原子与蓝图思路，不含 `v2.0.0+` 专有内容，详见 `references/editorial-styles/NOTICE.md`）
- [VaneAi888/vane-gpt-image-skills (`skills/versatile-cover-designer`)](https://github.com/VaneAi888/vane-gpt-image-skills)：MIT，Copyright (c) 2026 VaneAi888（收录 99 种编号照片杂志封面目录与 11 张九宫格风格图鉴，详见 `references/photo-styles/NOTICE.md`）

**参考来源（仅借鉴视觉分类与设计思路，未拷贝上游代码或第三方商标资产，均遵循 MIT 许可）**：
- [oil-oil/oil-cover](https://github.com/oil-oil/oil-cover)：MIT，Copyright (c) 2026 oil 欧呦（`oil-oil`）（参考科技杂志风与证据卡思路，未引入其产品 Logo 商标资产）
- [Vivixiao980/xhs-cover-skill](https://github.com/Vivixiao980/xhs-cover-skill)：MIT，Copyright (c) 2026 Vivi（参考小红书风格与人物姿态分类思路）

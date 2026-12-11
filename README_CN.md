# Creative Agent Skills（AI 创意与影视制作技能集合）

[English](README.md) | **简体中文**

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-blue.svg)](LICENSE)
[![Agent Skills Standard](https://img.shields.io/badge/Standard-Agent%20Skills-10B981.svg)](https://agentskills.io)
[![Skills: 18](https://img.shields.io/badge/Skills-18-F43F5E.svg)](#包含的插件与技能)
[![Plugins: 3](https://img.shields.io/badge/Plugins-3-38BDF8.svg)](#包含的插件与技能)

一套面向商业创意设计、影视导演、短剧漫剧工业化生产、增长广告实验与视觉精修的开源 **Agent Skills 集合**：包含 **3 套零重叠的 Antigravity 原生插件**、**18 个经过 RED→GREEN 对比测试验证的专项技能**，以及 **3 个零第三方依赖的 Python 生产辅助脚本**。

遵循 [Agent Skills](https://agentskills.io) 开放规范，兼容 **Antigravity**、**Claude Code**、**Codex**、**Cursor**、**GitHub Copilot** 与 **OpenCode**。

---

## 快速安装

### 方式一：通过 `npx skills` 一键安装全部 18 个技能（跨平台）

```bash
# 安装全部 18 个技能（自动识别已安装的编码智能体）
npx skills add pengchengwanli2024/creative-agent-skills --skill '*'

# 指定目标客户端并全局安装 (-g)
npx skills add pengchengwanli2024/creative-agent-skills --skill '*' -a antigravity -g
npx skills add pengchengwanli2024/creative-agent-skills --skill '*' -a claude-code -g
npx skills add pengchengwanli2024/creative-agent-skills --skill '*' -a cursor -g
```

### 方式二：作为可独立开关的原生插件安装到 Antigravity

克隆仓库后将 `plugins/` 下 3 个插件目录拷贝至 `~/.gemini/config/plugins/`（全局）或 `<项目根目录>/.agents/plugins/`（工作区）：

```bash
git clone https://github.com/pengchengwanli2024/creative-agent-skills.git

mkdir -p ~/.gemini/config/plugins
cp -R creative-agent-skills/plugins/lovart \
      creative-agent-skills/plugins/tapnow \
      creative-agent-skills/plugins/libtv \
      ~/.gemini/config/plugins/
```

下一轮对话起自动生效，可在 **Customizations → Installed** 中分别管理开关。

> **关于 LibTV 远程 MCP**：`plugins/libtv/mcp_config.json` 内置了官方公开的远程 HTTP MCP 端点（`https://mcp.liblib.tv/mcp`，采用标准 OAuth 2.1 + PKCE + 动态客户端注册）。仓库不包含任何凭据或密钥，使用者通过自己的 LibTV 账号完成授权即可。

---

## 包含的插件与技能

18 个技能严格按职能划分为 **3 套互补工作室插件**，零功能重叠：

### 1. Lovart Creative Studio（`plugins/lovart` — 7 个技能）
*商业品牌视觉全案、多尺寸营销延展、电商视觉、直接微操精修与品牌风格技能蒸馏。*

| 技能 | 核心能力 |
| :--- | :--- |
| [`creative-campaign-director`](plugins/lovart/skills/creative-campaign-director/) | 跨工具创意总控、Fast/Thinking Brief 门禁、参考板使用契约、占位事实声明、防双倍扣费与静默失败 QA |
| [`lovart-brand-vi`](plugins/lovart/skills/lovart-brand-vi/) | 品牌 VI、3D 徽标材质探索、包装设计、双档样机（纯徽标极简 / 延展微排版）、配色提取与风格迁移 |
| [`lovart-campaign-and-social`](plugins/lovart/skills/lovart-campaign-and-social/) | 营销海报、多尺寸安全区延展（小红书 / YouTube `1546×423` / 淘宝 / 展架 / 直播贴片）、连续叙事社媒套图、邮件长图与应用商店素材 |
| [`lovart-ecommerce-visual`](plugins/lovart/skills/lovart-ecommerce-visual/) | 卖点转视觉策略、Amazon（合规零促销）与淘宝（可替换促销组件）分流、零文字棚拍模特与生活场景、真实非摆拍 UGC、直播素材 |
| [`lovart-video-commercial`](plugins/lovart/skills/lovart-video-commercial/) | 15s/30s 单主题品牌 TVC、种草短视频、动态海报、4–15s Logo 动效、多形态不变角色 DNA 与主影片同源抽帧网页降级 |
| [`lovart-visual-polish`](plugins/lovart/skills/lovart-visual-polish/) | 保真 AI 图片质感清洗（去塑料皮肤/灰雾/噪边）、17 项直接微操路由、发丝去背、拆层、真 4K 超分与 `SHA-256`/Alpha 校验 |
| [`lovart-skill-distiller`](plugins/lovart/skills/lovart-skill-distiller/) | 将已过审的品牌视觉、关键帧、平台资产 ID 与改稿反馈封装为可复用的本地品牌风格 Skill |

---

### 2. TapNow Creative Studio（`plugins/tapnow` — 5 个技能 + 1 个脚本）
*电影级光学与机位控制、3D 白模预演、多宫格自动切分、角色资产工坊、模块化 3 秒钩子增长实验、确定性代码视频与 DAG 安全编排。*

| 技能 | 核心能力 |
| :--- | :--- |
| [`tapnow-cinema-director`](plugins/tapnow/skills/tapnow-cinema-director/) | 四轮电影摄影机/镜头光学参数（`Arricam`/`IMAX` + `Cooke`/`Panavision`/`K-35`）、3D 白模走位预演、一镜到底精确尾帧接首帧、九宫格切分与 3D 球面打光 |
| [`tapnow-character-foundry`](plugins/tapnow/skills/tapnow-character-foundry/) | 可复用品牌代言人与角色资产包、多视图与表情/服装联系表、风格隔离主体库注册与未经授权名人肖像合规红线 |
| [`tapnow-growth-ad-lab`](plugins/tapnow/skills/tapnow-growth-ad-lab/) | 模块化 3 秒钩子 A/B 实验（锁中段只换 0–3s 钩子）、标题变体、跨国文化转创（德语扩容 20–35%、日语断句/敬语）、跨平台原生重构与反编造数据红线 |
| [`tapnow-code-video-pipeline`](plugins/tapnow/skills/tapnow-code-video-pipeline/) | 代码确定性渲染决策门禁（`Remotion` + `Three.js` + Zod 可编辑参数卡 + `invideo` 混音精修），告别 AI 扩散文字与品牌色失真 |
| [`tapnow-workflow-canvas`](plugins/tapnow/skills/tapnow-workflow-canvas/) | 双模态 DAG 节点图编排、`手动生成` 预演防烧费门禁、非线性版本分叉、子图编组转模板与六段式防幻觉技能契约 |

---

### 3. LibTV Film & Drama Studio（`plugins/libtv` — 6 个技能 + 2 个脚本 + 远程 MCP）
*短剧漫剧工业化生产、四轴连续性账本、双向剧情推演与毫秒级重拍、音画时间线防坑工程、16:9 中文导演提案与双协议开放编排。*

| 技能 | 核心能力 |
| :--- | :--- |
| [`libtv-script-to-storyboard`](plugins/libtv/skills/libtv-script-to-storyboard/) | 剧本拆解、跨场次钩子与伏笔联动预警、`script_v2` 结构化分镜表、`9/25 宫格` 漏斗选片、动机化对话反打与微表情精控 |
| [`libtv-continuity-foundry`](plugins/libtv/skills/libtv-continuity-foundry/) | 四轴连续性账本（`continuity-ledger.json`）：角色微特征 + 横版白底三视图 + `voice_id`、景 1 垫景 2 无人空景、`@Image1/@Image2` 商拍锁货与 4 轴影视定调 |
| [`libtv-plot-deduction-reshoot`](plugins/libtv/skills/libtv-plot-deduction-reshoot/) | 双向剧情推演（`5秒前` / `3秒后` / 四宫格）、毫秒级非破坏性片段重拍（样片模式低价试错）、任意时刻续写、4 轴爆款拉片与实播放优先 QA |
| [`libtv-audio-timeline-edit`](plugins/libtv/skills/libtv-audio-timeline-edit/) | 多轨 AI 音频与音色克隆、`OmniHuman 1.5` 对口型、`POP MV` 严格 30 秒无重叠不补静音分段、`decibel: -60` 强制静音防漏音、乐观锁 `revision` 与平台字幕安全区 |
| [`libtv-director-treatment`](plugins/libtv/skills/libtv-director-treatment/) | 将画布或素材文件夹整理为离线可演示的 16:9 中文导演提案 HTML（三层证据分级、对客文案与内部审计彻底隔离、诚实缺项策略） |
| [`libtv-agent-open-skills`](plugins/libtv/skills/libtv-agent-open-skills/) | 双协议开放编排（OpenAPI vs. 远程 HTTP MCP）、实时 `get_model.inputContract` 发现、`run=false` 保留参考不降级、`idempotency_key` 原键恢复与 Blender 白模转 Seedance 2.5 九步实拍链路 |

---

## 内置零依赖 Python 生产脚本

3 个本地工具均仅依赖 Python 3 标准库（配合 `ffmpeg`/`ffprobe`，或 macOS 原生 `sips` / 可选 Pillow）：

1. **[`slice_grid.py`](plugins/tapnow/skills/tapnow-cinema-director/scripts/slice_grid.py)** — 将 `2×2` / `3×3` / `4×4` / `5×5` 分镜或三视图联系表确定性切分为独立编号 PNG，支持去网格线裁边与 `SHA-256` 校验。
2. **[`storyboard_compiler.py`](plugins/libtv/skills/libtv-script-to-storyboard/scripts/storyboard_compiler.py)** — 审计剧本 JSON（镜号连续性、未绑定资产、跨场次伏笔/钩子联动完整性）并编译输出 `script_v2.json`、`grid_batches.json` 与 `director_storyboard.md`。
3. **[`extract_shots.py`](plugins/libtv/skills/libtv-plot-deduction-reshoot/scripts/extract_shots.py)** — 支持按镜头突变阈值或精确时间戳批量抽帧，以及按严格连续无重叠、不补静音规则（如 `0–30s / 30–60s / ... / 余长`）切分 48kHz 音频分段。

---

## 免责声明与开源许可

本项目为独立开源社区技能集合，提炼自现代 AI 创意画布与影视制作工作流经验，用于跨工具编码智能体协同（Kling AI、invideo、Canva、Stitch、Figma、Mobbin、Remotion 等）。本项目与 Lovart、TapNow、LiblibAI/LibTV 官方无隶属、赞助或背书关系，所涉商标归各自权利人所有。

本项目基于 [Apache License 2.0](LICENSE) 协议开源。

# DocuMind AI - Design Spec

> This document is the human-readable design narrative — rationale, audience, style, color choices, content outline. The machine-readable execution contract lives in `spec_lock.md`.

## I. Project Information

| Item | Value |
| ---- | ----- |
| **Project Name** | DocuMind AI |
| **Canvas Format** | PPT 16:9 (1280×720) |
| **Page Count** | 10 |
| **Design Style** | General Versatile (A) |
| **Target Audience** | 技术决策者、AI 开发者、产品经理、潜在投资人 |
| **Use Case** | 技术产品发布会 / 方案汇报 |
| **Created Date** | 2026-05-07 |

---

## II. Canvas Specification

| Property | Value |
| -------- | ----- |
| **Format** | PPT 16:9 |
| **Dimensions** | 1280×720 |
| **viewBox** | `0 0 1280 720` |
| **Margins** | left/right 60px, top/bottom 50px |
| **Content Area** | 1160×620 |

---

## III. Visual Theme

### Theme Style

- **Style**: General Versatile
- **Theme**: Light theme
- **Tone**: Tech, professional, modern, innovative, trustworthy

### Color Scheme

| Role | HEX | Purpose |
| ---- | --- | ------- |
| **Background** | `#FFFFFF` | Page main background |
| **Secondary bg** | `#F0F6FF` | Card background, section background |
| **Primary** | `#1565C0` | Title decorations, key sections, icons |
| **Accent** | `#00ACC1` | Data highlights, key information, links |
| **Secondary accent** | `#42A5F5` | Secondary emphasis, gradient transitions |
| **Body text** | `#263238` | Main body text |
| **Secondary text** | `#607D8B` | Captions, annotations |
| **Tertiary text** | `#90A4AE` | Supplementary info, footers |
| **Border/divider** | `#B0BEC5` | Card borders, divider lines |
| **Success** | `#2E7D32` | Positive indicators |
| **Warning** | `#E65100` | Issue markers |

### Gradient Scheme

```xml
<linearGradient id="titleGradient" x1="0%" y1="0%" x2="100%" y2="100%">
  <stop offset="0%" stop-color="#1565C0"/>
  <stop offset="100%" stop-color="#00ACC1"/>
</linearGradient>

<radialGradient id="bgDecor" cx="80%" cy="20%" r="50%">
  <stop offset="0%" stop-color="#1565C0" stop-opacity="0.08"/>
  <stop offset="100%" stop-color="#1565C0" stop-opacity="0"/>
</radialGradient>
```

---

## IV. Typography System

### Font Plan

**Typography direction**: Modern CJK sans

| Role | Chinese | English | Fallback tail |
| ---- | ------- | ------- | ------------- |
| **Title** | `"Microsoft YaHei", "PingFang SC"` | `Arial` | `sans-serif` |
| **Body** | `"Microsoft YaHei", "PingFang SC"` | `Arial` | `sans-serif` |
| **Emphasis** | — | `Georgia` | `serif` |
| **Code** | — | `Consolas, "Courier New"` | `monospace` |

**Per-role font stacks**:

- Title: `"Microsoft YaHei", "PingFang SC", Arial, sans-serif`
- Body: `"Microsoft YaHei", "PingFang SC", Arial, sans-serif`
- Emphasis: `Georgia, "Times New Roman", serif`
- Code: `Consolas, "Courier New", monospace`

### Font Size Hierarchy

**Baseline**: Body font size = 20px

| Purpose | Ratio to body | px | Weight |
| ------- | ------------- | -- | ------ |
| Cover title | 3x | 60px | Bold |
| Chapter / section opener | 2.2x | 44px | Bold |
| Page title | 1.6x | 32px | Bold |
| Subtitle | 1.3x | 26px | SemiBold |
| **Body content** | **1x** | **20px** | Regular |
| Annotation / caption | 0.75x | 15px | Regular |
| Page number / footnote | 0.55x | 11px | Regular |

---

## V. Layout Principles

### Page Structure

- **Header area**: 100px from top, contains page title with left accent bar
- **Content area**: 500px central zone (y: 120–620)
- **Footer area**: 40px bottom strip, page number + project name

### Layout Pattern Library

| Pattern | Suitable Scenarios |
| ------- | ----------------- |
| **Single column centered** | Cover, closing page |
| **Three-column cards** | Pain points, feature lists, tech stack |
| **Top-bottom split** | Architecture overview with description |
| **Asymmetric split (3:7)** | Diagram + explanation side by side |
| **Center-radiating** | Multi-agent architecture diagram |
| **Numbered vertical list** | Reasoning steps, process flow |

### Spacing Specification

**Universal**:

| Element | Value |
| ------- | ----- |
| Safe margin from canvas edge | 60px |
| Content block gap | 32px |
| Icon-text gap | 12px |

**Card-based layouts**:

| Element | Value |
| ------- | ----- |
| Card gap | 24px |
| Card padding | 24px |
| Card border radius | 12px |
| Single-row card height | 540px |
| Three-column card width | 360px each |

---

## VI. Icon Usage Specification

### Source

- **Built-in icon library**: `tabler-filled` (rounded, modern, suitable for AI/tech product tone)
- **Usage method**: SVG placeholder `<use data-icon="tabler-filled/icon-name" .../>`

### Recommended Icon List

| Purpose | Icon Path | Page |
| ------- | --------- | ---- |
| AI / Intelligence | `tabler-filled/puzzle` | P01, P03 |
| Document search | `tabler-filled/search` | P03 |
| Pain point / Warning | `tabler-filled/alert-triangle` | P04 |
| Agent / Users | `tabler-filled/users` | P05 |
| Orchestrator / System | `tabler-filled/settings` | P05 |
| Analysis / Insight | `tabler-filled/eye` | P06 |
| Verification / Security | `tabler-filled/shield-check` | P07 |
| Data / Storage | `tabler-filled/database` | P08 |
| Code / Tech | `tabler-filled/code-circle` | P08 |
| Cloud / Deploy | `tabler-filled/cloud-computing` | P08 |
| KPI / Metrics | `tabler-filled/chart-donut` | P09 |
| Success / Check | `tabler-filled/circle-check` | P09 |
| Performance / Speed | `tabler-filled/clock` | P09 |
| Document / File | `tabler-filled/book` | P03 |
| Flow / Arrow | `tabler-filled/arrow-big-right-lines` | P06 |
| Frontend / Desktop | `tabler-filled/device-desktop` | P08 |

---

## VII. Visualization Reference List

**Read-audit**:
```
Catalog read: 70 templates / 11 categories
Runners-up considered: hub_spoke (rejected: hub_spoke needs capability descriptions per spoke; agent roles table better suited for consulting_table approach), vertical_list (rejected: tailored to advantages/features list; reasoning steps need numbered_steps for sequential emphasis), process_flow (rejected: 6 reasoning steps benefit from numbered emphasis rather than plain arrow connections)
```

| Visualization Type | Reference Template | Used In |
| ------------------ | ------------------ | ------- |
| `numbered_steps` | `templates/charts/numbered_steps.svg` | P06 (长链推理6步骤) |
| `layered_architecture` | `templates/charts/layered_architecture.svg` | P05 (多Agent架构层) |
| `kpi_cards` | `templates/charts/kpi_cards.svg` | P09 (预期效果KPI) |

---

## VIII. Image Resource List

No images used in this deck. Content is driven by icons, infographics, and text-based layouts.

---

## IX. Content Outline

### Part 1: Opening

#### P01 - Cover

- **Layout**: Single column centered + top accent bar
- **Title**: DocuMind AI
- **Subtitle**: 基于多Agent协作与长链推理的智能文档理解平台
- **Info**: 2026.05

#### P02 - Agenda

- **Layout**: Vertical list with large numbers
- **Title**: 议程
- **Content**:
  1. 项目背景
  2. 核心痛点
  3. 核心逻辑流 — 多Agent协作 + 长链推理
  4. 技术选型
  5. 预期效果

### Part 2: Context & Problem

#### P03 - Project Overview

- **Layout**: Left-right asymmetric (4:6), text left + concept right
- **Title**: 项目简介
- **Content**:
  - DocuMind AI 是什么
  - 基于 RAG + 多Agent协作 + 长链推理
  - 实现"检索→分析→验证→生成"完整链路
  - 解决文档问答三大痛点

#### P04 - Core Pain Points

- **Layout**: Three-column cards
- **Title**: 核心痛点
- **Content**:
  - Card 1: 检索精度低 — 传统关键词搜索无法理解语义，长文档信息碎片化
  - Card 2: 大模型幻觉 — LLM编造事实，缺乏引用来源，答案不可信
  - Card 3: 复杂推理缺失 — 多跳问题无法一步到位，缺乏逐步验证

### Part 3: Core Logic Flow

#### P05 - Multi-Agent Architecture Overview

- **Layout**: Hub-spoke radial + bottom description
- **Title**: 整体架构：6 Agent 协作体系
- **Visualization**: `layered_architecture`
- **Content**:
  - Orchestrator — 总调度，任务分解与分配
  - Retriever — 多策略检索（向量+关键词+知识图谱）
  - Analyzer — 6步长链推理，提取证据链
  - Verifier — 交叉验证事实，检测矛盾
  - Synthesizer — 综合生成带引用答案
  - Critic — 自我批判，触发迭代改进

#### P06 - Long-Chain Reasoning (6 Steps)

- **Layout**: Top-bottom: title + numbered steps horizontal
- **Title**: 长链推理：6步推理链
- **Visualization**: `numbered_steps`
- **Content**:
  - Step 1: Query Parsing — 复杂问题分解为子问题
  - Step 2: Multi-Stage Retrieval — 向量+BM25+Cross-encoder
  - Step 3: Chunk Reranking — 语义相似度重排序
  - Step 4: Evidence Extraction — 构建证据链，标注逻辑关系
  - Step 5: Fact Verification — 交叉验证，标记矛盾
  - Step 6: Synthesis — 生成带引用的最终答案

#### P07 - Agent Collaboration Pattern

- **Layout**: Asymmetric split (4:6), left text + right diagram
- **Title**: 多Agent协作模式
- **Content**:
  - 黑板架构（Blackboard Architecture）
  - 共享 AgentContext，读写协作
  - Orchestrator 控制执行顺序
  - Critic 质量把关，最多3轮迭代
  - 关键设计决策：
    - 推理链透明度 — 每步可审计
    - 多策略检索融合 — 语义+关键词+关系互补
    - 置信度量化 — 每个中间步骤输出分数

### Part 4: Technology & Results

#### P08 - Tech Stack

- **Layout**: Three-column layout (grouped by layer)
- **Title**: 技术选型
- **Content**:
  - AI & Model Layer: Claude 4.5 (LLM) + text-embedding-3-large (Embedding)
  - Data & Storage: Qdrant (向量检索) + pgvector (混合检索) + Redis (缓存)
  - Engineering: Python 3.12 + FastAPI (后端) + React 18 + TypeScript + TailwindCSS (前端)
  - Deployment: Docker Compose (开发) / Kubernetes (生产)

#### P09 - Expected Results

- **Layout**: KPI cards (2×2 grid)
- **Title**: 预期效果
- **Visualization**: `kpi_cards`
- **Content**:
  - Metric 1: 检索准确率 Top-5 Recall > 92%
  - Metric 2: 事实性 > 95%（Critic+Verifier 双重保障）
  - Metric 3: 复杂多跳问题解决率提升 40%+
  - Metric 4: 平均问答延迟 < 3秒（含完整推理链）

### Part 5: Closing

#### P10 - Summary & Outlook

- **Layout**: Single column centered
- **Title**: 总结与展望
- **Content**:
  - DocuMind AI = RAG 基础 + 长链推理引擎 + 多Agent协作
  - 解决三大痛点：检索精度、答案可信度、复杂推理
  - 未来方向：支持更多文档类型、增强多模态理解、开放 API 生态

---

## X. Speaker Notes Requirements

- **File naming**: `01_cover.md` through `10_summary.md`
- **Total duration**: ~15-20 minutes
- **Notes style**: Conversational, technical audience
- **Purpose**: Inform + persuade
- Split note files must NOT contain `#` heading lines

---

## XI. Technical Constraints Reminder

### SVG Generation Must Follow:

1. viewBox: `0 0 1280 720`
2. Background uses `<rect>` elements
3. Text wrapping uses `<tspan>` (`<foreignObject>` FORBIDDEN)
4. Transparency uses `fill-opacity` / `stroke-opacity`; `rgba()` FORBIDDEN
5. FORBIDDEN: `mask`, `<style>`, `class`, `foreignObject`
6. FORBIDDEN: `textPath`, `animate*`, `script`
7. Text characters: write typography & symbols as raw Unicode; HTML named entities FORBIDDEN. XML reserved chars in text MUST be escaped as `&amp;` `&lt;` `&gt;` `&quot;` `&apos;`
8. `marker-start` / `marker-end` conditionally allowed
9. `clipPath` conditionally allowed only on `<image>` elements

### PPT Compatibility Rules:

- `<g opacity="...">` FORBIDDEN (group opacity); set on each child element individually
- Image transparency uses overlay mask layer
- Inline styles only; external CSS and `@font-face` FORBIDDEN

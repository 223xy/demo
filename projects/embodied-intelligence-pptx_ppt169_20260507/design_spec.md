# embodied-intelligence-pptx - Design Spec

> Human-readable design narrative. Machine-readable contract in `spec_lock.md`.

## I. Project Information

| Item | Value |
| ---- | ----- |
| **Project Name** | embodied-intelligence-pptx |
| **Canvas Format** | PPT 16:9 (1280×720) |
| **Page Count** | 13 |
| **Design Style** | General Versatile |
| **Target Audience** | 科技从业者、AI爱好者、投资人 |
| **Use Case** | 技术分享会 / 概念科普演讲 |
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
- **Tone**: Tech-forward, innovative, clean, modern

### Color Scheme

| Role | HEX | Purpose |
| ---- | --- | ------- |
| **Background** | `#FFFFFF` | Page background |
| **Secondary bg** | `#F5F7FA` | Card background, section background |
| **Primary** | `#1565C0` | Title decorations, key sections, icons |
| **Accent** | `#0D47A1` | Deep accent, cover backgrounds |
| **Secondary accent** | `#42A5F5` | Highlights, gradient transitions |
| **Body text** | `#212121` | Main body text |
| **Secondary text** | `#757575` | Captions, annotations |
| **Tertiary text** | `#BDBDBD` | Supplementary info, footers |
| **Border/divider** | `#E0E0E0` | Card borders, divider lines |
| **Success** | `#2E7D32` | Positive indicators |
| **Warning** | `#F57C00` | Emphasis markers |

### Gradient Scheme

```xml
<linearGradient id="titleGradient" x1="0%" y1="0%" x2="100%" y2="100%">
  <stop offset="0%" stop-color="#1565C0"/>
  <stop offset="100%" stop-color="#42A5F5"/>
</linearGradient>
<linearGradient id="coverBg" x1="0%" y1="0%" x2="100%" y2="100%">
  <stop offset="0%" stop-color="#0D47A1"/>
  <stop offset="100%" stop-color="#1565C0"/>
</linearGradient>
```

---

## IV. Typography System

### Font Plan

**Typography direction**: Modern CJK sans

| Role | Chinese | English | Fallback tail |
| ---- | ------- | ------- | ------------- |
| **Title** | `"Microsoft YaHei", "PingFang SC"` | `Georgia` | `serif` |
| **Body** | `"Microsoft YaHei", "PingFang SC"` | `Arial` | `sans-serif` |
| **Emphasis** | — | `Georgia` | `serif` |
| **Code** | — | `Consolas, "Courier New"` | `monospace` |

**Per-role font stacks**:

- Title: `Georgia, "Microsoft YaHei", "PingFang SC", serif`
- Body: `"Microsoft YaHei", "PingFang SC", Arial, sans-serif`
- Emphasis: `Georgia, "Times New Roman", serif`
- Code: `Consolas, "Courier New", monospace`

### Font Size Hierarchy

**Baseline**: Body font size = 20px

| Purpose | Ratio to body | Size (px) | Weight |
| ------- | ------------- | --------- | ------ |
| Cover title | 3x | 60 | Bold |
| Chapter opener | 2.2x | 44 | Bold |
| Page title | 1.6x | 32 | Bold |
| Subtitle | 1.3x | 26 | SemiBold |
| **Body** | **1x** | **20** | Regular |
| Annotation | 0.75x | 15 | Regular |
| Footnote | 0.6x | 12 | Regular |

---

## V. Layout Principles

### Page Structure

- **Header area**: Top 60px — page title with left accent bar
- **Content area**: 620px height — flexible layout
- **Footer area**: Bottom 40px — page number + source

### Layout Pattern Library

| Pattern | Suitable Scenarios |
| ------- | ----------------- |
| **Single column centered** | Cover, closing |
| **Asymmetric split (3:7)** | Definition pages, concept explanations |
| **Three-column cards** | Core tech pillars, scenarios |
| **Top-bottom split** | Processes, timelines |
| **Full-bleed + floating text** | Cover, chapter dividers |
| **Matrix grid (2×3)** | Platform showcases |
| **Center-radiating** | Core concept emphasis |

### Spacing

| Element | Value |
| ------- | ----- |
| Safe margin | 60px |
| Content block gap | 32px |
| Icon-text gap | 12px |
| Card gap | 24px |
| Card padding | 28px |
| Card border radius | 12px |

---

## VI. Icon Usage Specification

### Source

- **Library**: `chunk-filled` — solid, geometric, tech-oriented
- **Placeholder syntax**: `<use data-icon="chunk-filled/icon-name" .../>`

### Icon Inventory

| Purpose | Icon Path | Page |
| ------- | --------- | ---- |
| Brain / intelligence | `chunk-filled/brain` | P03 |
| Eye / perception | `chunk-filled/eye` | P04, P05 |
| Route / planning | `chunk-filled/route` | P04, P06 |
| Hand / control | `chunk-filled/hand` | P04, P07 |
| Robot | `chunk-filled/robot` | P08 |
| Globe / applications | `chunk-filled/globe` | P09 |
| Factory | `chunk-filled/factory` | P10 |
| Home | `chunk-filled/home` | P10 |
| Heart / healthcare | `chunk-filled/heart` | P10 |
| Trending up | `chunk-filled/trending-up` | P11 |
| Lightbulb | `chunk-filled/lightbulb` | P12 |
| Star | `chunk-filled/star` | P13 |
| Shield | `chunk-filled/shield` | P12 |
| Arrow right | `chunk-filled/arrow-right` | P02 |
| Cog / settings | `chunk-filled/cog` | P07 |
| Chart bar | `chunk-filled/chart-bar` | P09 |
| CPU / chip | `chunk-filled/cpu` | P04 |
| Scan | `chunk-filled/scan` | P05 |
| Target | `chunk-filled/target` | P06 |
| Check circle | `chunk-filled/check-circle` | P02 |

---

## VII. Visualization Reference List

Catalog read: 0 templates / 0 categories (no data charts needed — concept presentation)
Runners-up considered: none (concept deck, no data viz pages)

---

## VIII. Image Resource List

| Filename | Dimensions | Ratio | Purpose | Type | Status |
| -------- | --------- | ----- | ------- | ---- | ------ |
| cover_bg.png | 1280×720 | 1.78 | Cover background gradient | Background | Placeholder |
| robot_platform.png | 800×500 | 1.6 | Robot platform illustration | Illustration | Placeholder |
| scenario_factory.png | 600×400 | 1.5 | Manufacturing scenario | Illustration | Placeholder |

---

## IX. Content Outline

### Part 1: 认知篇 — 何为具身智能

#### Slide 01 — 封面 Cover
- **Layout**: Full-bleed blue gradient background + centered title
- **Title**: 具身智能
- **Subtitle**: Embodied Intelligence — 当AI拥有了身体
- **Info**: 2026 · 科技概念报告

#### Slide 02 — 目录 Agenda
- **Layout**: Left-right split — left agenda items, right key visual
- **Title**: 今日议程
- **Content**: 5 chapters with icons (定义→核心技术→平台→应用→未来)

#### Slide 03 — 什么是具身智能 Definition
- **Layout**: Left text (70%) + right icon illustration (30%)
- **Title**: 什么是具身智能
- **Content**: Core definition, perception-cognition-action loop, contrast with traditional AI

#### Slide 04 — 三大核心技术支柱 Core Tech
- **Layout**: Three-column cards
- **Title**: 三大核心技术支柱
- **Content**: Perception / Planning / Control — each with icon + description

#### Slide 05 — 感知技术 Perception
- **Layout**: Left text + right feature list
- **Title**: 感知：机器理解世界的入口
- **Content**: Multi-modal sensors, VLM, tactile/force sensing

#### Slide 06 — 规划技术 Planning
- **Layout**: Left text + right flow diagram
- **Title**: 规划：从感知到行动的桥梁
- **Content**: LLM task planning, TAMP, motion trajectory generation

#### Slide 07 — 控制技术 Control
- **Layout**: Top title + bottom 4-column steps
- **Title**: 控制：精细动作的终极执行
- **Content**: Impedance control, admittance control, MPC, Sim-to-Real

### Part 2: 平台篇 — 平台与应用

#### Slide 08 — 代表性平台 Platforms
- **Layout**: 2×3 grid cards (6 platforms)
- **Title**: 全球具身智能平台一览
- **Content**: Tesla Optimus, Atlas, Figure 02, 宇树 H1, 智元, 1X NEO

#### Slide 09 — 应用场景全景 Applications
- **Layout**: Center-radiating + tag cloud
- **Title**: 具身智能正在进入哪些领域
- **Content**: Manufacturing, logistics, home service, healthcare, agriculture, retail

#### Slide 10 — 三大核心场景 Scenarios
- **Layout**: Three-column cards
- **Title**: 三大核心应用场景
- **Content**: Manufacturing (mature), Home Service (emerging), Healthcare (high-value)

### Part 3: 展望篇 — 未来已来

#### Slide 11 — 未来发展趋势 Trends
- **Layout**: Left number list (70%) + right visual (30%)
- **Title**: 具身智能的下一个十年
- **Content**: 4 trends: VLA fusion, general manipulation, cost reduction, human-robot collaboration

#### Slide 12 — 关键挑战 Challenges
- **Layout**: Top title + bottom 2×2 cards
- **Title**: 前进路上的关键挑战
- **Content**: Safety, data scarcity, generalization, cost

#### Slide 13 — 总结 Closing
- **Layout**: Centered single column
- **Title**: 身体，是智能的终极载体
- **Content**: Key takeaway + thank you

---

## X. Speaker Notes Requirements

- **File naming**: Match SVG names, e.g., `01_cover.md`
- **Style**: Conversational, tech-forward
- **Duration**: ~20-25 minutes total
- **Purpose**: Inform + inspire

---

## XI. Technical Constraints Reminder

### SVG Generation Rules:
1. viewBox: `0 0 1280 720`
2. Background uses `<rect>` elements
3. Text wrapping uses `<tspan>` (`<foreignObject>` FORBIDDEN)
4. Transparency uses `fill-opacity` / `stroke-opacity`; `rgba()` FORBIDDEN
5. FORBIDDEN: `mask`, `<style>`, `class`, `foreignObject`, `textPath`, `animate*`, `script`
6. HTML named entities FORBIDDEN — use raw Unicode
7. `<g opacity>` FORBIDDEN — set on each child element
8. Icon placeholders use `<use data-icon="chunk-filled/name" .../>`

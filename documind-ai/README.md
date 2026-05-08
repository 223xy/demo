# DocuMind AI

## 智能文档理解与问答系统

基于 **RAG + 多 Agent 协作 + 长链推理** 的新一代文档智能问答平台。

---

## 核心痛点

### 1. 传统文档检索精度低
- 关键词匹配无法理解语义
- 长文档中的答案被碎片化
- 检索结果缺乏上下文关联

### 2. 大模型"幻觉"不可控
- LLM 直接生成答案可能编造事实
- 缺乏可审计的推理路径
- 用户无法验证答案来源

### 3. 复杂问题无法一步到位
- 需要分解为子问题逐一解决
- 需要跨文档、跨段落关联推理
- 单次 RAG 检索无法覆盖多跳推理

---

## 核心逻辑流

```
用户提问
  ↓
【Orchestrator Agent】任务分解 → 生成子任务图
  ↓
【Retriever Agent】多策略检索
  ├─ 向量检索（语义匹配）
  ├─ BM25 检索（关键词匹配）
  └─ 知识图谱检索（实体关联）
  ↓
【Analyzer Agent】长链推理
  ├─ Step 1: 查询解析
  ├─ Step 2: 文档检索
  ├─ Step 3: 片段重排
  ├─ Step 4: 证据提取
  ├─ Step 5: 事实校验
  └─ Step 6: 综合生成
  ↓
【Verifier Agent】交叉验证
  ├─ 事实一致性检查
  └─ 矛盾检测
  ↓
【Critic Agent】自我批判
  ├─ 答案完整性评估
  └─ 迭代改进（最多3轮）
  ↓
【Synthesizer Agent】生成最终答案
  └─ 带引用、可追溯、可审计
```

---

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | React 18 + TypeScript + TailwindCSS |
| 后端 | Python 3.12 + FastAPI |
| 向量数据库 | Qdrant / pgvector |
| 嵌入模型 | text-embedding-3-large |
| LLM | Claude 4.5 (长链推理) |
| 缓存 | Redis |
| 部署 | Docker Compose + K8s |

---

## 快速开始

```bash
docker compose -f docker/docker-compose.yml up -d
```

访问 http://localhost:3000

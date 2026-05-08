"""DocuMind AI — Streamlit Frontend"""
import streamlit as st
import requests
import time
import json

API_BASE = "http://localhost:8000/api/v1"

st.set_page_config(page_title="DocuMind AI", page_icon="🧠", layout="wide")

# ── sidebar ──────────────────────────────────────────────────────────

with st.sidebar:
    st.title("🧠 DocuMind AI")
    st.caption("智能文档理解平台")
    st.divider()

    st.subheader("📤 上传文档")
    uploaded_file = st.file_uploader(
        "支持 PDF / DOCX / TXT / MD",
        type=["pdf", "docx", "txt", "md"],
    )
    doc_title = st.text_input("文档名称（可选）", placeholder="留空则使用文件名")

    if uploaded_file:
        if st.button("开始索引", use_container_width=True):
            with st.spinner("正在解析文档并生成向量索引..."):
                files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
                data = {}
                if doc_title:
                    data["title"] = doc_title
                try:
                    r = requests.post(f"{API_BASE}/ingest", files=files, data=data)
                    if r.ok:
                        result = r.json()
                        st.success(f"索引完成！{result['chunks']} 个片段")
                    else:
                        st.error(r.json().get("detail", "索引失败"))
                except requests.ConnectionError:
                    st.error("后端服务未启动，请先运行 API 服务")

    st.divider()

    # Show indexed docs
    st.subheader("📚 已索引文档")
    try:
        r = requests.get(f"{API_BASE}/documents")
        if r.ok:
            docs = r.json().get("documents", [])
            if docs:
                for d in docs:
                    st.text(f"• {d['name']} ({d['chunks']} 片段)")
            else:
                st.caption("暂无文档，请上传")
    except requests.ConnectionError:
        st.caption("后端未连接")

# ── main ────────────────────────────────────────────────────────────

col1, col2 = st.columns([3, 2])

with col1:
    st.title("DocuMind AI")
    st.caption("基于多 Agent 协作 + 长链推理的智能问答")

    question = st.text_input(
        "输入你的问题",
        placeholder="例如：这些文档中提到的核心策略是什么？A策略和B策略有冲突吗？",
    )

    if st.button("🔍 提问", type="primary", use_container_width=True, disabled=not question):
        with st.spinner("多 Agent 协作推理中..."):
            start = time.time()

            # Call backend
            payload = {
                "question": question,
                "reasoning_depth": 6,
                "enable_agents": True,
            }

            try:
                r = requests.post(f"{API_BASE}/ask", json=payload)

                if r.ok:
                    result = r.json()
                    elapsed = time.time() - start

                    # Show answer
                    st.divider()
                    st.subheader("📝 答案")
                    st.markdown(result["answer"])

                    st.caption(f"置信度: {result['confidence']:.2%} · 迭代: {result['iterations']} 轮 · 耗时: {elapsed:.1f}s")

                    # Store in session for detail view
                    st.session_state.last_result = result
                    st.session_state.last_question = question
                else:
                    st.error(r.json().get("detail", "请求失败"))
            except requests.ConnectionError:
                st.error("后端服务未启动。请先运行: cd backend && uvicorn app.main:app --reload")

with col2:
    st.subheader("🔍 推理过程")

    if "last_result" in st.session_state:
        result = st.session_state.last_result

        # Agent execution trace
        st.markdown("**Agent 执行轨迹**")
        for step in result.get("execution_trace", []):
            agent = step.get("agent", "Unknown")
            output = step.get("output", "")
            with st.expander(f"{agent}", expanded=False):
                st.text(output[:500])

        # Reasoning chain
        st.markdown("**长链推理步骤**")
        for step in result.get("reasoning_trace", []):
            st.text(f"✓ {step}")
    else:
        st.info("提出问题后，这里将展示完整的推理链路")

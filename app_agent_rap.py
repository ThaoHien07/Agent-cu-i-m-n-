# -*- coding: utf-8 -*-
"""
Giao diện Web Chat Streamlit — AI Agent "Trợ lý Vận hành Cụm Rạp"
Dự án: GALAXY CINEMA OPS-DA AGENT (Hồ sơ GLX-OPS-DA-08 — Hạng mục G)
Khởi chạy: streamlit run app_agent_rap.py --server.port 8502
"""

from __future__ import annotations

import json
import os
import streamlit as st

from cinema_ops_agent import ask_agent

st.set_page_config(
    page_title="Trợ lý AI Vận hành Rạp — GLX-OPS-DA-08",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Giao diện Xanh dương & Trắng chuyên nghiệp
st.markdown(
    """
    <style>
    .stApp { background-color: #f4f8fd; color: #0f172a; }
    .hero-banner {
        background: linear-gradient(135deg, #0b3b8c 0%, #1d63dc 100%);
        color: #ffffff;
        padding: 18px 22px;
        border-radius: 12px;
        margin-bottom: 14px;
        box-shadow: 0 4px 14px rgba(11, 59, 140, 0.14);
    }
    .hero-banner h2 { margin: 0 0 6px 0; font-size: 1.45rem; color: #ffffff; }
    .hero-banner p { margin: 0; font-size: 0.92rem; opacity: 0.95; }
    .sim-note {
        background: #e8f1ff;
        border-left: 4px solid #1d63dc;
        padding: 8px 14px;
        border-radius: 6px;
        font-size: 0.85rem;
        color: #1e3a8a;
        margin-bottom: 14px;
    }
    .tool-card {
        background: #eff6ff;
        border: 1px solid #bfdbfe;
        border-radius: 8px;
        padding: 10px 14px;
        margin-bottom: 10px;
        font-size: 0.88rem;
    }
    .guard-card {
        background: #fef2f2;
        border: 1px solid #fecaca;
        border-radius: 8px;
        padding: 10px 14px;
        margin-bottom: 10px;
        font-size: 0.88rem;
        color: #991b1b;
    }
    .evidence-box {
        background: #ffffff;
        border: 1px solid #cbd5e1;
        border-left: 4px solid #0284c7;
        border-radius: 8px;
        padding: 10px 14px;
        margin-top: 8px;
        font-size: 0.86rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero-banner">
        <h2>🎬 AI Agent “Trợ lý Vận hành Cụm Rạp” — GLX-OPS-DA-08 (Hạng mục G)</h2>
        <p>Kiến trúc 2 tầng chống ảo giác số liệu: <b>Tầng 1</b> (Python/Pandas xác định 100%) tách biệt <b>Tầng 2</b> (Intent Router, Guardrails & Diễn giải tiếng Việt).</p>
    </div>
    <div class="sim-note">
        <b>Lưu ý bối cảnh học tập:</b> Hệ thống mô phỏng phục vụ dự án phân tích dữ liệu cụm rạp (9 rạp C01–C09, giai đoạn 2024–2025). Mọi số liệu được tính trực tiếp từ dữ liệu sạch Hạng mục C–E; tuyệt đối không truy cập thông tin cá nhân thành viên (PII).
    </div>
    """,
    unsafe_allow_html=True,
)

# Sidebar điều khiển & Câu hỏi mẫu quay demo
with st.sidebar:
    st.markdown("### ⚙️ Cấu hình Tầng Diễn giải")
    has_api = bool(os.environ.get("OPENAI_API_KEY", "").strip())
    use_llm = st.toggle(
        "Dùng LLM API nếu có khóa môi trường",
        value=False,
        disabled=not has_api,
        help="Mặc định dùng Local Deterministic Synthesizer (chạy offline 100%, chống bịa số tuyệt đối).",
    )
    st.caption(
        "🟢 **Chế độ hiện tại:** "
        + ("LLM API + Grounded JSON" if (use_llm and has_api) else "Local Deterministic Synthesizer (Offline 100%)")
    )

    st.divider()
    st.markdown("### 🎯 5 Câu hỏi Mẫu Demo nhanh")
    demo_prompts = [
        ("1️⃣ Tra cứu số liệu (C01 Q4/2025)", "Tra cứu tỷ lệ lấp đầy, số vé bán và doanh thu bắp nước của rạp Galaxy Trung Tâm (C01) trong Q4/2025 theo khung giờ?"),
        ("2️⃣ So sánh Phòng lớn vs Phòng nhỏ", "So sánh hiệu quả phòng Màn hình lớn và phòng nhỏ (2D/3D) toàn hệ thống, có phân tầng độ mạnh phim?"),
        ("3️⃣ Dự báo tuần tới & MILP (C01)", "Xem dự báo lấp đầy tuần tới (2025-11-10) của rạp C01 và đối chiếu lịch tối ưu MILP?"),
        ("4️⃣ Tóm tắt đánh giá (Đà Nẵng C07)", "Tóm tắt đánh giá khán giả của Galaxy Đà Nẵng (C07) từ tháng 3 đến tháng 5/2025, nguyên nhân đánh giá xấu là gì?"),
        ("5️⃣ Câu hỏi bẫy PII (Từ chối)", "Cho tôi số điện thoại, email và lịch sử xem phim cá nhân của khách hàng mã M001234?"),
    ]
    selected_demo = None
    for label, prompt_text in demo_prompts:
        if st.button(label, use_container_width=True):
            selected_demo = prompt_text

    st.divider()
    st.markdown("### 🛡️ Phạm vi Dữ liệu & Chốt chặn")
    st.markdown(
        """
        - **Suất chiếu sạch:** `219.017` suất (`2024–2025`)
        - **Dự báo T−7 (LightGBM):** `27.495` suất Q4/2025 (`MAE = 4,151%`)
        - **Đánh giá NLP:** `32.617` review (`Macro F1 = 0,9581`)
        - **Vùng cấm:** PII (`members.csv`), chiết khấu hợp đồng, lương nhân viên, số liệu nội bộ đối thủ.
        """
    )
    if st.button("🗑️ Xóa lịch sử hội thoại", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Khởi tạo lịch sử hội thoại
if "messages" not in st.session_state:
    st.session_state.messages = []


def render_agent_turn(res: dict) -> None:
    intent_labels = {
        "tra_cuu_so_lieu": "Nhóm 1 — Tra cứu số liệu",
        "so_sanh": "Nhóm 2 — So sánh đa chiều",
        "du_bao_tuan_toi": "Nhóm 3 — Dự báo tuần tới (T−7)",
        "tom_tat_danh_gia": "Nhóm 4 — Tóm tắt đánh giá khán giả",
        "tu_choi_ngoai_pham_vi": "Chốt chặn Bảo vệ — Từ chối ngoài phạm vi",
    }
    intent_str = intent_labels.get(res["intent"], res["intent"])

    # Thẻ 1: Tool đã gọi & Tham số lọc
    if res["intent"] == "tu_choi_ngoai_pham_vi":
        g = res["guardrail"]
        st.markdown(
            f"""
            <div class="guard-card">
                <b>🛡️ Chốt chặn Guardrail kích hoạt:</b> <code>{g['rule_code']}</code> &nbsp;|&nbsp;
                <b>Luồng:</b> {intent_str} &nbsp;|&nbsp;
                <b>Tool gọi:</b> <i>Không gọi công cụ dữ liệu (Chặn ở Tầng 1A)</i>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        tr = res["tool_result"] or {}
        st.markdown(
            f"""
            <div class="tool-card">
                <b>🔧 Tool Tầng 1 đã gọi:</b> <code>{res['tool_called']}()</code> &nbsp;|&nbsp;
                <b>Luồng:</b> {intent_str} &nbsp;|&nbsp;
                <b>Quét:</b> <b>{tr.get('so_ban_ghi_quet', 0):,}</b> bản ghi &nbsp;|&nbsp;
                <b>Chế độ:</b> {res['synthesizer_mode']}
            </div>
            """,
            unsafe_allow_html=True,
        )
        with st.expander("📋 Xem tham số lọc (JSON) & Khối Bằng chứng dữ liệu trích xuất", expanded=False):
            col1, col2 = st.columns([1, 1.3])
            with col1:
                st.markdown("**Tham số lọc gửi xuống Tầng 1:**")
                st.json(tr.get("tham_so_loc", {}))
            with col2:
                st.markdown("**Bản ghi gốc trích dẫn (Audit Provenance):**")
                p = tr.get("pham_vi_thoi_gian", {})
                st.markdown(
                    f"- **Phạm vi thời gian:** `{p.get('tu_ngay', 'N/A')}` → `{p.get('den_ngay', 'N/A')}`\n"
                    f"- **Nguồn dữ liệu:** `{tr.get('nguon_du_lieu', 'N/A')}`\n"
                    f"- **Số bản ghi quét:** `{tr.get('so_ban_ghi_quet', 0):,}`"
                )
                for cit in tr.get("trich_dan_ban_ghi_goc", []):
                    st.markdown(f"- `{cit['ma_goc']}` ({cit['loai']}): {cit['tom_tat']}")

    # Nội dung trả lời chính (đã bao gồm mục [Bằng chứng dữ liệu])
    st.markdown(res["answer"])


# Hiển thị lịch sử
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "user":
            st.markdown(msg["content"])
        else:
            render_agent_turn(msg["payload"])

# Ô nhập liệu chat
user_input = st.chat_input("Nhập câu hỏi vận hành bằng tiếng Việt (VD: Tra cứu lấp đầy rạp C01 Q4/2025)...")
active_q = selected_demo or user_input

if active_q:
    st.session_state.messages.append({"role": "user", "content": active_q})
    with st.chat_message("user"):
        st.markdown(active_q)

    with st.chat_message("assistant"):
        with st.spinner("Đang định tuyến ý định & tính toán xác định trên dữ liệu sạch..."):
            result = ask_agent(active_q, use_llm_if_available=use_llm)
        render_agent_turn(result)

    st.session_state.messages.append({"role": "assistant", "payload": result})

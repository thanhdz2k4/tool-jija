"""
Trang đăng nhập Jira
"""
import os
import sys
from pathlib import Path

import streamlit as st

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.jira_service import JiraService
from config import JIRA_URL

# Project context storage
PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONTEXT_FILE = PROJECT_ROOT / "Docs" / "project_context.md"


def _load_context() -> str:
    try:
        return CONTEXT_FILE.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return ""
    except Exception:
        return ""


def _save_context(text: str) -> None:
    CONTEXT_FILE.parent.mkdir(parents=True, exist_ok=True)
    CONTEXT_FILE.write_text(text.strip(), encoding="utf-8")

st.set_page_config(page_title="Jija Tool - Đăng nhập", page_icon="🔐", layout="centered")

# Modern Styles
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700&display=swap');

:root {
    --primary: #0ea5e9;
    --primary-dark: #0284c7;
    --secondary: #06b6d4;
    --accent: #14b8a6;
    --bg-main: #ffffff;
    --bg-secondary: #f8fafc;
    --bg-card: rgba(255, 255, 255, 0.98);
    --text-primary: #0f172a;
    --text-secondary: #64748b;
    --border: rgba(148, 163, 184, 0.2);
    --shadow: rgba(0, 0, 0, 0.06);
}

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #ffffff 0%, #f0f9ff 50%, #ecfeff 100%);
    background-size: 400% 400%;
    animation: gradientShift 25s ease infinite;
}

@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.block-container {
    padding-top: 3rem;
    max-width: 520px;
}

/* Header Styling */
.login-header {
    text-align: center;
    margin-bottom: 2.5rem;
    animation: fadeInDown 0.8s ease-out;
}

.app-logo {
    font-size: 3.5rem;
    margin-bottom: 0.5rem;
    filter: drop-shadow(0 0 20px rgba(99, 102, 241, 0.6));
    animation: pulse 2s ease-in-out infinite;
}

@keyframes pulse {
    0%, 100% { transform: scale(1); }
    50% { transform: scale(1.05); }
}

.app-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.5rem;
    font-weight: 700;
    background: linear-gradient(135deg, var(--primary), var(--accent));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.5rem;
    letter-spacing: -0.02em;
}

.app-subtitle {
    color: var(--text-secondary);
    font-size: 1rem;
    font-weight: 500;
}

@keyframes fadeInDown {
    from {
        opacity: 0;
        transform: translateY(-20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Card Styling */
div[data-testid="stExpander"] {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 20px;
    backdrop-filter: blur(12px);
    box-shadow: 0 4px 20px var(--shadow), 0 1px 3px rgba(0, 0, 0, 0.05);
    margin-bottom: 1.5rem;
    animation: fadeIn 0.6s ease-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}

details[data-testid="stExpander"] > summary {
    background: linear-gradient(135deg, rgba(14, 165, 233, 0.08), rgba(6, 182, 212, 0.08));
    border: 1px solid rgba(14, 165, 233, 0.3);
    border-radius: 16px;
    padding: 1rem 1.25rem;
    color: var(--text-primary);
    font-weight: 600;
    transition: all 0.3s ease;
}

details[data-testid="stExpander"] > summary:hover {
    background: linear-gradient(135deg, rgba(14, 165, 233, 0.15), rgba(6, 182, 212, 0.15));
    border-color: rgba(14, 165, 233, 0.5);
    transform: translateY(-2px);
}

/* Form Styling */
.stForm {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 2rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 4px 20px var(--shadow), 0 1px 3px rgba(0, 0, 0, 0.05);
    animation: fadeIn 0.8s ease-out 0.2s both;
}

.stForm h3 {
    color: var(--text-primary);
    font-weight: 700;
    margin-bottom: 1.5rem;
    font-size: 1.5rem;
}

/* Input Fields */
input[type="text"],
input[type="password"],
textarea {
    background: rgba(255, 255, 255, 0.9) !important;
    border: 2px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text-primary) !important;
    padding: 0.75rem 1rem !important;
    font-size: 0.95rem !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 1px 2px var(--shadow) !important;
}

input[type="text"]:focus,
input[type="password"]:focus,
textarea:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
    background: rgba(15, 23, 42, 0.8) !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--primary), var(--secondary));
    border: none;
    border-radius: 12px;
    color: white;
    font-weight: 600;
    font-size: 1rem;
    padding: 0.75rem 1.5rem;
    transition: all 0.3s ease;
    box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3);
    width: 100%;
}

.stButton > button:hover {
    background: linear-gradient(135deg, var(--primary-dark), var(--secondary));
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(99, 102, 241, 0.4);
}

.stButton > button:active {
    transform: translateY(0);
}

/* Alerts */
div[data-testid="stAlert"] {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    backdrop-filter: blur(12px);
    animation: slideIn 0.4s ease-out;
}

@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateX(-10px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

div[data-testid="stAlert"][data-baseweb="notification"] > div:first-child {
    font-weight: 600;
}

/* Captions */
.stCaptionContainer {
    color: var(--text-secondary);
    font-size: 0.9rem;
}

/* Spinner */
div[data-testid="stSpinner"] > div {
    border-color: var(--primary) transparent transparent transparent;
}
</style>
""",
    unsafe_allow_html=True,
)

# Header
st.markdown(
    """
<div class="login-header">
    <div class="app-logo">🤖</div>
    <h1 class="app-title">JIJA TOOL</h1>
    <p class="app-subtitle">AI-Powered Jira Automation • Đăng nhập</p>
</div>
""",
    unsafe_allow_html=True,
)

# Project Context
if "project_context" not in st.session_state:
    st.session_state["project_context"] = _load_context()

with st.expander("📌 Project Context", expanded=True):
    st.caption(
        "Dán context dự án một lần để mọi người hiểu hệ thống đang làm. Nội dung sẽ được lưu cục bộ."
    )
    st.text_area(
        "Context",
        key="project_context",
        height=220,
        placeholder="Dán nội dung context dự án tại đây (chỉ cần 1 lần)...",
    )

    if st.button("💾 Lưu Context", use_container_width=True):
        if st.session_state["project_context"].strip():
            _save_context(st.session_state["project_context"])
            st.success("✅ Đã lưu context.")
        else:
            st.error("❌ Vui lòng dán context trước khi lưu.")

# Login Form
with st.form("login_form"):
    st.markdown("### 🔐 Đăng nhập Jira")

    username = st.text_input("👤 Username", placeholder="Nhập username Jira của bạn")

    token = st.text_input(
        "🔑 API Token / Password",
        type="password",
        placeholder="Nhập API Token hoặc Password",
    )

    submitted = st.form_submit_button("🚀 Đăng nhập", use_container_width=True)

    if submitted:
        if not username or not token:
            st.error("❌ Vui lòng nhập đầy đủ thông tin!")
        else:
            with st.spinner("Đang xác thực..."):
                jira = JiraService(url=JIRA_URL)

                if jira.authenticate(username, token):
                    # Lưu vào session
                    st.session_state["authenticated"] = True
                    st.session_state["username"] = username
                    st.session_state["jira"] = jira

                    st.success("✅ Đăng nhập thành công!")
                    st.switch_page("pages/2_Dashboard.py")
                else:
                    st.error(
                        "❌ Sai thông tin đăng nhập! Kiểm tra lại username và token."
                    )

# Help info
st.markdown("---")
st.info(
    """
**💡 Cách lấy API Token:**
1. Đăng nhập Jira tại https://work.horusjsc.com
2. Vào **Profile** → **Security** → **API Token**
3. Tạo token mới và copy vào đây
"""
)

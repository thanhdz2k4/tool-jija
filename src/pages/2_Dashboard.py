"""
Trang dashboard hiển thị issues và nút AI
"""
import os
import sys
from pathlib import Path
import hashlib
import re

import streamlit as st

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.ai_service import AIService
from services.converter_service import markdown_to_wiki, split_markdown_sections
from config import AC_FIELD_ID, SYSTEM_PROMPT

st.set_page_config(
    page_title="Jija Tool - Dashboard",
    page_icon="📋",
    layout="wide",
)

# Global styles
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --primary: #0ea5e9;
    --primary-dark: #0284c7;
    --secondary: #06b6d4;
    --accent: #14b8a6;
    --success: #10b981;
    --warning: #f59e0b;
    --danger: #ef4444;
    --bg-main: #ffffff;
    --bg-secondary: #f8fafc;
    --bg-card: rgba(255, 255, 255, 0.98);
    --text-primary: #0f172a;
    --text-secondary: #475569;
    --text-muted: #64748b;
    --border: rgba(148, 163, 184, 0.2);
    --shadow: rgba(0, 0, 0, 0.06);
}

* {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #ffffff 0%, #f0f9ff 50%, #ecfeff 100%);
    background-size: 400% 400%;
    animation: gradientShift 30s ease infinite;
    color: var(--text-primary);
}

@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.block-container {
    padding: 1.5rem 2rem;
    max-width: 1400px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #ffffff, var(--bg-secondary));
    border-right: 1px solid var(--border);
    box-shadow: 2px 0 8px var(--shadow);
}

section[data-testid="stSidebar"] * {
    color: var(--text-primary);
}

/* Header */
.dashboard-header {
    margin-bottom: 1.5rem;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.2rem;
    font-weight: 800;
    background: linear-gradient(135deg, var(--primary), var(--accent));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -0.02em;
    margin: 0;
}

.hero-subtitle {
    color: var(--text-secondary);
    font-size: 0.95rem;
    font-weight: 500;
    margin-top: 0.25rem;
}

/* User Chip */
.user-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: linear-gradient(135deg, rgba(14, 165, 233, 0.1), rgba(6, 182, 212, 0.1));
    border: 1px solid rgba(14, 165, 233, 0.3);
    padding: 0.5rem 1rem;
    border-radius: 999px;
    font-size: 0.9rem;
    font-weight: 600;
    color: var(--text-primary);
    backdrop-filter: blur(8px);
    animation: fadeIn 0.6s ease-out;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(-10px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--primary), var(--secondary));
    border: none;
    border-radius: 10px;
    color: white;
    font-weight: 600;
    padding: 0.6rem 1.2rem;
    transition: all 0.3s ease;
    box-shadow: 0 4px 12px rgba(99, 102, 241, 0.25);
}

.stButton > button:hover {
    background: linear-gradient(135deg, var(--primary-dark), var(--secondary));
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(99, 102, 241, 0.35);
}

.stButton > button:active {
    transform: translateY(0);
}

/* Form Buttons */
button[kind="primary"] {
    background: linear-gradient(135deg, var(--success), var(--accent)) !important;
}

button[kind="primary"]:hover {
    background: linear-gradient(135deg, #0d9488, #0891b2) !important;
}

/* Select Box */
div[data-baseweb="select"] > div {
    background: var(--bg-card) !important;
    border: 2px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
    backdrop-filter: blur(8px);
    transition: all 0.3s ease;
}

div[data-baseweb="select"] > div:hover {
    border-color: var(--primary) !important;
}

/* Input Fields */
input[type="text"],
textarea {
    background: rgba(255, 255, 255, 0.9) !important;
    border: 2px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
    padding: 0.75rem 1rem !important;
    backdrop-filter: blur(8px);
    transition: all 0.3s ease !important;
    box-shadow: 0 1px 2px var(--shadow) !important;
}

input[type="text"]:focus,
textarea:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
}

/* Cards */
.section-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    backdrop-filter: blur(12px);
    box-shadow: 0 2px 12px var(--shadow), 0 1px 3px rgba(0, 0, 0, 0.05);
    margin-bottom: 1.5rem;
    animation: slideUp 0.6s ease-out;
}

@keyframes slideUp {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Expander */
details[data-testid="stExpander"] {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    backdrop-filter: blur(8px);
}

details[data-testid="stExpander"] > summary {
    background: linear-gradient(135deg, rgba(14, 165, 233, 0.08), rgba(6, 182, 212, 0.08));
    border: 1px solid rgba(14, 165, 233, 0.25);
    border-radius: 10px;
    padding: 0.75rem 1rem;
    color: var(--text-primary);
    font-weight: 600;
    transition: all 0.3s ease;
}

details[data-testid="stExpander"] > summary:hover {
    background: linear-gradient(135deg, rgba(14, 165, 233, 0.15), rgba(6, 182, 212, 0.15));
    border-color: rgba(14, 165, 233, 0.4);
    transform: translateX(4px);
}

/* Issue Table */
.issue-row {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1rem;
    margin-bottom: 0.75rem;
    backdrop-filter: blur(8px);
    transition: all 0.3s ease;
    animation: slideUp 0.4s ease-out;
    box-shadow: 0 1px 3px var(--shadow);
}

.issue-row:hover {
    border-color: var(--primary);
    transform: translateY(-2px);
    box-shadow: 0 4px 16px rgba(14, 165, 233, 0.15), 0 2px 4px var(--shadow);
}

.issue-key {
    font-family: 'JetBrains Mono', monospace;
    font-weight: 700;
    font-size: 0.9rem;
    color: var(--accent);
    background: rgba(6, 182, 212, 0.1);
    padding: 0.25rem 0.6rem;
    border-radius: 6px;
    border: 1px solid rgba(6, 182, 212, 0.3);
}

.issue-summary {
    color: var(--text-primary);
    font-size: 0.95rem;
    line-height: 1.5;
}

.status-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.35rem 0.8rem;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 600;
    backdrop-filter: blur(8px);
}

.status-todo {
    background: rgba(251, 191, 36, 0.15);
    color: #fbbf24;
    border: 1px solid rgba(251, 191, 36, 0.3);
}

.status-progress {
    background: rgba(59, 130, 246, 0.15);
    color: #3b82f6;
    border: 1px solid rgba(59, 130, 246, 0.3);
}

.status-done {
    background: rgba(16, 185, 129, 0.15);
    color: #10b981;
    border: 1px solid rgba(16, 185, 129, 0.3);
}

.status-review {
    background: rgba(139, 92, 246, 0.15);
    color: #8b5cf6;
    border: 1px solid rgba(139, 92, 246, 0.3);
}

/* AI Button */
button[key*="ai_"] {
    background: linear-gradient(135deg, rgba(14, 165, 233, 0.15), rgba(6, 182, 212, 0.15)) !important;
    border: 1px solid rgba(14, 165, 233, 0.4) !important;
    border-radius: 8px !important;
    font-size: 1.2rem !important;
    padding: 0.4rem 0.8rem !important;
    transition: all 0.3s ease !important;
}

button[key*="ai_"]:hover {
    background: linear-gradient(135deg, rgba(14, 165, 233, 0.3), rgba(6, 182, 212, 0.3)) !important;
    transform: scale(1.1) rotate(10deg) !important;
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
    from { opacity: 0; transform: translateX(-10px); }
    to { opacity: 1; transform: translateX(0); }
}

/* Code Blocks */
code, pre, .stCodeBlock {
    font-family: 'JetBrains Mono', monospace !important;
    background: rgba(241, 245, 249, 0.95) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text-primary) !important;
}

/* Progress Bar */
div[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, var(--primary), var(--secondary), var(--accent));
    border-radius: 999px;
}

/* Dialog/Modal */
div[data-testid="stDialog"],
section[role="dialog"] {
    pointer-events: none !important;
}

div[data-testid="stDialog"] > div,
section[role="dialog"] > div {
    background: rgba(255, 255, 255, 0.98) !important;
    border: 1px solid var(--border) !important;
    border-radius: 24px !important;
    backdrop-filter: blur(20px) !important;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.15), 0 2px 8px var(--shadow) !important;
    width: 98vw !important;
    max-width: 2000px !important;
    margin: 1vh auto !important;
    min-height: 96vh !important;
    pointer-events: auto !important;
}

div[data-testid="stDialog"] .stDialogContent,
section[role="dialog"] .stDialogContent {
    max-height: 94vh !important;
    overflow: auto;
    padding: 2rem 3rem !important;
}

/* Make modal content wider */
div[data-testid="stDialog"] .stDialogContent > div {
    max-width: 100% !important;
}

/* Prevent backdrop click from closing dialog */
div[data-testid="stDialog"]::before,
section[role="dialog"]::before {
    content: '';
    position: fixed;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: rgba(0, 0, 0, 0.4);
    z-index: -1;
    pointer-events: none !important;
}

/* Scrollbar */
::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}

::-webkit-scrollbar-track {
    background: var(--bg-secondary);
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(135deg, var(--primary), var(--secondary));
    border-radius: 5px;
    border: 2px solid var(--bg-secondary);
}

::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(135deg, var(--primary-dark), var(--secondary));
}

/* Divider */
hr {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--border), transparent);
    margin: 1rem 0;
}
</style>
""",
    unsafe_allow_html=True,
)

# Check authentication
if not st.session_state.get("authenticated"):
    st.switch_page("pages/1_Login.py")

# Get services from session
jira = st.session_state["jira"]
username = st.session_state["username"]

# Project context storage
PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONTEXT_FILE = PROJECT_ROOT / "Docs" / "project_context.md"
PROMPT_FILE = PROJECT_ROOT / "Docs" / "prompt_override.txt"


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


def _load_prompt_override() -> str:
    try:
        return PROMPT_FILE.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return ""
    except Exception:
        return ""


def _save_prompt_override(text: str) -> None:
    PROMPT_FILE.parent.mkdir(parents=True, exist_ok=True)
    PROMPT_FILE.write_text(text.strip(), encoding="utf-8")


def _extract_placeholders(text: str) -> set[str]:
    return set(re.findall(r"{\s*([a-zA-Z_][a-zA-Z0-9_]*)\s*}", text))


def _validate_prompt_placeholders(text: str) -> tuple[list[str], list[str]]:
    required = {"summary", "project_context", "user_role"}
    found = _extract_placeholders(text)
    missing = sorted(required - found)
    extra = sorted(found - required)
    return missing, extra


# Cache AI results to avoid re-request on save/rerun
if "ai_cache" not in st.session_state:
    st.session_state["ai_cache"] = {}

# Header
col1, col2, col3 = st.columns([6, 1, 1])
with col1:
    st.markdown(
        """
        <div class="dashboard-header">
            <h1 class="hero-title">🤖 Jija Tool</h1>
            <div class="hero-subtitle">AI-Powered Jira Automation • Dashboard</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col2:
    if st.button("🔄 Refresh", use_container_width=True):
        st.rerun()
with col3:
    if st.button("🚪 Logout", use_container_width=True):
        st.session_state.clear()
        st.switch_page("pages/1_Login.py")

# Welcome message
st.markdown(
    f'<div class="user-chip">👤 Xin chào, <strong>{username}</strong></div>',
    unsafe_allow_html=True,
)
st.markdown("<br>", unsafe_allow_html=True)

# User role
if "user_role" not in st.session_state:
    st.session_state["user_role"] = "Chưa chọn"

role_options = ["Chưa chọn", "Backend", "Frontend", "Designer", "Tester", "BA"]
st.selectbox("👤 Vai trò", role_options, key="user_role")

# Prompt Editor
if "prompt_override" not in st.session_state:
    st.session_state["prompt_override"] = _load_prompt_override()

def _render_prompt_editor() -> None:
    st.markdown("### ✏️ Prompt Editor")
    st.caption("Giữ nguyên placeholders: `{summary}`, `{project_context}`, `{user_role}`.")
    prompt_value = st.text_area(
        "Prompt",
        value=st.session_state["prompt_override"] or SYSTEM_PROMPT,
        height=200,
    )
    col_a, col_b = st.columns([1, 1])
    with col_a:
        if st.button("💾 Lưu Prompt", use_container_width=True, key="save_prompt"):
            missing, extra = _validate_prompt_placeholders(prompt_value)
            if missing:
                st.error(f"❌ Thiếu placeholders: {', '.join(missing)}")
                return
            if extra:
                st.error(f"❌ Placeholder không hợp lệ: {', '.join(extra)}")
                return
            st.session_state["prompt_override"] = prompt_value.strip()
            _save_prompt_override(st.session_state["prompt_override"])
            st.success("✅ Đã lưu prompt.")
    with col_b:
        if st.button("↩️ Reset mặc định", use_container_width=True, key="reset_prompt"):
            st.session_state["prompt_override"] = ""
            if PROMPT_FILE.exists():
                PROMPT_FILE.unlink(missing_ok=True)
            st.success("✅ Đã reset về prompt mặc định.")

if st.button("🧠 Chỉnh Prompt", use_container_width=True):
    if hasattr(st, "dialog"):
        @st.dialog("Prompt Settings")
        def _prompt_dialog() -> None:
            _render_prompt_editor()

        _prompt_dialog()
    else:
        _render_prompt_editor()

# Project Context
if "project_context" not in st.session_state:
    st.session_state["project_context"] = _load_context()

st.markdown('<div class="section-card">', unsafe_allow_html=True)
with st.expander("📌 Project Context", expanded=False):
    st.caption(
        "Dán context dự án một lần để AI hiểu hệ thống đang làm. Nội dung sẽ được lưu cục bộ."
    )
    st.text_area(
        "Context",
        key="project_context",
        height=120,
        placeholder="Dán nội dung context dự án tại đây (chỉ cần 1 lần)...",
    )

    if st.button("💾 Lưu Context", use_container_width=True, key="save_context_dashboard"):
        if st.session_state["project_context"].strip():
            _save_context(st.session_state["project_context"])
            st.success("✅ Đã lưu context.")
        else:
            st.error("❌ Vui lòng dán context trước khi lưu.")
st.markdown("</div>", unsafe_allow_html=True)

# Fetch issues
with st.spinner("Đang tải issues..."):
    issues = jira.get_my_issues()

st.info(f"📊 Bạn có **{len(issues)}** issues được gán")

st.markdown('<div class="section-card">', unsafe_allow_html=True)

# Search
search = st.text_input("🔍 Tìm kiếm issue...", placeholder="Nhập key hoặc summary")

st.markdown("<br>", unsafe_allow_html=True)

# Issues list with modern cards
for issue in issues:
    # Filter by search
    if search:
        if search.lower() not in issue["key"].lower() and search.lower() not in issue[
            "summary"
        ].lower():
            continue

    # Status styling
    status = issue["status"]
    status_class = "status-todo"
    status_emoji = "🟡"
    
    if status == "In Progress":
        status_class = "status-progress"
        status_emoji = "🔵"
    elif status == "Done":
        status_class = "status-done"
        status_emoji = "🟢"
    elif status == "Review":
        status_class = "status-review"
        status_emoji = "🟣"
    
    # Create issue card
    st.markdown(f"""
    <div class="issue-row">
        <div style="display: flex; align-items: center; gap: 1rem;">
            <span class="issue-key">{issue['key']}</span>
            <span class="issue-summary" style="flex: 1;">{issue['summary']}</span>
            <span class="status-badge {status_class}">{status_emoji} {status}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # AI button positioned after the card
    col_spacer, col_btn = st.columns([9, 1])
    with col_btn:
        if st.button("🤖", key=f"ai_{issue['key']}", help="Tạo nội dung bằng AI", use_container_width=True):
            st.session_state["selected_issue"] = issue["key"]

st.markdown("</div>", unsafe_allow_html=True)

# AI Processing Modal
def _render_ai_panel(issue_key: str) -> None:
    st.markdown(f"""
    <div style="text-align: center; margin-bottom: 2rem;">
        <h1 style="font-family: 'Space Grotesk', sans-serif; font-size: 2rem; font-weight: 700; 
                   background: linear-gradient(135deg, #6366f1, #8b5cf6, #06b6d4);
                   -webkit-background-clip: text; -webkit-text-fill-color: transparent; 
                   background-clip: text; margin-bottom: 0.5rem;">
            🤖 AI đang xử lý
        </h1>
        <div style="display: inline-flex; align-items: center; gap: 0.5rem; 
                    background: rgba(99, 102, 241, 0.15); border: 1px solid rgba(99, 102, 241, 0.3);
                    padding: 0.5rem 1rem; border-radius: 999px; font-weight: 600;">
            <span style="font-family: 'JetBrains Mono', monospace; color: #06b6d4;">{issue_key}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Get issue details
    issue_data = jira.get_issue(issue_key)
    summary = issue_data["fields"]["summary"]

    st.markdown(f"""
    <div style="background: linear-gradient(135deg, rgba(236, 254, 255, 0.9), rgba(240, 249, 255, 0.9)); 
                border: 2px solid rgba(6, 182, 212, 0.3); border-radius: 12px; padding: 1.2rem; 
                margin-bottom: 1.5rem; backdrop-filter: blur(8px); box-shadow: 0 2px 8px rgba(6, 182, 212, 0.1);">
        <div style="color: #0891b2; font-size: 0.85rem; font-weight: 700; margin-bottom: 0.5rem; 
                    text-transform: uppercase; letter-spacing: 0.05em;">📝 Summary</div>
        <div style="color: #0f172a; font-size: 1rem; line-height: 1.6; font-weight: 500;">{summary}</div>
    </div>
    """, unsafe_allow_html=True)

    project_context = st.session_state.get("project_context", "").strip()
    user_role = st.session_state.get("user_role", "").strip()
    if user_role == "Chưa chọn":
        user_role = ""

    role_map = {
        "Designer": "Designer (UI/UX)",
        "Backend": "Backend Engineer",
        "Frontend": "Frontend Engineer",
        "Tester": "Tester/QA",
        "BA": "Business Analyst",
    }
    role_for_prompt = role_map.get(user_role, user_role)
    prompt_override = st.session_state.get("prompt_override", "").strip()
    prompt_source = prompt_override or SYSTEM_PROMPT
    prompt_hash = hashlib.md5(prompt_source.encode("utf-8")).hexdigest()

    cached = st.session_state["ai_cache"].get(issue_key)
    if (
        cached
        and cached.get("context") == project_context
        and cached.get("role") == role_for_prompt
        and cached.get("prompt_hash") == prompt_hash
    ):
        if "description_wiki" in cached:
            st.info("ℹ️ Đã có kết quả AI cho issue này. Không gọi lại AI.")
            description_wiki = cached["description_wiki"]
            ac_wiki = cached.get("ac_wiki", "")
        elif "wiki_content" in cached:
            # Backward compatibility for older cache shape
            st.info("ℹ️ Đã có kết quả AI cho issue này. Không gọi lại AI.")
            description_wiki = cached["wiki_content"]
            ac_wiki = ""
        else:
            cached = None
    if (
        not cached
        or cached.get("context") != project_context
        or cached.get("role") != role_for_prompt
        or cached.get("prompt_hash") != prompt_hash
    ):
        # Progress with modern styling
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(240, 249, 255, 0.9), rgba(236, 254, 255, 0.9)); 
                    border: 2px solid rgba(14, 165, 233, 0.3); border-radius: 12px; padding: 1.5rem; 
                    backdrop-filter: blur(8px); margin-bottom: 1.5rem; box-shadow: 0 2px 8px rgba(14, 165, 233, 0.1);">
            <div style="color: #0c4a6e; font-weight: 700; margin-bottom: 1rem; font-size: 1.05rem;">🔄 Đang xử lý...</div>
        """, unsafe_allow_html=True)
        
        progress = st.progress(0)
        status_text = st.empty()

        # Step 1
        status_text.markdown("**✅ Bước 1:** Đọc thông tin Issue")
        progress.progress(20)

        # Step 2
        status_text.markdown("**🔄 Bước 2:** AI đang generate nội dung...")
        progress.progress(40)

        ai = AIService()
        ai_content = ai.generate_content(
            summary, project_context, role_for_prompt, prompt_override
        )

        # Step 3
        status_text.markdown("**🔄 Bước 3:** Chuyển đổi Wiki Markup...")
        progress.progress(60)

        description_md, ac_md = split_markdown_sections(ai_content)
        description_wiki = markdown_to_wiki(description_md)
        ac_wiki = markdown_to_wiki(ac_md) if ac_md else ""

        # Cache result to prevent re-request on save
        st.session_state["ai_cache"][issue_key] = {
            "summary": summary,
            "description_wiki": description_wiki,
            "ac_wiki": ac_wiki,
            "context": project_context,
            "role": role_for_prompt,
            "prompt_hash": prompt_hash,
        }

        # Step 4
        status_text.markdown("**✅ Hoàn tất!**")
        progress.progress(100)
        
        st.markdown("</div>", unsafe_allow_html=True)

    # Editable Preview Section
    st.markdown("""
    <style>
        .stTextArea textarea {
            font-family: 'JetBrains Mono', 'Consolas', monospace !important;
            font-size: 0.92rem !important;
            line-height: 1.6 !important;
            background: linear-gradient(135deg, #ffffff 0%, #fefefe 100%) !important;
            border: 2px solid rgba(14, 165, 233, 0.25) !important;
            border-radius: 10px !important;
            color: #0f172a !important;
            padding: 1rem !important;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05) !important;
        }
        .stTextArea textarea:focus {
            border-color: #0ea5e9 !important;
            box-shadow: 0 0 0 3px rgba(14, 165, 233, 0.15), 0 2px 8px rgba(0, 0, 0, 0.08) !important;
            background: #ffffff !important;
        }
        .stTextArea textarea::placeholder {
            color: #94a3b8 !important;
        }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style="display: flex; align-items: center; gap: 0.5rem; margin: 1.5rem 0 0.75rem 0; 
                padding: 0.75rem 1rem; background: linear-gradient(135deg, rgba(14, 165, 233, 0.08), rgba(6, 182, 212, 0.08));
                border-left: 4px solid #0ea5e9; border-radius: 8px;">
        <span style="font-size: 1.3rem;">📄</span>
        <span style="font-weight: 700; color: #0c4a6e; font-size: 1.1rem; letter-spacing: -0.01em;">Description</span>
        <span style="color: #64748b; font-size: 0.85rem; margin-left: auto; font-weight: 500;">✏️ Có thể chỉnh sửa</span>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize editable content in session state if not exists
    if f"edit_desc_{issue_key}" not in st.session_state:
        st.session_state[f"edit_desc_{issue_key}"] = description_wiki
    
    edited_description = st.text_area(
        "Description",
        value=st.session_state[f"edit_desc_{issue_key}"],
        height=250,
        key=f"desc_editor_{issue_key}",
        label_visibility="collapsed"
    )
    # Update session state
    st.session_state[f"edit_desc_{issue_key}"] = edited_description

    st.markdown("""
    <div style="display: flex; align-items: center; gap: 0.5rem; margin: 1.5rem 0 0.75rem 0;
                padding: 0.75rem 1rem; background: linear-gradient(135deg, rgba(16, 185, 129, 0.08), rgba(20, 184, 166, 0.08));
                border-left: 4px solid #10b981; border-radius: 8px;">
        <span style="font-size: 1.3rem;">✅</span>
        <span style="font-weight: 700; color: #065f46; font-size: 1.1rem; letter-spacing: -0.01em;">Acceptance Criteria</span>
    </div>
    """, unsafe_allow_html=True)
    
    if f"edit_ac_{issue_key}" not in st.session_state:
        st.session_state[f"edit_ac_{issue_key}"] = ac_wiki
    
    if ac_wiki.strip() or st.session_state.get(f"edit_ac_{issue_key}", "").strip():
        edited_ac = st.text_area(
            "Acceptance Criteria",
            value=st.session_state[f"edit_ac_{issue_key}"],
            height=150,
            key=f"ac_editor_{issue_key}",
            label_visibility="collapsed"
        )
        st.session_state[f"edit_ac_{issue_key}"] = edited_ac
    else:
        st.info("ℹ️ Không tìm thấy Acceptance Criteria trong nội dung AI.")
        edited_ac = ""

    # Actions with modern button layout
    st.markdown("<div style='margin-top: 1.5rem;'></div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)

    with col1:
        if st.button("💾 Lưu vào Jira", type="primary", use_container_width=True, key=f"save_to_jira_{issue_key}"):
            # Use edited content from text areas
            final_description = st.session_state.get(f"edit_desc_{issue_key}", description_wiki)
            final_ac = st.session_state.get(f"edit_ac_{issue_key}", ac_wiki)
            
            success = jira.update_issue(
                key=issue_key,
                description=final_description,
                ac_field_id=AC_FIELD_ID,
                ac_content=final_ac,
            )
            if success:
                st.success(f"✅ Đã cập nhật {issue_key}!")
                st.balloons()
                # Clean up session state
                if f"edit_desc_{issue_key}" in st.session_state:
                    del st.session_state[f"edit_desc_{issue_key}"]
                if f"edit_ac_{issue_key}" in st.session_state:
                    del st.session_state[f"edit_ac_{issue_key}"]
                del st.session_state["selected_issue"]
                st.rerun()
            else:
                st.error("❌ Lỗi khi cập nhật!")

    with col2:
        if st.button("❌ Hủy", use_container_width=True, key=f"cancel_ai_{issue_key}"):
            # Clean up session state
            if f"edit_desc_{issue_key}" in st.session_state:
                del st.session_state[f"edit_desc_{issue_key}"]
            if f"edit_ac_{issue_key}" in st.session_state:
                del st.session_state[f"edit_ac_{issue_key}"]
            del st.session_state["selected_issue"]
            st.rerun()


if "selected_issue" in st.session_state:
    issue_key = st.session_state["selected_issue"]
    if hasattr(st, "dialog"):
        @st.dialog("🤖 AI Preview", width="large")
        def _ai_dialog() -> None:
            _render_ai_panel(issue_key)

        _ai_dialog()
    else:
        _render_ai_panel(issue_key)

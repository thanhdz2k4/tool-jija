# Jija Tool - Hướng dẫn Triển khai Web Application

> **Mục đích tài liệu**: Hướng dẫn từng bước để AI (Gemini/GPT) hoặc Developer triển khai ứng dụng web Jija Tool

---

## 1. TỔNG QUAN DỰ ÁN

### 1.1 Mô tả
Jija Tool là ứng dụng web Python cho phép:
- Đăng nhập bằng tài khoản Jira (https://work.horusjsc.com)
- Hiển thị danh sách Issues được gán cho user
- Mỗi Issue có nút 🤖 AI - click để tự động generate Description/Acceptance Criteria

### 1.2 Tech Stack
| Thành phần | Công nghệ | Phiên bản |
|------------|-----------|-----------|
| Frontend/UI | Streamlit | >= 1.30.0 |
| Jira API | atlassian-python-api | >= 3.41.0 |
| AI | Google Generative AI (Gemini) | >= 0.3.0 |
| Environment | python-dotenv | >= 1.0.0 |

---

## 2. CẤU TRÚC THƯ MỤC

Tạo cấu trúc thư mục sau:

```
Jija-tool/
├── src/
│   ├── app.py                      # Entry point chính
│   ├── config.py                   # Cấu hình
│   ├── pages/
│   │   ├── 1_Login.py              # Trang đăng nhập
│   │   └── 2_Dashboard.py          # Trang danh sách issues
│   └── services/
│       ├── __init__.py
│       ├── jira_service.py         # Kết nối Jira API
│       ├── ai_service.py           # Tạo nội dung bằng AI
│       └── converter_service.py    # Chuyển Markdown → Wiki
├── .env                            # Biến môi trường (KHÔNG commit)
├── .env.example                    # Mẫu biến môi trường
└── requirements.txt                # Dependencies
```

---

## 3. TỪNG BƯỚC TRIỂN KHAI

### BƯỚC 1: Tạo file requirements.txt

```txt
streamlit>=1.30.0
atlassian-python-api>=3.41.0
google-generativeai>=0.3.0
python-dotenv>=1.0.0
requests>=2.31.0
```

### BƯỚC 2: Tạo file .env.example

```env
# Jira Configuration
JIRA_URL=https://work.horusjsc.com

# Google AI Configuration
GOOGLE_API_KEY=your_gemini_api_key_here

# Jira Custom Field ID cho Acceptance Criteria
# Tìm bằng cách gọi: /rest/api/2/issue/{key}/editmeta
AC_FIELD_ID=customfield_10100
```

### BƯỚC 3: Tạo file src/config.py

```python
"""
Cấu hình ứng dụng - đọc từ biến môi trường
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Jira
JIRA_URL = os.getenv("JIRA_URL", "https://work.horusjsc.com")

# AI
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Custom Fields
AC_FIELD_ID = os.getenv("AC_FIELD_ID", "customfield_10100")

# Prompt Template cho AI
SYSTEM_PROMPT = """
Bạn là BA/PO chuyên nghiệp. Chuyển đổi Summary sau thành tài liệu kỹ thuật:

**Cấu trúc bắt buộc:**
## Context
[Giải thích TẠI SAO cần làm task này, giá trị mang lại]

## Requirements  
[Liệt kê các bước thực hiện CHI TIẾT kèm CON SỐ cụ thể như: số API, số test, thời gian]

## Acceptance Criteria
- [ ] Tiêu chí 1 có thể đo lường
- [ ] Tiêu chí 2 có thể đo lường
- [ ] Tiêu chí 3 có thể đo lường

**Quy tắc:**
- Viết văn xuôi, tránh gạch đầu dòng khô khan
- PHẢI có số liệu cụ thể
- Nêu độ khó và level nhân sự cần

**Summary cần xử lý:** {summary}
"""
```

### BƯỚC 4: Tạo file src/services/__init__.py

```python
# Empty file to make this a Python package
```

### BƯỚC 5: Tạo file src/services/jira_service.py

```python
"""
Service kết nối và thao tác với Jira API
"""
from atlassian import Jira
from typing import List, Dict, Optional


class JiraService:
    """Wrapper cho Jira API"""
    
    def __init__(self, url: str, username: str = None, token: str = None):
        self.url = url
        self.username = username
        self.token = token
        self.client: Optional[Jira] = None
    
    def authenticate(self, username: str, token: str) -> bool:
        """
        Xác thực với Jira Server
        
        Args:
            username: Jira username
            token: API Token hoặc password
            
        Returns:
            True nếu thành công, False nếu thất bại
        """
        try:
            self.client = Jira(
                url=self.url,
                username=username,
                password=token
            )
            # Test connection bằng cách lấy thông tin user
            self.client.myself()
            self.username = username
            self.token = token
            return True
        except Exception as e:
            print(f"Authentication failed: {e}")
            return False
    
    def get_my_issues(self, max_results: int = 50) -> List[Dict]:
        """
        Lấy danh sách issues được gán cho user đang đăng nhập
        
        Args:
            max_results: Số lượng tối đa issues trả về
            
        Returns:
            List các issue dạng dict với key, summary, status
        """
        if not self.client:
            return []
        
        try:
            # JQL query lấy issues assigned to me, chưa done
            jql = "assignee = currentUser() AND status != Done ORDER BY updated DESC"
            
            issues = self.client.jql(jql, limit=max_results)
            
            result = []
            for issue in issues.get("issues", []):
                result.append({
                    "key": issue["key"],
                    "summary": issue["fields"]["summary"],
                    "status": issue["fields"]["status"]["name"],
                    "description": issue["fields"].get("description", ""),
                })
            
            return result
        except Exception as e:
            print(f"Error fetching issues: {e}")
            return []
    
    def get_issue(self, key: str) -> Optional[Dict]:
        """
        Lấy chi tiết một issue theo key
        
        Args:
            key: Issue key (VD: AR-483)
            
        Returns:
            Dict chứa thông tin issue hoặc None
        """
        if not self.client:
            return None
        
        try:
            return self.client.issue(key)
        except Exception as e:
            print(f"Error fetching issue {key}: {e}")
            return None
    
    def update_issue(self, key: str, description: str, ac_field_id: str, ac_content: str) -> bool:
        """
        Cập nhật Description và Acceptance Criteria của issue
        
        Args:
            key: Issue key
            description: Nội dung Description mới
            ac_field_id: ID của custom field Acceptance Criteria
            ac_content: Nội dung AC mới
            
        Returns:
            True nếu thành công
        """
        if not self.client:
            return False
        
        try:
            fields = {
                "description": description,
                ac_field_id: ac_content
            }
            self.client.update_issue_field(key, fields)
            return True
        except Exception as e:
            print(f"Error updating issue {key}: {e}")
            return False
```

### BƯỚC 6: Tạo file src/services/ai_service.py

```python
"""
Service tạo nội dung bằng Google Gemini AI
"""
import google.generativeai as genai
from src.config import GOOGLE_API_KEY, SYSTEM_PROMPT


class AIService:
    """Wrapper cho Google Gemini AI"""
    
    def __init__(self):
        if GOOGLE_API_KEY:
            genai.configure(api_key=GOOGLE_API_KEY)
            self.model = genai.GenerativeModel(
                'gemini-1.5-flash',
                generation_config={
                    'temperature': 0.3,  # Thấp để tăng độ chính xác
                    'top_p': 0.9,
                    'max_output_tokens': 2048
                }
            )
        else:
            self.model = None
    
    def generate_content(self, summary: str) -> str:
        """
        Tạo Description và AC từ Summary
        
        Args:
            summary: Tiêu đề task từ Jira
            
        Returns:
            Nội dung Markdown với Context/Requirements/AC
        """
        if not self.model:
            return "❌ Lỗi: GOOGLE_API_KEY chưa được cấu hình"
        
        try:
            prompt = SYSTEM_PROMPT.format(summary=summary)
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"❌ Lỗi AI: {str(e)}"
```

### BƯỚC 7: Tạo file src/services/converter_service.py

```python
"""
Chuyển đổi Markdown sang Jira Wiki Markup
"""
import re


def markdown_to_wiki(markdown_text: str) -> str:
    """
    Chuyển đổi Markdown sang Jira Wiki Markup
    
    Jira Server v10007 sử dụng Wiki Markup, không phải Markdown.
    
    Args:
        markdown_text: Nội dung Markdown từ AI
        
    Returns:
        Nội dung Wiki Markup cho Jira
    """
    result = markdown_text
    
    # Headers (xử lý theo thứ tự h3 → h2 → h1)
    result = re.sub(r'^### (.+)$', r'h3. \1', result, flags=re.MULTILINE)
    result = re.sub(r'^## (.+)$', r'h2. \1', result, flags=re.MULTILINE)
    result = re.sub(r'^# (.+)$', r'h1. \1', result, flags=re.MULTILINE)
    
    # Bold: **text** → *text*
    result = re.sub(r'\*\*(.+?)\*\*', r'*\1*', result)
    
    # Unordered lists: - item → * item
    result = re.sub(r'^- (.+)$', r'* \1', result, flags=re.MULTILINE)
    
    # Checklist unchecked: - [ ] → * (!)
    result = re.sub(r'^\* \[ \] (.+)$', r'* (!) \1', result, flags=re.MULTILINE)
    
    # Checklist checked: - [x] → * (/)
    result = re.sub(r'^\* \[x\] (.+)$', r'* (/) \1', result, flags=re.MULTILINE)
    
    # Code blocks: ```lang → {code:lang}
    result = re.sub(
        r'```(\w*)\n(.*?)```',
        r'{code:\1}\n\2{code}',
        result,
        flags=re.DOTALL
    )
    
    # Inline code: `text` → {{text}}
    result = re.sub(r'`([^`]+)`', r'{{\1}}', result)
    
    # Links: [text](url) → [text|url]
    result = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'[\1|\2]', result)
    
    return result
```

### BƯỚC 8: Tạo file src/app.py (Entry Point)

```python
"""
Jija Tool - Entry Point
Chạy: streamlit run src/app.py
"""
import streamlit as st

st.set_page_config(
    page_title="Jija Tool",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Redirect to Login page
st.switch_page("pages/1_Login.py")
```

### BƯỚC 9: Tạo file src/pages/1_Login.py

```python
"""
Trang đăng nhập Jira
"""
import streamlit as st
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.jira_service import JiraService
from config import JIRA_URL

st.set_page_config(page_title="Jija Tool - Đăng nhập", page_icon="🔐")

# Header
st.markdown("""
<div style="text-align: center; padding: 2rem 0;">
    <h1>🤖 JIJA TOOL</h1>
    <p style="color: gray;">AI-Powered Jira Automation</p>
</div>
""", unsafe_allow_html=True)

# Login Form
with st.form("login_form"):
    st.markdown("### 🔐 Đăng nhập Jira")
    
    username = st.text_input(
        "👤 Username", 
        placeholder="Nhập username Jira của bạn"
    )
    
    token = st.text_input(
        "🔑 API Token / Password",
        type="password",
        placeholder="Nhập API Token hoặc Password"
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
                    st.session_state['authenticated'] = True
                    st.session_state['username'] = username
                    st.session_state['jira'] = jira
                    
                    st.success("✅ Đăng nhập thành công!")
                    st.switch_page("pages/2_Dashboard.py")
                else:
                    st.error("❌ Sai thông tin đăng nhập! Kiểm tra lại username và token.")

# Help info
st.markdown("---")
st.info("""
**💡 Cách lấy API Token:**
1. Đăng nhập Jira tại https://work.horusjsc.com
2. Vào **Profile** → **Security** → **API Token**
3. Tạo token mới và copy vào đây
""")
```

### BƯỚC 10: Tạo file src/pages/2_Dashboard.py

```python
"""
Trang dashboard hiển thị issues và nút AI
"""
import streamlit as st
import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.ai_service import AIService
from services.converter_service import markdown_to_wiki
from config import AC_FIELD_ID

# Check authentication
if not st.session_state.get('authenticated'):
    st.switch_page("pages/1_Login.py")

st.set_page_config(
    page_title="Jija Tool - Dashboard",
    page_icon="📋",
    layout="wide"
)

# Get services from session
jira = st.session_state['jira']
username = st.session_state['username']

# Header
col1, col2, col3 = st.columns([6, 1, 1])
with col1:
    st.title("📋 My Issues")
with col2:
    if st.button("🔄 Refresh"):
        st.rerun()
with col3:
    if st.button("🚪 Logout"):
        st.session_state.clear()
        st.switch_page("pages/1_Login.py")

# Welcome message
st.markdown(f"👤 Xin chào, **{username}**!")

# Fetch issues
with st.spinner("Đang tải issues..."):
    issues = jira.get_my_issues()

st.info(f"📊 Bạn có **{len(issues)}** issues được gán")

# Search
search = st.text_input("🔍 Tìm kiếm issue...", placeholder="Nhập key hoặc summary")

# Issues table header
st.markdown("---")
cols = st.columns([1, 4, 1.5, 1])
with cols[0]:
    st.markdown("**Key**")
with cols[1]:
    st.markdown("**Summary**")
with cols[2]:
    st.markdown("**Status**")
with cols[3]:
    st.markdown("**AI**")

st.markdown("---")

# Issues list
for issue in issues:
    # Filter by search
    if search:
        if search.lower() not in issue['key'].lower() and search.lower() not in issue['summary'].lower():
            continue
    
    cols = st.columns([1, 4, 1.5, 1])
    
    with cols[0]:
        st.markdown(f"**{issue['key']}**")
    
    with cols[1]:
        summary = issue['summary']
        if len(summary) > 60:
            summary = summary[:60] + "..."
        st.write(summary)
    
    with cols[2]:
        status = issue['status']
        status_emoji = {
            "To Do": "🟡",
            "In Progress": "🔵", 
            "Done": "🟢",
            "Review": "🟣"
        }
        emoji = status_emoji.get(status, "⚪")
        st.write(f"{emoji} {status}")
    
    with cols[3]:
        if st.button("🤖", key=f"ai_{issue['key']}", help="Tạo nội dung bằng AI"):
            st.session_state['selected_issue'] = issue['key']
    
    st.markdown("---")

# AI Processing Modal
if 'selected_issue' in st.session_state:
    issue_key = st.session_state['selected_issue']
    
    st.markdown(f"## 🤖 AI đang xử lý: {issue_key}")
    
    # Get issue details
    issue_data = jira.get_issue(issue_key)
    summary = issue_data['fields']['summary']
    
    st.markdown(f"**Summary:** {summary}")
    
    # Progress
    progress = st.progress(0)
    status_text = st.empty()
    
    # Step 1
    status_text.write("✅ Bước 1: Đọc thông tin Issue")
    progress.progress(20)
    
    # Step 2
    status_text.write("🔄 Bước 2: AI đang generate nội dung...")
    progress.progress(40)
    
    ai = AIService()
    ai_content = ai.generate_content(summary)
    
    # Step 3
    status_text.write("🔄 Bước 3: Chuyển đổi Wiki Markup...")
    progress.progress(60)
    
    wiki_content = markdown_to_wiki(ai_content)
    
    # Step 4
    status_text.write("✅ Hoàn tất!")
    progress.progress(100)
    
    # Preview
    st.markdown("### 📄 Preview nội dung")
    st.code(wiki_content, language="text")
    
    # Actions
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("💾 Lưu vào Jira", type="primary", use_container_width=True):
            success = jira.update_issue(
                key=issue_key,
                description=wiki_content,
                ac_field_id=AC_FIELD_ID,
                ac_content=wiki_content
            )
            if success:
                st.success(f"✅ Đã cập nhật {issue_key}!")
                st.balloons()
                del st.session_state['selected_issue']
                st.rerun()
            else:
                st.error("❌ Lỗi khi cập nhật!")
    
    with col2:
        if st.button("✏️ Chỉnh sửa", use_container_width=True):
            st.session_state['edit_content'] = wiki_content
    
    with col3:
        if st.button("❌ Hủy", use_container_width=True):
            del st.session_state['selected_issue']
            st.rerun()
```

---

## 4. CÁCH CHẠY ỨNG DỤNG

### Bước 1: Cài đặt dependencies
```bash
cd Jija-tool
pip install -r requirements.txt
```

### Bước 2: Tạo file .env
```bash
cp .env.example .env
# Sau đó sửa file .env, thêm GOOGLE_API_KEY thực
```

### Bước 3: Chạy ứng dụng
```bash
streamlit run src/app.py
```

### Bước 4: Truy cập
Mở trình duyệt: http://localhost:8501

---

## 5. LUỒNG HOẠT ĐỘNG

```
1. User mở http://localhost:8501
      ↓
2. Hiển thị trang Login
      ↓
3. User nhập username + API Token → Click "Đăng nhập"
      ↓
4. Gọi Jira API /rest/api/2/myself để xác thực
      ↓
5. Nếu OK → Lưu session → Chuyển sang Dashboard
      ↓
6. Dashboard gọi JQL: "assignee = currentUser()"
      ↓
7. Hiển thị danh sách Issues với nút 🤖 mỗi dòng
      ↓
8. User click 🤖 trên issue AR-483
      ↓
9. Đọc Summary của AR-483
      ↓
10. Gọi Gemini AI với prompt template → sinh nội dung Markdown
      ↓
11. Chuyển Markdown → Wiki Markup
      ↓
12. Hiển thị preview cho user xem
      ↓
13. User click "💾 Lưu vào Jira"
      ↓
14. Gọi PUT /rest/api/2/issue/AR-483 với fields mới
      ↓
15. Hiện thông báo thành công ✅
```

---

## 6. LƯU Ý QUAN TRỌNG

### 6.1 Về Jira API Token
- Lấy tại: https://work.horusjsc.com → Profile → Security → API Token
- Token phải có quyền Write cho project

### 6.2 Về Custom Field ID
- Acceptance Criteria là custom field, mỗi Jira có ID khác nhau
- Tìm ID bằng cách gọi: `GET /rest/api/2/issue/{key}/editmeta`
- Mặc định: `customfield_10100`

### 6.3 Về Wiki Markup
- Jira Server v10007 KHÔNG dùng Markdown
- Phải chuyển đổi sang Wiki Markup trước khi cập nhật
- VD: `## Heading` → `h2. Heading`

### 6.4 Về Google API Key
- Đăng ký tại: https://aistudio.google.com/
- Sử dụng model: `gemini-1.5-flash`

---

**Phiên bản**: 1.0.0  
**Cập nhật**: 2026-02-03
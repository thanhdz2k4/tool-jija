# Jija Tool - Công cụ Tự động hóa Jira bằng AI

## Mục lục
1. [Tổng quan dự án](#tổng-quan-dự-án)
2. [Cấu trúc dự án](#cấu-trúc-dự-án)
3. [Kiến trúc hệ thống](#kiến-trúc-hệ-thống)
4. [Hướng dẫn triển khai](#hướng-dẫn-triển-khai)
5. [API Reference](#api-reference)
6. [Hướng dẫn sử dụng AI Gemini](#hướng-dẫn-sử-dụng-ai-gemini)

---

## Tổng quan dự án

### Mục đích
**Jija Tool** là công cụ Python tự động hóa việc cập nhật Jira Issues bằng AI, giúp:
- Tự động viết **Description** và **Acceptance Criteria** cho Jira Tasks
- Đảm bảo tuân thủ chuẩn định dạng để hệ thống AI chấm điểm Story Point
- Tiết kiệm thời gian cho developers khi tạo/cập nhật tasks

### Vấn đề cần giải quyết
Theo chính sách mới từ 01/01/2026, hệ thống chấm điểm AI yêu cầu các task phải có:
- **Context**: Mô tả bối cảnh, lý do thực hiện task
- **Requirements**: Yêu cầu kỹ thuật chi tiết, có định lượng
- **Acceptance Criteria**: Tiêu chí nghiệm thu cụ thể

> ⚠️ **Quan trọng**: Task thiếu thông tin sẽ bị hệ thống gán 0 điểm Story Point

### Jira Server Target
- **URL**: https://work.horusjsc.com/
- **Phiên bản**: Jira Server/Data Center v10007
- **Định dạng văn bản**: Wiki Markup (không phải Markdown thuần)

---

## Cấu trúc dự án

```
Jija-tool/
├── Docs/
│   ├── README.md                 # Tài liệu này - Tổng quan dự án
│   ├── architecture.md           # Chi tiết kiến trúc và code Python cơ bản
│   ├── context.md                # Bối cảnh chi tiết, chiến lược prompting
│   └── api.html                  # Tài liệu Jira REST API v10007 (Atlassian)
│
├── src/                          # [CẦN TẠO] Source code chính
│   ├── main.py                   # Entry point ứng dụng
│   ├── config.py                 # Cấu hình và biến môi trường
│   │
│   ├── jira/                     # Module tương tác Jira API
│   │   ├── __init__.py
│   │   ├── client.py             # Jira API client wrapper
│   │   ├── issue_service.py      # CRUD operations cho Issues
│   │   └── field_mapper.py       # Ánh xạ custom fields
│   │
│   ├── ai/                       # Module xử lý AI/LLM
│   │   ├── __init__.py
│   │   ├── prompt_builder.py     # Xây dựng prompts theo CO-STAR
│   │   ├── llm_client.py         # Client cho OpenAI/Gemini
│   │   └── response_parser.py    # Parse và validate AI response
│   │
│   ├── converters/               # Chuyển đổi định dạng
│   │   ├── __init__.py
│   │   └── markdown_to_wiki.py   # Markdown -> Wiki Markup converter
│   │
│   └── validators/               # Validation layer
│       ├── __init__.py
│       ├── policy_validator.py   # Kiểm tra tuân thủ chính sách
│       └── summary_validator.py  # Validate format Summary
│
├── prompts/                      # [CẦN TẠO] Prompt templates
│   ├── system_prompt.txt         # System prompt cho AI
│   ├── context_template.txt      # Template cho Context generation
│   └── requirements_template.txt # Template cho Requirements
│
├── tests/                        # [CẦN TẠO] Unit tests
│   ├── test_jira_client.py
│   ├── test_ai_service.py
│   └── test_converters.py
│
├── .env.example                  # [CẦN TẠO] Template biến môi trường
├── requirements.txt              # [CẦN TẠO] Python dependencies
└── README.md                     # Quick start guide
```

---

## Kiến trúc hệ thống

### Sơ đồ luồng dữ liệu

```mermaid
flowchart TD
    subgraph Frontend["🖥️ Frontend (Streamlit/CLI)"]
        A[User Input: Issue Key]
        B[Review & Edit Panel]
        C[Confirm Update]
    end

    subgraph Backend["⚙️ Backend (Python)"]
        D[Jira API Wrapper]
        E[AI Orchestration Layer]
        F[Policy Validator]
        G[Format Converter]
    end

    subgraph External["🌐 External Services"]
        H[(Jira Server\nwork.horusjsc.com)]
        I[LLM Provider\nGemini/OpenAI]
    end

    A --> D
    D -->|GET Issue Summary| H
    D -->|Summary + Context| E
    E -->|Prompt| I
    I -->|AI Response| E
    E --> F
    F -->|Validated Content| G
    G -->|Wiki Markup| B
    B --> C
    C -->|PUT Request| D
    D -->|Update Fields| H
```

### 3 Lớp chính

| Lớp | Chức năng | Công nghệ |
|-----|-----------|-----------|
| **Frontend** | Nhập Issue Key, hiển thị và chỉnh sửa nội dung AI tạo ra | Streamlit/Mesop/CLI |
| **Backend** | Kết nối Jira API, orchestrate AI, validate & convert | Python + FastAPI |
| **AI Layer** | Tạo nội dung Description/AC theo chuẩn CO-STAR | OpenAI/Gemini API |

---

## Hướng dẫn triển khai

### Giai đoạn 1: Thiết lập môi trường (Tuần 1)

#### 1.1 Cài đặt dependencies
```bash
pip install atlassian-python-api openai python-dotenv streamlit
```

#### 1.2 Tạo file `.env`
```env
# Jira Configuration
JIRA_URL=https://work.horusjsc.com
JIRA_USERNAME=your_username
JIRA_API_TOKEN=your_personal_access_token

# AI Configuration
OPENAI_API_KEY=your_openai_key
# hoặc
GOOGLE_API_KEY=your_gemini_key

# Custom Fields (tìm từ editmeta API)
AC_CUSTOM_FIELD_ID=customfield_10100
```

#### 1.3 Tìm ID Custom Field "Acceptance Criteria"
```python
from atlassian import Jira

jira = Jira(
    url='https://work.horusjsc.com',
    username='your_username',
    password='your_api_token'
)

# Lấy metadata của một issue bất kỳ
meta = jira.get_issue_editmeta('AR-483')
print(meta)  # Tìm field có name = "Acceptance Criteria"
```

### Giai đoạn 2: Tích hợp AI (Tuần 2)

#### 2.1 Prompt template theo CO-STAR
```python
SYSTEM_PROMPT = """
Bạn là một chuyên gia Business Analyst/Product Owner tại công ty phần mềm.

CONTEXT: Bạn đang làm việc với dự án {project_name}. 
Project Overview: {project_overview}

OBJECTIVE: Chuyển đổi tiêu đề task sau thành tài liệu kỹ thuật Markdown gồm 3 phần:
- Context: Giải thích bối cảnh và giá trị của task
- Requirements: Liệt kê các bước thực hiện CHI TIẾT với CON SỐ cụ thể
- Acceptance Criteria: Checklist có thể đo lường

STYLE: Viết dưới dạng văn xuôi (prose), không dùng quá nhiều gạch đầu dòng.

CONSTRAINT: 
- PHẢI bao gồm số liệu cụ thể (số lượng API, unit test, etc.)
- PHẢI nêu rõ độ khó và rủi ro tiềm ẩn
- KẾT QUẢ trả về phải theo định dạng Markdown

TIÊU ĐỀ TASK: {task_summary}
"""
```

#### 2.2 Code tạo nội dung AI
```python
import google.generativeai as genai
from config import GOOGLE_API_KEY

genai.configure(api_key=GOOGLE_API_KEY)

def generate_description(task_summary: str, project_overview: str) -> str:
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = SYSTEM_PROMPT.format(
        project_name="AI Recruitment",
        project_overview=project_overview,
        task_summary=task_summary
    )
    
    response = model.generate_content(prompt)
    return response.text
```

### Giai đoạn 3: Converter & Validator (Tuần 3)

#### 3.1 Markdown to Wiki Markup Converter
```python
def markdown_to_wiki(markdown_text: str) -> str:
    """Chuyển đổi Markdown sang Jira Wiki Markup."""
    
    # Headers
    result = markdown_text
    result = re.sub(r'^### (.+)$', r'h3. \1', result, flags=re.MULTILINE)
    result = re.sub(r'^## (.+)$', r'h2. \1', result, flags=re.MULTILINE)
    result = re.sub(r'^# (.+)$', r'h1. \1', result, flags=re.MULTILINE)
    
    # Bold
    result = re.sub(r'\*\*(.+?)\*\*', r'*\1*', result)
    
    # Lists
    result = re.sub(r'^- (.+)$', r'* \1', result, flags=re.MULTILINE)
    
    # Checklist
    result = re.sub(r'^- \[ \] (.+)$', r'* (!) \1', result, flags=re.MULTILINE)
    result = re.sub(r'^- \[x\] (.+)$', r'* (/) \1', result, flags=re.MULTILINE)
    
    # Code blocks
    result = re.sub(r'```(\w*)\n(.*?)```', r'{code:\1}\n\2{code}', result, flags=re.DOTALL)
    
    return result
```

#### 3.2 Summary Validator
```python
import re

VALID_ROLES = ['BE', 'FE', 'QC', 'BA', 'DevOps', 'PM', 'Designer']

def validate_summary(summary: str) -> tuple[bool, str]:
    """
    Validate format: [Role] Task Name - Description
    
    Returns:
        (is_valid, error_message)
    """
    pattern = r'^\[(' + '|'.join(VALID_ROLES) + r')\]\s+.+'
    
    if not re.match(pattern, summary):
        return False, f"Summary phải bắt đầu bằng [{'/'.join(VALID_ROLES)}] Task Name"
    
    return True, ""
```

### Giai đoạn 4: Tích hợp hoàn chỉnh (Tuần 4)

#### 4.1 Main Application Flow
```python
from atlassian import Jira
from ai.prompt_builder import generate_description
from converters.markdown_to_wiki import markdown_to_wiki
from validators.policy_validator import validate_summary
from config import JIRA_URL, JIRA_USERNAME, JIRA_API_TOKEN, AC_CUSTOM_FIELD_ID

def process_issue(issue_key: str, project_overview: str):
    # 1. Kết nối Jira
    jira = Jira(url=JIRA_URL, username=JIRA_USERNAME, password=JIRA_API_TOKEN)
    
    # 2. Lấy thông tin issue
    issue = jira.issue(issue_key)
    summary = issue['fields']['summary']
    
    # 3. Validate summary format
    is_valid, error = validate_summary(summary)
    if not is_valid:
        return {"error": error}
    
    # 4. Gọi AI tạo nội dung
    ai_content = generate_description(summary, project_overview)
    
    # 5. Chuyển đổi sang Wiki Markup
    wiki_content = markdown_to_wiki(ai_content)
    
    # 6. Cập nhật Jira
    fields = {
        "description": wiki_content,
        AC_CUSTOM_FIELD_ID: wiki_content  # AC cũng dùng cùng content
    }
    
    jira.update_issue_field(issue_key, fields)
    
    return {"success": True, "content": wiki_content}
```

---

## API Reference

### Jira REST API v10007 Endpoints quan trọng

| Endpoint | Method | Mô tả |
|----------|--------|-------|
| `/rest/api/2/issue/{issueIdOrKey}` | GET | Lấy thông tin issue |
| `/rest/api/2/issue/{issueIdOrKey}` | PUT | Cập nhật issue fields |
| `/rest/api/2/issue/{issueIdOrKey}/editmeta` | GET | Lấy metadata (tìm custom field IDs) |
| `/rest/api/2/myself` | GET | Kiểm tra authentication |

### Cấu trúc Request Update Issue
```json
{
  "fields": {
    "description": "Nội dung Description (Wiki Markup)",
    "customfield_10100": "Nội dung Acceptance Criteria"
  }
}
```

### Hoặc dùng update operations
```json
{
  "update": {
    "description": [{"set": "Nội dung mới"}],
    "customfield_10100": [{"set": "AC mới"}]
  }
}
```

> 📚 **Chi tiết đầy đủ**: Xem file [api.html](./api.html) để có tài liệu API reference đầy đủ từ Atlassian

---

## Hướng dẫn sử dụng AI Gemini

Để AI Gemini có thể hỗ trợ update issues cho dự án này, hãy cung cấp context sau:

### Prompt Template cho Gemini
```
Tôi đang làm việc với dự án Jija Tool - công cụ Python tự động cập nhật Jira Issues.

**Thông tin hệ thống:**
- Jira URL: https://work.horusjsc.com/
- Jira Version: Server v10007  
- Text Renderer: Wiki Markup (KHÔNG PHẢI Markdown)

**Issue cần update:**
- Issue Key: [AR-XXX]
- Summary hiện tại: [Copy summary từ Jira]

**Yêu cầu:**
Hãy tạo nội dung cho Description và Acceptance Criteria theo cấu trúc:

## Context
[Giải thích bối cảnh, lý do tại sao cần làm task này]

## Requirements
[Liệt kê các bước thực hiện CHI TIẾT kèm CON SỐ cụ thể]

## Acceptance Criteria
- [ ] [Tiêu chí có thể đo lường được]
- [ ] [Tiêu chí khác]

**Lưu ý:**
- Viết dạng văn xuôi (prose) để thân thiện với AI chấm điểm
- PHẢI có số liệu cụ thể (số API, số test case, etc.)
- Nêu rõ độ khó và rủi ro tiềm ẩn
```

### Ví dụ Issue Mẫu

**Input (Summary):**
```
[BE] Tích hợp Facebook API - Đăng bài tuyển dụng lên Fanpage
```

**Output mong đợi (Description + AC):**
```markdown
## Context
Để mở rộng kênh tuyển dụng và tiếp cận ứng viên tiềm năng, hệ thống cần tích hợp 
với Facebook Graph API. Việc này cho phép tự động đăng bài tuyển dụng từ hệ thống 
lên Fanpage công ty, giảm thời gian thao tác thủ công của bộ phận HR.

## Requirements
1. Nghiên cứu tài liệu Facebook Graph API v18.0 (ước tính 4 giờ)
2. Đăng ký và cấu hình Facebook Developer App
3. Triển khai 3 endpoint backend:
   - POST /api/facebook/auth - Xử lý OAuth flow
   - POST /api/facebook/publish - Đăng bài lên Fanpage  
   - GET /api/facebook/status - Kiểm tra trạng thái bài đăng
4. Viết 8 unit tests covering 80% logic controller
5. Xử lý token refresh khi hết hạn (error code 190)

## Acceptance Criteria
- [ ] OAuth flow hoạt động, lấy được Page Access Token
- [ ] Đăng bài text + hình ảnh thành công lên Fanpage staging
- [ ] Xử lý được 3 loại error chính: 190 (token), 200 (permission), 368 (spam)
- [ ] Coverage test >= 80%
- [ ] Tài liệu API đầy đủ trong Swagger
```

---

## Tài liệu tham khảo

| File | Mô tả |
|------|-------|
| [architecture.md](./architecture.md) | Chi tiết cách triển khai logic AI và code Python |
| [context.md](./context.md) | Bối cảnh chính sách, chiến lược prompting CO-STAR |
| [api.html](./api.html) | Tài liệu Jira REST API v10007 đầy đủ từ Atlassian |

---

## Checklist triển khai

- [ ] Cài đặt Python 3.10+ và dependencies
- [ ] Tạo Personal Access Token trên Jira
- [ ] Tìm ID của custom field "Acceptance Criteria"  
- [ ] Cấu hình API key cho LLM (OpenAI/Gemini)
- [ ] Viết và test Markdown to Wiki converter
- [ ] Xây dựng Streamlit UI hoặc CLI
- [ ] Test end-to-end với 1 issue thực tế
- [ ] Deploy lên server (optional)

---

**Phiên bản**: 1.0.0  
**Cập nhật lần cuối**: 2026-02-03  
**Tác giả**: AI Documentation Team

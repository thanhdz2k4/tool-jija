"""
Cấu hình ứng dụng - đọc từ biến môi trường
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Jira
JIRA_URL = os.getenv("JIRA_URL", "https://work.horusjsc.com")

# Gemini via Vertex AI REST (API key in query)
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_BASE_URL = os.getenv("GEMINI_BASE_URL", "https://aiplatform.googleapis.com/v1")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-pro")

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
- Không được thêm lời chào, lời giới thiệu, hoặc câu mở đầu kiểu hội thoại
- Chỉ viết nội dung phù hợp VAI TRÒ được cung cấp, không đề cập hay phân công vai trò khác

**Vai trò người dùng:**
{user_role}

**Project Context (bối cảnh dự án):**
{project_context}

**Summary cần xử lý:** {summary}
"""

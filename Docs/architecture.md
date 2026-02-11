Dưới đây là hướng dẫn chi tiết về cách triển khai phần logic AI (Prompting) và mã nguồn Python sử dụng Jira API v10007 để tự động cập nhật nội dung dựa trên hình ảnh bạn đã cung cấp.

1. Cách triển khai Logic AI (Prompting Strategy)
Để AI có thể tự động viết đúng "ngữ cảnh" và "tiêu chí nghiệm thu" như yêu cầu trong chính sách mới, bạn cần xây dựng một Prompt System đóng vai trò là một chuyên gia BA/PO.

Cấu trúc Prompt tối ưu (theo khung CO-STAR):

Context (Bối cảnh): Cung cấp tiêu đề task hiện tại. Ví dụ từ ảnh: - Tôi muốn tìm hiểu cách liên kết với Facebook để đăng bài tuyển.

Objective (Mục tiêu): Chuyển đổi tiêu đề này thành bản mô tả kỹ thuật Markdown gồm 3 phần: Context, Requirements, Acceptance Criteria (AC).

Style (Phong cách): Viết dưới dạng văn xuôi (prose) để thân thiện với hệ thống chấm điểm AI.

Constraint (Ràng buộc): Phải nêu rõ số lượng API hoặc các bước kỹ thuật cụ thể (ví dụ: số lượng endpoint cần gọi) để định lượng khối lượng công việc.

2. Triển khai Jira API v10007 với Python
Trong phiên bản v10007 (thường là Jira Server/Data Center), các trường như Description là mặc định, nhưng Acceptance Criteria thường là một Custom Field.

Bước 1: Xác định ID của trường Acceptance Criteria
Vì mỗi hệ thống Jira có mã ID khác nhau cho các trường tùy chỉnh, bạn cần tìm ID này bằng cách truy cập URL: https://<ten_mien_jira>/rest/api/2/issue/AR-483/editmeta. Tìm trong kết quả trường có tên "Acceptance Criteria", mã của nó sẽ có dạng customfield_XXXXX.

Bước 2: Mã nguồn Python thực thi
Bạn nên sử dụng thư viện atlassian-python-api vì tính ổn định và hỗ trợ tốt cho Jira Server.

Python
from atlassian import Jira
import openai # Hoặc thư viện AI bạn dùng

# 1. Cấu hình kết nối
jira = Jira(
    url='https://your-jira-domain.com',
    username='your_username',
    password='your_api_token_or_password'
)

issue_key = "AR-483"

# 2. Lấy thông tin task để làm ngữ cảnh cho AI
issue = jira.issue(issue_key)
summary = issue['fields']['summary'] # " - Tôi muốn tìm hiểu cách liên kết với Facebook..."

# 3. Gọi AI để tạo nội dung (giả lập)
# Prompt nên chứa thông tin Summary và Project Overview của bạn
ai_response = """
## Context
Để mở rộng kênh tuyển dụng, hệ thống cần tích hợp API của Facebook...

## Requirements
1. Nghiên cứu tài liệu Graph API của Facebook.
2. Khởi tạo ứng dụng trên Facebook Developer Portal.
3. Viết 2 endpoint backend để xử lý OAuth token.

## Acceptance Criteria
- [ ] Đăng bài thành công từ backend lên Fanpage.
- [ ] Xử lý lỗi token hết hạn (error 190).
"""

# 4. Cập nhật vào Jira
# Lưu ý: Với v10007, nếu AI trả về Markdown, bạn nên dùng 
# các hàm replace đơn giản để chuyển sang Wiki Markup (vd: ## thành h2.) [7]
fields = {
    "description": ai_response,
    "customfield_10100": ai_response # Thay ID đúng của Acceptance Criteria vào đây
}

jira.update_issue_field(issue_key, fields)
print(f"Đã cập nhật thành công {issue_key}")
3. Các lưu ý quan trọng khi triển khai
Xử lý định dạng văn bản: Jira Server v10007 sử dụng Wiki Style Renderer (như thấy trong ảnh có nút "Visual/Text") . Nếu bạn gửi Markdown thuần (ví dụ: **Chữ đậm**), Jira có thể hiển thị nguyên văn thay vì in đậm. Hãy yêu cầu AI trả về định dạng Wiki Markup hoặc sử dụng hàm chuyển đổi trong Python.

Tuân thủ cấu trúc Summary: Như trong ảnh bạn cung cấp, Summary đã có tiền tố ``. Đây là cấu trúc bắt buộc để AI chấm điểm có thể phân loại vai trò. Công cụ của bạn nên có bước kiểm tra (validation) xem người dùng có nhập đúng định dạng này không trước khi cho phép AI viết tiếp.

Định lượng Requirements: Để không bị hệ thống chấm 0 điểm, AI của bạn khi viết phần Requirements phải liệt kê các con số cụ thể (ví dụ: số lượng Unit Test, số lượng API tích hợp) thay vì chỉ viết chung chung là "viết code".

Bảo mật: Không để mật khẩu Jira trực tiếp trong code. Hãy sử dụng biến môi trường hoặc file .env để lưu trữ mã token truy cập.

Bạn có thể bắt đầu bằng việc cài đặt thư viện: pip install atlassian-python-api openai và thực hiện bước tìm ID trường tùy chỉnh đầu tiên.

Để xây dựng một công cụ hoàn chỉnh có cả Frontend (giao diện) và Backend (xử lý logic) để tự động hóa việc cập nhật Jira bằng AI, bạn có thể sử dụng các framework hiện đại như Streamlit hoặc Mesop cho Frontend (nhanh chóng, chuyên cho AI) và FastAPI/Flask kết hợp với thư viện Jira cho Backend.Dưới đây là cấu trúc triển khai chi tiết cho hệ thống của bạn:1. Kiến trúc tổng thể (Architecture)Hệ thống nên được chia thành 3 lớp dịch vụ chính:Lớp Giao diện (Frontend): Nhận Issue Key (ví dụ: AR-483), hiển thị nút "Bắt đầu" và cho phép người dùng kiểm duyệt nội dung AI viết trước khi lưu.Lớp Xử lý Logic (Backend): Kết nối Jira API để lấy thông tin Summary ban đầu và gọi AI (LLM) để tạo nội dung.Lớp AI (Orchestration): Sử dụng các Prompt kỹ thuật như CO-STAR để đảm bảo AI viết đúng cấu trúc Context, Requirements và Acceptance Criteria.2. Triển khai Backend & API IntegrationBạn sử dụng thư viện atlassian-python-api để tương tác với Jira v10007.Các bước API cần thực hiện:Xác thực (Login): Sử dụng Personal Access Token (PAT) để bảo mật thay vì mật khẩu.Lấy Ngữ cảnh (Get Issue): Gọi jira.issue(issue_key) để lấy tiêu đề Summary phục vụ việc làm Prompt cho AI.Cập nhật (Update Issue): Sử dụng phương thức PUT gửi dữ liệu JSON lên Jira.Python# Ví dụ cấu trúc cập nhật API cho Jira Server v10007
fields = {
    "description": ai_generated_description,
    "customfield_10100": ai_generated_ac # ID thực tế của Acceptance Criteria
}
jira.update_issue_field(issue_key, fields)
3. Triển khai AI Logic (Prompting Strategy)AI cần được cung cấp thông tin "Project Overview" và các "Tác vụ mẫu" (Sample Tasks) để hiểu cách chấm điểm Story Point của công ty.Luồng xử lý của AI:Bước 1 (Extract): Đọc Summary từ Jira (VD:  - Liên kết Facebook).Bước 2 (Augment): Kết hợp Summary với Project Overview của dự án.Bước 3 (Generate): AI đóng vai trò BA/PO để viết nội dung dưới dạng văn xuôi (prose) thay vì gạch đầu dòng để "thân thiện với AI chấm điểm".4. Giao diện người dùng (Frontend - Gợi ý dùng Streamlit)Streamlit là lựa chọn tốt nhất để tạo tool nhanh bằng Python.Chức năngMô tả thực thiLogin PanelÔ nhập Jira URL, Token và API Key của LLM (OpenAI/Gemini). Input AreaÔ nhập Issue Key (Ví dụ từ ảnh: AR-483).Review AreaHiển thị nội dung AI vừa tạo để người dùng "tweak" (chỉnh sửa) lại trước khi bấm nút "Update Jira". Trigger ButtonNút "Bắt đầu AI" để kích hoạt chuỗi: Lấy data -> Gọi AI -> Hiển thị kết quả.5. Lộ trình thực hiện ngay (Follow-up Steps)Backend Core: Viết một script Python đơn giản thực hiện việc GET thông tin AR-483 và in ra Summary.AI Prompting: Thử nghiệm Prompt với Gemini/GPT bằng cách đưa Summary và yêu cầu nó viết theo cấu trúc: ## Context, ## Requirements, ## Acceptance Criteria.Custom Field ID: Bạn phải tìm ID của trường "Acceptance Criteria" (thường là customfield_XXXXX) vì đây là trường tùy chỉnh, không phải trường hệ thống như Description.Frontend Wrapper: Dùng Streamlit để bọc toàn bộ code trên vào một giao diện web đơn giản.Lưu ý kỹ thuật cho v10007: Do giao diện Jira của bạn có nút "Visual/Text" (Renderer), hãy đảm bảo AI trả về định dạng Wiki Markup (ví dụ dùng h2. thay vì ##) để khi update lên Jira, văn bản được hiển thị đúng định dạng đẹp mắt ngay lập tức.
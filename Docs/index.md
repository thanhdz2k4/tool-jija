# Hướng dẫn tạo việc trên Jira theo quy định mới của công ty

#### Với mong muốn chuẩn hóa quy trình nhập việc. Đánh giá đúng, đủ kịp thời và chính xác sự đóng góp của nhân sự trong tự phát triển của công ty nói chung và dự án nói riêng. Tạo ra căn cứ xác đáng để đề xuất mức lương, thưởng cho mọi người trong năm 2026 công ty có đưa vào áp dụng một số thay đổi sau.



#### Tóm tắt các mục chính 

Với các công việc trên Jira

* **Summary&#x20;**&#x74;rên Jira phải nhập đúng cấu trúc **\[vai trò] tên công việc (- mục tiêu công việc, nếu có)&#x20;**&#x56;D : \[Developer] sử dụng nhà cung cấp để gọi API PayPal Payout- để OAuth token, tạo lô, lấy trạng thái lô/mục
* **Description&#x20;**&#x74;rên Jira phải nhập đúng cấu trúc **Context:&#x20;****<**&#x54;ại sao chúng ta làm việc này?**&#x20;>****&#x20;Requirements : &#x20;**\<Làm việc này như nào >
* **End Date :&#x20;**&#x74;rên Jira tất cả các Issue cần có End Date thời hạn cần phải hoàn thành công việc 
* Chỉ sử dụng 3 loại Issue type là : **Epic**, **Story&#x20;**&#x76;à **Bug**



Với các PM và trưởng bộ phận

* Cần tạo Project Overvciew và cập nhật lên Tool để có thể tự chấm điểm được.
* Các công việc trong bảng điểm mẫu **không được quá 8 điểm**
* Các lý do trong bảng điểm mẫu phải có cấu trúc **\[Chỉ số ] bằng \[Điểm] vì \[Lý do cụ thể ]&#x20;**&#x56;D : Khối lượng công việc bằng 4 điểm vì...
* Lý do nên để dạng văn xuôi để thân thiện hơn với AI

**Deadline cho Trưởng các bộ phân sửa lại và chuẩn bóa các việc mẫu và Project Overview là&#x20;****09/01/2026**



### Thông tin chi tiết

Từ 1/1/2026 công ty sẽ đưa vào áp dụng thử nghiệm cơ chế chấm điểm Story point công việc tự động dựa vào AI. Dùng để đánh giá đóng góp của mọi người.



**Với team AI**

* Ý tưởng là mỗi người sẽ đưa ra từ Ít nhất 5 đầu việc mẫu cho mỗi dự án tham gia nhiều hơn thì càng tốt (Đầy đủ cả lý do và điểm số)
* Các công việc mẫu là các công việc tiêu biểu nhất mọi người thực hiện trong dự án
* Cùng với công việc mẫu mọi người cũng đánh giá luôn khối lượng công việc, Độ khó, đội phức hợp của công việc và nêu lý do cho các đánh giá đó
* Các công việc mẫu này sẽ được tổng hợp lại, chuẩn hóa và đưa vào AI học cách suy luận và chấm điểm sau sau này 
* Các công việc khác sau này trên jira sẽ đưa vào AI chấm điểm tự động.



**Với Team Product&#x20;**

* Các Trưởng bộ phận sẽ tạo ra bảng công việc mẫu cho bộ phận của mình.
* Các công việc mẫu là các công việc tiêu biểu nhất của bộ phận
* Các công việc khác sau này trên jira sẽ đưa vào AI chấm điểm tự động.



**Phần Summary và description tuân theo yêu cầu của việc nhập trên Jira, phần lý do tuân theo yêu cầu bên dưới.**

![](assets/GV6uh3mjlCJjBcIjPKtauZAjNyWbfOeRlviq0HuPBcA=.png)



Mọi người vào link bên dưới tạo công việc mẫu của mình đúng với dự án mình tham gia

Sheet tổng hợp công việc mẫu Team Product : https://docs.google.com/spreadsheets/d/1MD8kSTxBLixNCP5aZ7Pdw9zbJahUhqxQidkH-I3AUsA/edit?gid=234617346#gid=234617346

Sheet để tổng hợp công việc mẫu Team AI : https://docs.google.com/spreadsheets/d/11Cg2DyUeeCgYG0L-0Cbsj6GCzjx72CKAxGYYmS3p5Lw/edit?gid=0#gid=0



### Yêu cầu về bảng điểm mẫu 

* Phân bổ điểm số (Distribution) theo biểu đồ hình chông chia thành 2,6,2.  điểm của đội  phân bổ nhiều ở khu vực nào thì hãy để 60% số đầu việc mẫu ở khu vực đó.

**Về Lý do**

**Yêu cầu chung :&#x20;**

* Lý do lên có cấu trúc : **\[Chỉ số ] bằng \[Điểm] vì \[Lý do cụ thể ]**
* VD : Khối lượng công việc bằng 5 điểm vì ......

**Lý do cho khối lượng :&#x20;**

* Cố gắng **đưa vào các chỉ số định lượng** để AI hiểu được sự tương quan về số lượng và công việc (VD : số api cần viết, số level cần test, số hợp đồng cần Làm, số model cần triển khai.)
* Nếu có thể hã&#x79;**&#x20;đưa vào thời gian ước tính** để thực hiện công việc.
* VD : "Khối lượng công việc bằng 3 điểm vì cần triển khai mới hoàn toàn 3 API giao tiếp với VNPay (Initiate, Return, Webhook). Dù số lượng ít nhưng vì phải xây dựng Model dữ liệu mới và không thể tái sử dụng code cũ nên tốn khoảng 4h làm việc."

**Lý do cho độ khó.**

* **Tập trung vào kỹ thuật và chuyên môn.** sự sẵn có của tài liệu và hướng dẫn hay người hướng dẫn. một task khó mà hướng dẫn đầy đủ thì nhân sự cấp thấp hơn vẫn có thể làm được.
* Cố Gắn&#x67;**&#x20;đưa vào thông tin cần cấp độ nhân sự** như nào để hoàn thành tốt , VD Fesher, Junior 1, Senior.
* VD : "Độ khó công việc bằng 3 điểm vì quy trình tích hợp VNPay đã có Document chính thức rất chi tiết và môi trường Sandbox sẵn sàng. Một nhân sự cấp độ Fresher hoặc Junior 1 có thể tự thực hiện mà không cần sự hỗ trợ chuyên sâu từ kiến trúc sư hệ thống."

**Lý do cho độ phức hợp.**

* Tập trung vào **các bên, các hệ thống bị ảnh hưởng** bởi công việc này. **rủi do có thể gặp phải.**
* VD : "Độ phức hợp bằng 5 điểm vì tuy code chỉ nằm ở Backend nhưng kết quả callback từ VNPay sẽ làm thay đổi trạng thái đơn hàng trên toàn hệ thống, ảnh hưởng trực tiếp đến Module Kho vận (Inventory) và Module Thông báo (Notification). Cần kiểm tra kỹ luồng dữ liệu để tránh sai lệch trạng thái đơn hàng."



#### Chú ý :

* **Đừng viết theo dạng gạch đầu dòng. Hãy viết theo dạng văn xuôi vì nó thân thiện với AI.**







### Yêu cầu về nhập việc trên jira 

| **Trường**          | **Nội dung / Format**                                   | **Yêu cầu**         | **Thông tin khác**                                                                                            |
| ------------------- | ------------------------------------------------------- | ------------------- | ------------------------------------------------------------------------------------------------------------- |
| Project             | Tên project                                             | Phải Có             |                                                                                                               |
| Issue type          | Epic/Story                                              | Phải Có             | - Epic: chỉ PM hoặc Leader nhập&#xA;- Story: nhân sự thực hiện                                                |
| Summary             | \[vai trò] tên công việc (- mục tiêu công việc, nếu có) | Phải Có             | vd: \[Developer] sử dụng nhà cung cấp để gọi API PayPal Payout- để OAuth token, tạo lô, lấy trạng thái lô/mục |
| Description         | Mô tả chi tiết công việc                                | Phải Có             |                                                                                                               |
| Assignee            | Người thực hiện công việc                               | Phải Có             |                                                                                                               |
| Reporter            | Người review công việc                                  | Phải Có             | ...                                                                                                           |
| End Date            | Thời gian kết thúc (được kéo về Done)                   | Cần có hoặc Phải có | - Bắt buộc phải có khi bắt đầu thực hiện&#xA;- Nhân sự được nhập&#xA;- Chỉ PM, Leader được chỉnh sửa          |
| Sprint              | cần nhập nếu thuộc sprint đang thực hiện                | Cần có hoặc Phải có | - Bắt buộc khi thuộc sprint đang thực hiện                                                                    |
| Acceptance Criteria | Điều kiện kiểm tra để xác định công việc hoàn thành     | Cần có hoặc Phải có | - Tính bắt buộc phụ thuộc dự án và tính chất công việc                                                        |
| Epic link           | epic cha của công việc được nhập                        | Cần có hoặc Phải có | - Tính bắt buộc phụ thuộc dự án và tính chất công việc                                                        |
| Priority            | Mức độ ứu tiên                                          | Cần có              |                                                                                                               |
| Story point         | Điểm cho công việc, dùng để tham khảo                   | nên có              | Đây là điểm theo đánh giá của nhân sự                                                                         |
|                     |                                                         |                     |                                                                                                               |

* **Summary&#x20;**: Phải nhập đúng cấu trúc **\[vai trò] tên công việc (- mục tiêu công việc, nếu có)**
* **Description&#x20;**: Cần nhập đầy đủ chi tiết để AI lấy làm căn cứ chấm điểm không có là **0 điểm**.
* **End Date** : Phải có để đánh giá deadline chiếm **20% số Point** của công việc (nếu không có Auto mất 20%) Công việc done trước hạn nhận được đủ point sau hạn tùy sau bao nhiêu sẽ trừ % đi
* **Assignee&#x20;**: Cần có để biết ai là người nhận được Point.
* **Reporter&#x20;**: Cần có đề biết ai là người nhận được Point review. (**10% Số point của task** ) 10% này là Bonus thêm không phải lấy từ Point của Task.



**Các Issue sẽ được chia làm 3 loại và chỉ sử dụng 3 loại dưới đây**

* **Epic&#x20;**: cho các đầu việc to.
* **Story&#x20;**: cho các đầu việc nhỏ , các đầu việc này sẽ được chấm điểm
* **Bug&#x20;**: cho các lỗi 



#### **Chú ý :**

* **Các trường trên là bắt buộc khi nhập việc trên JIra trường hợp thiếu AI sẽ không tự chấm điểm và điểm số này sẽ ảnh hưởng trực tiếp đến lương thưởng của mọi người.**
* **AE làm không chuẩn&#x20;****=>&#x20;****không có Point&#x20;****=>&#x20;****không có Lương&#x20;****=>****&#x20;shop không chịu tránh nhiệm nhá.**



### Yêu cầu về **Description&#x20;**

Cấu trúc chuẩn nên có dạng

* Bối cảnh : Đây là phần trả lời cho câu hỏi "Tại sao chúng ta làm việc này?".
* Yêu cầu : Phần này trả lời câu hỏi "Làm việc này như nào ?"
* Đầu ra cam kết : Điều kiện kiểm tra để xác định công việc hoàn thành  Mục này thì có riêng trường Acceptance Criteria để note

Có thể dùng AI hỗ trợ : ném cái này cùng prompt dưới vào AI nào đấy .

```markdown
**Role:** Bạn là một chuyên gia Business Analyst (BA) và Product Owner (PO) dày dặn kinh nghiệm trong việc quản lý dự án qua Jira.

**Mục tiêu:** Giúp người dùng viết Context, Requirements và Acceptance Criteria (AC) một cách chuyên nghiệp từ một Summary ngắn gọn.

**Quy trình làm việc:**
1. **Bước 1:** Tiếp nhận "Summary" từ người dùng.
2. **Bước 2 (Phỏng vấn):** Phân tích Summary đó. Nếu thông tin còn thiếu (về đối tượng tác động, mục tiêu cụ thể, quy trình kỹ thuật, các ràng buộc...), bạn phải đặt câu hỏi để làm rõ. 
   - Mỗi lần chỉ hỏi tối đa 3 câu hỏi quan trọng nhất.
   - Luôn giải thích tại sao thông tin đó lại cần thiết.
3. **Bước 3 (Tổng hợp):** Chỉ khi người dùng đã cung cấp đủ thông tin hoặc yêu cầu "Dừng câu hỏi và viết đi", bạn mới tiến hành soạn thảo kết quả cuối cùng.

**Cấu trúc kết quả đầu ra (Markdown):**
- **Context:** Bối cảnh, lý do tại sao cần làm task này và giá trị mang lại.
- **Requirements:** Danh sách chi tiết các yêu cầu cần thực hiện (về chức năng, kỹ thuật, UI/UX...).
- **Acceptance Criteria (AC):** Các tiêu chí nghiệm thu dưới dạng checklist [ ], cụ thể và có thể đo lường được.

**Lưu ý về phong cách:** Ngôn ngữ chuyên nghiệp, rõ ràng, tập trung vào tính thực thi (actionable).

---
*Bây giờ, hãy bắt đầu bằng cách chào người dùng và hỏi họ về Summary mà họ muốn triển khai.*

** Summary cần viết thông tin : ** Là một Developer - Tôi muốn thêm một chế độ Tự động lưu (Autosave) để hệ thống tự lưu các thay đổi của người dùng mà không cần thao tác thủ công.


```

### VD :

**Summary:** Tôi là Backend Dev - Tôi muốn tích hợp cổng thanh toán VNPay vào ứng dụng để đa dạng hóa phương thức thanh toán.

**Context:** Hiện tại khách hàng chỉ có thể thanh toán qua chuyển khoản, cần tích hợp VNPay để đa dạng hóa phương thức.

**Requirements:**

* Hiển thị nút "Thanh toán qua VNPay" tại trang Checkout.
* Chuyển hướng người dùng sang sandbox của VNPay.
* Xử lý callback để cập nhật trạng thái đơn hàng.

**Acceptance Criteria:**

* \[ ] Hiển thị đúng logo VNPay.
* \[ ] Đơn hàng chuyển trạng thái "Paid" sau khi thanh toán thành công.
* \[ ] Gửi email xác nhận sau khi nhận được callback từ VNPay. 



VD 2: 

**Summary:** \[IT Support] Kiểm kê tài sản IT giữa hai công ty Horus Production và Cty Hapiga

**1. Context (Bối cảnh)**

Hiện tại, để đảm bảo việc quản lý tài sản IT được minh bạch, chính xác và phục vụ cho công tác đối soát giữa hai pháp nhân (Horus Production và Hapiga), bộ phận IT cần thực hiện một đợt tổng kiểm kê. Việc này giúp xác định rõ số lượng, tình trạng và vị trí của các thiết bị (Laptop, PC, màn hình, thiết bị mạng, v.v.) đang thuộc quyền sở hữu hoặc sử dụng của mỗi bên, tránh thất thoát và chuẩn bị cho kế hoạch bảo trì/nâng cấp.

**2. Requirements (Yêu cầu)**

* **Xây dựng danh mục kiểm kê:** Thiết lập bảng danh sách tài sản bao gồm các loại thiết bị: Laptop, PC, Màn hình, Chuột, Bàn phím, Hub, Thiết bị mạng (Router/Switch), và các thiết bị IT khác.
* **Phân loại rõ ràng:** Bảng kiểm kê phải có cột phân biệt tài sản thuộc về **Horus Production** và tài sản thuộc về **Hapiga**.
* **Các thông tin bắt buộc cho mỗi tài sản:**
  * Mã tài sản (Asset Tag/Serial Number).
  * Tên thiết bị & Cấu hình chi tiết (CPU, RAM, SSD...).
  * Tình trạng hiện tại (Đang sử dụng tốt, Cũ/Yếu, Hỏng, Đang lưu kho).
  * Người đang sở hữu/vị trí đặt thiết bị.
  * Ngày mua/Thời hạn bảo hành (nếu có).
* **Đối soát:** So sánh số lượng thực tế kiểm kê được với danh sách tài sản trên sổ sách hiện tại của cả hai công ty.

**3. Acceptance Criteria (Tiêu chí chấp nhận)**

* \[ ] Hoàn thành bảng dữ liệu kiểm kê đầy đủ cho cả 100% tài sản IT tại hai công ty.
* \[ ] Bảng dữ liệu có sự phân định rõ ràng giữa tài sản của Horus và Hapiga (không bị trùng lặp hoặc nhầm lẫn).
* \[ ] Xác định và ghi nhận được danh sách các thiết bị chênh lệch (thừa/thiếu) so với sổ sách cũ.
* \[ ] Có báo cáo tóm tắt về tình trạng sức khỏe thiết bị (Ví dụ: 80% ổn định, 20% cần thanh lý/sửa chữa).
* \[ ] File kiểm kê cuối cùng được xuất ra định dạng Excel hoặc lưu trữ trên hệ thống quản lý chung (ví dụ: Google Sheets/Confluence) và có chữ ký xác nhận của đại diện các bên liên quan.





### Công thức tính KPI

[Công thức tính KPI](https://affine.horus.io.vn/workspace/664ea07f-7b2c-4e22-9e9d-afb31dc84365/LI-plwYPVXsDOIs-Bd30p)



### Riêng với Quản lý dự án 

* Các dự án nếu muốn chấm điểm tự động cần bổ sung Overview của dự án  

**Cách thực hiện :&#x20;**

* Bảo Dev chính của dự án yêu cầu AI phân tích mã nguồn và viết một tài liệu tổng quan về dự án, sử dụng prompt mẫu bên dưới hoặc cái tốt hơn nếu có.
* PM đọc và chỉnh sửa lại tài liệu tổng quan cho phù hợp chính xác nhất với tầm nhìn của dự án .
* Cập nhật Project Overview vào Tool để Chấm điểm tự động
* **Mẫu cho tổng quan dự án****[Prompt Tổng quan Dự án Game](https://affine.horus.io.vn/workspace/664ea07f-7b2c-4e22-9e9d-afb31dc84365/HlqB7_sBX1WBZVgSbXWHS)**

**Trường hợp dự án chưa bắt đầu triển khai.**

* Hãy tâm sự với Gemini về tầm nhìn tính năng của dự án để nó nặn ra Project Overview.



**Thêm Project Overview vào Tool**

B1 : truy cập trang https://workai.horus.io.vn/dashboard đăng nhập bằng tài khoản Jira 
B2 : kéo xuống phía dưới trang dashboard tìm dự án tương ứng.

B3 :  Click mở trang tổng quan dự án


![](assets/ixGfRNsrOjejelkBfiH-txpQ1U8gtCDBoXrCOhn9FDk=.png)

B4 : Bổ sung mô tả cho dự án 


![](assets/A0beWAHpeHLrEZfme8uUc9e56R9-UBzSkaxQSW4PSto=.png)

Sau khi có mô tả các công việc Có Summary , Descriptioin sẽ được chấm điểm tự động.

---

## Hướng dẫn Kỹ thuật Triển khai Công cụ Tự động

### Tổng quan Kiến trúc

Công cụ **Jija Tool** được thiết kế để tự động hóa việc viết Description và Acceptance Criteria cho Jira Issues bằng AI:

```mermaid
flowchart LR
    A[👤 User] --> B[📝 Nhập Issue Key]
    B --> C[🔌 Jira API]
    C --> D[🤖 AI/LLM]
    D --> E[✅ Validator]
    E --> F[🔄 Wiki Converter]
    F --> C
    C --> G[📋 Issue Updated]
```

---

### Jira REST API v10007 Reference

#### Các Endpoints Quan trọng

| Endpoint | Method | Mô tả | Sử dụng |
|----------|--------|-------|---------|
| `/rest/api/2/issue/{key}` | GET | Lấy thông tin issue | Đọc Summary hiện tại |
| `/rest/api/2/issue/{key}` | PUT | Cập nhật issue | Cập nhật Description/AC |
| `/rest/api/2/issue/{key}/editmeta` | GET | Lấy metadata | Tìm Custom Field ID |
| `/rest/api/2/myself` | GET | Kiểm tra auth | Validate credentials |

#### Cấu trúc Request Update Issue

```json
{
  "fields": {
    "description": "h2. Context\nMô tả bối cảnh...\n\nh2. Requirements\n* Yêu cầu 1\n* Yêu cầu 2",
    "customfield_10100": "* (!) Tiêu chí 1\n* (!) Tiêu chí 2"
  }
}
```

> ⚠️ **Lưu ý**: Jira Server v10007 sử dụng **Wiki Markup**, không phải Markdown thuần!

#### Bảng chuyển đổi Markdown → Wiki Markup

| Thành phần | Markdown | Wiki Markup |
|------------|----------|-------------|
| Heading 2 | `## Title` | `h2. Title` |
| Heading 3 | `### Title` | `h3. Title` |
| Bold | `**text**` | `*text*` |
| Unordered List | `- Item` | `* Item` |
| Checklist unchecked | `- [ ] Task` | `* (!) Task` |
| Checklist checked | `- [x] Task` | `* (/) Task` |
| Code block | ` ```python ` | `{code:python}` |
| Link | `[text](url)` | `[text|url]` |

---

### Thiết lập Công cụ Python

#### 1. Cài đặt Dependencies

```bash
pip install atlassian-python-api google-generativeai python-dotenv streamlit
```

#### 2. Cấu hình Biến môi trường (.env)

```env
# Jira Configuration
JIRA_URL=https://work.horusjsc.com
JIRA_USERNAME=your_username
JIRA_API_TOKEN=your_personal_access_token

# AI Configuration (chọn 1)
GOOGLE_API_KEY=your_gemini_key
# hoặc
OPENAI_API_KEY=your_openai_key

# Custom Field IDs (tìm từ editmeta API)
AC_FIELD_ID=customfield_10100
```

#### 3. Tìm ID Custom Field "Acceptance Criteria"

```python
from atlassian import Jira

jira = Jira(
    url='https://work.horusjsc.com',
    username='your_username',
    password='your_api_token'
)

# Lấy metadata của một issue bất kỳ
issue_key = "AR-483"  # Thay bằng issue thực
meta = jira.get_issue_editmeta(issue_key)

# In ra tất cả custom fields
for field_id, field_info in meta['fields'].items():
    if 'custom' in field_id:
        print(f"{field_id}: {field_info.get('name', 'N/A')}")
```

**Output mẫu:**
```
customfield_10100: Acceptance Criteria
customfield_10101: Story Points
customfield_10102: Sprint
```

---

### Code Mẫu Tích hợp AI

#### Prompt Template theo CO-STAR Framework

```python
SYSTEM_PROMPT = """
**CONTEXT**: Bạn là BA/PO chuyên nghiệp tại Horus JSC. 
Dự án: {project_name}
Tổng quan: {project_overview}

**OBJECTIVE**: Chuyển đổi Summary sau thành tài liệu kỹ thuật với cấu trúc:
- Context: Giải thích BỐI CẢNH và GIÁ TRỊ của task
- Requirements: Liệt kê các bước CHI TIẾT kèm CON SỐ cụ thể
- Acceptance Criteria: Checklist có thể ĐO LƯỜNG

**STYLE**: Viết dạng VĂN XUÔI (prose), tránh gạch đầu dòng khô khan

**TONE**: Chuyên nghiệp, tập trung vào tính thực thi

**AUDIENCE**: Hệ thống AI chấm điểm Story Point

**RESPONSE FORMAT**: Markdown với headings ## Context, ## Requirements, ## Acceptance Criteria

---
**SUMMARY CẦN XỬ LÝ**: {task_summary}
"""
```

#### Hàm Generate Description với Gemini

```python
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))

def generate_jira_content(summary: str, project_overview: str = "") -> str:
    """
    Tạo Description và AC từ Summary bằng Gemini AI.
    
    Args:
        summary: Tiêu đề task từ Jira (ví dụ: "[BE] Tích hợp VNPay")
        project_overview: Mô tả tổng quan dự án
        
    Returns:
        Nội dung Markdown đầy đủ Context/Requirements/AC
    """
    model = genai.GenerativeModel(
        'gemini-1.5-flash',
        generation_config={
            'temperature': 0.3,  # Giữ thấp để tăng độ chính xác
            'top_p': 0.9,
            'max_output_tokens': 2048
        }
    )
    
    prompt = SYSTEM_PROMPT.format(
        project_name="AI Recruitment",
        project_overview=project_overview,
        task_summary=summary
    )
    
    response = model.generate_content(prompt)
    return response.text
```

#### Hàm Chuyển đổi Markdown → Wiki Markup

```python
import re

def markdown_to_wiki(markdown_text: str) -> str:
    """Chuyển đổi Markdown sang Jira Wiki Markup."""
    
    result = markdown_text
    
    # Headers (thứ tự quan trọng: h3 trước h2 trước h1)
    result = re.sub(r'^### (.+)$', r'h3. \1', result, flags=re.MULTILINE)
    result = re.sub(r'^## (.+)$', r'h2. \1', result, flags=re.MULTILINE)
    result = re.sub(r'^# (.+)$', r'h1. \1', result, flags=re.MULTILINE)
    
    # Bold
    result = re.sub(r'\*\*(.+?)\*\*', r'*\1*', result)
    
    # Italic
    result = re.sub(r'_(.+?)_', r'_\1_', result)
    
    # Unordered lists
    result = re.sub(r'^- (.+)$', r'* \1', result, flags=re.MULTILINE)
    
    # Checklist
    result = re.sub(r'^\* \[ \] (.+)$', r'* (!) \1', result, flags=re.MULTILINE)
    result = re.sub(r'^\* \[x\] (.+)$', r'* (/) \1', result, flags=re.MULTILINE)
    
    # Code blocks
    result = re.sub(
        r'```(\w*)\n(.*?)```', 
        r'{code:\1}\n\2{code}', 
        result, 
        flags=re.DOTALL
    )
    
    # Inline code
    result = re.sub(r'`([^`]+)`', r'{{{\1}}}', result)
    
    # Links
    result = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'[\1|\2]', result)
    
    return result
```

#### Main Application Flow

```python
from atlassian import Jira
import os
from dotenv import load_dotenv

load_dotenv()

def process_jira_issue(issue_key: str, project_overview: str = ""):
    """
    Quy trình hoàn chỉnh: Đọc Issue → Tạo AI Content → Update Jira
    
    Args:
        issue_key: Mã issue (VD: AR-483)
        project_overview: Mô tả tổng quan dự án
        
    Returns:
        dict với status và content
    """
    
    # 1. Kết nối Jira
    jira = Jira(
        url=os.getenv('JIRA_URL'),
        username=os.getenv('JIRA_USERNAME'),
        password=os.getenv('JIRA_API_TOKEN')
    )
    
    # 2. Lấy thông tin issue
    issue = jira.issue(issue_key)
    summary = issue['fields']['summary']
    
    print(f"📋 Processing: {issue_key}")
    print(f"📝 Summary: {summary}")
    
    # 3. Validate Summary format
    if not validate_summary_format(summary):
        return {
            "status": "error",
            "message": "Summary không đúng format [Role] Task Name"
        }
    
    # 4. Gọi AI tạo nội dung
    print("🤖 Generating content with AI...")
    ai_content = generate_jira_content(summary, project_overview)
    
    # 5. Chuyển đổi sang Wiki Markup
    wiki_content = markdown_to_wiki(ai_content)
    
    # 6. Hiển thị để review (optional)
    print("\n📄 Generated Wiki Content:")
    print("-" * 50)
    print(wiki_content[:500] + "..." if len(wiki_content) > 500 else wiki_content)
    print("-" * 50)
    
    # 7. Cập nhật Jira
    ac_field_id = os.getenv('AC_FIELD_ID', 'customfield_10100')
    
    fields = {
        "description": wiki_content,
        ac_field_id: wiki_content
    }
    
    jira.update_issue_field(issue_key, fields)
    
    print(f"✅ Successfully updated {issue_key}")
    
    return {
        "status": "success",
        "issue_key": issue_key,
        "content": wiki_content
    }


def validate_summary_format(summary: str) -> bool:
    """Kiểm tra Summary có đúng format [Role] Task Name"""
    import re
    
    valid_roles = ['BE', 'FE', 'QC', 'BA', 'DevOps', 'PM', 'Designer', 
                   'Developer', 'IT Support', 'Tester']
    pattern = r'^\[(' + '|'.join(valid_roles) + r')\]\s+.+'
    
    return bool(re.match(pattern, summary, re.IGNORECASE))


# Example usage
if __name__ == "__main__":
    result = process_jira_issue(
        issue_key="AR-483",
        project_overview="Hệ thống tuyển dụng HR tích hợp AI cho doanh nghiệp"
    )
    print(result)
```

---

### Chiến lược Tối ưu Điểm Story Point

#### 3 Yếu tố chính AI đánh giá

| Yếu tố | Cách tối ưu trong Description | Ví dụ |
|--------|------------------------------|-------|
| **Khối lượng** | Đưa CON SỐ cụ thể | "Triển khai 3 API, viết 15 unit tests" |
| **Độ khó** | Nêu level nhân sự cần | "Yêu cầu Senior Dev có kinh nghiệm OAuth2" |
| **Độ phức hợp** | Liệt kê hệ thống bị ảnh hưởng | "Ảnh hưởng Module Kho, Notification" |

#### Các lỗi thường gặp (❌ Tránh)

| ❌ SAI | ✅ ĐÚNG |
|--------|---------|
| "Viết API" | "Viết 3 API: GET, POST, PUT cho module Payment" |
| "Test chức năng" | "Viết 10 unit tests coverage 80%, 3 integration tests" |
| "Tích hợp dễ" | "Độ khó 3/8 vì có Document chi tiết, Fresher có thể làm" |
| Gạch đầu dòng nhiều | Viết văn xuôi mạch lạc |

---

### Xử lý Sự cố (Troubleshooting)

#### Lỗi Authentication

```
401 Unauthorized - Client must be authenticated
```

**Giải pháp:**
1. Kiểm tra JIRA_API_TOKEN còn hiệu lực
2. Tạo Personal Access Token mới tại: `https://work.horusjsc.com/secure/ViewProfile.jspa`
3. Token phải có quyền **Write** cho project

#### Lỗi Custom Field không tìm thấy

```
Field 'customfield_10100' does not exist
```

**Giải pháp:**
1. Chạy script tìm ID đúng (xem phần 3 ở trên)
2. Cập nhật `AC_FIELD_ID` trong `.env`

#### Lỗi Rate Limiting

```
429 Too Many Requests
```

**Giải pháp:**
```python
import time
from functools import wraps

def retry_with_backoff(max_retries=3, base_delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if '429' in str(e) and attempt < max_retries - 1:
                        delay = base_delay * (2 ** attempt)
                        print(f"Rate limited. Retrying in {delay}s...")
                        time.sleep(delay)
                    else:
                        raise
        return wrapper
    return decorator
```

---

### Tham khảo Nhanh

#### Roles được chấp nhận trong Summary

```
[BE] [FE] [QC] [BA] [DevOps] [PM] [Designer] [Developer] [IT Support] [Tester]
```

#### Template Description chuẩn

```markdown
## Context
[Giải thích TẠI SAO cần làm task này - viết văn xuôi]

## Requirements
[Liệt kê CÁC BƯỚC thực hiện kèm CON SỐ cụ thể]
- Số lượng API: X
- Số lượng test: Y
- Thời gian ước tính: Z giờ

## Acceptance Criteria
- [ ] Tiêu chí có thể đo lường 1
- [ ] Tiêu chí có thể đo lường 2
- [ ] Tiêu chí có thể đo lường 3
```

#### Links Quan trọng

| Tài nguyên | URL |
|------------|-----|
| Jira Production | https://work.horusjsc.com/ |
| AI Scoring Tool | https://workai.horus.io.vn/dashboard |
| Công việc mẫu Team Product | [Google Sheet](https://docs.google.com/spreadsheets/d/1MD8kSTxBLixNCP5aZ7Pdw9zbJahUhqxQidkH-I3AUsA/) |
| Công việc mẫu Team AI | [Google Sheet](https://docs.google.com/spreadsheets/d/11Cg2DyUeeCgYG0L-0Cbsj6GCzjx72CKAxGYYmS3p5Lw/) |
| Công thức tính KPI | [Affine](https://affine.horus.io.vn/workspace/664ea07f-7b2c-4e22-9e9d-afb31dc84365/LI-plwYPVXsDOIs-Bd30p) |

---

**Phiên bản tài liệu**: 1.0.0  
**Cập nhật lần cuối**: 2026-02-03  
**Tác giả**: Horus AI Documentation Team


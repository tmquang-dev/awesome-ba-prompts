# Module 10: Mermaid Visual Diagrams

Bộ prompt mở rộng giúp BA tự động tạo các sơ đồ trực quan bằng cú pháp **Mermaid**, dễ dàng nhúng vào tài liệu Markdown, Notion, Confluence hoặc Jira.

---

### 📊 Visual Prompt 1: Business Process Flowchart (Luồng Quy Trình Nghiệp Vụ)
```text
Đóng vai Business Analyst kiêm Solution Designer. Hãy vẽ sơ đồ luồng quy trình nghiệp vụ (Business Process Flowchart) cho:
[Mô tả nghiệp vụ, ví dụ: Quy trình hoàn tiền đơn hàng E-commerce khi khách trả hàng].

Yêu cầu:
1. Xuất ra mã Mermaid `flowchart TD` hoặc `flowchart LR`.
2. Sử dụng `subgraph` để phân chia rõ ràng các bộ phận/swimlane: [Khách hàng], [CSKH / Vận hành], [Kho hàng], [Kế toán / Hệ thống tự động].
3. Đầy đủ các điểm rẽ nhánh điều kiện: Hàng hợp lệ / Hàng lỗi do khách / Hết hạn đổi trả.
4. Trạng thái kết thúc rõ ràng: [Hoàn tiền thành công], [Từ chối hoàn tiền], [Gửi trả lại hàng cho khách].
```

---

### 📊 Visual Prompt 2: System Sequence Diagram (Sơ Đồ Tuần Tự Tích Hợp API)
```text
Hãy tạo mã Mermaid `sequenceDiagram` mô tả tương tác và trao đổi dữ liệu giữa các thành phần cho tính năng:
[Ví dụ: Xác thực sinh trắc học và thanh toán ví điện tử].

Các thành phần tham gia (Participants):
- User (Khách hàng)
- MobileApp (Frontend App)
- APIGateway (Cổng API)
- AuthService (Dịch vụ xác thực)
- PaymentCore (Hệ thống thanh toán lõi)
- BankPartner (Ngân hàng liên kết)

Bao gồm:
1. Luồng chính (Happy path: OTP/Biometric hợp lệ, tài khoản đủ số dư).
2. Khối `alt` xử lý lỗi: Sai sinh trắc học quá 3 lần, tài khoản không đủ số dư, ngân hàng timeout.
3. Chú thích rõ ràng tên API hoặc Event tương ứng giữa các bước.
```

---

### 📊 Visual Prompt 3: Entity State Diagram (Vòng Đời Trạng Thái Của Thực Thể)
```text
Hãy tạo mã Mermaid `stateDiagram-v2` thể hiện vòng đời trạng thái của đối tượng:
[Ví dụ: Trạng thái của một Hợp đồng vay tín chấp (Loan Application)].

Bao gồm:
- Trạng thái khởi tạo (`[*] --> Draft`)
- Các trạng thái trung gian: Submitted, In_Review, Info_Required, Approved, Rejected, Disbursed, Settled, Defaulted.
- Sự kiện hoặc điều kiện kích hoạt chuyển trạng thái (e.g. `Approved --> Disbursed : Giải ngân thành công`).
- Trạng thái kết thúc hợp lệ và hủy bỏ.
```

---

### 📊 Visual Prompt 4: Entity Relationship Diagram (Sơ Đồ Quan Hệ Thực Thể - ERD)
```text
Dựa trên mô tả nghiệp vụ sau:
[Mô tả các thực thể của hệ thống Quản lý khóa học trực tuyến LMS: User, Course, Module, Lesson, Enrollment, Review, Payment].

Hãy tạo mã Mermaid `erDiagram` với:
1. Tên thực thể và danh sách trường chính (Primary Key `PK`, Foreign Key `FK`, Data Type).
2. Quan hệ và tính đếm (Cardinality: `||--o{`, `}|--||`, `||--||`) giữa các bảng.
3. Giải thích ngắn gọn các mối quan hệ nghiệp vụ quan trọng.
```

# Ví Dụ Mẫu: Khung Sườn Tài Liệu Đặc Tả Yêu Cầu (Mini-BRD)

**Dự án**: Hệ Thống Quản Lý & Tự Động Hóa Chiết Khấu Đại Lý (Partner Rebate System)  
**Tác giả**: Senior BA Team  
**Phiên bản**: v1.0 - Draft for Review  

---

## 1. Mục Đích & Phạm Vi (Purpose & Scope)

### 1.1 Mục Đích Dự Án
Chuyển đổi quy trình tính toán chiết khấu đại lý từ bảng tính Excel thủ công sang module tính toán tự động trên nền tảng ERP nội bộ, giảm thiểu 95% sai sót đối soát số liệu và rút ngắn chu kỳ chi trả từ 15 ngày xuống còn 2 ngày làm việc cuối tháng.

### 1.2 Phạm Vi Triển Khai
* **IN-SCOPE**:
  - Cấu hình các công thức bậc thang chiết khấu theo doanh thu và nhóm ngành hàng.
  - Tự động đồng bộ hóa doanh số từ hệ thống Quản lý đơn hàng (OMS).
  - Cổng thông tin (Portal) cho đại lý xem báo cáo doanh số và tiền thưởng tạm tính theo thời gian thực.
  - Luồng phê duyệt chiết khấu 2 cấp (Trưởng phòng Kinh doanh -> Kế toán trưởng).
* **OUT-OF-SCOPE**:
  - Tự động chuyển khoản ngân hàng trực tiếp từ ERP (giai đoạn 1 vẫn xuất file chi hộ cho Kế toán tải lên Internet Banking).
  - Quản lý công nợ xấu của đại lý (thuộc phạm vi Module Credit Control).

---

## 2. Danh Sách Stakeholders & Ma Trận Phân Quyền

| Stakeholder | Vai trò | Mức quan tâm | Mức ảnh hưởng | Mối quan tâm chính | Chiến lược tiếp cận |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Trần Văn A** | Giám đốc Kinh doanh | High | High | Tăng động lực bán hàng của đại lý | Demo tính năng bảng xếp hạng & chiết khấu bậc thang |
| **Lê Thị B** | Kế toán trưởng | High | High | Tính chính xác tuyệt đối, tránh thất thoát | Cung cấp báo cáo đối soát và audit trail chi tiết |
| **Đại lý cấp 1** | Người dùng ngoài | High | Medium | Minh bạch số liệu, xem được thưởng ngay | Giao diện Portal đơn giản trên mobile & web |

---

## 3. Yêu Cầu Chức Năng (Functional Requirements)

* **FR-01 [Must Have]**: Hệ thống phải cho phép Admin tạo chính sách chiết khấu bậc thang theo doanh số (ví dụ: Doanh số 100M - 500M: 3%; >500M: 5%).  
  * *Lý do*: Nghiệp vụ cốt lõi không thể thiếu để vận hành chương trình kích cầu.
* **FR-02 [Must Have]**: Hệ thống tự động khóa sổ chốt số liệu doanh số vào lúc 23:59:59 ngày cuối cùng của tháng.
* **FR-03 [Should Have]**: Cho phép đại lý gửi yêu cầu khiếu nại đối soát trực tiếp trên Portal kèm tệp đính kèm hóa đơn.
* **FR-04 [Could Have]**: Gửi thông báo tự động qua Zalo ZNS cho đại lý khi doanh số sắp chạm mốc bậc thang tiếp theo.

---

## 4. Yêu Cầu Phi Chức Năng (Non-Functional Requirements)

* **NFR-01 (Hiệu năng)**: Thời gian tự động tính toán chiết khấu toàn bộ 2,000 đại lý không được vượt quá 30 phút trong đêm khóa sổ.
* **NFR-02 (Bảo mật)**: Đại lý chỉ được xem dữ liệu doanh số và tỷ lệ chiết khấu của chính mình; không thể truy cập dữ liệu của đại lý khác.
* **NFR-03 (Audit Log)**: Mọi thao tác chỉnh sửa công thức hoặc can thiệp số liệu chiết khấu bằng tay phải được lưu vết (Ai sửa, lúc nào, giá trị cũ/mới, lý do).

---

## 5. Giả Định & Rủi Ro (Assumptions & Risks)

* **Giả định (Assumption)**: Dữ liệu đơn hàng từ hệ thống OMS luôn được đồng bộ sang ERP với độ trễ không quá 5 phút.
* **Rủi ro (Risk)**: Đội ngũ đại lý truyền thống có thể gặp khó khăn khi làm quen với Web Portal -> *Giải pháp*: Tổ chức 2 buổi đào tạo online và phát video hướng dẫn ngắn 2 phút.

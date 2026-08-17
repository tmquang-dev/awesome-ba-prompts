# Ví Dụ Mẫu: User Story & Acceptance Criteria (Gherkin Format)

### US-PAY-042: Rút Tiền Từ Ví Điện Tử Về Tài Khoản Ngân Hàng Đã Liên Kết

**Đặc tả User Story**:
* **As a** Người dùng ví điện tử đã xác thực danh tính (KYC Level 2),
* **I want to** Rút tiền từ số dư khả dụng trong ví về tài khoản ngân hàng liên kết chính chủ,
* **So that** Tôi có thể sử dụng tiền mặt hoặc chi tiêu ngoài hệ sinh thái ví.

**Đánh giá INVEST**:
* **Independent**: Độc lập với luồng Nạp tiền và Chuyển tiền P2P.
* **Negotiable**: Có thể điều chỉnh hạn mức rút tối thiểu/tối đa theo từng giai đoạn.
* **Valuable**: Giúp người dùng an tâm giữ tiền trong ví vì thanh khoản cao.
* **Estimable**: Team Dev có thể ước lượng ~5 Story Points (đã có kết nối Core Banking).
* **Small**: Đóng gói vừa vặn trong 1 Sprint.
* **Testable**: Có thể kiểm thử tự động với Mock Banking API.

---

### Acceptance Criteria (AC)

```gherkin
Scenario 1: Rút tiền thành công trong hạn mức (Happy Path)
  Given Người dùng đã đăng nhập vào ứng dụng
    And Tài khoản đã hoàn tất định danh KYC Level 2
    And Số dư khả dụng trong ví là 2,000,000 VND
    And Đã liên kết tài khoản ngân hàng Vietcombank hợp lệ
  When Người dùng nhập số tiền rút là 500,000 VND
    And Chọn ngân hàng nhận là Vietcombank
    And Nhấn "Tiếp tục" và xác thực thành công bằng FaceID
  Then Hệ thống trừ 500,000 VND khỏi số dư khả dụng của ví
    And Tạo một giao dịch rút tiền trạng thái "PROCESSING"
    And Gửi lệnh chuyển tiền đến cổng Ngân hàng Vietcombank
    And Hiển thị màn hình thông báo "Giao dịch rút tiền đang được xử lý trong vòng 5 phút"
    And Gửi thông báo Push Notification xác nhận giao dịch thành công

Scenario 2: Rút tiền vượt quá số dư khả dụng (Validation Error)
  Given Người dùng có số dư khả dụng là 300,000 VND
  When Người dùng nhập số tiền rút là 500,000 VND
  Then Hệ thống vô hiệu hóa nút "Tiếp tục"
    And Hiển thị thông báo lỗi màu đỏ dưới ô nhập tiền: "Số tiền rút vượt quá số dư khả dụng (300,000 VND)"
    And Không tạo bất kỳ giao dịch nào trong cơ sở dữ liệu

Scenario 3: Ngân hàng đối tác timeout / bảo trì (System Exception)
  Given Người dùng đã xác thực sinh trắc học thành công cho lệnh rút 500,000 VND
  When Cổng ngân hàng đối tác phản hồi lỗi Timeout (>30 giây) hoặc mã "BANK_MAINTENANCE"
  Then Hệ thống tự động hoàn lại 500,000 VND vào số dư khả dụng của ví
    And Cập nhật trạng thái giao dịch thành "FAILED_REFUNDED"
    And Hiển thị thông báo: "Ngân hàng nhận đang bảo trì, tiền đã được hoàn lại ví của bạn. Vui lòng thử lại sau."
    And Ghi log mã lỗi chi tiết vào hệ thống giám sát kỹ thuật

Scenario 4: Xác thực OTP/Sinh trắc học thất bại quá số lần quy định (Security Rule)
  Given Người dùng đang ở bước xác thực OTP rút tiền
  When Người dùng nhập sai mã OTP 3 lần liên tiếp
  Then Hệ thống khóa chức năng rút tiền của tài khoản trong vòng 30 phút
    And Hủy lệnh rút tiền hiện tại
    And Gửi cảnh báo bảo mật qua Email và SMS đã đăng ký
```

---

### 🔍 Self-Critique & Hoàn Thiện Của BA:
1. **Lỗ hổng đã soi thấy**: Chưa quy định rõ phí giao dịch rút tiền (Free hay trừ vào số tiền rút).
2. **Khắc phục**: Đã bổ sung quy tắc nghiệp vụ: *Miễn phí 3 giao dịch rút tiền đầu tiên trong tháng; từ giao dịch thứ 4 áp dụng mức phí 1,100 VND + 0.5% giá trị rút.*

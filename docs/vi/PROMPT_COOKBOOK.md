# BA Copilot Pro v2.2 — Kho 35+ Prompt Gợi Ý Thực Chiến (Cookbook)

> **Ngôn ngữ:** [English](../PROMPT_COOKBOOK.md) | **Tiếng Việt**  
> **Hướng dẫn chi tiết:** [Hướng Dẫn Sử Dụng Toàn Tập](USAGE_GUIDE.md)

Khác với các mẫu prompt 20 dòng dài lê thê thời 2024, `ba-copilot-pro` v2.2 đã tích hợp sẵn toàn bộ kỷ luật Senior BA bên trong **7 Playbooks**. Bạn chỉ cần copy các câu lệnh ngắn **2–4 dòng** bên dưới, thay phần trong ngoặc `[...]` bằng bối cảnh thật là Agent sẽ tự bung toàn bộ cấu trúc (Decision Table, State Matrix, Gherkin, Safe Mermaid, Python ROI/IRR, UAT/RTM, Adversarial Audit).

---

## Mục Lục Nhanh
- [1. Khơi Gợi Yêu Cầu & Chuẩn Bị Họp (Playbook 01)](#1-khơi-gợi-yêu-cầu--chuẩn-bị-họp-playbook-01)
- [2. Đặc Tả, User Story & Quy Tắc Nghiệp Vụ (Playbook 02)](#2-đặc-tả-user-story--quy-tắc-nghiệp-vụ-playbook-02)
- [3. Quy Trình, Sơ Đồ & Prototype (Playbook 03)](#3-quy-trình-sơ-đồ--prototype-playbook-03)
- [4. Chiến Lược, Quản Trị, Tài Chính & Giao Tiếp (Playbook 04)](#4-chiến-lược-quản-trị-tài-chính--giao-tiếp-playbook-04)
- [5. Audit, Đánh Giá Change Request & Phòng Vệ Dự Án (Playbook 05)](#5-audit-đánh-giá-change-request--phòng-vệ-dự-án-playbook-05)
- [6. BA Cho Tính Năng AI / LLM (Playbook 06)](#6-ba-cho-tính-năng-ai--llm-playbook-06)
- [7. UAT, Chuyển Đổi Dữ Liệu, RTM & Go-Live (Playbook 07)](#7-uat-chuyển-đổi-dữ-liệu-rtm--go-live-playbook-07)
- [8. Luyện Nghề & Phỏng Vấn BA (`ba-career-coach`)](#8-luyện-nghề--phỏng-vấn-ba-ba-career-coach)
- [9. Combo Liên Hoàn Cho Dự Án Thật](#9-combo-liên-hoàn-cho-dự-án-thật)

---

## 1. Khơi Gợi Yêu Cầu & Chuẩn Bị Họp (Playbook 01)

### 1.0 Chốt Đúng Bài Toán — Chống Làm "Order-Taker" (Trước Khi Viết Spec!)
> **Tự kích hoạt:** Tách vấn đề gốc khỏi giải pháp áp đặt, Impact Mapping/JTBD, định lượng Chi phí nếu không làm gì và kiểm tra phương án quy trình `$0`.
```text
Stakeholder yêu cầu xây dựng: "[mô tả tính năng / dashboard / công cụ được yêu cầu]".
Trước khi viết spec, hãy chạy Cổng Problem Framing (Anti-Order-Taker): tách vấn đề gốc khỏi giải pháp, định lượng Chi phí nếu không làm gì trong 12 tháng, đề xuất ít nhất 1 phương án quy trình/vận hành $0, và khuyến nghị Làm tiếp / Đổi hướng / Dừng.
```

### 1.1 Hồ Sơ Nghiên Cứu Stakeholder & Silent Stakeholders
> **Tự kích hoạt:** Tra cứu ngữ cảnh, rủi ro chính trị nội bộ, danh sách *Silent Stakeholders* và câu hỏi bắt buộc phải hỏi.
```text
Lập hồ sơ chuẩn bị trước cuộc họp với [Tên, Chức danh] thuộc [Công ty/Phòng ban] về dự án [mô tả dự án].
Bối cảnh/căng thẳng đã biết: [tóm tắt ngắn].
Chỉ ra các "silent stakeholders" có thể chặn dự án về sau, top 3 rủi ro lệch kỳ vọng và 1 câu hỏi tối quan trọng không được bỏ sót.
```

### 1.2 Phỏng Vấn Khơi Gợi Từng Bước (Ý Tưởng Mờ → Spec)
> **Tự kích hoạt:** Hỏi 1–2 câu/lượt kèm gợi ý A/B/C + tóm tắt cuốn chiếu mỗi 2 lượt.
```text
Tôi cần đặc tả tính năng mới: [mô tả sơ bộ 1–2 câu] cho sản phẩm [ngành/hệ thống].
Đừng viết spec vội — hãy phỏng vấn tôi theo chế độ Guided Discovery (mỗi lượt 1–2 câu kèm lựa chọn A/B/C đề xuất) cho đến khi chốt xong phạm vi, quy tắc và edge cases.
```

### 1.3 Nghị Trình Họp 60 Phút & Câu Hỏi Hình Phễu
> **Tự kích hoạt:** Agenda phân bổ phút ưu tiên khám phá + câu hỏi khui mâu thuẫn giữa các bên.
```text
Thiết kế nghị trình họp 60 phút cho buổi [kickoff / workshop chốt yêu cầu / phỏng vấn 1-1] dự án [tên dự án].
Thành phần tham dự: [danh sách tên & vai trò].
Kèm bộ câu hỏi hình phễu tự nhiên giúp bóc tách xung đột ưu tiên giữa [Phòng A] và [Phòng B].
```

### 1.4 Đóng Vai Stakeholder Khó Tính (Roleplay)
> **Tự kích hoạt:** Trả lời sát thực tế (mơ hồ/phản bác) + tổng kết lỗi phỏng vấn khi thoát vai.
```text
Đóng vai [Tên, Chức danh], thái độ [dè dặt/phản đối] với dự án [tên dự án] vì [lý do].
Hãy trả lời mơ hồ giống người thật và giấu 2–3 mối lo ngầm trừ khi tôi hỏi đúng trọng tâm. Hỏi đáp từng câu một; khi tôi nói "thoát vai", hãy nhận xét những gì tôi bỏ sót và viết lại 2 câu hỏi yếu nhất của tôi.
```

### 1.5 Biến Ghi Chú / Transcript Cuộc Họp Thành Bảng REQ + Email BLUF
> **Tự kích hoạt:** Gắn nhãn `[CONFIRMED/INFERRED/ASSUMPTION/CONFLICT]` + Email tóm tắt `< 350` từ mở đầu bằng Quyết định & Action Items.
```text
Trích xuất yêu cầu có cấu trúc từ [file transcript đính kèm / ghi chú bên dưới] cho dự án [tên dự án] (Thành phần: [danh sách]).
Gắn nhãn nguồn gốc từng yêu cầu, chỉ ra mâu thuẫn giữa các bên, và soạn sẵn email tóm tắt BLUF (<350 từ) gửi lại ngay cho người dự họp.
```

### 1.6 Kế Hoạch Khơi Gợi Yêu Cầu 1 Trang
> **Tự kích hoạt:** Bảng chọn kỹ thuật tối ưu theo từng nhóm + thứ tự tiếp cận + rủi ro thiếu nguồn.
```text
Lập kế hoạch khơi gợi yêu cầu gọn trong 1 trang cho sáng kiến [mô tả] trong [X tuần].
Các nhóm stakeholder: [danh sách]. Tài liệu/quyết định đã có sẵn: [liệt kê hoặc đọc trong docs/].
Đề xuất kỹ thuật phù hợp từng nhóm, thứ tự gặp ai trước và cờ rủi ro bị sót nhóm người dùng.
```

---

## 2. Đặc Tả, User Story & Quy Tắc Nghiệp Vụ (Playbook 02)

### 2.1 User Story Sẵn Sàng Sprint Planning (Chế Độ Gấp)
> **Tự kích hoạt:** INVEST + Cờ cắt nhỏ SPIDR + Decision Table + State Matrix + Constraints Matrix + Gherkin AC + `<= 3` câu chốt A/B/C.
```text
Viết User Story + Acceptance Criteria (Gherkin) chuẩn Agent-Ready cho tính năng: [mô tả & giới hạn chính].
Ngữ cảnh: [ngành / đọc codebase nếu có].
Đang gấp để họp Sprint Planning — xuất bản thảo đầy đủ ngay, tự liệt kê giả định nguy hiểm và để lại tối đa 3 quyết định A/B/C cần PO chốt.
```

### 2.2 Chia Nhỏ Epic / Story Quá Khổ (SPIDR)
> **Tự kích hoạt:** 2 phương án cắt dọc (Slice 1 giao giá trị demo ngay) + khuyến nghị 1 phương án.
```text
Epic/Story này quá lớn cho 1 Sprint: "[dán mô tả Epic/Story]".
Ngữ cảnh & ràng buộc: [hệ thống, quy mô team, độ dài Sprint].
Chia nhỏ thành 2 phương án lát cắt dọc theo SPIDR (không tách ngang Frontend/Backend), đề xuất chọn 1 phương án và đánh dấu lát cắt nào vẫn còn quá to.
```

### 2.3 Dựng BRD / PRD Chuẩn Agent-Ready
> **Tự kích hoạt:** Mã truy vết xuyên suốt (`OBJ → FR → BR → AC`), tách Ràng buộc vs. Giả định, lưu `docs/ba/`, tự chạy `check_traceability.py --strict`.
```text
Viết tài liệu BRD/PRD chuẩn Agent-Ready cho dự án [tên & mục tiêu] và lưu vào docs/ba/[slug].md.
Đọc docs/schema hiện có trong workspace trước. Bao gồm Mục tiêu, Non-Goals, Mermaid, RACI, Business Rules + Decision Table, State Matrix, Gherkin AC và bảng Giả định nguy hiểm.
Chạy check_traceability.py --strict sau khi lưu.
```

### 2.4 Bóc Tách Quy Tắc Nghiệp Vụ & Decision Table Từ Chính Sách
> **Tự kích hoạt:** Phân loại Constraint/Computation/Derivation/Inference + Bảng quyết định không sót nhánh.
```text
Bóc tách toàn bộ quy tắc nghiệp vụ từ [file PDF chính sách / văn bản đính kèm].
Chuyển mọi luật nhiều điều kiện hoặc bậc thang thành Decision Table xác định, đánh dấu các tổ hợp bị thiếu hoặc mâu thuẫn, và viết câu hỏi A/B/C để xác nhận với chủ nghiệp vụ.
```

### 2.5 Từ Điển Dữ Liệu Đọc Thẳng Từ Codebase / Schema
> **Tự kích hoạt:** Đọc Prisma/SQL/OpenAPI/TS thực tế, bám đúng chuẩn đặt tên repo, gắn phân loại PII.
```text
Đọc [đường dẫn file schema/models/OpenAPI hoặc danh sách trường] và lập Data Dictionary hoàn chỉnh.
Giữ đúng quy ước đặt tên hiện tại của repo, phân loại PII/độ nhạy từng trường, ghi rõ quy tắc validation/làm tròn và đánh dấu các trường mơ hồ hoặc thiếu cột audit/idempotency.
```

### 2.6 Đặc Tả Ánh Xạ Trường Tích Hợp Hệ Thống (API / Event Field Mapping)
> **Tự kích hoạt:** Bảng ánh xạ Source → Transform → Target, Hợp đồng Auth/SLA/Versioning, chính sách Retry/Idempotency/DLQ.
```text
Lập Đặc tả Ánh xạ Trường Tích hợp (Integration Field Mapping) giữa [Hệ thống nguồn, VD: OMS] và [Hệ thống đích, VD: ERP] cho [API/Event].
Đọc trước schema/contract hiện có trong repo. Xuất phần Contract Header, bảng ánh xạ từng trường (biến đổi, null/default, làm tròn, PII) và chính sách Retry + Dead-Letter Queue (DLQ).
```

---

## 3. Quy Trình, Sơ Đồ & Prototype (Playbook 03)

### 3.1 Khai Phá Quy Trình As-Is Từ Codebase (Phát Hiện `[CODE-DRIFT]`)
> **Tự kích hoạt:** Đọc code/cron job thật → Cấu trúc BPMN + chỉ rõ điểm code chạy khác tài liệu.
```text
Đọc [đường dẫn code / controller / batch job] để vẽ lại quy trình As-Is THỰC TẾ của nghiệp vụ [tên quy trình].
Xuất cấu trúc chuẩn BPMN (Pools, Lanes, Events, Verb-Noun Tasks, điều kiện Gateway chính xác, Message Flows) và gắn cờ [CODE-DRIFT] ở mọi điểm code đang chạy khác với [tài liệu/lời mô tả].
```

### 3.2 Thiết Kế Cải Tiến As-Is → To-Be + Mermaid An Toàn
> **Tự kích hoạt:** Bảng định lượng cải tiến + Mermaid Swimlane bọc ngoặc kép chống lỗi + lộ trình 2 pha.
```text
Cải tiến quy trình As-Is sau sang To-Be nhằm giải quyết [các điểm nghẽn chính] trong ràng buộc [ngân sách/pháp lý/kỹ thuật]:
[mô tả As-Is hoặc chỉ định file].
Xuất bảng Điểm nghẽn → Thay đổi → Tác động định lượng, sơ đồ Mermaid Flowchart phân làn an toàn cú pháp, và kế hoạch triển khai 2 giai đoạn.
```

### 3.3 Phân Tích Nguyên Nhân Gốc Rễ (5 Whys RCA)
> **Tự kích hoạt:** Chuỗi nhân quả 5 Whys + phân biệt nguyên nhân gốc vs yếu tố góp phần + bước kiểm chứng nhanh.
```text
Thực hiện phân tích 5 Whys cho sự cố vận hành/sản phẩm sau: [triệu chứng + số liệu/mốc thời gian].
Phân biệt rõ nguyên nhân gốc rễ với yếu tố góp phần, đánh giá xác suất + bằng chứng, và đề xuất 2–3 bước kiểm chứng rẻ nhất trước khi đề xuất giải pháp.
```

### 3.4 Viết SOP Cho Nhân Sự Tuần Đầu Tiên
> **Tự kích hoạt:** Hướng dẫn chi tiết từng cú click/hệ thống + bảng Ngoại lệ + Thẻ tra cứu 1 màn hình.
```text
Chuyển [quy trình / file] thành tài liệu SOP cho [đối tượng, ví dụ: Nhân viên CSKH mới].
Các bước hay làm sai: [liệt kê]. Các ngoại lệ hay gặp: [liệt kê].
Bổ sung bảng Xử lý Ngoại lệ và thẻ tra cứu nhanh 1 màn hình ở cuối tài liệu.
```

### 3.5 Bộ 3 Sơ Đồ Hệ Thống (Sequence + State + ERD)
> **Tự kích hoạt:** Mermaid chuẩn cú pháp có khối `alt` timeout/lỗi, trạng thái đối soát và quan hệ PK/FK.
```text
Vẽ bộ sơ đồ Mermaid an toàn cú pháp cho tính năng [tên tính năng/hệ thống]:
1. sequenceDiagram mô tả tương tác API/Event kèm các nhánh `alt` timeout và lỗi
2. stateDiagram-v2 mô tả trọn vòng đời thực thể gồm cả trạng thái lỗi/đối soát
3. erDiagram có PK/FK, kiểu dữ liệu, tính đếm (Cardinality) và các quy tắc toàn vẹn chính.
```

### 3.6 Soi Lỗ Hổng Thiết Kế UI & Xuất Prototype HTML Tương Tác
> **Tự kích hoạt:** Soi thiếu Empty/Loading/Error/Permission trên Figma/ảnh + xuất file `.html` bấm thử được ngay.
```text
[Dán link Figma / đính kèm ảnh UI HOẶC mô tả luồng màn hình]:
1. Soi luồng giao diện và liệt kê mọi trạng thái còn thiếu (Empty, Loading, Error, Không có quyền, Timeout, Tràn chữ).
2. Tạo file HTML prototype tương tác đơn tệp (lưu tại docs/ba/[slug]-prototype.html) để demo bấm thử luồng chính và ca lỗi cho Stakeholder duyệt trước khi Dev code.
```

---

## 4. Chiến Lược, Quản Trị, Tài Chính & Giao Tiếp (Playbook 04)

### 4.1 Bản Đồ Stakeholder & Chiến Lược Gây Ảnh Hưởng
> **Tự kích hoạt:** Ma trận Quan tâm/Ảnh hưởng + Thái độ có bằng chứng + Chiến lược cá nhân hóa không sáo rỗng.
```text
Lập bản đồ Stakeholder và phân tích tầm ảnh hưởng cho dự án [mô tả] gồm: [danh sách tên, vai trò, phòng ban, thái độ].
Tránh lời khuyên chung chung ("giữ liên lạc") — ghi rõ kênh, tần suất, câu hỏi lặp lại mỗi lần gặp, cặp cần gặp riêng trước khi họp nhóm và dấu hiệu rủi ro cản trở.
```

### 4.2 Ma Trận RACI & Kiểm Toán Điểm Nghẽn Thẩm Quyền
> **Tự kích hoạt:** Kiểm tra chặt quy tắc 1 `A`, >=1 `R`, `>3 C` nghẽn, `>4 A` quá tải và lệch thẩm quyền thực tế.
```text
Lập ma trận RACI cho dự án [tên dự án] gồm Các hoạt động: [danh sách] và Vai trò: [danh sách].
Tự kiểm toán điểm nghẽn (>3 C), quá tải (>4 A), vai trò thừa, và chỉ ra vai trò `A` nào không thực sự có thẩm quyền duyệt ngân sách/chính sách trong tổ chức.
```

### 4.3 Hòa Giải Xung Đột Giữa 2 Stakeholder
> **Tự kích hoạt:** Tìm nhu cầu ngầm bên dưới + 3 phương án hòa giải + kịch bản điều phối cuộc họp.
```text
Hòa giải xung đột yêu cầu trong ràng buộc [ngân sách/deadline/kỹ thuật]:
- [Bên A, Vai trò] đòi [X] vì [lý do].
- [Bên B, Vai trò] đòi [Y] vì [lý do].
Tìm nhu cầu gốc đằng sau lập trường, đề xuất 3 phương án giải quyết (ai được gì/nhượng gì/tác động dự án), chọn phương án mở màn và viết kịch bản lời thoại trung lập cho buổi họp.
```

### 4.4 Ưu Tiên Hóa MoSCoW / RICE / WSJF + Kịch Bản Cắt 30% Ngân Sách
> **Tự kích hoạt:** Lý do không sáo rỗng + rủi ro trì hoãn + kế hoạch thu gọn nhóm Must Have.
```text
Ưu tiên hóa danh sách yêu cầu cho dự án [tên] trong ràng buộc [deadline/ngân sách/capacity] theo [MoSCoW / RICE / WSJF]:
[dán danh sách hoặc trỏ tới docs/ba/file.md].
Nêu rõ rủi ro nếu dời pha, phụ thuộc chéo, và chỉ ra nhóm "Must Have" nào có thể cắt gọn thành bản nhỏ hơn nếu ngân sách hoặc tiến độ bị cắt 30%.
```

### 4.5 Business Case Tài Chính Trình CFO (ROI, Fixed/Variable OPEX Ramp-Up, Discounted Payback, IRR & Tail Risk)
> **Tự kích hoạt:** Chạy thật `financial_case_calc.py` với `--ramp-curve`, `--variable-opex` và `--leakage-stress` — 0% sai số + Discounted Payback + IRR + bảng độ nhạy 4 chiều + Tail Risk (`Combined + Leakage`) + kiểm toán Hard vs. Soft Savings.
```text
Lập Business Case tài chính trình CFO cho dự án [mô tả].
Thông số: CAPEX [X] trong [N] tháng build, OPEX cố định [Y1]/tháng + OPEX biến đổi [Y2]/tháng, lợi ích gộp ổn định [Z]/tháng từ tháng [M] theo đường cong ramp-up [VD: 25,60,100%], khung đánh giá [24/36] tháng, WACC [10%], rủi ro thất thoát thử nghiệm (Leakage Stress) [L]/tháng.
Chạy financial_case_calc.py tính Base, -30% Lợi ích, +30% Chi phí, Kịch bản Kép, Leakage Stress, Tail Risk (Combined + Leakage), Hòa vốn, Discounted Payback, IRR và NPV; kiểm toán Hard vs. Soft Savings và viết tóm tắt 30 giây cho CFO.
```

### 4.6 Bộ Giao Tiếp Chuẩn Điều Hành (Email BLUF / Slack / Dịch Dev → Biz)
> **Tự kích hoạt:** Chặn cứng số từ (`<250` từ Email, `<100` từ Slack, `<200` từ dịch không jargon) + trạng thái RAG.
```text
Soạn [Email báo cáo tiến độ BLUF (<250 từ) / Tin nhắn Slack (<100 từ) / Bản dịch kỹ thuật sang kinh doanh (<200 từ)] gửi [đối tượng].
Dữ kiện / giải thích từ Dev: [dán ghi chú hoặc lời Dev].
Quyết định cần duyệt: [liệt kê]. Mở đầu bằng trạng thái RAG, khuyến nghị rõ ràng và định lượng tác động.
```

### 4.7 Đánh Giá Mua Hay Tự Xây (Buy vs. Build) & Chấm Thầu RFP Có Trọng Số
> **Tự kích hoạt:** So sánh TCO 3–5 năm (gồm chi phí thoát khóa nhà cung cấp), Ma trận chấm điểm RFP có trọng số & cổng Pass/Fail, kịch bản demo bắt bài thực tế và điều khoản bảo vệ hợp đồng.
```text
Thực hiện phân tích Buy vs. Build và lập Ma trận Chấm thầu RFP có trọng số cho [hệ thống, VD: ERP / Billing / Nền tảng CSKH AI].
Các phương án: [Vendor A], [Vendor B] và [Tự xây In-House]. Ràng buộc: [ngân sách, tuân thủ dữ liệu, tiến độ].
So sánh TCO 3 năm (chạy financial_case_calc.py) kèm chi phí chuyển đổi/rời bỏ (switching cost), lập bảng chấm điểm RFP có cổng bắt buộc, viết 4 kịch bản demo ca khó bắt vendor chạy trực tiếp và 3 điều khoản bảo vệ hợp đồng.
```

---

## 5. Audit, Đánh Giá Change Request & Phòng Vệ Dự Án (Playbook 05)

### 5.1 Đánh Giá Tác Động Change Request 6 Chiều (Đọc Codebase)
> **Tự kích hoạt:** Đọc code/docs/tracker trước → Phán quyết CR, Delta `ADD/MODIFY/DEPRECATE`, Decision Table, Rollback Triggers, 3 phương án, RACI, Safe Mermaid & Email gửi Sếp.
```text
Đọc codebase/docs hiện tại [và Jira/issue tracker nếu có] để đánh giá tác động Change Request 6 chiều cho yêu cầu: [mô tả CR & mức độ gấp].
Đưa ra Phán quyết rõ ràng, bảng Delta yêu cầu + Gherkin AC, ngưỡng Rollback, so sánh 3 phương án, bảng Giả định nguy hiểm và email BLUF gửi Sếp chốt quyết định.
```

### 5.2 Audit Đặc Tả 3 Lăng Kính + Chạy Kiểm Tra Truy Vết
> **Tự kích hoạt:** Chạy `check_traceability.py --strict` + soi qua QA, Tech Lead, Security + đề xuất bản viết lại thay thế ngay.
```text
Chạy check_traceability.py --strict trên [docs/ba/ hoặc tài liệu bên dưới], sau đó audit qua đủ 3 lăng kính phản biện (QA đồng thời/biên, Tech Lead hiệu năng/rollback, Security/Fraud/Tuân thủ).
Xếp hạng lỗi theo Blocker / High / Medium kèm đoạn viết lại hoàn chỉnh có thể dán thay trực tiếp.
```

### 5.3 Thẩm Định Rủi Ro Giả Định (Assumptions Audit `L×I / 25`)
> **Tự kích hoạt:** Lôi ra giả định ngầm, chấm điểm cao nhất lên đầu, không nói giảm nói tránh, kèm bài test `< 1 ngày`.
```text
Chạy Assumptions Audit không khoan nhượng trên [dán đề xuất / trỏ file docs/ba/file.md].
Liệt kê cả giả định tường minh lẫn giả định ngầm, xếp hạng theo Danger Score (Xác suất sai 1–5 × Tác động 1–5), nêu rõ điều gì hỏng nếu sai và cách kiểm chứng rẻ nhất (<1 ngày).
```

### 5.4 Bắt Phình Phạm Vi (Scope Creep Detection)
> **Tự kích hoạt:** Đối chiếu Scope gốc + phân loại `Absorb / Defer / Reject / Formal CR`.
```text
So khớp Scope Statement đã ký ([dán hoặc trỏ file]) với danh sách yêu cầu hiện tại ([dán hoặc trỏ file]).
Phân loại từng mục thành In-Scope, Scope Creep hay Mơ hồ, và đề xuất hướng xử lý (Absorb / Dời Phase 2 / Từ chối / Lập CR chính thức) kèm lý do 1 câu.
```

### 5.5 Dự Báo Thất Bại 12 Tháng (Solution Pre-Mortem) & Risk Register
> **Tự kích hoạt:** 5 kịch bản thất bại sát thực tế nhất + 1 hành động ngay tháng này cho mỗi kịch bản (0 rủi ro sáo rỗng).
```text
Chạy Solution Pre-Mortem 12 tháng tới và lập Risk Register cho [giải pháp đề xuất / file spec].
Viết 5 kịch bản thất bại khả dĩ nhất (chuyện gì hỏng, tín hiệu sớm nào bị phớt lờ, ai chịu thiệt) kèm 1 việc cụ thể phải làm ngay trong tháng này cho từng kịch bản.
```

---

## 6. BA Cho Tính Năng AI / LLM (Playbook 06)

### 6.1 Đặc Tả Tính Năng AI / LLM Chuẩn Production
> **Tự kích hoạt:** Cổng phân quyền LLM vs. Deterministic Rule Engine, Decision Table định tuyến AI, Ma trận sai sót bất đối xứng & Hợp đồng EVAL (`EVAL-###`), Shadow → Canary → Circuit Breaker, Gherkin chống Prompt Injection và kinh tế học Token mùa tải đỉnh.
```text
Viết đặc tả nghiệp vụ chuẩn Agent-Ready cho tính năng AI/LLM: [mô tả tính năng, sản lượng, mục tiêu, ràng buộc].
Áp dụng nguyên tắc sắt tách LLM vs. Deterministic Policy Rule Engine, lập Decision Table định tuyến AI, định nghĩa Ma trận sai sót & Hợp đồng EVAL (EVAL-###), viết Gherkin AC chặn Prompt Injection / Timeout / Circuit Breaker, và tính trần chi phí Token + phương án tải đỉnh 5x.
```

### 6.2 Thẩm Định Rủi Ro Tính Năng AI Trước Khi Duyệt Ngân Sách
> **Tự kích hoạt:** Stress-test ranh giới thẩm quyền LLM, lách ngưỡng (smurfing), tuân thủ PII và tác động Leakage lên Payback qua Python script.
```text
Thẩm định rủi ro đề xuất tính năng AI sau ([dán nội dung hoặc file]) trước khi trình Ban giám đốc:
1. Quyết định nào BẮT BUỘC phải rút khỏi LLM đưa về Rule Engine tất định?
2. Các lỗ hổng Prompt Injection / lách hạn mức (smurfing) / giả mạo dữ liệu?
3. Rủi ro bảo mật PII & tuân thủ pháp lý?
4. Chạy financial_case_calc.py kiểm tra nếu tỷ lệ duyệt sai (Leakage) là 2%–3% thì thời gian hoàn vốn thay đổi ra sao?
```

---

## 7. UAT, Chuyển Đổi Dữ Liệu, RTM & Go-Live (Playbook 07)

### 7.1 Đặc Tả Chuyển Đổi Dữ Liệu Cũ & Cut-Over (Freeze Hoặc Zero-Downtime CDC)
> **Tự kích hoạt:** Soi dữ liệu bẩn trước khi chuyển đổi (Data Profiling), chọn mô hình Freeze vs. Zero-Downtime Dual-Write/CDC, bảng ánh xạ & làm sạch, cổng đối soát Dry-Run (`0.00` sai lệch), điểm không thể quay đầu (PoNR).
```text
Viết Đặc tả Chuyển đổi Dữ liệu & Cut-Over (Data Migration Spec) chuyển [nhóm dữ liệu & độ sâu lịch sử, VD: 24 tháng công nợ mở] từ [Hệ thống cũ] sang [Hệ thống mới] với ràng buộc downtime [cửa sổ đóng băng HOẶC 24/7 zero downtime].
Đọc schema sẵn có trước. Bao gồm Data Profiling dữ liệu bẩn, chọn mô hình Freeze vs. Zero-Downtime Dual-Write/CDC, bảng Mapping & Cleansing, thứ tự nạp dữ liệu, cổng Dry-Run đối soát (số dòng + 0.00 sai lệch) và Điểm không thể quay đầu (Rollback PoNR).
```

### 7.2 Bộ Kế Hoạch UAT, Phân Loại Lỗi S1–S4 & Biên Bản Ký Duyệt
> **Tự kích hoạt:** UAT Entry/Exit Criteria, Ma trận kịch bản nghiệp vụ (`UAT-###`), SLA xử lý lỗi `S1–S4`, mẫu ký duyệt Business Sign-Off.
```text
Tạo Bộ Kế hoạch Nghiệm thu UAT từ [docs/ba/file.md hoặc phạm vi release] cho đợt phát hành [tên release].
Bao gồm Entry/Exit Criteria, Ma trận kịch bản nghiệp vụ phủ 100% Must-Have FR/BR/AC theo từng vai trò RBAC, bảng phân loại lỗi S1–S4 kèm SLA và khung biên bản ký duyệt UAT.
```

### 7.3 Ma Trận Truy Vết (RTM) & Sẵn Sàng Go/No-Go + Kiểm Toán KPI 30/60/90 Ngày
> **Tự kích hoạt:** Chạy `check_traceability.py --strict`, xuất RTM `OBJ → FR → BR → US → AC → UAT`, Checklist Go/No-Go & kế hoạch đo lợi ích sau Go-Live.
```text
Chạy check_traceability.py --strict trên [docs/ba/], sau đó lập:
1. Ma trận Truy vết Yêu cầu đầy đủ (RTM: OBJ -> FR -> BR -> US -> AC -> UAT) đánh dấu mọi yêu cầu chưa được kiểm thử
2. Checklist Go/No-Go Release Readiness & Hypercare (14 ngày đầu)
3. Kế hoạch kiểm toán hiện thực hóa lợi ích sau 30 / 60 / 90 ngày đối chiếu lại OBJ-### và P&L thực tế.
```

---

## 8. Luyện Nghề & Phỏng Vấn BA (`ba-career-coach`)

> Gọi tường minh bằng `/ba-career-coach` (hoặc *"Dùng skill `ba-career-coach`..."*).

- **Chuyển kinh nghiệm cũ sang ngôn ngữ BA trên CV:**
  > `/ba-career-coach Dịch kinh nghiệm [X năm] làm [CSKH / QA / Vận hành] của tôi sang các gạch đầu dòng CV chuẩn BA có kết quả định lượng. Hãy hỏi tôi số liệu thực trước và cảnh báo nếu câu nào bị phóng đại quá mức.`
- **Phỏng vấn thử thực chiến:**
  > `/ba-career-coach Đóng vai Hiring Manager phỏng vấn tôi vị trí [Junior / Mid / Senior] BA ngành [Fintech / E-commerce / SaaS]. Hỏi từng câu một xen kẽ hành vi & tình huống, chất vấn lại nếu tôi trả lời chung chung, và chấm điểm tổng kết sau 8 câu.`
- **Sinh đề bài Case Study & Đóng vai Stakeholder:**
  > `/ba-career-coach Tạo 1 đề bài BA thực tế trong ngành [Logistics / Bán lẻ / Y tế] gồm 4–5 stakeholder xung đột nhau kèm nỗi lo ẩn. Đừng giải giúp — hãy đóng vai bất kỳ stakeholder nào tôi phỏng vấn.`
- **Nhờ Senior BA chấm điểm Portfolio (Thang A–F):**
  > `/ba-career-coach Chấm điểm bài [BRD / User Story / Use Case] bên dưới như một Senior BA khó tính duyệt tài liệu của nhân viên mới trước giờ gặp khách. Cho điểm A–F, chỉ ra 3 lỗi nặng nhất, viết lại câu yếu nhất và đánh giá thẳng dưới góc nhìn nhà tuyển dụng.`

---

## 9. Combo Liên Hoàn Cho Dự Án Thật

### Combo A: Dự Án Mới Từ Ý Tưởng → Hồ Sơ Sẵn Sàng Cho Dev
1. **Lượt 1 (Discovery):** `"Phỏng vấn mình theo chế độ Guided Discovery (1–2 câu kèm A/B/C) cho ý tưởng [mô tả]."`
2. **Lượt 2 (BRD + Sơ đồ):** `"Tổng hợp các điểm đã chốt thành docs/ba/[slug]-brd.md kèm Decision Table, State Matrix và Mermaid an toàn. Chạy check_traceability.py --strict."`
3. **Lượt 3 (Prototype + Cắt Story):** `"Tạo file prototype bấm thử docs/ba/[slug]-prototype.html để demo Stakeholder, và tách BRD thành các User Story lát cắt dọc trong docs/ba/[slug]-stories.md."`
4. **Lượt 4 (Chốt an toàn):** `"Chạy Solution Pre-Mortem 12 tháng, Assumptions Audit và 3-Lens Adversarial Audit trên docs/ba/ — vá trực tiếp mọi lỗi Blocker/High vào tài liệu."`

### Combo B: Xử Lý Gấp Change Request Trên Hệ Thống Đang Chạy (Brownfield)
1. **Lượt 1 (Đọc code & Đánh giá):** `"Đọc schema/cron jobs/docs trong repo hiện tại và đánh giá tác động CR 6 chiều cho [mô tả CR]. Đưa ra Phán quyết, ngưỡng Rollback, 3 phương án và 3 câu chốt A/B/C."`
2. **Lượt 2 (Báo cáo Sếp):** `"Viết cả tin nhắn Slack (<100 từ) và email BLUF (<250 từ) trình Sếp phê duyệt Phương án 2 trước [deadline]."`
3. **Lượt 3 (Cập nhật Spec):** `"Sau khi Sếp duyệt Phương án 2, viết các User Story bổ sung + Gherkin AC + checklist chạy bóng sai số 0 vào docs/ba/cr-[id].md và kiểm tra bằng check_traceability.py --strict."`

### Combo C: Trình Duyệt Dự Án Tính Năng AI Cho Ban Giám Đốc / CFO
1. **Lượt 1 (Spec + Toán kiểm chứng):** `"Viết đặc tả tính năng AI (Playbook 06) và chạy financial_case_calc.py cho [mô tả dự án + thông số CAPEX/OPEX/Lợi ích + Leakage Stress]."`
2. **Lượt 2 (Phòng vệ trước Hội đồng):** `"Chạy Assumptions Audit không nói giảm + Pre-Mortem AI 12 tháng (lách ngưỡng, bùng chi phí token mùa sale, bẫy soft-savings) và cô đọng 3 điều kiện tiên quyết giải ngân trong tóm tắt 30 giây cho CFO."`

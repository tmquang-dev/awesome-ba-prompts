# BA Copilot Pro v2.2 — Hướng Dẫn Sử Dụng Toàn Tập

> **Ngôn ngữ:** [English](../USAGE_GUIDE.md) | **Tiếng Việt**  
> **Tài liệu kèm theo:** [Kho 35+ Prompt Gợi Ý Thực Chiến](PROMPT_COOKBOOK.md)

Tài liệu này hướng dẫn cách khai thác **100% sức mạnh của `ba-copilot-pro` v2.2** trên **Claude Code, OpenAI Codex, Cursor, GitHub Copilot, OpenCode, Gemini CLI, Antigravity** — và cả **ChatGPT / Claude Web Projects**.

---

## 1. 3 Phút Đầu Tiên: Kiểm Tra Skill Đã Chạy Thật Chưa

Sau khi cài đặt (xem [README.vi.md](../../README.vi.md)), hãy mở một **phiên chat mới** và chạy thử câu kiểm tra nhanh:

> `"Viết nhanh User Story + Acceptance Criteria (Gherkin) cho tính năng rút tiền từ ví điện tử về ngân hàng liên kết, tối đa 50 triệu/ngày. Đang gấp để họp Sprint Planning trong 15 phút nữa nên viết luôn giúp mình đừng hỏi nhiều."`

### 4 Dấu Hiệu Nhận Biết `ba-copilot-pro` v2.2 Đang Hoạt Động Thật
1. **Có mã truy vết xuyên suốt:** `US-###`, `BR-###`, `NFR-###`, `AC-###`, `ASM-###`.
2. **Bảng xác định thay cho văn xuôi:** Có **Decision Table** theo thứ tự ưu tiên, **State Transition Matrix** (khi ngân hàng timeout phải giữ `PENDING_RECONCILIATION`, tuyệt đối không auto-refund!), và **Constraints Matrix** (Idempotency, Concurrency, RBAC, Non-Goals).
3. **Đánh giá kích thước trung thực & Giả định chấm điểm:** Có cờ **INVEST + SPIDR Slicing** nếu Story quá lớn, kèm bảng **Assumptions chấm điểm `L×I / 25`** và tối đa **3 quyết định A/B/C**.
4. **Kiểm chứng toán bằng Python:** Khi hỏi Business Case (ROI/Payback/NPV), Agent sẽ chạy thật `financial_case_calc.py` thay vì tự nhẩm.

### Cách Chủ Động Gọi Khi Agent Chưa Tự Kích Hoạt
- Dùng slash command (Claude Code / Antigravity / Cursor / Codex): `/ba-copilot-pro <yêu cầu>`
- Nhắc trực tiếp bằng ngôn ngữ tự nhiên: `"Hãy dùng skill ba-copilot-pro để..."`
- Gọi skill luyện nghề BA tách riêng (0 token nền khi làm dự án): `/ba-career-coach <yêu cầu>`

---

## 2. Làm Chủ 2 Chế Độ Tương Tác & 3 Mức Độ Chặt (Lite / Standard / Enterprise)

| Chế độ | Khi nào dùng | Cách kích hoạt | Agent sẽ làm gì |
| :--- | :--- | :--- | :--- |
| **Khám phá cuốn chiếu (Guided Discovery)** | Ý tưởng còn mờ, chưa chốt luật nghiệp vụ/phạm vi. | *"Đừng viết vội — hãy phỏng vấn mình từng bước (1–2 câu kèm lựa chọn A/B/C)."* | Hỏi **1–2 câu trọng tâm/lượt** kèm **A / B / C có gợi ý mặc định**, tự tóm tắt các điểm đã chốt `[CONFIRMED]` mỗi 2 lượt trước khi viết spec. |
| **Chế độ Gấp (Urgent / Ship-Now)** | Sắp họp Sprint Planning, Sếp hỏi gấp, hoặc muốn có bản v1 ngay để phản biện. | *"Đang gấp — bỏ qua phỏng vấn, xuất bản thảo đầy đủ ngay kèm giả định nguy hiểm."* | Xuất **đầy đủ tài liệu hoàn chỉnh ngay lập tức**, liệt kê mọi giả định chấm điểm `L×I / 25`, và chỉ để lại **`<= 3` quyết định A/B/C** cho User Story (hoặc **`<= 5`** cho BRD/CR). |

---

## 3. Quy Trình End-to-End Trên Một Dự Án Thật (Xâu Chuỗi Cả 7 Playbooks)

Thay vì dùng rời rạc từng lệnh, hãy xâu chuỗi cả 7 Playbooks trong cùng thư mục `docs/ba/` để mã truy vết liên thông từ Mục tiêu Kinh doanh → Ký duyệt UAT → Kiểm toán KPI sau Go-Live:

```mermaid
flowchart LR
    D1["1. Khung bài toán & Khơi gợi (Playbook 01)"] --> D2["2. Quy trình & Prototype (Playbook 03)"]
    D2 --> D3["3. BRD, Mapping & AI Spec (Playbook 02 & 06)"]
    D3 --> D4["4. Stories & ROI Ramp-Up (Playbook 02 & 04)"]
    D4 --> D5["5. Audit & Pre-Mortem (Playbook 05)"]
    D5 --> D6["6. Migration, UAT & Go-Live (Playbook 07)"]
```

1. **Chặng 1 — Problem Framing & Discovery (`Playbook 01`):** Kiểm tra xem bài toán có thật sự cần viết code hay giải pháp quy trình `$0` đã đủ, sau đó nạp transcript/ghi chú họp vào `docs/ba/01-discovery.md` (`[CONFIRMED]`, `[INFERRED]`, `[ASSUMPTION]`, `[CONFLICT]`) + email BLUF (`< 350` từ).
2. **Chặng 2 — As-Is/To-Be & Prototype (`Playbook 03`):** Đọc code hiện tại bắt `[CODE-DRIFT]`, vẽ quy trình To-Be BPMN + Mermaid an toàn, và xuất file `.html` prototype bấm thử chốt nhanh với Stakeholder.
3. **Chặng 3 — Agent-Ready BRD, API Mapping & AI Spec (`Playbook 02` + `Playbook 06`):** Tổng hợp `docs/ba/03-brd.md` gồm `OBJ/FR/BR`, Decision Table, State Matrix, bảng ánh xạ trường tích hợp (`Source → Transform → Target`), NFR chuẩn quốc tế (WCAG, RTO/RPO, Đa tiền tệ) và cổng `EVAL-###` nếu là tính năng AI.
4. **Chặng 4 — Cắt nhỏ Story & Business Case CFO (`Playbook 02` + `Playbook 04`):** Chia Epic theo SPIDR vào `docs/ba/04-stories.md` kèm Gherkin AC + Constraints Matrix; chạy `financial_case_calc.py --ramp-curve` lấy ROI, Discounted Payback, IRR và NPV.
5. **Chặng 5 — Audit Phản Biện & Pre-Mortem (`Playbook 05` + `check_traceability.py`):** Chạy `check_traceability.py --strict docs/ba` (kiểm tra truy vết đúng hướng hạ nguồn, US có AC, từ mơ hồ và an toàn Mermaid) + Audit 3 lăng kính + Pre-Mortem 12 tháng.
6. **Chặng 6 — Data Migration, UAT & Đo Hiệu Quả Sau Go-Live (`Playbook 07`):** Viết đặc tả chuyển đổi dữ liệu cũ, bộ kế hoạch & ký duyệt UAT (`S1–S4`), lập Ma trận truy vết RTM, Checklist Go/No-Go và kế hoạch kiểm toán KPI 30/60/90 ngày.

---

## 4. Mẹo "Bơm Ngữ Cảnh" Để Ra Chất Lượng Senior BA (Power-Ups)

### A. Làm việc trên dự án có code sẵn (Brownfield — 80% việc BA thực tế)
Mở Agent **ngay trong thư mục mã nguồn dự án** và nhắc Agent đọc trước:
- *"Đọc `prisma/schema.prisma`, `src/routes/refunds*` và `docs/` trước, rồi đánh giá tác động Change Request 6 chiều cho yêu cầu..."*
- *"Đọc job `jobs/monthly_rebate.*` để bóc tách luồng As-Is thực tế và chỉ ra mọi `[CODE-DRIFT]` khác với tài liệu `docs/rebate-policy.md`."*

### B. Đầu vào đa phương thức (Multimodal)
Đính kèm trực tiếp file transcript (`.txt/.md/.vtt`), file PDF quy trình/hợp đồng, ảnh chụp bảng trắng, file Excel export hoặc ảnh chụp màn hình thiết kế UI.

### C. Kết nối MCP / CLI (Tự động nâng cấp nếu có, không có vẫn chạy mượt)
- **Có kết nối Jira / Linear / GitHub Issues / Figma MCP:** Dán mã ticket hoặc link Figma → Agent tự đọc phụ thuộc chéo và soi các trạng thái UI bị thiếu (Empty / Loading / Error / Timeout).
- **Không cài MCP nào:** Mọi Playbook vẫn hoạt động 100% độc lập bằng file cục bộ, HTML prototype đơn tệp và Markdown chuẩn.

### D. Chạy tay 2 Script Python (hoặc gắn vào CI / Pre-PR Gate)
Cả 2 script dùng **Python 3 chuẩn (không cần `pip install`)**:
```bash
# 1. Tính ROI / Simple & Discounted Payback / IRR / NPV / Ramp-Up (Fixed + Variable OPEX) / Độ nhạy 4 chiều + Leakage & Tail Risk
python3 skills/ba-copilot-pro/scripts/financial_case_calc.py \
  --capex 1200 --build-months 3 --horizon-months 24 \
  --monthly-benefit 600 --monthly-opex 120 --variable-opex 60 \
  --ramp-curve 25,60,100 --leakage-stress 150 --discount-rate 0.10 \
  --currency "trieu VND" --post-golive-ref

# 2. Kiểm tra truy vết ID & quét từ mơ hồ trong thư mục tài liệu spec
python3 skills/ba-copilot-pro/scripts/check_traceability.py --strict docs/ba
```

---

## 5. Prompt Thường vs. Prompt Khai Thác Hết Sức Mạnh

| Tác vụ | Prompt thường (đầu ra chung chung) | Prompt chuẩn v2.2 (đầu ra bàn giao thẳng cho Dev/CFO) |
| :--- | :--- | :--- |
| **User Story** | *"Viết User Story cho tính năng hủy đơn hàng."* | *"Viết User Story + Gherkin AC cho khách tự hủy đơn hàng (cho hủy trước khi ĐVVC lấy hàng; không hủy từng phần; hoàn về nguồn thanh toán gốc). Đọc `src/orders/state.ts` trước. Chế độ gấp — xuất bản đầy đủ + <=3 câu chốt A/B/C."* |
| **Change Request** | *"Đánh giá tác động đổi thanh toán tháng sang năm."* | *"Đọc schema billing và cron jobs trong repo, chạy đánh giá tác động Change Request 6 chiều khi thêm gói trả trước theo năm song song gói tháng. Kèm ngưỡng Rollback, 3 phương án và email BLUF (<250 từ) gửi Sếp."* |
| **Business Case** | *"Tính ROI cho chatbot AI hỗ trợ khách hàng."* | *"Lập Business Case trình CFO cho AI Chatbot: CAPEX 1.2 tỷ (3 tháng build), OPEX 180tr/tháng, 40k ticket/tháng × 25k VND, giảm 60% từ tháng 4, khung 24 tháng, WACC 10%. Chạy script tài chính kèm Leakage Stress 100tr/tháng và kiểm toán Hard vs. Soft Savings."* |
| **Audit Spec** | *"Xem giúp BRD này có lỗi gì không."* | *"Audit `docs/ba/03-brd.md` qua 3 lăng kính phản biện (QA đồng thời/biên, Tech Lead tải/rollback, Security/Fraud), chạy `check_traceability.py --strict` và viết lại hoàn chỉnh từng điểm lỗi Blocker/High."* |

---

## 6. Dùng Trên Web UI (ChatGPT Projects / Claude.ai Projects)

1. Tạo một **Project** mới trên ChatGPT hoặc Claude.ai.
2. Dán nội dung `skills/ba-copilot-pro/SKILL.md` vào **Project Instructions**.
3. Tải đủ **7 file** trong `skills/ba-copilot-pro/playbooks/` và **5 file** trong `skills/ba-copilot-pro/templates/` vào **Project Files**.
4. **Mẹo hay trên Web:** Tải thêm `scripts/financial_case_calc.py` và bật **Code Interpreter / Analysis** để Web AI chạy script tính chính xác; bật **Artifacts / Canvas** để xem trực tiếp Mermaid và HTML prototype tương tác.

---

## 7. Xử Lý Lỗi Thường Gặp (FAQ)

| Vấn đề | Cách xử lý |
| :--- | :--- |
| **Agent không tự kích hoạt skill** | Mở **phiên chat mới** sau khi cài (Agent quét skill lúc khởi tạo phiên). Hoặc gõ thẳng `/ba-copilot-pro` / *"Đọc và làm theo skill `ba-copilot-pro`."* |
| **Agent hỏi quá nhiều khi mình đang gấp** | Thêm câu *"Chế độ gấp (Urgent Mode) — xuất bản thảo đầy đủ ngay kèm bảng giả định nguy hiểm và tối đa 3 quyết định A/B/C."* |
| **Lỗi `python: command not found` trên macOS/Linux** | Dùng `python3` thay cho `python` (cần Python 3.8+, không cần cài thư viện ngoài). |
| **Mermaid lỗi hiển thị trên Notion/GitHub** | Nhắc Agent kiểm tra lại luật **Safe Mermaid** (Playbook 03): bọc ngoặc kép `""` mọi nhãn tiếng Việt có dấu `()`, `/`, `:`, `&` và giữ mã Node ID hoàn toàn ASCII không dấu. |
| **Cập nhật bản mới thế nào?** | Chạy lại `npx skills add tmquang-dev/awesome-ba-prompts`, hoặc nếu cài bằng `--link` thì chỉ cần `git pull` trong repo đã clone. |

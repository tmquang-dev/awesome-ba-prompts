# 🚀 BA Copilot Pro — The Complete AI Toolkit for Business Analysts

[![Awesome](https://awesome.re/badge.svg)](https://github.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Prompts: 43+ Templates](https://img.shields.io/badge/Prompts-43%2B%20Templates-orange.svg)](#-danh-mục-43-prompt-templates-chuẩn-hóa)
[![Diagrams: Mermaid](https://img.shields.io/badge/Visuals-Mermaid%20JS-ff69b4.svg)](#module-10-sơ-đồ-trực-quan-mermaid-visual-diagrams)
[![Standard: INVEST & Gherkin](https://img.shields.io/badge/Standard-INVEST%20%7C%20Gherkin%20%7C%20BPMN-success.svg)](#)

> **Bộ công cụ & Thư viện Prompt AI toàn diện dành cho Business Analyst (BA), Product Owner (PO) và Solution Architect.**  
> Được phát triển và chuẩn hóa dựa trên thư viện **43 Prompt thực chiến của BAvolta**, mở rộng thêm hệ thống trực quan hóa **Mermaid Diagrams**, ma trận phân tích kỹ thuật và các biểu mẫu chuẩn quốc tế (BABOK, Agile/Scrum, INVEST, Gherkin).

---

## 📖 Mục Lục
1. [Giới Thiệu Chung](#-giới-thiệu-chung)
2. [4 Nguyên Tắc Cốt Lõi (BAvolta Philosophy)](#-4-nguyên-tắc-cốt-lõi-bavolta-philosophy)
3. [Cấu Trúc Thư Mục](#-cấu-trúc-thư-mục)
4. [Danh Mục 43 Prompt Templates Chuẩn Hóa](#-danh-mục-43-prompt-templates-chuẩn-hóa)
5. [Hướng Dẫn Cài Đặt & Tích Hợp](#-hướng-dẫn-cài-đặt--tích-hợp)
6. [Hướng Dẫn Sử Dụng Thực Chiến](#-hướng-dẫn-sử-dụng-thực-chiến)
7. [Ví Dụ Mẫu (Sample Outputs)](#-ví-dụ-mẫu-sample-outputs)
8. [Best Practices Khi Sử Dụng AI Cho BA](#-best-practices-khi-sử-dụng-ai-cho-ba)
9. [Đóng Góp & Giấy Phép](#-đóng-góp--giấy-phép)

---

## 🌟 Giới Thiệu Chung

Trong kỷ nguyên AI tạo sinh (GenAI), thách thức lớn nhất của một Business Analyst không phải là thiếu công cụ, mà là hiện tượng **"Garbage In, Garbage Out"** — prompt quá chung chung dẫn đến kết quả trả về hời hợt, thiếu ngữ cảnh và không thể áp dụng vào dự án thực tế.

**BA Copilot Pro** ra đời nhằm giải quyết triệt để vấn đề này bằng cách:
* Biến AI từ một cỗ máy sinh nội dung đơn thuần thành **một đối tác tư duy (Collaborative Thinking Partner)** và một **Senior BA cố vấn**.
* Đóng gói sẵn **43 Prompt chuyên sâu** bao phủ 100% vòng đời phân tích nghiệp vụ: từ nghiên cứu Stakeholder, khơi gợi yêu cầu, viết User Story, phân tích GAP/Impact, vẽ sơ đồ quy trình, đến thẩm định rủi ro và bảo vệ phạm vi dự án.
* Tự động phản biện (*Self-Critique*), bóc tách trường hợp ngoại lệ (*Edge Cases*) và chuẩn hóa dữ liệu đầu ra dưới dạng Bảng Markdown, Sơ đồ Mermaid, Cú pháp Gherkin.

---

## ⚡ 4 Nguyên Tắc Cốt Lõi (BAvolta Philosophy)

```
       ┌────────────────────────────────────────────────────────┐
       │             4 NGUYÊN TẮC VÀNG CỦA BA COPILOT           │
       └────────────────────────────────────────────────────────┘
                                   │
         ┌─────────────────────────┼─────────────────────────┐
         ▼                         ▼                         ▼
┌──────────────────┐      ┌──────────────────┐      ┌──────────────────┐
│  Ask Questions   │      │    Context is    │      │  Self-Critique   │
│ Before Answering │      │    Everything    │      │     and Fix      │
│  (5 Chữ Vàng)    │      │(Cá nhân hóa 100%)│      │(Nâng cấp bản thảo│
└──────────────────┘      └──────────────────┘      └──────────────────┘
                                   │
                                   ▼
                        ┌──────────────────┐
                        │   Quy Tắc 70 / 30│
                        │ (AI 70% Cơ học - │
                        │  BA 30% Đánh giá)│
                        └──────────────────┘
```

1. **"Ask me questions before answering" (Hỏi trước khi làm)**:
   * AI sẽ không vội vàng sinh ngay một tài liệu mẫu chung chung. Thay vào đó, AI chủ động đặt từ **3 - 5 câu hỏi trọng tâm** để làm rõ bối cảnh nghiệp vụ, người dùng mục tiêu, ràng buộc kỹ thuật và ngân sách trước khi bắt đầu.
2. **Context is everything (Ngữ cảnh là số 1)**:
   * Mọi câu trả lời phải gắn chặt với domain cụ thể (Fintech, E-commerce, SaaS, Logistics, EdTech, Y tế...).
3. **Self-Critique & Fix (Tự phản biện và vá lỗ hổng)**:
   * Sau khi sinh bản thảo đầu tiên, AI tự đặt câu hỏi: *"Tiêu chí này đã đủ testable chưa? Còn thiếu edge cases nào? Đội Dev có đủ thông tin để code không?"* và tự nâng cấp bản thảo lên độ hoàn thiện 90-95%.
4. **Phân định 70 / 30 (AI Draft - Human Polish)**:
   * AI xử lý 70% công việc cơ học (cấu trúc, bao quát kịch bản, định dạng bảng, từ điển dữ liệu); BA giữ 30% quan trọng nhất (quan hệ con người, nhạy cảm chính trị doanh nghiệp, quyết định cuối cùng).

---

## 📂 Cấu Trúc Thư Mục

```bash
ba-copilot-pro/
├── README.md                                # Tài liệu tổng quan và hướng dẫn sử dụng
├── SKILL.md                                 # File định nghĩa Skill chuẩn cho Antigravity AI
├── references/                              # Thư viện 43 Prompts chia theo 10 Module chuyên đề
│   ├── 01_meeting_prep_and_elicitation.md   # Prompts 1 - 8: Chuẩn bị họp & Khơi gợi yêu cầu
│   ├── 02_requirements_and_user_stories.md  # Prompts 9 - 13: User Story, INVEST, Gherkin AC, BRD, Data Dictionary
│   ├── 03_stakeholder_and_governance.md     # Prompts 14 - 16: Bản đồ Stakeholder, Ma trận RACI, Xử lý xung đột
│   ├── 04_process_modeling_and_analysis.md  # Prompts 17 - 21: BPMN, AS-IS to TO-BE, Viết SOP, 5 Whys RCA
│   ├── 05_gap_prioritization_and_finance.md # Prompts 22 - 24: Soi lỗ hổng GAP, MoSCoW, Business Case (ROI/TCO)
│   ├── 06_communication_and_change_mgmt.md # Prompts 25 - 28: Email tiến độ, Tin nhắn nhanh, Dịch Dev->Biz, Change Request
│   ├── 07_quality_review_and_audits.md      # Prompts 29 - 32: Audit yêu cầu, Audit Use Case, Audit Giả định rủi ro
│   ├── 08_agile_and_project_safeguards.md   # Prompts 33 - 38: Scope Creep, Risk Register, Sprint Planning, Pre-Mortem
│   ├── 09_career_and_skill_building.md      # Prompts 39 - 43: Chuyển đổi CV sang BA, Mock Interview, Chấm điểm A-F
│   └── 10_mermaid_visual_diagrams.md        # Mở rộng: Mẫu sơ đồ Flowchart, Sequence, State Machine, ERD
└── examples/                                # Các sản phẩm mẫu thực tế hoàn chỉnh
    ├── example_user_story_with_gherkin.md   # Mẫu US Rút tiền ví điện tử + AC Gherkin + Self-critique
    └── example_brd_full_cycle.md            # Mẫu Mini-BRD Hệ thống chiết khấu đại lý (Partner Rebates)
```

---

## 📚 Danh Mục 43 Prompt Templates Chuẩn Hóa

### Module 01: Chuẩn Bị Họp & Khơi Gợi Yêu Cầu (Elicitation)
* [x] **Prompt 1**: *Stakeholder Research Brief* — Lập hồ sơ nghiên cứu chân dung stakeholder trước buổi gặp quan trọng.
* [x] **Prompt 2**: *Meeting Agenda with Discovery Questions* — Thiết kế nghị trình họp 60 phút ưu tiên câu hỏi khơi gợi.
* [x] **Prompt 3**: *Pre-Meeting Risk Assessment* — Đánh giá rủi ro xung đột và phát hiện "silent stakeholders".
* [x] **Prompt 4**: *Stakeholder Simulation (Roleplay)* — Đóng vai mô phỏng stakeholder khó tính để luyện phỏng vấn.
* [x] **Prompt 5**: *Meeting Notes to Structured Requirements* — Chuyển đổi ghi chép thô thành danh sách yêu cầu có cấu trúc.
* [x] **Prompt 6**: *Meeting Summary & Action Items* — Tóm tắt cuộc họp gửi email (<400 từ) tập trung vào quyết định và việc cần làm.
* [x] **Prompt 7**: *Interview Question Generator* — Sinh 10 câu hỏi phỏng vấn hình phễu từ tổng quan đến chi tiết.
* [x] **Prompt 8**: *Elicitation Plan Builder* — Lập kế hoạch khơi gợi yêu cầu 1 trang lựa chọn kỹ thuật tối ưu cho từng nhóm.

### Module 02: Đặc Tả Yêu Cầu & Agile Stories
* [x] **Prompt 9**: *User Stories with Acceptance Criteria* — Viết Story INVEST kèm tiêu chí Gherkin (`Given-When-Then`) & Self-critique.
* [x] **Prompt 10**: *Epic & Story Slicer* — Chia nhỏ Epic quá khổ theo 4 chiến lược (Workflow, User type, Data variation, Exception).
* [x] **Prompt 11**: *Requirements Document Scaffold* — Hỏi 5-7 câu bối cảnh trước khi dựng khung tài liệu BRD/FRD.
* [x] **Prompt 12**: *Business Rules Extraction* — Bóc tách quy tắc nghiệp vụ (Constraint, Computation, Derivation, Inference).
* [x] **Prompt 13**: *Data Dictionary Generator* — Lập từ điển dữ liệu chuẩn snake_case, validation rules, kiểu dữ liệu và giá trị mẫu.

### Module 03: Phân Tích Stakeholder & Quản Trị
* [x] **Prompt 14**: *Stakeholder Map Generator* — Lập ma trận Quyền lực/Mối quan tâm (Interest/Influence) và chiến lược cá nhân hóa.
* [x] **Prompt 15**: *RACI Matrix Generator & Bottleneck Audit* — Phân bổ RACI và kiểm tra quá tải trách nhiệm / điểm nghẽn.
* [x] **Prompt 16**: *Conflict Resolution Strategy* — Tìm nhu cầu ngầm bên dưới và đề xuất 3 phương án hòa giải xung đột.

### Module 04: Mô Hình Hóa & Phân Tích Quy Trình
* [x] **Prompt 17**: *Process Description to Workflow* — Chuyển văn bản mô tả thành luồng tuần tự có điểm rẽ nhánh [DECISION].
* [x] **Prompt 18**: *BPMN-Ready Process Structure* — Chuẩn hóa các thành phần BPMN (Pools, Lanes, Tasks, Gateways, Message flows).
* [x] **Prompt 19**: *As-Is to To-Be Analysis* — Đề xuất quy trình tương lai giải quyết triệt để các điểm nghẽn của hiện trạng.
* [x] **Prompt 20**: *SOP Writer* — Viết hướng dẫn vận hành chuẩn từng bước cho nhân viên tuần đầu tiên.
* [x] **Prompt 21**: *Root Cause Analysis (5 Whys RCA)* — Phân tích nguyên nhân gốc rễ thay vì chữa triệu chứng bề nổi.

### Module 05: Phân Tích GAP, Ưu Tiên Hóa & Bài Toán Tài Chính
* [x] **Prompt 22**: *Requirements Gap Identification* — Soi lỗ hổng về phạm vi, hành trình người dùng, NFRs và tính khả vết.
* [x] **Prompt 23**: *MoSCoW Prioritization with Rationale* — Xếp hạng Must/Should/Could/Won't kèm 1 câu lý do bảo vệ thuyết phục.
* [x] **Prompt 24**: *Business Case Financial Summary* — Tính toán ROI, thời gian hoàn vốn (Payback Period), TCO và tóm tắt cho CFO.

### Module 06: Giao Tiếp & Quản Lý Thay Đổi
* [x] **Prompt 25**: *Stakeholder Update Email* — Soạn email báo cáo tiến độ dự án súc tích (<300 từ) cho ban lãnh đạo.
* [x] **Prompt 26**: *Quick Stakeholder Message* — Soạn tin nhắn Slack/Teams giải quyết công việc nhanh (<100 từ).
* [x] **Prompt 27**: *Technical-to-Business Translation* — Dịch thuật ngữ kỹ thuật phức tạp của Dev sang ngôn ngữ kinh doanh (<200 từ).
* [x] **Prompt 28**: *Change Request Impact Analysis* — Phân tích tác động 6 chiều khi có yêu cầu thay đổi tính năng giữa chừng.

### Module 07: Kiểm Tra Chất Lượng & Tự Audit
* [x] **Prompt 29**: *Requirements Quality Review* — Quét lỗi mơ hồ, kiểm tra tính test được và tính mâu thuẫn của yêu cầu.
* [x] **Prompt 30**: *Use Case Review* — Kiểm tra tính toàn diện của Use Case (Pre-conditions, Happy Path, Alternate Flows).
* [x] **Prompt 31**: *Stakeholder Register Audit* — Phát hiện các nhóm đối tượng bị bỏ sót hoặc chiến lược tiếp cận chung chung.
* [x] **Prompt 32**: *Assumptions Audit (Danger Rating)* — Lập bảng đánh giá độ nguy hiểm của các giả định chưa được kiểm chứng.

### Module 08: Agile & Bảo Vệ Dự Án
* [x] **Prompt 33**: *Scope Creep Detection* — So khớp danh sách tính năng phát sinh với Scope Statement ban đầu.
* [x] **Prompt 34**: *Project Risk Register Builder* — Lập bảng theo dõi 10 rủi ro chính kèm dấu hiệu cảnh báo sớm (Early Warning Signs).
* [x] **Prompt 35**: *Cross-Artifact Consistency Check* — Kiểm tra tính nhất quán chéo giữa BRD, Use Cases và Stakeholder Register.
* [x] **Prompt 36**: *Sprint Planning Support* — Tối ưu hóa khối lượng Backlog đưa vào Sprint dựa trên Capacity và Business Value.
* [x] **Prompt 37**: *Retrospective & Lessons Learned* — Phân tích cải tiến quy trình sau mỗi Sprint theo cơ chế 5 Whys.
* [x] **Prompt 38**: *Solution Pre-Mortem* — Dự báo 5 kịch bản thất bại sau 12 tháng triển khai để phòng ngừa từ sớm.

### Module 09: Chuyển Ngành & Luyện Phỏng Vấn BA
* [x] **Prompt 39**: *Translate Experience into BA Language* — Chuyển đổi kinh nghiệm cũ sang thuật ngữ chuẩn BA trên CV.
* [x] **Prompt 40**: *BA Interview Simulation* — Phỏng vấn thử 8-10 câu hỏi hóc búa kèm nhận xét điểm yếu và gợi ý sửa.
* [x] **Prompt 41**: *Practice Case Generator* — Tạo đề bài thực hành gắn liền với ngành nghề bạn đã quen thuộc.
* [x] **Prompt 42**: *Learn Concept Through Background* — Giải thích các khái niệm BA khó hiểu bằng phép ẩn dụ từ công việc cũ.
* [x] **Prompt 43**: *Mock Senior BA Review* — Nhờ Senior BA chấm điểm gắt gao theo thang A-F cho tài liệu tự làm.

### Module 10: Sơ Đồ Trực Quan (Mermaid Visual Diagrams)
* [x] **Visual Prompt 1**: *Business Process Flowchart* — Sơ đồ luồng quy trình nghiệp vụ phân làn (Subgraphs/Swimlanes).
* [x] **Visual Prompt 2**: *System Sequence Diagram* — Sơ đồ tuần tự tương tác API, Frontend, Backend và cổng thanh toán bên thứ ba.
* [x] **Visual Prompt 3**: *Entity State Diagram* — Sơ đồ vòng đời trạng thái dữ liệu (Draft -> Submitted -> Approved -> Disbursed).
* [x] **Visual Prompt 4**: *Entity Relationship Diagram (ERD)* — Sơ đồ quan hệ thực thể, khóa chính/ngoại và tính đếm (Cardinality).

---

## 💻 Hướng Dẫn Cài Đặt & Tích Hợp

### Cách 1: Sử dụng làm Antigravity Skill (Khuyến nghị)
Copy toàn bộ thư mục `ba-copilot-pro` vào thư mục Skills cấu hình của Antigravity:
```bash
# Windows
xcopy /E /I "D:\MyProject\Skills\ba-copilot-pro" "%USERPROFILE%\.gemini\config\skills\ba-copilot-pro"

# macOS / Linux
cp -r ./ba-copilot-pro ~/.gemini/config/skills/ba-copilot-pro
```
*Antigravity sẽ tự động nhận diện `SKILL.md` và kích hoạt bộ công cụ khi bạn trò chuyện về các chủ đề Business Analysis.*

### Cách 2: Sử dụng với Claude Projects / ChatGPT Custom GPT / Cursor / Copilot
1. Tạo một Project mới trên **Claude.ai** hoặc **ChatGPT**.
2. Tải file `SKILL.md` lên phần **Project Instructions** hoặc **Custom Instructions**.
3. Tải các file trong thư mục `references/` lên phần **Project Knowledge / Files**.
4. Bắt đầu tương tác với các câu lệnh ngắn gọn!

---

## 🎯 Hướng Dẫn Sử Dụng Thực Chiến

### Ví Dụ 1: Viết User Story kèm Tiêu chí Gherkin & Edge Cases
```text
Hãy đóng vai Senior BA. Viết User Story và Acceptance Criteria chi tiết cho tính năng:
"Người dùng yêu cầu hoàn tiền đơn hàng E-commerce khi hàng bị lỗi".
Áp dụng quy tắc INVEST, viết AC chuẩn Given/When/Then và tự phản biện các edge cases (mất mạng, hết hạn hoàn tiền, hoàn một phần).
```

### Ví Dụ 2: Dựng Sơ Đồ Quy Trình Phân Làn Bằng Mermaid
```text
Vẽ sơ đồ quy trình nghiệp vụ (Mermaid Flowchart) cho luồng:
"Phê duyệt hợp đồng mua sắm thiết bị trên 500 triệu đồng".
Bao gồm các làn (swimlanes): Nhân viên đề xuất, Trưởng phòng, Kế toán trưởng, Tổng giám đốc.
```

### Ví Dụ 3: Luyện Phỏng Vấn Thử Trước Buổi Tuyển Dụng
```text
Đóng vai Trưởng phòng BA tại một ngân hàng số đang phỏng vấn tôi cho vị trí BA.
Hãy hỏi tôi từng câu một, xoáy sâu vào kỹ năng xử lý xung đột yêu cầu giữa Khối Kinh doanh và Khối Rủi ro. Sau 5 câu hãy chấm điểm và nhận xét thẳng thắn cho tôi.
```

---

## 📊 Ví Dụ Mẫu (Sample Outputs)

### Sơ Đồ Mermaid Sinh Ra Từ Skill (Flowchart Mẫu)

```mermaid
flowchart TD
    Start([Khách hàng gửi yêu cầu hoàn tiền]) --> Step1[CSKH tiếp nhận & kiểm tra hạn 7 ngày]
    Step1 --> Decision1{Còn trong hạn 7 ngày?}
    
    Decision1 -- Không --> Reject1[Từ chối hoàn tiền & Thông báo lý do] --> End1([Kết thúc])
    Decision1 -- Có --> Step2[Tạo mã vận đơn thu hồi hàng về kho]
    
    Step2 --> Step3[Kho nhận hàng & đối soát tình trạng]
    Step3 --> Decision2{Hàng còn nguyên vẹn/Lỗi do NSX?}
    
    Decision2 -- Sai lệch --> Reject2[Từ chối hoàn tiền & Gửi trả hàng] --> End1
    Decision2 -- Đạt chuẩn --> Step4[Kế toán duyệt lệnh hoàn tiền tự động]
    
    Step4 --> Step5[Tiền về ví/tài khoản khách trong 24h]
    Step5 --> Success([Hoàn tất hoàn tiền])
```

---

## 🛡️ Best Practices Khi Sử Dụng AI Cho BA

| Nên Làm (Do's) | Không Nên Làm (Don'ts) |
| :--- | :--- |
| ✅ **Ẩn danh hóa dữ liệu (Anonymize)**: Thay thế tên khách hàng thực, số CMND/CCCD, thẻ tín dụng bằng dữ liệu giả định trước khi đưa vào AI. | ❌ **Tuyệt đối không paste dữ liệu nhạy cảm**: Không đưa thông tin PII, bí mật kinh doanh, mã nguồn bảo mật vào AI công cộng. |
| ✅ **Thúc đẩy hội thoại 2 chiều**: Cung cấp mục tiêu kinh doanh, ngân sách và đối tượng người dùng cụ thể. | ❌ **Không chấp nhận bản nháp đầu tiên mà không kiểm duyệt**: AI có thể tạo ra văn phong bóng bẩy nhưng sai logic nghiệp vụ. |
| ✅ **Kiểm chứng tính khả thi kỹ thuật**: Luôn cùng Tech Lead và QA rà soát lại trước khi ký duyệt tài liệu. | ❌ **Không dùng AI thay thế giao tiếp con người**: Đừng để AI đi đàm phán quan hệ chính trị hay đọc cảm xúc của Stakeholder trong phòng họp. |

---

## 🤝 Đóng Góp & Giấy Phép

* **Tác giả phát triển bộ skill**: Tích hợp & Mở rộng bởi [Antigravity Community](https://github.com).
* **Nguồn cảm hứng**: Dựa trên nghiên cứu từ [BAvolta.com](https://bavolta.com) bởi Mindaugas.
* **Giấy phép (License)**: Dự án được phát hành dưới giấy phép [MIT License](LICENSE) — Bạn hoàn toàn tự do sử dụng, tùy biến và chia sẻ cho mục đích cá nhân lẫn thương mại.

---

<div align="center">
  <sub>Được thiết kế với sự tận tâm dành riêng cho cộng đồng Business Analyst Việt Nam & Quốc tế.</sub>
</div>

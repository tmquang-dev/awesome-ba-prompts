# 🚀 BA Copilot Pro v2.2 — Hệ Điều Hành Phân Tích Nghiệp Vụ Đa-Agent

> **Ngôn ngữ:** [English](README.md) | **Tiếng Việt**

[![Version: 2.2 Hardened](https://img.shields.io/badge/Version-2.2%20Hardened-blue.svg)](CHANGELOG.md)
[![Spec: agentskills.io](https://img.shields.io/badge/Standard-agentskills.io-purple.svg)](https://agentskills.io)
[![Agents: Claude | Codex | Cursor | Copilot | Gemini | OpenCode](https://img.shields.io/badge/Agents-Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20Copilot%20%7C%20Gemini%20%7C%20OpenCode-00b894.svg)](#-cài-đặt-nhanh-cho-mọi-ai-agent)
[![CI: Python Tests + Traceability](https://img.shields.io/badge/CI-Unit%20Tests%20%2B%20Strict%20Linter-brightgreen.svg)](.github/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Hệ điều hành Phân tích Nghiệp vụ chuẩn mở ([`agentskills.io`](https://agentskills.io)) dành cho Business Analyst (BA), Product Owner (PO), Product Manager và Solution Architect.**  
> Tương thích trọn vẹn với **Claude Code, OpenAI Codex, Cursor, GitHub Copilot, OpenCode, Gemini CLI, Antigravity** — và cả **ChatGPT / Claude.ai Web Projects**. Tự động phản hồi & xuất tài liệu bằng đúng ngôn ngữ bạn dùng.

📚 **Đọc ngay sau khi cài:** **[Hướng Dẫn Sử Dụng Toàn Tập](docs/vi/USAGE_GUIDE.md)** · **[Kho 35+ Prompt Gợi Ý](docs/vi/PROMPT_COOKBOOK.md)** · **[Báo Cáo Kiểm Chứng RED–GREEN](evals/red_green_verification_report.md)** · **[Changelog](CHANGELOG.md)**

---

## ⚡ Cài Đặt Nhanh Cho Mọi AI Agent

### Cách 1: 1 dòng lệnh cho mọi Agent hỗ trợ `skills` CLI *(Khuyến nghị)*
Hoạt động trên **Claude Code, Codex, Cursor, GitHub Copilot, OpenCode, Gemini CLI, Windsurf, Antigravity**:
```bash
npx skills add tmquang-dev/awesome-ba-prompts
```

### Cách 2: Cài trực tiếp làm Plugin trong Claude Code
```text
/plugin marketplace add tmquang-dev/awesome-ba-prompts
/plugin install ba-copilot-pro@awesome-ba-prompts
```

### Cách 3: Dùng Installer script (Không cần Node.js)
```bash
git clone https://github.com/tmquang-dev/awesome-ba-prompts.git
cd awesome-ba-prompts
```

- **macOS / Linux:**
  ```bash
  ./install/install.sh                        # Mặc định: ~/.agents/skills/ (chuẩn chung đa Agent)
  ./install/install.sh --target detect --link # Tự nhận diện mọi Agent đang cài & tạo symlink
  ./install/install.sh --target claude        # Hoặc: codex | cursor | copilot | gemini | opencode | all
  ./install/install.sh --project /path/to/app # Cài vào repo dự án cho cả team dùng chung
  ```
- **Windows (PowerShell 5.1 & 7+):**
  ```powershell
  .\install\install.ps1                        # Mặc định: %USERPROFILE%\.agents\skills\
  .\install\install.ps1 -Target detect -Link   # Tự nhận diện mọi Agent & tạo junction
  .\install\install.ps1 -Target claude         # Hoặc: codex | cursor | copilot | gemini | opencode | all
  .\install\install.ps1 -Project "C:\path\app" # Cài vào repo dự án cụ thể
  ```

### Cách 4: Dành cho BA dùng Web UI (ChatGPT Projects / Claude.ai Projects)
1. Tạo một **Project** mới trên ChatGPT hoặc Claude.ai.
2. Dán nội dung [skills/ba-copilot-pro/SKILL.md](skills/ba-copilot-pro/SKILL.md) vào **Project Instructions**.
3. Tải các file trong [skills/ba-copilot-pro/playbooks/](skills/ba-copilot-pro/playbooks/) và [skills/ba-copilot-pro/templates/](skills/ba-copilot-pro/templates/) lên **Project Files**. *(Tùy chọn: tải thêm `scripts/financial_case_calc.py` và bật Code Interpreter!)*

---

## 🎯 Quickstart 3 Phút & Top 6 Prompt Dùng Ngay

Mở **phiên chat mới** trong Agent của bạn rồi dán bất kỳ câu lệnh nào bên dưới (thay phần `[...]` bằng bối cảnh thật):

| Mục tiêu | Câu lệnh mẫu (Copy-Paste) |
| :--- | :--- |
| **1. Khơi gợi từ ý tưởng mờ** | `"Tôi muốn làm tính năng [mô tả 1 câu]. Đừng viết spec vội — hãy phỏng vấn tôi theo chế độ Guided Discovery (1–2 câu/lượt kèm gợi ý A/B/C) để chốt phạm vi và luật nghiệp vụ."` |
| **2. Viết User Story gấp** | `"Viết User Story + Gherkin AC chuẩn Agent-Ready cho [tính năng & giới hạn]. Đang gấp cho Sprint Planning — xuất bản thảo đầy đủ ngay kèm giả định nguy hiểm và <=3 câu chốt A/B/C."` |
| **3. Change Request trên code sẵn** | `"Đọc codebase/schema hiện tại trong repo và đánh giá tác động Change Request 6 chiều cho [mô tả CR]. Kèm ngưỡng Rollback, 3 phương án triển khai và email BLUF (<250 từ) gửi Sếp."` |
| **4. Business Case ROI trình CFO** | `"Lập Business Case tài chính cho [dự án]: CAPEX [X] (build [N] tháng), OPEX [Y]/tháng, lợi ích [Z]/tháng từ tháng [M] theo đường cong ramp-up [25,60,100%], khung [24] tháng, WACC [10%]. Chạy financial_case_calc.py lấy Discounted Payback, IRR, độ nhạy và kiểm toán Hard vs. Soft Savings."` |
| **5. Đặc tả tính năng AI / LLM** | `"Viết đặc tả nghiệp vụ cho tính năng AI: [mô tả]. Tách rõ LLM vs. Deterministic Rule Engine, bảng định tuyến, hợp đồng EVAL, Gherkin chống Prompt Injection và giới hạn chi phí Token tải đỉnh."` |
| **6. Migration, UAT & Go-Live** | `"Lập Đặc tả Data Migration, Bộ kế hoạch UAT (Entry/Exit + phân loại S1–S4), bảng RTM đầy đủ, Checklist Go/No-Go và kế hoạch kiểm toán KPI 30/60/90 ngày từ docs/ba/."` |

👉 **Xem đầy đủ hơn tại:** **[Hướng Dẫn Sử Dụng Toàn Tập](docs/vi/USAGE_GUIDE.md)** (Quy trình 6 chặng, Rigor Tiers, Brownfield, Web UI, FAQ) và **[Kho 35+ Prompt Gợi Ý Thực Chiến](docs/vi/PROMPT_COOKBOOK.md)**.

---

## 🌟 Điểm Đột Phá Của Phiên Bản v2.2

| Chiều nâng cấp | v1.0 (Thư viện Prompt tĩnh) | v2.2 (Universal Hardened Agentic BA OS) |
| :--- | :--- | :--- |
| **Đa nền tảng & Context** | Bám 1 runtime; mô tả dài dễ bị loại khỏi *context budget*. | Chuẩn mở **`agentskills.io`** (~70 dòng router), manifest Claude/Codex/AAIF, phân tầng độ chặt (`Lite/Standard/Enterprise`), 0 phụ thuộc cục bộ. |
| **Đọc bối cảnh (Brownfield)** | Bắt người dùng copy-paste tay (`[Paste notes/schema]`). | **Workspace-First**: tự đọc codebase, schema DB, API routes, docs & MCP/CLI kết nối trước khi hỏi; gắn nhãn `[CODE]`, `[CONFIRMED]`, `[ASSUMPTION]`. |
| **Khơi gợi thông minh** | Hỏi 5–7 câu mở dài dòng ngay cả khi đang gấp. | **Adaptive Discovery**: 1–2 câu kèm A/B/C khi khám phá; xuất ngay bản đầy đủ + bảng Giả định nguy hiểm khi đang gấp. |
| **Độ chặt đặc tả** | Văn xuôi + self-critique hình thức; dễ sót đồng thời & đối soát. | **Agent-Ready Specs**: Traceability IDs (`OBJ → FR → BR → US → AC → NFR/EVAL`), **Decision Table**, **State Matrix**, **Constraints Matrix**, và **Adversarial Audit 3 lăng kính** vá thẳng vào spec. |
| **Toán & Truy vết** | Tự nhẩm ROI và kiểm chéo bằng mắt. | **Python 3 scripts** (stdlib thuần) bảo đảm 0% sai số cộng trừ và quét tự động ID mồ côi/từ mơ hồ. |
| **Nghiệp vụ AI 2026+** | Chưa có mảng tính năng AI/LLM; Mermaid dễ gãy cú pháp. | **Playbook 06 chuyên cho AI/LLM** (Eval Gates, Prompt Injection, Circuit Breaker, Token Surge), Mermaid an toàn cú pháp, và prototype `.html` bấm thử độc lập. |
| **Tối ưu Token nền** | Gộp chung luyện phỏng vấn vào skill làm dự án. | Tách thành **`ba-career-coach`** riêng (`disable-model-invocation: true`, **0 token nền**). |

---

## 📂 Cấu Trúc Gói Phân Phối Đa-Agent

```text
awesome-ba-prompts/
├── README.md / README.vi.md                   # Tổng quan Tiếng Anh (mặc định) & Tiếng Việt
├── CHANGELOG.md / CONTRIBUTING.md / LICENSE   # Lịch sử phiên bản, hướng dẫn đóng góp, MIT
├── .github/workflows/verify.yml               # GitHub Actions CI (unit test, linter, installer)
├── docs/                                      # Hướng dẫn & Kho 35+ Prompt (EN + VI, 0 token nền)
├── .claude-plugin/ · .codex-plugin/ · .agents/# Manifest cho Claude Code, Codex & chuẩn AAIF
├── install/                                   # install.sh (macOS/Linux) & install.ps1 (Windows)
├── skills/
│   ├── ba-copilot-pro/
│   │   ├── SKILL.md                           # Router cốt lõi chuẩn agentskills.io
│   │   ├── playbooks/ (01 → 07)               # 7 Agentic Playbooks trọn vòng đời BA
│   │   ├── templates/                         # 5 khung đầu ra cấu trúc bắt buộc (Story, BRD, CR, AI, UAT/Migration)
│   │   ├── scripts/                           # financial_case_calc.py & check_traceability.py
│   │   └── examples/                          # 2 đặc tả mẫu chuẩn quốc tế (45/45 ID Pass)
│   └── ba-career-coach/SKILL.md               # Skill luyện nghề BA tách riêng (0 context load)
├── tests/test_scripts.py                      # Bộ Unit Test tự động cho scripts & repo
└── evals/                                     # Bộ kiểm thử & báo cáo RED–GREEN
```

---

## 📚 7 Agentic Playbooks Trọn Vòng Đời & Skill Đồng Hành

1. **[01_discovery_elicitation.md](skills/ba-copilot-pro/playbooks/01_discovery_elicitation.md)** — **Cổng Problem Framing chống làm Order-Taker** (JTBD/Impact Mapping, Chi phí không làm gì, phương án `$0`), Nghiên cứu Stakeholder & *Silent Stakeholders*, Phỏng vấn Guided Discovery (A/B/C), Nghị trình họp 60 phút, Roleplay, Chuyển transcript/ảnh thành REQ + Email BLUF.
2. **[02_specs_stories_rules.md](skills/ba-copilot-pro/playbooks/02_specs_stories_rules.md)** — User Story (INVEST + SPIDR + Decision Table + State Matrix + Constraints Matrix + Gherkin), BRD/PRD đầy đủ truy vết, Business Rules, Data Dictionary đọc từ schema, **Ánh xạ trường tích hợp API/Event (`Source → Transform → Target → DLQ`)** và **Checklist NFR Enterprise** (WCAG 2.1 AA, RTO/RPO, Đa tiền tệ/FX/i18n).
3. **[03_process_visuals_prototypes.md](skills/ba-copilot-pro/playbooks/03_process_visuals_prototypes.md)** — Khai phá As-Is từ code (`[CODE-DRIFT]`), BPMN, To-Be, 5 Whys RCA, SOP ngày đầu, Mermaid an toàn cú pháp, soi thiếu trạng thái UI/Figma và xuất prototype `.html` đơn tệp.
4. **[04_strategy_finance_governance.md](skills/ba-copilot-pro/playbooks/04_strategy_finance_governance.md)** — Stakeholder Map & Influence, RACI Audit thẩm quyền, Hòa giải xung đột, MoSCoW/RICE/WSJF, Business Case CFO (Ramp-Up, Discounted Payback, IRR, NPV), và bộ giao tiếp BLUF/RAG.
5. **[05_audit_safeguards_impact.md](skills/ba-copilot-pro/playbooks/05_audit_safeguards_impact.md)** — Change Request Impact 6 chiều (đọc codebase + Rollback + 3 phương án), Audit 3 lăng kính, Assumptions Audit (`L×I / 25`), Scope Creep, Risk Register, Sprint/Retro và Pre-Mortem 12 tháng.
6. **[06_ai_feature_ba.md](skills/ba-copilot-pro/playbooks/06_ai_feature_ba.md)** — BA cho tính năng AI/LLM: ranh giới LLM vs. Deterministic Rule Engine, Decision Table định tuyến AI, Ma trận chi phí sai sót & Hợp đồng Eval (`EVAL-###`), Shadow → Canary → Circuit Breaker, Prompt Injection/PII, SLA Model Drift/Deprecation & Token tải đỉnh.
7. **[07_uat_migration_release.md](skills/ba-copilot-pro/playbooks/07_uat_migration_release.md)** — Chặng cuối vòng đời BA: Đặc tả **Data Migration & Cut-Over** (đối soát `0.00` sai lệch), Bộ kế hoạch **UAT & Ký duyệt** (Entry/Exit, phân loại lỗi `S1–S4`), Ma trận truy vết **RTM**, Checklist **Go/No-Go Release Readiness**, và Kiểm toán hiện thực hóa lợi ích **30/60/90 ngày**.
8. **[ba-career-coach](skills/ba-career-coach/SKILL.md)** — Skill đồng hành tách riêng (`/ba-career-coach`): dịch CV sang BA, phỏng vấn thử có chấm điểm, sinh Case Study + Roleplay, học khái niệm qua ẩn dụ, chấm điểm portfolio A–F.

---

## 🧪 Công Cụ Kiểm Chứng Tự Động

```bash
# 1. Tính ROI, Simple & Discounted Payback, IRR, NPV, Ramp-Up (Fixed + Variable OPEX), Độ nhạy 4 chiều + Leakage & Tail Risk
python3 skills/ba-copilot-pro/scripts/financial_case_calc.py \
  --capex 1200 --build-months 3 --horizon-months 24 \
  --monthly-benefit 600 --monthly-opex 120 --variable-opex 60 \
  --ramp-curve 25,60,100 --leakage-stress 150 --discount-rate 0.10 \
  --currency "trieu VND" --post-golive-ref

# 2. Kiểm tra truy vết đúng hướng hạ nguồn, US có AC, từ mơ hồ & an toàn Mermaid
python3 skills/ba-copilot-pro/scripts/check_traceability.py --strict skills/ba-copilot-pro/examples

# 3. Chạy toàn bộ bộ Unit Test & kiểm tra toàn vẹn repo
python3 -B -m unittest discover -s tests -v
```

Xem báo cáo kiểm chứng thực nghiệm (**5/5 kịch bản PASS**: 3 kịch bản đối chứng RED–GREEN đa ngôn ngữ + 2 kịch bản Out-of-Distribution tiếng Anh `v2.2` sạch kèm raw outputs + 26 bài unit test tự động) tại [evals/red_green_verification_report.md](evals/red_green_verification_report.md).

---

## 🤝 Tác Giả & Giấy Phép

- **Tác giả & Kiến trúc v2.x:** [Quang](https://github.com/tmquang-dev).
- **Cảm hứng ban đầu (v1.0):** Bộ 43 BA prompts từ [BAvolta.com](https://bavolta.com).
- **Giấy phép & Đóng góp:** [MIT License](LICENSE) — xem [CONTRIBUTING.md](CONTRIBUTING.md) và [CHANGELOG.md](CHANGELOG.md).

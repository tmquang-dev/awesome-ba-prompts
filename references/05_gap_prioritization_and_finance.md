# Module 05: Gap Analysis, MoSCoW & Financial Case

Tập trung vào phát hiện lỗ hổng phạm vi, sắp xếp độ ưu tiên theo MoSCoW có luận cứ bảo vệ, và lập bài toán tài chính (ROI, Payback, TCO) trình ban giám đốc.

---

### 📌 Prompt 22: Requirements Gap Identification (Soi Lỗ Hổng Yêu Cầu)
* **Khi nào dùng**: Rà soát bộ tài liệu yêu cầu trước khi chốt Scope Sign-off.
```text
Here is my current requirements document for [project]:
[Paste your requirements or a summary]

The project objectives are:
[List the stated business objectives]

The primary users are:
[List user groups and their key needs]

Analyze this requirements set for:
1. Coverage gaps - which business objectives are not addressed by any requirement?
2. User journey gaps - what steps in the user's typical workflow are not covered?
3. Non-functional gaps - are performance, security, usability, and accessibility adequately addressed?
4. Edge case gaps - what error scenarios or unusual conditions are not handled?
5. Dependency gaps - are there requirements that depend on other systems, teams, or decisions not yet documented?
6. Traceability gaps - are there requirements without a clear source or business justification?

For each gap found, suggest a specific requirement to fill it, written in the same format as the existing ones.
```

---

### 📌 Prompt 23: MoSCoW Prioritization with Rationale (Ưu Tiên Hóa MoSCoW Kèm Lý Do)
* **Khi nào dùng**: Phân loại Must/Should/Could/Won't khi dung lượng Sprint hoặc ngân sách bị cắt giảm.
```text
Here are the requirements for [project]:
[List requirements with brief descriptions]

Project constraints:
- Budget: [amount]
- Timeline: [deadline]
- Team capacity: [brief description]
- Technical constraints: [any relevant limits]

Assign MoSCoW priority (Must Have / Should Have / Could Have / Won't Have) to each requirement with:
1. The priority assignment
2. A one-sentence rationale explaining WHY this priority (not just repeating the definition of the category)
3. Dependencies (does this requirement block others?)
4. Risk of deferral (what happens if we push this to a later phase?)

Also identify which "Must Have" requirements could be descoped to a smaller version that still delivers core value if the budget or timeline gets cut.
```

---

### 📌 Prompt 24: Business Case Financial Summary (Tính Toán Tài Chính: ROI / Payback / TCO)
* **Khi nào dùng**: Xây dựng hoặc thẩm định phần tài chính của bản Business Case cho CFO và ban giám đốc.
```text
I am building a business case for [project description].

Here are the known costs and benefits:
Costs: [list all known costs - implementation, licensing, training, ongoing maintenance, support]
Benefits: [list expected benefits - cost savings, revenue increase, efficiency gains, risk reduction]
Timeline: [implementation duration and benefit realization period]

Generate a financial analysis including:
1. ROI calculation over [3/5] years with the formula shown
2. Payback period - the month when cumulative benefits exceed cumulative costs
3. Total Cost of Ownership (TCO) - all costs over the analysis period, not just implementation
4. Sensitivity analysis: what happens to the payback period if benefits are 30% lower than projected? What if costs are 30% higher?
5. A one-paragraph executive summary of the financial case that a CFO could read in 30 seconds

Present the numbers in a clear table format. Flag any assumptions you made and suggest which ones I should validate with the finance team.
```

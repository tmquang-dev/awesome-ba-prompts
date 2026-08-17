# Module 02: Requirements & User Stories

Tập trung vào khâu tài liệu hóa yêu cầu: Viết User Story chuẩn INVEST, Acceptance Criteria chuẩn Gherkin, kỹ thuật chia nhỏ Epic, dựng khung tài liệu BRD và Data Dictionary.

---

### 📌 Prompt 9: User Stories with Acceptance Criteria (User Story + Gherkin AC + Self-Critique)
* **Khi nào dùng**: Viết Story cho Sprint Backlog kèm tiêu chí chấp nhận chi tiết và tự phản biện chất lượng.
```text
Based on the following requirement description, write a user story with acceptance criteria.

Requirement: [Describe the requirement in plain language]
Context: [Brief project context, system name, user type]
Constraints: [Any known technical, budget, or timeline constraints that affect how this should be built]

Format:
- User Story: As a [role], I want [capability], so that [benefit]
- Acceptance Criteria (Given/When/Then format):
  - At least 3 criteria covering the happy path
  - At least 2 negative/edge case criteria (what happens when input is invalid, system is unavailable, user lacks permissions, etc.)
  - All criteria must be testable with a specific pass/fail condition
  - Include performance thresholds where applicable (e.g., "results load within 3 seconds")

Avoid vague terms like "quickly," "user-friendly," or "efficiently" - replace each with a measurable value.

After writing the user story and acceptance criteria, critique your own output:
- Which acceptance criteria are still too vague to test?
- What edge cases did you miss?
- Would a developer have enough information to implement this without asking follow-up questions?

Then rewrite any weak criteria based on your critique.
```
> **Pro Tip**: Bước Self-Critique giúp nâng chất lượng bản nháp từ 70% lên 90% trước khi bạn dùng chuyên môn chỉnh sửa 10% còn lại.

---

### 📌 Prompt 10: Epic and Story Slicer (Kỹ Thuật Chia Nhỏ Epic)
* **Khi nào dùng**: Khi Story quá lớn (oversized) mà team Dev không biết bắt đầu từ đâu trong buổi Refinement.
```text
This story is too large:
"[paste epic or oversized story]"

Context: [system, users, any technical constraints]

Slice it into smaller stories using multiple strategies:
by workflow step, by user type, by data variation, and by happy path first then exceptions.

Show 2 different slicing options. Each option must be an ordered list where the first story alone delivers something demonstrable to a stakeholder.

Recommend one option and justify the recommendation in two sentences. Then flag any slice that is still too large to build and test independently.
```

---

### 📌 Prompt 11: Requirements Document Scaffold (Dựng Khung Tài Liệu BRD/FRD)
* **Khi nào dùng**: Khi bắt đầu xây dựng tài liệu đặc tả yêu cầu cho dự án mới.
```text
I need to create a requirements document for [project name].

Before you generate anything, ask me 5-7 questions about the project context, stakeholders, constraints, and existing documentation so your output is specific to my situation - not a generic template.

After I answer your questions, generate a requirements document scaffold with:
1. Purpose and Scope statement (explicitly stating what is IN scope and what is OUT of scope, with the reasoning behind each exclusion)
2. Stakeholder table (name, role, interest level, influence level, primary concern, engagement approach)
3. 5-7 functional requirements with:
   - Unique IDs (FR-001 format)
   - MoSCoW priority with a one-sentence rationale that explains WHY, not just the priority level
   - Acceptance criteria in Given/When/Then format
   - Source (which stakeholder raised this)
   - Dependencies on other requirements
4. 2-3 non-functional requirements with measurable targets (not "the system should be fast" but "search results return within 2 seconds for datasets under 10,000 records")
5. Assumptions and constraints section (separate assumptions from constraints - they are different)
6. Dependencies section with risk assessment per dependency
7. Open questions - things you flagged as ambiguous based on the context I provided

This is a first draft for me to refine - prioritize completeness over polish.
```

---

### 📌 Prompt 12: Business Rules Extraction (Bóc Tách Quy Tắc Nghiệp Vụ)
* **Khi nào dùng**: Khi nhận được tài liệu chính sách (Policy), quy chế doanh nghiệp hoặc giải thích quy trình dạng văn bản tự do.
```text
Below is a description of a business process:
[Paste the process description, policy document, or stakeholder explanation]

Extract all business rules from this text. For each rule:
1. State the rule clearly and unambiguously
2. Classify it as: Constraint / Computation / Derivation / Inference
3. Identify the source (which part of the text)
4. Flag any rules that are ambiguous or potentially conflicting
5. Suggest validation questions I should ask stakeholders to confirm each rule

Format as a numbered list with clear categorization.
```

---

### 📌 Prompt 13: Data Dictionary Generator (Từ Điển Dữ Liệu & Đặc Tả Trường)
* **Khi nào dùng**: Khi có cấu trúc database, form nhập liệu màn hình hoặc API response và cần chuẩn hóa định nghĩa dữ liệu.
```text
Here is a list of fields from [source: database table / form / spreadsheet / API response]:
[Paste the field names, or describe the data structure]

For each field, generate a data dictionary entry with:
1. Field name (standardized to snake_case)
2. Business definition (plain English, precise enough that two people reading it would collect the same data)
3. Data type and format (text, integer, decimal, date, boolean - with length/precision)
4. Allowable values or range (specific list, min/max, or pattern)
5. Required or optional
6. Validation rule (what the system should check on entry)
7. Example value

Flag any fields where the name is ambiguous (e.g., "status" - status of what?) and suggest clarification questions.

If you need more context about the business domain to write accurate definitions, ask me before generating.
```

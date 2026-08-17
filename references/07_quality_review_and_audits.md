# Module 07: Quality Review & Self-Audits

Tập trung vào khâu tự kiểm tra và nâng cấp chất lượng tài liệu BA: kiểm tra độ mơ hồ, audit Use Case, rà soát Stakeholder Register và thẩm định rủi ro của các giả định.

---

### 📌 Prompt 29: Requirements Quality Review (Kiểm Tra Chất Lượng & Tính Test Được)
* **Khi nào dùng**: Rà soát tài liệu yêu cầu trước khi gửi cho Tech Lead và QA review chính thức.
```text
Review the following requirements for quality issues:
[Paste your requirements]

Check for:
1. Ambiguity - flag any requirement using vague words (quickly, easily, user-friendly, efficient, etc.)
2. Testability - can each acceptance criterion be verified with a specific test? If not, suggest a rewrite.
3. Completeness - are there obvious missing requirements based on the described scope?
4. Consistency - do any requirements contradict each other?
5. Traceability - does each requirement have a clear source?
6. Feasibility - are there requirements that seem unrealistic given typical technical constraints?

For each issue found, provide:
- The specific requirement ID
- The problem
- A suggested rewrite or fix
```

---

### 📌 Prompt 30: Use Case Review (Audit Tính Hoàn Chỉnh Của Use Case)
* **Khi nào dùng**: Đánh giá bản Use Case xem đã bao phủ hết các nhánh rẽ và trường hợp ngoại lệ chưa.
```text
Review this use case for completeness and quality:
[Paste your use case]

Check for:
1. Is the primary actor clearly defined?
2. Are preconditions realistic and complete?
3. Does the main flow cover the full happy path without skipping steps?
4. Are there missing alternate flows? (Think about: what if the search returns no results? What if the user enters invalid data? What if the system times out?)
5. Are postconditions defined for both success and failure?
6. Do business rules include specific, measurable thresholds?
7. Are step numbers referenced correctly in alternate flows?

Suggest specific additions or rewrites for each issue found.
```

---

### 📌 Prompt 31: Stakeholder Register Audit (Rà Soát Danh Sách Stakeholder)
* **Khi nào dùng**: Kiểm tra xem có bỏ quên nhóm người dùng ngầm (silent stakeholders) nào không.
```text
Review this stakeholder register for gaps:
[Paste your stakeholder register]

The project is [brief description].

Check for:
1. Missing stakeholders - based on the project description, who might be affected but is not listed?
2. Generic engagement strategies - flag any strategy that says "keep informed" or "regular updates" without specificity
3. Interest/influence mismatches - does the engagement effort match the stakeholder's influence level?
4. Missing conflict detection - are there stakeholders with opposing interests that are not flagged?
5. Engagement frequency - is there a clear cadence for each stakeholder?

For each issue, suggest a specific improvement.
```

---

### 📌 Prompt 32: Assumptions Audit (Thẩm Định Rủi Ro Của Các Giả Định)
* **Khi nào dùng**: Chạy trước khi trình bày giải pháp. Mọi phân tích đều dựa trên giả định, những giả định nguy hiểm nhất là những điều bạn ngầm công nhận mà không để ý.
```text
Here is my analysis and recommendation:
[paste]

List every assumption this analysis depends on, including assumptions I clearly made without stating them.

For each assumption:
1. What happens to my recommendation if it is false
2. How I could cheaply test it before presenting
3. Danger rating: likelihood of being wrong times impact on the recommendation

Order the list by danger rating, highest first. Do not soften the findings. An assumption I cannot defend in the meeting is a hole in the analysis.
```

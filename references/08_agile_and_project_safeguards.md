# Module 08: Agile & Project Safeguards

Tập trung vào các công cụ bảo vệ dự án: phát hiện phình phạm vi (Scope Creep), lập Risk Register, hỗ trợ Sprint Planning, phân tích Retrospective và kỹ thuật Pre-Mortem (dự báo thất bại).

---

### 📌 Prompt 33: Scope Creep Detection (Phát Hiện Phình Phạm Vi Dự Án)
* **Khi nào dùng**: So sánh danh sách yêu cầu hiện tại với Scope Statement ban đầu đã được ký duyệt.
```text
Here is the original project scope statement:
[Paste scope statement]

Here are the requirements that have been documented since the scope was approved:
[Paste requirements list]

Identify:
1. Which requirements are clearly within the approved scope
2. Which requirements extend beyond the original scope (potential scope creep)
3. Which requirements are ambiguous - could be argued either way
4. For scope creep items, suggest whether they should be:
   - Absorbed (minor, high value)
   - Deferred to Phase 2 (significant, lower priority)
   - Rejected with rationale
   - Escalated for scope change approval
```

---

### 📌 Prompt 34: Project Risk Register Builder (Lập Bảng Quản Trị Rủi Ro Dự Án)
* **Khi nào dùng**: Lập danh mục rủi ro kèm dấu hiệu cảnh báo sớm khi bắt đầu dự án.
```text
Project context:
[paste summary: scope, timeline, stakeholders, systems, constraints]

Draft a risk register with at least 10 risks. For each:
1. Risk statement (cause, event, impact)
2. Category: delivery / adoption / technical / compliance
3. Likelihood and impact (High/Medium/Low)
4. Early warning sign: what I would observe first if this risk is materializing
5. One concrete mitigation

Prioritize risks specific to this project context over generic project risks. Mark which risks a business analyst can personally influence versus which need escalation.
```

---

### 📌 Prompt 35: Cross-Artifact Consistency Check (Kiểm Tra Tính Nhất Quán Giữa Các Tài Liệu)
* **Khi nào dùng**: Kiểm tra chéo giữa Stakeholder Register, BRD và Use Cases để đảm bảo tính truy xuất nguồn gốc (Traceability).
```text
I have produced the following artifacts for this project. Check them against each other for consistency:

Stakeholder Register: [Paste or summarize]
Requirements Document: [Paste or summarize]
Use Cases: [Paste or summarize]

Check for:
1. Stakeholders mentioned in requirements but missing from the register (or vice versa)
2. Requirements referenced in use cases that don't exist in the requirements document
3. Use case actors that don't map to documented stakeholders
4. Business rules in use cases that contradict requirements
5. Scope gaps - areas covered in one artifact but missing from others
```

---

### 📌 Prompt 36: Sprint Planning Support (Hỗ Trợ Lập Kế Hoạch Sprint)
* **Khi nào dùng**: Chuẩn bị trước buổi Sprint Planning cùng Scrum Master và Product Owner.
```text
Here is our prioritized backlog for the upcoming sprint:
[List user stories with priorities and estimates]

Sprint capacity: [X story points / Y days]

Help me:
1. Identify the optimal set of stories that fits within capacity while maximizing business value
2. Flag dependencies between stories that affect ordering
3. Identify stories that are too large and should be split (with suggested split approach)
4. Suggest acceptance criteria additions for any stories that seem under-specified
5. Identify risks - stories that might take longer than estimated and why
```

---

### 📌 Prompt 37: Retrospective & Lessons Learned (Phân Tích Cải Tiến Quy Trình Sau Sprint)
* **Khi nào dùng**: Sau khi kết thúc Sprint hoặc một giai đoạn bàn giao quan trọng.
```text
Here is what happened during [sprint X / Phase Y / the project]:
What went well: [list]
What went poorly: [list]
Surprises: [anything unexpected]
Stakeholder feedback: [any notable quotes or themes]

Help me structure a retrospective analysis:
1. For each "went poorly" item, apply root cause analysis to distinguish symptoms from causes
2. For each root cause, propose a specific, actionable process change (not "communicate better" but "add a 15-minute dependency check to sprint planning")
3. For "went well" items, identify what specifically made them work so we can replicate it
4. Identify patterns - are any of the problems recurring from previous retrospectives?
5. Recommend the top 3 changes to implement next sprint, prioritized by impact-to-effort ratio
```

---

### 📌 Prompt 38: Solution Pre-Mortem (Dự Báo 5 Kịch Bản Thất Bại Của Giải Pháp)
* **Khi nào dùng**: Sau khi thiết kế giải pháp xong nhưng trước khi ký duyệt triển khai. Đây là thời điểm tìm ra lỗi với chi phí sửa chữa rẻ nhất.
```text
Proposed solution:
[paste]

Run a pre-mortem. It is 12 months from now and this solution failed. Write the 5 most plausible failure narratives, each in 3 to 4 sentences: what went wrong, what early signal was ignored, and who was affected.

For each narrative, propose one thing I could do this month to reduce that failure mode.

Rank the narratives by plausibility given the context I provided, not by drama.
```

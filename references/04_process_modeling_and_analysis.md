# Module 04: Process Modeling & Root Cause Analysis

Tập trung vào phân tích quy trình nghiệp vụ: chuẩn hóa BPMN, chuyển đổi AS-IS sang TO-BE, viết SOP và kỹ thuật 5 Whys tìm nguyên nhân gốc rễ.

---

### 📌 Prompt 17: Process Description to Workflow (Chuyển Mô Tả Thành Luồng Quy Trình)
* **Khi nào dùng**: Khi có bản ghi chép phỏng vấn về cách một quy trình đang vận hành và cần cấu trúc hóa.
```text
I need to document a business process. Here is how a team member described it:
"[Paste the verbal/written process description]"

Convert this into a structured process flow with:
1. Clearly defined start and end points
2. Sequential steps numbered (Step 1, Step 2, etc.)
3. Decision points marked with [DECISION] and both Yes/No branches
4. Handoffs between roles/systems clearly indicated
5. Any parallel or concurrent activities identified
6. Estimated time for each step (if inferable from context)
7. Pain points or inefficiencies I should investigate further

Also identify any steps that are ambiguous or where the description assumes knowledge I should clarify with the stakeholder.
```

---

### 📌 Prompt 18: BPMN-Ready Process Structure (Cấu Trúc Chuẩn Hóa BPMN)
* **Khi nào dùng**: Chuẩn bị trước các thành phần logic trước khi mở phần mềm vẽ BPMN (Camunda, Draw.io, Signavio).
```text
Convert this process description into a BPMN-ready structure:
[paste as-is process documentation]

Output:
1. Pools and lanes (actors and systems)
2. Start and end events
3. Tasks in sequence, using verb-noun naming
4. Gateways with the exact condition on each branch
5. Message flows between pools

Note anything in the description that cannot be modeled cleanly, and explain why. Do not invent branches or conditions that are not supported by the description; flag gaps as questions for the process owner instead.
```
> **Pro Tip**: Các điểm nghẽn/lỗ hổng mà AI đánh dấu chính là danh sách câu hỏi cho buổi walkthrough tiếp theo với Process Owner.

---

### 📌 Prompt 19: As-Is to To-Be Analysis (Phân Tích Cải Tiến AS-IS sang TO-BE)
* **Khi nào dùng**: Đề xuất quy trình số hóa/tự động hóa thay thế quy trình thủ công hiện tại.
```text
Here is the current (as-is) process:
[Describe or paste the current process]

Known problems with this process:
[List pain points, bottlenecks, complaints]

Constraints for any proposed changes:
[Budget, timeline, technology, regulatory, organizational]

Propose a to-be process that:
1. Addresses each listed pain point
2. Stays within the stated constraints
3. Identifies which steps are eliminated, automated, or modified
4. Estimates the impact of each change (time saved, error reduction, cost impact)
5. Flags implementation risks for each proposed change
6. Suggests a phased rollout approach if all changes cannot be made simultaneously

Before proposing changes, ask me about any organizational constraints or past failed improvement attempts that would affect what is realistic.
```

---

### 📌 Prompt 20: SOP Writer (Viết Hướng Dẫn Vận Hành Cho Nhân Sự Mới)
* **Khi nào dùng**: Chuyển đổi quy trình đã thống nhất thành tài liệu hướng dẫn từng bước mà nhân viên tuần đầu tiên có thể làm theo.
```text
Turn this process into a standard operating procedure for [audience, e.g. new customer service agents]:
[paste process steps]

Format:
1. Purpose (2 sentences) and scope
2. Roles involved
3. Numbered instructions written at the level of a first-week employee: every click, every system, every handoff explicit
4. An exceptions section covering what to do when each of these occurs: [list known exceptions]
5. A one-screen quick-reference version at the end

Before writing, ask me which steps people currently get wrong most often, so the SOP can emphasize them.
```

---

### 📌 Prompt 21: Root Cause Analysis (5 Whys RCA)
* **Khi nào dùng**: Phân tích sự cố, lỗi vận hành hoặc khiếu nại của người dùng để tìm nguyên nhân gốc rễ thay vì chữa triệu chứng.
```text
We are experiencing the following problem:
[Describe the symptom - what users or stakeholders are reporting]

Available data/context:
[Paste any relevant data, metrics, timelines, or observations]

Perform a structured root cause analysis:
1. Apply the "5 Whys" technique to drill down from the symptom to potential root causes
2. For each potential root cause, assess:
   - Likelihood (High/Medium/Low)
   - Evidence supporting it from the data provided
   - What additional data I would need to confirm it
3. Distinguish between root causes and contributing factors
4. Recommend which root cause to investigate first and why
5. Suggest 2-3 validation steps I can take before proposing solutions
```

# Module 06: Communication & Change Management

Tập trung vào kỹ năng giao tiếp hàng ngày của BA: soạn email báo cáo tiến độ, tin nhắn Slack/Teams ngắn gọn, dịch kỹ thuật sang ngôn ngữ kinh doanh và phân tích tác động Change Request.

---

### 📌 Prompt 25: Stakeholder Update Email (Email Báo Cáo Tiến Độ Dự Án)
* **Khi nào dùng**: Soạn email gửi Ban điều hành (Steering Committee), Sponsor hoặc các bên liên quan.
```text
Draft a project status update email for [audience: steering committee / project sponsor / wider stakeholder group].

Project: [name]
Current phase: [phase]
Key progress since last update: [bullet points]
Risks or blockers: [list any]
Decisions needed: [list any pending decisions]
Next steps: [upcoming milestones]

Audience context: [What does this audience care about most? Are they detail-oriented or big-picture? Is there a specific concern they raised last time that I need to address?]

The email should:
- Lead with what the audience cares about most, not with what happened chronologically
- If decisions are needed, present the options with your recommended choice and a one-sentence rationale - do not just list the options
- If there are risks, quantify the impact (e.g., "2-week delay to Phase 2" not "potential timeline impact")
- Close with the single most important next step and who owns it
- Stay under [150/300] words

After drafting, critique: would a busy executive get the key message from reading only the first two sentences? If not, rewrite the opening.
```

---

### 📌 Prompt 26: Quick Stakeholder Message (Tin Nhắn Slack / Teams Nhanh)
* **Khi nào dùng**: Gửi tin nhắn trao đổi nhanh 5 lần mỗi ngày, cần sự phản hồi dứt khoát không dài dòng.
```text
I need to send a [Slack message / email / Teams message] to [Name, Role] about [topic].

Context: [1-2 sentences about what happened or what you need]
Tone: [direct / diplomatic / urgent / casual]
Goal: [what action do you want them to take?]

Write the message in under 100 words. Be specific about what I need and by when. Do not pad with pleasantries beyond a single greeting. If I need something by a deadline, make the deadline the first sentence after the greeting.
```

---

### 📌 Prompt 27: Technical-to-Business Translation (Dịch Ngôn Ngữ Dev Sang Kinh Doanh)
* **Khi nào dùng**: Khi Dev giải thích lý do kỹ thuật (lỗi API, Database lock, kiến trúc) và bạn cần giải thích lại cho Stakeholder kinh doanh hiểu để ra quyết định.
```text
A developer has provided this technical description:
"[Paste the technical explanation, error message, architecture decision, or technical constraint]"

Translate this into a clear explanation for a non-technical business stakeholder who needs to understand:
1. What this means for the project in business terms
2. What decision or action is needed from them
3. What the impact is if no action is taken
4. Any options available, with pros/cons in business language

Avoid all technical jargon. Use analogies if they help clarify the concept. Keep it under 200 words.
```

---

### 📌 Prompt 28: Change Request Impact Analysis (Phân Tích Tác Động Khi Yêu Cầu Thay Đổi)
* **Khi nào dùng**: Khi có yêu cầu thay đổi tính năng từ khách hàng giữa chừng dự án.
```text
A stakeholder has requested the following change to our project:

Change request: [describe the change]
Requested by: [name, role]
Current project state: [what's already been built/decided]

Analyze the impact of this change on:
1. Scope - what other requirements are affected?
2. Timeline - estimated delay (if any)
3. Budget - additional cost implications
4. Quality - any risks to existing functionality
5. Stakeholders - who else needs to be consulted or informed?
6. Dependencies - does this change trigger changes in other systems or teams?

Provide a recommendation: accept, accept with modifications, defer to next phase, or reject - with clear rationale.
```

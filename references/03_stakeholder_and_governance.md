# Module 03: Stakeholder Analysis & Governance

Tập trung vào quản trị mối quan hệ, lập ma trận quyền lực, phân công trách nhiệm (RACI) và kỹ thuật hòa giải xung đột nghiệp vụ.

---

### 📌 Prompt 14: Stakeholder Map Generator (Bản Đồ Stakeholder Chuyên Sâu)
* **Khi nào dùng**: Khi phân tích ma trận Stakeholder cho dự án phức tạp có nhiều phòng ban liên quan.
```text
I am working on [project description]. The following people are involved:
[For each stakeholder, provide: name, role, department, and any known attitudes, concerns, or past experiences with similar projects]

Create a stakeholder analysis including:
1. Interest/Influence matrix (High/Low for each axis) with a one-sentence justification for each placement
2. Attitude classification (Champion, Supportive, Neutral, Cautious, Resistant) with the evidence from my descriptions that supports each classification
3. A tailored engagement strategy for each stakeholder that specifies:
   - Communication channel (1:1, email, workshop, Slack)
   - Frequency (weekly, bi-weekly, milestone-based)
   - What content they need (detailed specs, executive summaries, demo walkthroughs)
   - What question to ask them in every interaction
4. Potential alliances - which stakeholders should I align with each other before the first group meeting, and why?
5. Risk flags - stakeholders who might derail the project, what the trigger would be, and what preemptive action I should take
6. "Influence map" - who influences whom? If I can only convince one stakeholder to champion this project, who should it be and why?

Do NOT use generic strategies like "keep informed" or "manage closely." Every recommendation should reference the specific stakeholder's context.

Before generating, ask me about any organizational dynamics, recent history, or political sensitivities that would affect stakeholder engagement.
```

---

### 📌 Prompt 15: RACI Matrix Generator & Bottleneck Audit (Ma Trận RACI & Soi Điểm Nghẽn)
* **Khi nào dùng**: Xác định rõ vai trò R (Responsible), A (Accountable), C (Consulted), I (Informed) cho các hoạt động của dự án.
```text
Here is a project with the following activities and people:

Activities: [list the key project activities, decisions, or deliverables]
People/Roles: [list the stakeholders and their roles]

Generate a RACI matrix (Responsible, Accountable, Consulted, Informed) for each activity-person combination.

Rules:
- Each activity must have exactly one Accountable person
- At least one person must be Responsible for each activity
- Flag any activity where more than 3 people are Consulted (potential bottleneck)
- Flag any person who is Accountable for more than 4 activities (potential overload)
- Flag any person who appears nowhere in the matrix (may not need to be on the project)

After generating, critique the matrix: are there activities where the Accountable person lacks the authority to actually be held accountable? Flag those.
```

---

### 📌 Prompt 16: Conflict Resolution Strategy (Chiến Lược Hòa Giải Xung Đột Nghiệp Vụ)
* **Khi nào dùng**: Khi 2 Stakeholder đưa ra 2 yêu cầu đối nghịch nhau không thể cùng thực hiện.
```text
I have two stakeholders with conflicting requirements:

Stakeholder A: [Name, Role] wants [their requirement/position] because [their reasoning]
Stakeholder B: [Name, Role] wants [their requirement/position] because [their reasoning]

Project constraints: [budget, timeline, technical limits]

Help me:
1. Identify the underlying need behind each position (not just the stated requirement)
2. Propose 3 potential resolution approaches, ranging from compromise to phased delivery to scope adjustment
3. For each approach, identify who gains what, who concedes what, and the project impact
4. Recommend which approach to present first and how to frame it to each stakeholder
5. Draft talking points I can use in a facilitation session
```

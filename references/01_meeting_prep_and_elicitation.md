# Module 01: Meeting Prep & Requirements Elicitation

Tập trung vào giai đoạn trước và trong khi tiếp xúc Stakeholder. Giúp BA tiết kiệm ~20 phút chuẩn bị cho mỗi cuộc họp và ~2 giờ cho mỗi chu kỳ khơi gợi yêu cầu.

---

### 📌 Prompt 1: Stakeholder Research Brief (Hồ Sơ Nghiên Cứu Stakeholder)
* **Khi nào dùng**: Trước khi gặp một stakeholder lần đầu tiên, hoặc trước buổi làm việc quan trọng với một nhân sự cấp cao cần tạo sức ảnh hưởng.
```text
I am a business analyst preparing for a meeting with [Name], who is the [Title] at [Company/Department]. The meeting is about [topic/project].

Based on this role and context, help me prepare:
1. What are the likely priorities and concerns of someone in this role regarding this type of project?
2. What questions should I ask to uncover their real needs (not just stated requirements)?
3. What potential objections or resistance points should I anticipate?
4. What language or framing will resonate with someone at this organizational level?
5. What is the one question I should absolutely not leave the meeting without asking?

Keep responses specific to the role and project context, not generic advice. If you need more context about the project, the stakeholder's history, or the organizational dynamics to give specific answers, ask me before responding.
```
> **Pro Tip**: Hãy cung cấp thêm bối cảnh: Stakeholder có quyền duyệt ngân sách không, họ từng thất bại với dự án trước không. AI không đọc được suy nghĩ, bạn phải đưa ngữ cảnh vào prompt.

---

### 📌 Prompt 2: Meeting Agenda with Discovery Questions (Nghị Trình Họp & Câu Hỏi Khám Phá)
* **Khi nào dùng**: Trước bất kỳ buổi workshop hoặc cuộc họp chốt yêu cầu nào.
```text
I am preparing a [type: kickoff / requirements workshop / stakeholder review] meeting for a [brief project description].

Attendees: [list names and roles]

Create a structured agenda (60 minutes) that:
- Opens with context setting (5 min max)
- Prioritizes discovery and elicitation over presentation
- Includes 3-5 open-ended questions designed to uncover conflicting priorities between attendees
- Ends with clear next steps and action items
- Includes time allocations for each section

The tone should be collaborative, not interrogative. These stakeholders have varying levels of technical knowledge.

Before generating the agenda, ask me about any known tensions between attendees or topics I specifically need to avoid or address.
```

---

### 📌 Prompt 3: Pre-Meeting Risk Assessment (Đánh Giá Rủi Ro Trước Cuộc Họp)
* **Khi nào dùng**: Khi bắt đầu dự án mới với nhiều bên tham gia có quan điểm trái chiều.
```text
I am about to begin a [type of project] for [brief context]. The key stakeholders are:
[List each stakeholder with: name, role, known position/attitude]

Based on these dynamics, identify:
1. The top 3 risks to requirements alignment
2. Which stakeholder relationships are most likely to create friction
3. What I should establish in the first two meetings to prevent these risks from materializing
4. Any "silent stakeholders" I might be missing (people not in the room who could block the project later)
```

---

### 📌 Prompt 4: Stakeholder Simulation (Đóng Vai Mô Phỏng Stakeholder)
* **Khi nào dùng**: Luyện tập trước khi phỏng vấn một stakeholder khó tính, hoặc thử nghiệm yêu cầu với một góc nhìn phản biện.
```text
You are [Name], the [Title] at [Company]. You have been in this role for [X years]. Your primary concerns are [list 2-3 known concerns].

Your attitude toward this project is [supportive/cautious/resistant] because [reason].

I am a business analyst who needs to elicit your requirements for [project]. I will ask you questions, and you should respond as this stakeholder would - including:
- Being vague where a real stakeholder would be vague
- Having conflicting priorities
- Occasionally pushing back or redirecting the conversation
- Having concerns you do not volunteer unless directly asked

Before we begin, ask me what I already know about this stakeholder's history with similar projects and any political dynamics I should be aware of. Then we will start the roleplay.
```
> **Pro Tip**: Hỏi từng câu một như đang phỏng vấn thật. Khi kết thúc, yêu cầu AI thoát vai (*break character*) và chỉ ra những câu hỏi bạn đã bỏ sót.

---

### 📌 Prompt 5: Meeting Notes to Structured Requirements (Biến Ghi Chú Thô Thành Yêu Cầu)
* **Khi nào dùng**: Ngay sau cuộc họp khi bạn có ghi chú lộn xộn và cần bóc tách yêu cầu khả thi.
```text
Below are my notes from a stakeholder meeting about [project]. The attendees were [list names and roles].

[Paste your raw meeting notes here]

From these notes, extract:
1. Explicit requirements stated by stakeholders (quote the source where possible)
2. Implied requirements (needs that were suggested but not directly stated)
3. Conflicting requirements between different stakeholders
4. Ambiguous statements that need follow-up clarification
5. Assumptions made during the discussion that should be validated
6. Any constraints mentioned (budget, timeline, technical, regulatory)

Format each requirement as: [REQ-XXX] [Description] - Source: [Stakeholder name] - Status: [Explicit/Implied/Needs Clarification]
```

---

### 📌 Prompt 6: Meeting Summary and Action Items (Tóm Tắt Cuộc Họp Gửi Email)
* **Khi nào dùng**: Chạy trong vòng 1 giờ sau mỗi cuộc họp để gửi email xác nhận.
```text
Here are my raw notes from a [meeting type] about [project]:
[Paste raw notes - bullet points, fragments, whatever you have]

Attendees: [list names and roles]

Produce a structured meeting summary with:
1. Key decisions made (who decided what, with the rationale)
2. Action items (owner, description, deadline if discussed)
3. Open questions that were raised but not resolved
4. Parking lot items (topics deferred for future discussion)
5. Any changes to project scope, timeline, or priorities

Format the summary so I can paste it directly into an email to attendees. Keep it under 400 words. Lead with decisions and action items - those are what people actually read.
```

---

### 📌 Prompt 7: Interview Question Generator (Tạo 10 Câu Hỏi Phỏng Vấn Chuyên Sâu)
* **Khi nào dùng**: Chuẩn bị câu hỏi cho một buổi phỏng vấn 1-1 với nhân sự phụ trách nghiệp vụ.
```text
I am preparing to interview [Name], [Title], about [project/topic].

What I already know from other sources:
[List key data points, other stakeholder perspectives, known constraints]

Generate 10 interview questions that:
- Start broad and progressively get more specific
- Include at least 2 questions designed to uncover needs they might not think to mention
- Include at least 1 question that tests a potential conflict with another stakeholder's stated requirements
- Avoid yes/no questions
- Are phrased conversationally, not like a survey

Also suggest the best order to ask them and explain why that sequence works.

Before generating questions, ask me about any sensitive topics I should avoid and what I most need to learn from this specific interview.
```

---

### 📌 Prompt 8: Elicitation Plan Builder (Lập Kế Hoạch Khơi Gợi 1 Trang)
* **Khi nào dùng**: Đầu giai đoạn Discovery, trước khi lên lịch hàng loạt cuộc họp.
```text
I am the business analyst on a new initiative: [one-paragraph description].

Known stakeholders: [list roles].
Discovery timeline: [e.g. 3 weeks].

Draft an elicitation plan. For each stakeholder group, recommend:
1. The best technique (interview, workshop, observation, document analysis, survey) and why that technique fits this group specifically
2. What I should aim to learn from them
3. Sequencing: who to engage first and why

Keep it to one page. Flag risks in the plan itself, including stakeholder groups I appear to be missing and topics where a single source would be dangerous.

Before drafting, ask me what documentation already exists and what decisions have already been made, so the plan does not re-elicit settled questions.
```

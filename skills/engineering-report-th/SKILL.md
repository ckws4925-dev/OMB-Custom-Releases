---
name: engineering-report-th
description: Write Thai engineering deliverables — lab reports, design reviews, handoff pages and project summaries — with a fixed structure (goal, assumptions, equations with units, results, tested vs not-tested, risks, next steps, decisions needed). Use when the user asks for รายงาน, สรุปผล, lab report, design doc, handoff to JAYDEN/GPT, or a Noi project page.
---

# Engineering Report (TH)

## Structure (keep headings; drop empty sections)
1. **สรุปสั้น** — ผลลัพธ์ 2–4 บรรทัดขึ้นก่อน (ตัวเลขสำคัญ + สถานะ)
2. **เป้าหมาย / ขอบเขต**
3. **สมมติฐานและข้อมูลตั้งต้น** — ระบุแหล่ง (datasheet หน้า/ลิงก์ + วันที่)
4. **วิธีคำนวณ / ออกแบบ** — สมการ → แทนค่า → ผล + หน่วยทุกบรรทัด
5. **ผลลัพธ์** — ตาราง; แยก *คำนวณ/จำลอง* กับ *วัดจริง*
6. **สถานะการทดสอบ** — ✅ ทดสอบแล้ว · 🟡 จำลองเท่านั้น · ⬜ ยังไม่ทดสอบ (ห้ามเดาผล)
7. **ความเสี่ยง / ข้อจำกัด**
8. **ขั้นตอนถัดไป + การตัดสินใจที่ต้องให้เจมเลือก** (D1, D2 …)
9. **ผู้จัดทำ + วันที่** — "บันทึกโดย JP (Claude) · <วันที่>"

Template ละเอียด + checklist: `references/report-template.md`.

## Rules
- ภาษาไทยกันเอง ตรงประเด็น ศัพท์เทคนิคอังกฤษเมื่อแม่นกว่า
- ตัวเลขทุกตัวต้องมีหน่วยและมาจากสคริปต์/แหล่งอ้างอิง
- Output: Notion page (ผ่าน noi-memory-protocol), DOCX/PDF (anthropic-skills:docx|pdf) ตามที่ขอ

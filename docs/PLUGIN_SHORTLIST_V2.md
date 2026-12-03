# PLUGIN_SHORTLIST_V2 — JP Upgrade ชุดใหม่

อัปเดต 3 ธ.ค. 2026 · JP (Claude) · ค้นจาก plugin catalog ของบัญชี (Anthropic Directory) — ไม่รวมตัวที่มีแล้ว/ข้ามไปใน v1 (ดู `SKILL_REGISTRY.md`)

Tier: **A** = Anthropic · **P** = Partner · **C** = Community · Reach: contained (ไม่ออกเน็ต/ไม่มี hook) · remote (ต่อ MCP ภายนอก) · privileged (hook/LSP รันในเครื่อง)

## 🔧 ฮาร์ดแวร์ / Embedded / วงจร (ตรงงานหลัก)
1. **PartsPlan** (C, remote) — ค้น datasheet ผู้ผลิตแล้วเปิดหน้าที่มี pinout / register map / ตาราง electrical พร้อมอ้างหน้า → ลดการเดาค่าจาก datasheet ⭐
2. **ESP32-AI-Agent-Skill** (C, contained) — เลือกชิป ESP32, ตรวจ GPIO, โค้ด Arduino/ESP-IDF, LVGL, บอร์ด Waveshare → เสริม `esp32-embedded` ⭐
3. **Text To Cad** (C, contained) — สร้าง 3D STEP/STL/3MF, engineering drawing, FEA, PCB, เช็ก DFM → กล่อง FP V2 / ชิ้นงานพิมพ์ 3D ⭐
4. **BoardRepo** (C, remote) — ดู PCB จริง, connectivity ของ schematic, BOM, KiCad check, เทียบ fab limits
5. **Napkin Math** (C, contained) — ประมาณค่าแบบมีสมมติฐาน + sanity-check ตัวเลข
6. **3DOptix** (C, remote) — ออกแบบ/จำลองแสง (ใช้เมื่อมีงาน optics เท่านั้น)

## 💻 โค้ด / Dev workflow (Anthropic official — แนะนำ)
7. **feature-dev** (A, contained) — workflow สร้างฟีเจอร์ + agent สำรวจโค้ด/ออกแบบ/รีวิว ⭐
8. **pr-review-toolkit** (A) — agent รีวิว PR: tests, error handling, silent failures, type design
9. **code-simplifier** (A, contained) — agent ทำโค้ดให้อ่านง่าย (ซ้อนกับ `/simplify` บางส่วน)
10. **commit-commands** (A) — `/commit`, `/commit-push-pr`, `/clean_gone`
11. **pyright-lsp** (A, privileged) — type checking Python แบบ LSP ⭐ (สคริปต์ทั้งหมดเป็น Python)
12. **typescript-lsp** (A) — ใช้เมื่อทำเว็บ/HTML tool (Wi-Fi CSI page ฯลฯ)
13. **plugin-dev** (A) — สร้าง/validate plugin, skill-reviewer agent → ดูแล repo นี้ ⭐
14. **hookify** (A, privileged) — สร้าง hook กันพฤติกรรมไม่ต้องการ
15. **security-guidance** (A, privileged) — เตือนช่องโหว่ระหว่างแก้โค้ด
16. **Claude Security plugin** (A, privileged) — สแกนช่องโหว่ทั้ง repo + threat model
17. **context7** (P, remote) — docs library ตามเวอร์ชันจริง (ต้อง sign-in Context7)
18. **playwright** (P, remote) — คุมเบราว์เซอร์/ทดสอบเว็บ (ใน Code มี Playwright อยู่แล้ว)
19. **github** (P, remote) — GitHub MCP official (ใน cloud ถูกบล็อก เครือข่าย; ใช้ `gh` แทนได้)
20. **mcp-apps** (P, contained) — สร้าง MCP App ที่มี UI
21. **Smart Commits** (C, contained) — commit message แบบ Conventional Commits
22. **OWASP Security Audit** / **finecomb** (C, contained) — checklist audit ละเอียด (เลือกอย่างเดียวพอ)

## 📚 เรียน / วิจัย / เขียน
23. **math-olympiad** (A, contained) — แก้โจทย์คณิตพร้อม verifier ตรวจคำตอบ
24. **Data** (A, remote) — วิเคราะห์ข้อมูล, สถิติ, กราฟ, dashboard (ใช้กับ log CSI/RSSI ได้) ⭐
25. **Mathbox** (C, contained) — งานคณิตเชิงวิจัยแบบตรวจย้อนได้
26. **research-superpowers** (C, privileged) — workflow วิจัย idea → literature → draft → peer-review
27. **Writing Intelligence Studio** (C, contained) — ทีมบรรณาธิการ ตรวจคุณภาพข้อความ
28. **StudyPath** (C, remote) — แผนเรียนจาก Coursera/O'Reilly + ลง Calendar/Notion (บางคอร์สเสียเงิน)
29. **JD Resume Tailor** (C, contained) — ปรับเรซูเม่ตาม JD จากข้อมูลจริงเท่านั้น (ต่อจาก Resume v3) ⭐
30. **Claude Education Skills Library** (C, contained) — 165 skill การสอน (เหมาะผู้สอนมากกว่า)

## 🗂 Productivity / Memory
31. **Productivity** (A, remote) — จัดการงาน/วางแผนวัน ซิงก์ Calendar/Gmail/Notion
32. **Notion** (P, remote) — Notion skills ทางการ (planner, organize semester, weekly digest) ⭐
33. **Cairn Memory** (C, contained) — จัดระเบียบ CLAUDE.md/memory ไม่ให้เก่า (เสริม ไม่แทน Noi)
34. **HandwritingOCR** (C, remote) — แปลงลายมือ/สแกนเป็นข้อความ (บริการภายนอก — มีค่าใช้จ่ายเป็นไปได้)

## ❌ ไม่แนะนำ / ข้าม
- **agentic-council** — privileged, 70+ skill/agent กิน context มาก ซ้อนกับ superpowers/engineering
- **Figma** (ซ้ำกับ design plugin ที่มีแล้ว) · **Zscaler / 42crunch / Kobiton / Atlassian** — ไม่ตรงงาน
- **ResumeNext ×4** — ส่งเรซูเม่ไปบริการภายนอก (ข้อมูลส่วนตัว) ใช้ JD Resume Tailor แทน
- **FontHound** — แอป Windows ทดลองใช้ฟรี/เสียเงิน · **dino** — เกม

## แพ็กแนะนำ (ติดตั้งตามลำดับ)
- **แพ็ก 1 คุ้มสุด (8):** PartsPlan, ESP32-AI-Agent-Skill, Text To Cad, feature-dev, pyright-lsp, plugin-dev, Data, JD Resume Tailor
- **แพ็ก 2 Dev (6):** pr-review-toolkit, commit-commands, code-simplifier, security-guidance, context7, Notion
- **แพ็ก 3 ตามงาน:** BoardRepo, Napkin Math, math-olympiad, Productivity, Cairn Memory, research-superpowers

# USER_GUIDE — สำหรับเจม

อัปเดต 3 ธ.ค. 2026 · JP (Claude)

## สิ่งที่ต้องทำเอง (3 ขั้น)
1. **อนุมัติ plugin** ในการ์ดที่ JP ส่งในแชต (แนะนำติ๊กออก skill-creator เพราะมีแล้ว) → จะ sync ไป Chat/Cowork/Code อัตโนมัติ
2. **อัปโหลด custom skills ไป claude.ai** (ให้ใช้ใน Chat + Cowork):
   claude.ai → Settings → Capabilities → Skills → Upload (ชื่อเมนูอาจต่างเล็กน้อย) → เลือกไฟล์ใน `dist/*.zip` ทีละไฟล์ (13 ไฟล์ — v2 เพิ่ม 6, v2.1 เพิ่ม skill-preflight + อัปเดต jp-skill-router) ตรวจ SHA256 ใน `dist/SHA256SUMS`
3. **Claude Code บนโน้ตบุ๊ก** (ถ้าใช้):
   ```bash
   claude plugin marketplace add ckws4925-dev/OMB-Custom-Releases
   claude plugin install jp-engineering-skills@jp-marketplace
   ```
   (ใช้ได้หลัง merge branch นี้เข้า default branch หรือระบุ branch ตามเอกสาร Claude Code)

## ให้ Claude เลือกสกิลก่อนลงมือ (skill-preflight)
- **Claude Code:** ติดตั้ง plugin แล้วจบ — hook เตือนทุก prompt ที่เป็นงาน (เงียบเมื่อพิมพ์ ok/ขอบคุณ/คำสั่ง `/`) · ปิดชั่วคราว: `export JP_PREFLIGHT=off`
- **claude.ai Chat / Cowork:** อัปโหลด `dist/skill-preflight.zip` แล้วเพิ่มบรรทัดนี้ใน Settings → Profile → personal preferences:
  > ก่อนเริ่มงานที่ไม่ใช่คำถามสั้น ๆ ให้ใช้สกิล skill-preflight เลือกและโหลดสกิลที่เหมาะสม (ไม่เกิน 2 ตัว) แล้วบอกบรรทัดเดียวว่าใช้สกิลอะไร ก่อนลงมือทำ
- ผลที่เห็น: บรรทัดแรกของคำตอบจะเป็น `🧭 สกิล: …` บอกว่าเลือกอะไรและทำไม

## ใช้งาน
ไม่ต้องเรียกชื่อสกิล — พิมพ์งานตามปกติ เช่น
- "ESP32-S3 N16R8 ต่อ LED ขา 35 ได้ไหม" → esp32-embedded รัน pin checker
- "LED 5V Vf 2V 20mA ใช้ R เท่าไร" → circuit-design-check
- "LoRa SF10 ไกลสุดกี่กิโล" → rf-link-budget
- "แบต 1000 mAh ESP32 deep sleep อยู่ได้กี่วัน" → power-battery-budget
- "ขด 125 kHz เส้นผ่าน 40 มม. ต้องพันกี่รอบ" → lf-rfid-coil
- "เช็ก BOM ไฟล์นี้ งบ 1,450" → bom-cost-check
- "แบ่ง subnet 192.168.1.0/24 ให้ 3 แผนก + config Packet Tracer" → network-lab
- งานส่วนตัว/โปรเจกต์ → JP อ่าน/อัปเดต Noi ตาม noi-memory-protocol

บังคับใช้: พิมพ์ `/jp-engineering-skills:esp32-embedded` (Code) หรือบอก "ใช้สกิล esp32-embedded"

## ดูแลระยะยาว
| งาน | คำสั่ง |
|---|---|
| ตรวจสกิล (frontmatter, ซ้ำ, secret) | `python3 tools/skill_registry.py check` |
| ทดสอบสคริปต์ | `python3 -m pytest tests -q` |
| แพ็กไฟล์อัปโหลดใหม่ | `python3 tools/skill_registry.py package` |
| วัดผล A/B | ดู `docs/BENCHMARK_REPORT.md` |
| ลบ | `claude plugin uninstall jp-engineering-skills@jp-marketplace` |

อัปเดตสกิล: แก้ไฟล์ → รันเทสต์ → bump version ใน `.claude-plugin/plugin.json` → commit → อัปโหลด zip ใหม่ ไม่อัปเดตเครื่องมือภายนอกอัตโนมัติ — อ่าน changelog/โค้ดก่อนทุกครั้ง

## ข้อจำกัดที่ควรรู้
- Skills ไม่ได้ทำให้โมเดลฉลาดขึ้นหรือเพิ่ม usage limit — ช่วยเรื่องขั้นตอน การตรวจด้วยสคริปต์ และบริบทส่วนตัว
- Arduino IDE / KiCad / LTspice / MATLAB / Packet Tracer อยู่บนโน้ตบุ๊ก — ผลบนบอร์ด/โปรแกรมจริงเจมต้องรันเอง

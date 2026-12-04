---
name: skill-preflight
description: Run this first, before starting any real task — building or fixing code, calculating, designing circuits or firmware, writing reports or documents, research, review, planning, data work, anything multi-step — to choose the right skills, plugins and connectors and load them before doing the work. Use it whenever a request could benefit from a specialized skill and the best one is not obvious, when many skills are installed, when the task changes stage (plan → build → debug → write-up), or when the user says "เลือกสกิล", "ใช้สกิลที่เหมาะ", "เช็กสกิลก่อนทำ". Skip greetings, thanks and one-line factual answers.
---

# Skill Preflight

Skills only help when they are loaded *before* the work starts. Without this step Claude improvises: it skips the bundled scripts, misses personal context in Noi, and re-derives checks a skill already has. Picking costs a few seconds; missing costs wrong numbers and re-work. Keep the whole preflight short — it is a gate, not a project.

## Steps

1. **Is this work?** Work = it produces a file, number, code, design, decision, plan or researched answer. Greetings, thanks, "ok/ต่อเลย", or a fact you can state in one line → answer directly and stop here.
2. **Name the task and its stage** in one phrase: explore · plan · build · debug · calculate · verify · write-up.
3. **Shortlist from what is actually installed** in this session (the available-skills list and connected tools), not from memory. Match on the description, not the name — "bug report" is debugging, not report writing.
4. **Pick at most two up front:**
   - a *process* skill if the stage needs one (see `references/stage-map.md`), then
   - a *domain* skill for the subject. For Jem's engineering and personal domains, `jp-skill-router` holds the table — open it only when the match is not obvious.
   - Tie-break: Jem's custom skills > Anthropic official > partner > community. If the same skill is installed twice (plugin copy and claude.ai upload), load one.
   - Note any connector the task needs (Notion/Noi, Drive, Gmail, Firecrawl) and any blocked one.
5. **Announce one line** in the user's language, before any other tool call:
   - `🧭 สกิล: superpowers:systematic-debugging → esp32-embedded (บอร์ดรีเซ็ตตอนเปิด Wi-Fi)`
   - `🧭 สกิล: ไม่ใช้ — ตอบได้ตรง ๆ`
6. **Load them and follow them** — Skill tool in Claude Code; in Chat/Cowork read the skill when it is offered. Naming a skill without loading it does not count, and never claim a skill was used when it wasn't.
7. **Re-run only on a change** of stage or domain mid-task (e.g. calculation done → now write the report). Follow-ups on the same task keep the current skills.

## Pitfalls
- Loading 4+ skills "just in case": context bloat and conflicting instructions. Add one later when a step needs it.
- Keyword matching instead of intent matching.
- A skill or connector fails (auth, network) → say so in one line, use the fallback, carry on.
- A skill that spends money, sends data out, or needs a new account → ask before using it.

## Platform notes
- **Claude Code:** the `jp-engineering-skills` plugin adds a short reminder on every prompt (UserPromptSubmit hook). Turn it off with env `JP_PREFLIGHT=off`.
- **claude.ai Chat / Cowork:** no hooks — this skill triggers from its description. A one-line personal preference makes it reliable (see the plugin's `docs/USER_GUIDE.md`).

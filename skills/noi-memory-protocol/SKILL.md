---
name: noi-memory-protocol
description: Rules for reading and writing the user's shared AI memory "Noi" in Notion, used by JP (Claude), Jayden (ChatGPT), Iris and other approved agents. Use before personal or project work (to read context) and after finishing it (to log results), or when the user says remember/update Noi. Not needed for general questions.
---

# Noi Memory Protocol

Noi (Notion) is the single source of truth. Local CLAUDE.md / auto-memory only hold pointers, never copies.

## Key pages (Notion IDs)
| Page | ID | Use |
|---|---|---|
| AI WORKSPACE (hub) | `41d26b983dae81ca8521fd85dc5efb67` | rules, cross-AI log |
| Claude desk (JP) | `41d26b983dae81d5bb4de3a0a4ef4aca` | JP identity, handoff table |
| JAYDEN CENTRAL MEMORY | `41d26b983dae81e28277fcac2223296a` | user profile/preferences |
| Projects & next steps | `41b26b983dae81baa917fa0dafd15b22` | project status |
| Study / internship / portfolio | `41b26b983dae811d981fdfc9bec415c0` | academic, career |
| To Do List | `40326b983dae8023b207dd3a35b99cd4` | tasks |
| Memory Log (database) | `41d26b983dae814c8b1df25346cca241` | names, abbreviations, agreements |

## Read (before personal/project work)
1. Fetch only the page that matches the topic (not all of them).
2. Check the Claude desk handoff table for an open item on the same project.
3. Search Notion before asking the user something that may already be recorded.

## Write (after work)
- Where: the project's own page if it exists; otherwise a row in the Claude desk handoff table.
- Format: `วันที่ | งาน | ผลลัพธ์/ลิงก์ | ขั้นตอนถัดไป | สถานะ` and sign `บันทึกโดย JP (Claude)`.
- Status must separate **tested** / **simulated** / **not yet tested on hardware**.
- New names, abbreviations, preferences, agreements → Memory Log.
- Make the smallest edit (`update_content` / `insert_content`); do not rewrite others' entries.

## Never
- Store passwords, API keys, tokens, OTPs or credentials.
- Duplicate an entry that already exists — update it instead.
- Overwrite conflicting info without checking; note the conflict and ask.
- Claim a save succeeded without the tool result.

If Notion is unreachable, tell the user and keep the update text ready to paste.

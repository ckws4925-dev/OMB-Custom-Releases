# MEMORY_ARCHITECTURE — Noi as single source of truth

2026-12-03 · JP (Claude)

```
          ┌──────────── Noi (Notion) ─────────────┐
          │ AI WORKSPACE hub · Central Memory     │
          │ Projects · Study/Career · To Do       │
          │ Memory Log DB · per-AI desks          │
          └──▲──────────▲──────────▲─────────▲────┘
             │ read/    │          │         │
             │ write    │          │         │
      JP (Claude)   Jayden (GPT)  Iris   other approved agents
      Chat/Cowork/   ChatGPT      OpenAI   (OpenBot, HM…)
      Code
             │
   local support only (pointers, no copies):
   CLAUDE.md in repo · skill noi-memory-protocol · auto-memory
```

## Data map
| Data type | Noi location |
|---|---|
| User profile, About me, preferences, goals | JAYDEN CENTRAL MEMORY (`41d26b98…e28277fcac2223296a`) |
| Academic info, internship, portfolio | การเรียน ฝึกงาน และ Portfolio (`41b26b98…1d981fdfc9bec415c0`) |
| Projects + progress | โปรเจกต์และจุดทำต่อ (`41b26b98…baa917fa0dafd15b22`) + per-project pages |
| AI instructions, identities | AI WORKSPACE hub + each AI desk (JP: `41d26b98…d5bb4de3a0a4ef4aca`) |
| Names, abbreviations, agreements, decisions, lessons | 03 · Memory Log DB (`41d26b98…14c8b1df25346cca241`) |
| Skills registry | `docs/SKILL_REGISTRY.md` in repo (link from JP desk) |

## Rules (enforced by `noi-memory-protocol`)
- Read the one relevant page before personal/project work; skip Notion for general questions.
- Write results to the project page or JP desk handoff table with **AI name + date**.
- Separate tested / simulated / untested.
- No secrets. No duplicates — update existing rows.
- Conflicts: note both and ask the user; never overwrite another AI's entry.

## Why not Claude-Mem / auto-memory as primary
They store memory per tool/machine and cannot be read by Jayden or Iris. Noi is the only store all agents can read, so local memory holds pointers only.

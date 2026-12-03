# CLAUDE.md

Repo of JP's custom skills (plugin `jp-engineering-skills`).

- Memory lives in Notion "Noi" — follow `skills/noi-memory-protocol/SKILL.md`; don't copy memory here.
- Before changing a skill: edit → `python3 -m pytest tests -q` → `python3 tools/skill_registry.py check` → bump version in `.claude-plugin/plugin.json` and `marketplace.json` → `python3 tools/skill_registry.py package`.
- Scripts must stay stdlib-only (they run in claude.ai's sandbox too).
- Registry of all tools and their status: `docs/SKILL_REGISTRY.md`.

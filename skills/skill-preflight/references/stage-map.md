# Stage → process skill (use what is installed; names vary by platform)

| Stage / signal | First choice | Fallback |
|---|---|---|
| New feature, new design, "อยากทำ…" | `superpowers:brainstorming` → `superpowers:writing-plans` | `feature-dev:feature-dev` |
| Bug, crash, failing test, "ไม่ทำงาน", reset loop | `superpowers:systematic-debugging` | `mattpocock-skills:diagnosing-bugs`, `engineering:debug` |
| Implement with tests | `superpowers:test-driven-development` | `mattpocock-skills:tdd` |
| About to say "เสร็จ/ผ่าน" | `superpowers:verification-before-completion` | run the test/script yourself |
| Review code / PR | built-in `code-review` | `pr-review-toolkit:review-pr` |
| Stress-test an idea | `mattpocock-skills:grilling` | — |
| Write report / handoff (Thai) | `engineering-report-th` | `anthropic-skills:docx` / `pdf` for the file |
| Make a skill / plugin | `anthropic-skills:skill-creator` | `plugin-dev:*` |
| Research with sources | `anthropic-skills:deep-research` | Firecrawl search |
| Chart / dashboard | `dataviz` | `data:create-viz` |
| PDF / DOCX / XLSX / PPTX output | `anthropic-skills:pdf|docx|xlsx|pptx` | — |
| 3D part / enclosure / PCB file | `text-to-cad:cad` / `text-to-cad:pcb` | `circuit-design-check` checklist |
| Datasheet facts for a named part | `partsplan:partsplan-datasheets` | Firecrawl + `anthropic-skills:pdf` |

Domain skills (ESP32, circuits, RF, LoRa, network, power, LF RFID, BOM, telecom, font, Noi memory): `jp-skill-router`.

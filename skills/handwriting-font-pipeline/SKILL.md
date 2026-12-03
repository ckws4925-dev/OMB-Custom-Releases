---
name: handwriting-font-pipeline
description: Turn a filled handwriting template (Goodnotes/scan PDF) into a personal TTF/OTF font — slice glyph cells, clean and vectorize (potrace), import into FontForge with metrics, Thai vowel/tone mark anchors, alternates for frequent letters, and test-render. Use for the Personal Handwriting Font project or any "ทำฟอนต์ลายมือ" request.
---

# Handwriting Font Pipeline

## Pipeline
1. **Input check** — PDF page count/size matches the template; rasterize at 300–600 dpi (`pdftoppm -r 400 -png`).
2. **Slice** — crop each cell by the template grid (known cell positions → bounding boxes); trim guide lines; threshold (Otsu) → 1-bit PNG.
3. **Vectorize** — `potrace -s` (SVG) per glyph; smooth with `--alphamax 1.0`, drop specks `-t 5`.
4. **Assemble** — FontForge Python (`fontforge -script build.py`): import SVG to the right Unicode, set em 1000, baseline/x-height from template guides, left/right bearings, space width.
5. **Thai** — above/below marks (่ ้ ๊ ๋ ิ ี ึ ื ั ็ ุ ู) as zero-width combining glyphs with mark anchors; GPOS mark-to-base + mark-to-mark for stacked tone marks; test เกี่ยว ปู ฟ้า ญี่ปุ่น.
6. **Natural look** — alternates (.alt1/.alt2) for frequent letters with `calt`/`rand` cycling; ligatures for frequent words if captured.
7. **Test** — render sample paragraph (Pillow/hb-view) → compare visually; check fontTools validation; install test on device.

## Tools
FontForge, potrace, poppler-utils, Pillow, fontTools (install in Code container; not in claude.ai sandbox for FontForge). Notes and Thai mark list: `references/thai-marks.md`.

## Report
Glyph coverage (x / total), known issues (spacing, stacking), files produced (TTF + source SFD).

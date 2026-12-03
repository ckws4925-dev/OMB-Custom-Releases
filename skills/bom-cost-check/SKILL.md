---
name: bom-cost-check
description: Check a bill of materials (CSV) — totals in THB with quantity and shipping, missing part number/price/source, duplicate references, budget limit, and per-category cost. Use when the user shares a BOM, asks "งบรวมเท่าไร", compares Shopee/Lazada/LCSC/AliExpress sources, or before ordering parts for a prototype (FP V2, LoRa node).
---

# BOM Cost Check

## Input
CSV with header (case-insensitive): `ref, part, qty, unit_price, source, category` (+ optional `shipping`). Extra columns are kept.

## Workflow
1. Save/receive the CSV, then:
   ```bash
   python3 scripts/bom_check.py bom.csv --budget 1450 --shipping 60
   ```
2. Script reports: line totals, grand total (+ shipping), per-category and per-source totals, problems (missing price/source, qty ≤ 0, duplicate refs), and budget pass/fail.
3. Never invent prices. Missing price → mark "ต้องเช็กราคา"; if the user wants current prices, look them up with Firecrawl/web and cite the link + date.
4. Suggest savings only with evidence (same spec, cheaper source); note lead time and shipping minimums.

## Report
Grand total vs budget, top-3 cost drivers, list of lines needing a price/source decision.

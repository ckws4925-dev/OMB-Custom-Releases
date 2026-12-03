#!/usr/bin/env python3
"""BOM CSV checker (stdlib only).

  bom_check.py bom.csv [--budget 1450] [--shipping 60]
"""
import argparse
import csv
import json
from collections import defaultdict


def _num(v):
    try:
        return float(str(v).replace(",", "").strip())
    except (TypeError, ValueError):
        return None


def check_rows(rows, budget=None, shipping=0.0):
    rows = [{k.strip().lower(): (v or "").strip() for k, v in r.items() if k} for r in rows]
    problems, seen = [], {}
    total = 0.0
    by_cat, by_src = defaultdict(float), defaultdict(float)
    for n, r in enumerate(rows, start=2):  # line 1 = header
        ref = r.get("ref", "")
        qty, price = _num(r.get("qty")), _num(r.get("unit_price"))
        if ref:
            if ref in seen:
                problems.append(f"line {n}: duplicate ref {ref} (also line {seen[ref]})")
            seen[ref] = n
        if qty is None or qty <= 0:
            problems.append(f"line {n}: bad qty '{r.get('qty')}'"); continue
        if price is None:
            problems.append(f"line {n}: missing price for {r.get('part') or ref}"); continue
        if not r.get("source"):
            problems.append(f"line {n}: missing source for {r.get('part') or ref}")
        line = qty * price + (_num(r.get("shipping")) or 0)
        total += line
        by_cat[r.get("category") or "uncategorized"] += line
        by_src[r.get("source") or "unknown"] += line
    grand = total + shipping
    out = {"items_total": round(total, 2), "shipping": shipping, "grand_total": round(grand, 2),
           "by_category": {k: round(v, 2) for k, v in sorted(by_cat.items(), key=lambda x: -x[1])},
           "by_source": {k: round(v, 2) for k, v in sorted(by_src.items(), key=lambda x: -x[1])},
           "problems": problems}
    if budget is not None:
        out["budget"] = budget
        out["within_budget"] = grand <= budget
        out["headroom"] = round(budget - grand, 2)
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("csv"); p.add_argument("--budget", type=float); p.add_argument("--shipping", type=float, default=0.0)
    a = p.parse_args()
    with open(a.csv, newline="", encoding="utf-8-sig") as f:
        print(json.dumps(check_rows(list(csv.DictReader(f)), a.budget, a.shipping), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

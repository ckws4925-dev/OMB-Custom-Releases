#!/usr/bin/env python3
"""Battery/power budget calculators (stdlib only).

  power_budget.py avg --states active:80:2 tx:120:0.2 sleep:0.015:57.8
  power_budget.py runtime --mah 1000 --avg-ma 3.2 --derate 0.8
  power_budget.py charge --mah 1000 --ic-ma 500
  power_budget.py reg --vin 3.7 --vout 3.3 --iout 0.25 --eff 0.9 [--dropout 0.2]
"""
import argparse
import json


def avg_current(states):
    """states: list of (name, mA, seconds). Returns weighted average mA and per-state share."""
    total_t = sum(t for _, _, t in states)
    if total_t <= 0:
        raise ValueError("total time must be > 0")
    charge = sum(i * t for _, i, t in states)
    share = {n: (i * t) / charge if charge else 0 for n, i, t in states}
    return {"avg_mA": charge / total_t, "period_s": total_t, "charge_share": share,
            "dominant": max(share, key=share.get)}


def runtime(mah, avg_ma, derate=0.8):
    if avg_ma <= 0:
        raise ValueError("avg current must be > 0")
    h = mah * derate / avg_ma
    return {"hours": h, "days": h / 24}


def charge_time(mah, ic_ma, factor=1.3):
    return {"hours_est": mah / ic_ma * factor, "C_rate": ic_ma / mah}


def regulator(vin, vout, iout, eff=0.9, dropout=0.2):
    ldo_p = (vin - vout) * iout
    buck_iin = vout * iout / (eff * vin)
    return {"ldo_P_W": ldo_p, "ldo_eff": vout / vin, "ldo_ok": vin >= vout + dropout,
            "buck_Iin_A": buck_iin, "buck_P_loss_W": vin * buck_iin - vout * iout}


def _states(raw):
    out = []
    for s in raw:
        n, i, t = s.split(":")
        out.append((n, float(i), float(t)))
    return out


def main():
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("avg"); a.add_argument("--states", nargs="+", required=True)
    r = sp.add_parser("runtime"); r.add_argument("--mah", type=float, required=True); r.add_argument("--avg-ma", type=float, required=True); r.add_argument("--derate", type=float, default=0.8)
    c = sp.add_parser("charge"); c.add_argument("--mah", type=float, required=True); c.add_argument("--ic-ma", type=float, required=True)
    g = sp.add_parser("reg"); g.add_argument("--vin", type=float, required=True); g.add_argument("--vout", type=float, required=True); g.add_argument("--iout", type=float, required=True); g.add_argument("--eff", type=float, default=0.9); g.add_argument("--dropout", type=float, default=0.2)
    x = p.parse_args()
    res = {"avg": lambda: avg_current(_states(x.states)),
           "runtime": lambda: runtime(x.mah, x.avg_ma, x.derate),
           "charge": lambda: charge_time(x.mah, x.ic_ma),
           "reg": lambda: regulator(x.vin, x.vout, x.iout, x.eff, x.dropout)}[x.cmd]()
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

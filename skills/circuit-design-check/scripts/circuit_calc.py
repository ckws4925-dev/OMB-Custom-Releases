#!/usr/bin/env python3
"""Circuit sanity calculators (stdlib only).

Usage examples:
  circuit_calc.py led --vs 5 --vf 2.0 --if 0.02
  circuit_calc.py divider --vin 5 --r1 10000 --r2 20000
  circuit_calc.py divider-for --vin 5 --vout 3.3 --r2 20000
  circuit_calc.py rc --r 10000 --c 1e-6
  circuit_calc.py wire-drop --i 2 --length 1.5 --awg 22
  circuit_calc.py ldo --vin 5 --vout 3.3 --i 0.5
"""
import argparse
import math

# E24 series for nearest standard resistor
E24 = [1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0,
       3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2, 6.8, 7.5, 8.2, 9.1]

# Copper resistance, ohm per metre, at 20 C
AWG_OHM_PER_M = {18: 0.02095, 20: 0.03331, 22: 0.05296, 24: 0.08422,
                 26: 0.1339, 28: 0.2129, 30: 0.3385}


def nearest_e24(value: float, round_up: bool = False) -> float:
    """Nearest E24 value; round_up=True returns the next value >= input."""
    if value <= 0:
        raise ValueError("value must be > 0")
    decade = 10 ** math.floor(math.log10(value))
    candidates = [m * decade for m in E24] + [10 * decade]
    if round_up:
        return min(c for c in candidates if c >= value * (1 - 1e-9))
    return min(candidates, key=lambda c: abs(c - value))


def led_resistor(vs: float, vf: float, i_f: float) -> dict:
    if vs <= vf:
        raise ValueError("supply must exceed LED forward voltage")
    r = (vs - vf) / i_f
    r_std = nearest_e24(r, round_up=True)  # round up so current stays <= target
    i_act = (vs - vf) / r_std
    p = i_act ** 2 * r_std
    return {"R_exact_ohm": r, "R_E24_ohm": r_std, "I_actual_A": i_act,
            "P_resistor_W": p, "suggest_rating_W": 0.25 if p < 0.125 else 0.5 if p < 0.25 else 1.0}


def divider(vin: float, r1: float, r2: float) -> dict:
    vout = vin * r2 / (r1 + r2)
    i = vin / (r1 + r2)
    return {"Vout_V": vout, "I_A": i, "P_total_W": vin * i, "Rth_ohm": r1 * r2 / (r1 + r2)}


def divider_for(vin: float, vout: float, r2: float) -> dict:
    if not 0 < vout < vin:
        raise ValueError("need 0 < vout < vin")
    r1 = r2 * (vin - vout) / vout
    r1_std = nearest_e24(r1)
    return {"R1_exact_ohm": r1, "R1_E24_ohm": r1_std, **divider(vin, r1_std, r2)}


def rc(r: float, c: float) -> dict:
    tau = r * c
    return {"tau_s": tau, "fc_Hz": 1 / (2 * math.pi * tau), "t_99pct_s": 5 * tau}


def wire_drop(i: float, length: float, awg: int) -> dict:
    if awg not in AWG_OHM_PER_M:
        raise ValueError(f"AWG must be one of {sorted(AWG_OHM_PER_M)}")
    r = AWG_OHM_PER_M[awg] * length * 2  # out and back
    return {"R_loop_ohm": r, "V_drop_V": i * r, "P_loss_W": i * i * r}


def ldo(vin: float, vout: float, i: float) -> dict:
    p = (vin - vout) * i
    return {"P_dissipated_W": p, "efficiency": vout / vin,
            "note": "check package thermal resistance: Tj = Ta + P * RthJA"}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("led"); a.add_argument("--vs", type=float, required=True); a.add_argument("--vf", type=float, required=True); a.add_argument("--if", dest="i_f", type=float, required=True)
    a = sp.add_parser("divider"); a.add_argument("--vin", type=float, required=True); a.add_argument("--r1", type=float, required=True); a.add_argument("--r2", type=float, required=True)
    a = sp.add_parser("divider-for"); a.add_argument("--vin", type=float, required=True); a.add_argument("--vout", type=float, required=True); a.add_argument("--r2", type=float, required=True)
    a = sp.add_parser("rc"); a.add_argument("--r", type=float, required=True); a.add_argument("--c", type=float, required=True)
    a = sp.add_parser("wire-drop"); a.add_argument("--i", type=float, required=True); a.add_argument("--length", type=float, required=True); a.add_argument("--awg", type=int, required=True)
    a = sp.add_parser("ldo"); a.add_argument("--vin", type=float, required=True); a.add_argument("--vout", type=float, required=True); a.add_argument("--i", type=float, required=True)
    ns = ap.parse_args(argv)
    fn = {"led": lambda: led_resistor(ns.vs, ns.vf, ns.i_f),
          "divider": lambda: divider(ns.vin, ns.r1, ns.r2),
          "divider-for": lambda: divider_for(ns.vin, ns.vout, ns.r2),
          "rc": lambda: rc(ns.r, ns.c),
          "wire-drop": lambda: wire_drop(ns.i, ns.length, ns.awg),
          "ldo": lambda: ldo(ns.vin, ns.vout, ns.i)}[ns.cmd]
    for k, v in fn().items():
        print(f"{k}: {v:.6g}" if isinstance(v, float) else f"{k}: {v}")


if __name__ == "__main__":
    main()

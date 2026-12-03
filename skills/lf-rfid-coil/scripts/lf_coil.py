#!/usr/bin/env python3
"""LF RFID coil / LC tank calculators (stdlib only).

  lf_coil.py cap   --f-khz 125 --l-uh 345
  lf_coil.py circ  --d-mm 40 --wire-mm 0.2 --turns 60
  lf_coil.py rect  --w-mm 40 --h-mm 25 --wire-mm 0.2 --turns 60
  lf_coil.py turns --d-mm 40 --wire-mm 0.2 --l-uh 345
  lf_coil.py q     --f-khz 125 --l-uh 345 --r-ohm 12
"""
import argparse
import json
import math

MU0 = 4e-7 * math.pi


def resonant_c(f_hz, l_h):
    return 1 / ((2 * math.pi * f_hz) ** 2 * l_h)


def resonant_f(l_h, c_f):
    return 1 / (2 * math.pi * math.sqrt(l_h * c_f))


def circular_loop_l(d_m, wire_d_m, turns):
    """Short circular coil (loop) inductance: N^2 * mu0 * R * (ln(8R/a) - 2)."""
    r, a = d_m / 2, wire_d_m / 2
    if r <= a:
        raise ValueError("coil radius must exceed wire radius")
    return turns ** 2 * MU0 * r * (math.log(8 * r / a) - 2)


def rect_loop_l(w_m, h_m, wire_d_m, turns):
    """Rectangular loop (Grover approximation) times N^2."""
    a = wire_d_m / 2
    d = math.hypot(w_m, h_m)
    l1 = (MU0 / math.pi) * (
        -w_m * math.log((w_m + d) / h_m) - h_m * math.log((h_m + d) / w_m)
        + w_m * math.log(2 * w_m / a) + h_m * math.log(2 * h_m / a)
        + 2 * d - 2 * (w_m + h_m))
    return turns ** 2 * l1


def turns_for(d_m, wire_d_m, l_target_h):
    per_turn2 = circular_loop_l(d_m, wire_d_m, 1)
    return math.sqrt(l_target_h / per_turn2)


def q_factor(f_hz, l_h, r_ohm):
    q = 2 * math.pi * f_hz * l_h / r_ohm
    return {"Q": q, "BW_Hz": f_hz / q, "XL_ohm": 2 * math.pi * f_hz * l_h}


def main():
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("cap"); c.add_argument("--f-khz", type=float, default=125); c.add_argument("--l-uh", type=float, required=True)
    ci = sp.add_parser("circ"); ci.add_argument("--d-mm", type=float, required=True); ci.add_argument("--wire-mm", type=float, required=True); ci.add_argument("--turns", type=float, required=True)
    re_ = sp.add_parser("rect"); re_.add_argument("--w-mm", type=float, required=True); re_.add_argument("--h-mm", type=float, required=True); re_.add_argument("--wire-mm", type=float, required=True); re_.add_argument("--turns", type=float, required=True)
    t = sp.add_parser("turns"); t.add_argument("--d-mm", type=float, required=True); t.add_argument("--wire-mm", type=float, required=True); t.add_argument("--l-uh", type=float, required=True)
    q = sp.add_parser("q"); q.add_argument("--f-khz", type=float, default=125); q.add_argument("--l-uh", type=float, required=True); q.add_argument("--r-ohm", type=float, required=True)
    x = p.parse_args()
    if x.cmd == "cap":
        cf = resonant_c(x.f_khz * 1e3, x.l_uh * 1e-6); res = {"C_nF": cf * 1e9}
    elif x.cmd == "circ":
        res = {"L_uH": circular_loop_l(x.d_mm / 1e3, x.wire_mm / 1e3, x.turns) * 1e6}
    elif x.cmd == "rect":
        res = {"L_uH": rect_loop_l(x.w_mm / 1e3, x.h_mm / 1e3, x.wire_mm / 1e3, x.turns) * 1e6}
    elif x.cmd == "turns":
        res = {"turns": turns_for(x.d_mm / 1e3, x.wire_mm / 1e3, x.l_uh * 1e-6)}
    else:
        res = q_factor(x.f_khz * 1e3, x.l_uh * 1e-6, x.r_ohm)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()

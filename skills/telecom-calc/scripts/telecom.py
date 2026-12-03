#!/usr/bin/env python3
"""Telecom quick calculators (stdlib only). See SKILL.md for usage."""
import argparse
import json
import math

C = 299_792_458.0


def mw_to_dbm(mw):
    if mw <= 0:
        raise ValueError("power must be > 0")
    return 10 * math.log10(mw)


def dbm_to_mw(dbm):
    return 10 ** (dbm / 10)


def shannon(bw_hz, snr_db):
    snr = 10 ** (snr_db / 10)
    return bw_hz * math.log2(1 + snr)


def noise_floor_dbm(bw_hz, nf_db=0.0):
    return -174 + 10 * math.log10(bw_hz) + nf_db


def adc(bits, vref=None):
    out = {"SQNR_dB": 6.02 * bits + 1.76, "levels": 2 ** bits}
    if vref:
        out["LSB_V"] = vref / 2 ** bits
    return out


def enob(sinad_db):
    return (sinad_db - 1.76) / 6.02


def bitrate(baud, m, code_rate=1.0):
    return baud * math.log2(m) * code_rate


def wavelength(f_hz):
    lam = C / f_hz
    return {"lambda_m": lam, "quarter_m": lam / 4, "half_m": lam / 2}


def main():
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    d = sp.add_parser("dbm"); g = d.add_mutually_exclusive_group(required=True); g.add_argument("--mw", type=float); g.add_argument("--dbm", type=float)
    s = sp.add_parser("shannon"); s.add_argument("--bw-hz", type=float, required=True); s.add_argument("--snr-db", type=float, required=True)
    n = sp.add_parser("noise"); n.add_argument("--bw-hz", type=float, required=True); n.add_argument("--nf-db", type=float, default=0)
    a = sp.add_parser("adc"); a.add_argument("--bits", type=int, required=True); a.add_argument("--vref", type=float)
    b = sp.add_parser("bitrate"); b.add_argument("--baud", type=float, required=True); b.add_argument("--m", type=int, required=True); b.add_argument("--code-rate", type=float, default=1.0)
    w = sp.add_parser("wave"); w.add_argument("--f-mhz", type=float, required=True)
    x = p.parse_args()
    if x.cmd == "dbm":
        res = {"dBm": mw_to_dbm(x.mw), "mW": x.mw} if x.mw is not None else {"dBm": x.dbm, "mW": dbm_to_mw(x.dbm)}
    elif x.cmd == "shannon":
        res = {"capacity_bps": shannon(x.bw_hz, x.snr_db)}
    elif x.cmd == "noise":
        res = {"noise_floor_dBm": noise_floor_dbm(x.bw_hz, x.nf_db)}
    elif x.cmd == "adc":
        res = adc(x.bits, x.vref)
    elif x.cmd == "bitrate":
        res = {"bitrate_bps": bitrate(x.baud, x.m, x.code_rate)}
    else:
        res = wavelength(x.f_mhz * 1e6)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()

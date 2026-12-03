#!/usr/bin/env python3
"""RF link budget helpers (stdlib only).

  link_budget.py fspl --f-mhz 923 --d-km 2
  link_budget.py budget --f-mhz 923 --d-km 2 --ptx-dbm 14 --gtx-dbi 2 --grx-dbi 2 --loss-db 3 --sens-dbm -137
  link_budget.py lora-sens --sf 12 --bw-khz 125 --nf-db 6
  link_budget.py fresnel --f-mhz 2400 --d-km 1
  link_budget.py max-range --f-mhz 923 --ptx-dbm 14 --gtx-dbi 2 --grx-dbi 2 --loss-db 3 --sens-dbm -137 --margin-db 10
"""
import argparse
import math

C = 299_792_458.0
# Semtech SX127x required demod SNR (dB) by spreading factor
LORA_SNR = {6: -5.0, 7: -7.5, 8: -10.0, 9: -12.5, 10: -15.0, 11: -17.5, 12: -20.0}


def fspl_db(f_mhz: float, d_km: float) -> float:
    """Free-space path loss, Friis: 20log10(d_km) + 20log10(f_MHz) + 32.44."""
    return 20 * math.log10(d_km) + 20 * math.log10(f_mhz) + 32.44


def lora_sensitivity(sf: int, bw_khz: float, nf_db: float = 6.0) -> float:
    """S = -174 + 10log10(BW_Hz) + NF + SNR_req."""
    return -174 + 10 * math.log10(bw_khz * 1e3) + nf_db + LORA_SNR[sf]


def budget(f_mhz, d_km, ptx_dbm, gtx_dbi, grx_dbi, loss_db, sens_dbm) -> dict:
    l = fspl_db(f_mhz, d_km)
    prx = ptx_dbm + gtx_dbi + grx_dbi - loss_db - l
    return {"FSPL_dB": l, "Prx_dBm": prx, "margin_dB": prx - sens_dbm}


def max_range_km(f_mhz, ptx_dbm, gtx_dbi, grx_dbi, loss_db, sens_dbm, margin_db) -> float:
    allowed = ptx_dbm + gtx_dbi + grx_dbi - loss_db - sens_dbm - margin_db
    return 10 ** ((allowed - 32.44 - 20 * math.log10(f_mhz)) / 20)


def fresnel_radius_m(f_mhz: float, d_km: float) -> dict:
    lam = C / (f_mhz * 1e6)
    d = d_km * 1000
    r1 = math.sqrt(lam * (d / 2) * (d / 2) / d)
    return {"wavelength_m": lam, "F1_mid_m": r1, "clear_60pct_m": 0.6 * r1}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("fspl"); a.add_argument("--f-mhz", type=float, required=True); a.add_argument("--d-km", type=float, required=True)
    for name in ("budget", "max-range"):
        a = sp.add_parser(name)
        for k in ("f-mhz", "ptx-dbm", "gtx-dbi", "grx-dbi", "loss-db", "sens-dbm"):
            a.add_argument(f"--{k}", type=float, required=True)
        if name == "budget":
            a.add_argument("--d-km", type=float, required=True)
        else:
            a.add_argument("--margin-db", type=float, default=10.0)
    a = sp.add_parser("lora-sens"); a.add_argument("--sf", type=int, required=True, choices=sorted(LORA_SNR)); a.add_argument("--bw-khz", type=float, required=True); a.add_argument("--nf-db", type=float, default=6.0)
    a = sp.add_parser("fresnel"); a.add_argument("--f-mhz", type=float, required=True); a.add_argument("--d-km", type=float, required=True)
    ns = ap.parse_args(argv)
    if ns.cmd == "fspl":
        res = {"FSPL_dB": fspl_db(ns.f_mhz, ns.d_km)}
    elif ns.cmd == "budget":
        res = budget(ns.f_mhz, ns.d_km, ns.ptx_dbm, ns.gtx_dbi, ns.grx_dbi, ns.loss_db, ns.sens_dbm)
    elif ns.cmd == "max-range":
        res = {"max_range_km_free_space": max_range_km(ns.f_mhz, ns.ptx_dbm, ns.gtx_dbi, ns.grx_dbi, ns.loss_db, ns.sens_dbm, ns.margin_db),
               "note": "free-space upper bound; real terrain/urban is far shorter"}
    elif ns.cmd == "lora-sens":
        res = {"sensitivity_dBm": lora_sensitivity(ns.sf, ns.bw_khz, ns.nf_db)}
    else:
        res = fresnel_radius_m(ns.f_mhz, ns.d_km)
    for k, v in res.items():
        print(f"{k}: {v:.4g}" if isinstance(v, float) else f"{k}: {v}")


if __name__ == "__main__":
    main()

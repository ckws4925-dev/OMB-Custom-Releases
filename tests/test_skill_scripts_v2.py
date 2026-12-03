"""Known-answer tests for v2 skill scripts. Run: python3 -m pytest tests -q"""
import importlib.util
import math
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills"


def load(rel):
    spec = importlib.util.spec_from_file_location(pathlib.Path(rel).stem, ROOT / rel)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


pb = load("power-battery-budget/scripts/power_budget.py")
lf = load("lf-rfid-coil/scripts/lf_coil.py")
bc = load("bom-cost-check/scripts/bom_check.py")
tc = load("telecom-calc/scripts/telecom.py")


# --- power ---
def test_avg_current_duty_cycle():
    r = pb.avg_current([("active", 80, 2), ("sleep", 0.01, 58)])
    assert r["avg_mA"] == pytest.approx((160 + 0.58) / 60)
    assert r["dominant"] == "active"


def test_runtime_and_charge():
    assert pb.runtime(1000, 10, 0.8)["hours"] == pytest.approx(80)
    assert pb.charge_time(1000, 500)["hours_est"] == pytest.approx(2.6)


def test_regulator_ldo_vs_buck():
    r = pb.regulator(5, 3.3, 0.5, eff=0.9)
    assert r["ldo_P_W"] == pytest.approx(0.85)
    assert r["buck_Iin_A"] == pytest.approx(3.3 * 0.5 / (0.9 * 5))
    assert pb.regulator(3.4, 3.3, 0.2)["ldo_ok"] is False


# --- LF coil ---
def test_resonant_c_125k_345uh():
    c = lf.resonant_c(125e3, 345e-6)
    assert c * 1e9 == pytest.approx(4.699, rel=1e-3)          # ~4.7 nF (EM4095 app-note pairing)
    assert lf.resonant_f(345e-6, c) == pytest.approx(125e3)


def test_circular_loop_and_turns_roundtrip():
    l = lf.circular_loop_l(0.04, 0.0002, 60)
    assert 300e-6 < l < 700e-6                                 # plausible LF reader coil range
    n = lf.turns_for(0.04, 0.0002, l)
    assert n == pytest.approx(60)


def test_rect_loop_close_to_square_reference():
    # independent square-loop formula (Grover): L = 2*mu0*a/pi * (ln(a/r) - 0.774)
    a, r = 0.1, 0.0005
    ref = 2 * lf.MU0 * a / math.pi * (math.log(a / r) - 0.774)
    l = lf.rect_loop_l(a, a, 2 * r, 1)
    assert l == pytest.approx(ref, rel=2e-3)                   # ~0.362 uH


def test_q_factor():
    q = lf.q_factor(125e3, 345e-6, 12)
    assert q["Q"] == pytest.approx(2 * math.pi * 125e3 * 345e-6 / 12)
    assert q["BW_Hz"] == pytest.approx(125e3 / q["Q"])


# --- BOM ---
def test_bom_totals_and_problems():
    rows = [
        {"ref": "U1", "part": "ESP32", "qty": "1", "unit_price": "180", "source": "Shopee", "category": "MCU"},
        {"ref": "R1", "part": "10k", "qty": "10", "unit_price": "0.5", "source": "LCSC", "category": "passive"},
        {"ref": "R1", "part": "dup", "qty": "1", "unit_price": "1", "source": "", "category": "passive"},
        {"ref": "C1", "part": "100nF", "qty": "5", "unit_price": "", "source": "LCSC", "category": "passive"},
    ]
    r = bc.check_rows(rows, budget=190, shipping=0)
    assert r["items_total"] == pytest.approx(186)
    assert r["within_budget"] is True
    joined = " ".join(r["problems"])
    assert "duplicate ref R1" in joined and "missing price" in joined and "missing source" in joined


def test_bom_over_budget_with_shipping():
    rows = [{"ref": "U1", "part": "x", "qty": "2", "unit_price": "100", "source": "s", "category": "c"}]
    r = bc.check_rows(rows, budget=220, shipping=40)
    assert r["grand_total"] == pytest.approx(240) and r["within_budget"] is False


# --- telecom ---
def test_dbm_roundtrip():
    assert tc.mw_to_dbm(100) == pytest.approx(20)
    assert tc.dbm_to_mw(30) == pytest.approx(1000)


def test_shannon_and_noise():
    assert tc.shannon(1e6, 0) == pytest.approx(1e6)            # SNR=1 -> 1 bit/s/Hz
    assert tc.noise_floor_dbm(125e3, 6) == pytest.approx(-117.03, abs=0.01)


def test_adc_and_bitrate_and_wave():
    a = tc.adc(12, 3.3)
    assert a["SQNR_dB"] == pytest.approx(74.0, abs=0.01)
    assert a["LSB_V"] == pytest.approx(3.3 / 4096)
    assert tc.bitrate(1e6, 16, 0.75) == pytest.approx(3e6)
    assert tc.wavelength(923e6)["quarter_m"] == pytest.approx(0.0812, abs=1e-4)

"""Known-answer tests for the custom skill scripts. Run: python3 -m pytest tests -q"""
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


cc = load("circuit-design-check/scripts/circuit_calc.py")
lb = load("rf-link-budget/scripts/link_budget.py")
sn = load("network-lab/scripts/subnet_calc.py")
ep = load("esp32-embedded/scripts/esp32_pin_check.py")


# --- circuit ---
def test_led_resistor_rounds_up_to_e24():
    r = cc.led_resistor(5, 2.0, 0.02)          # exact 150 ohm, E24 has 150
    assert r["R_exact_ohm"] == pytest.approx(150)
    assert r["R_E24_ohm"] == pytest.approx(150)
    r = cc.led_resistor(3.3, 2.0, 0.01)        # exact 130 -> 130 in E24
    assert r["R_E24_ohm"] == pytest.approx(130)
    r = cc.led_resistor(5, 3.0, 0.015)         # 133.3 -> 150 (round up)
    assert r["R_E24_ohm"] == pytest.approx(150)
    assert r["I_actual_A"] <= 0.015


def test_led_rejects_low_supply():
    with pytest.raises(ValueError):
        cc.led_resistor(2, 2.1, 0.01)


def test_divider_5v_to_3v3():
    d = cc.divider(5, 10e3, 20e3)
    assert d["Vout_V"] == pytest.approx(3.3333, rel=1e-4)
    f = cc.divider_for(5, 3.3, 20e3)
    assert f["R1_exact_ohm"] == pytest.approx(10303.03, rel=1e-4)
    assert f["R1_E24_ohm"] == pytest.approx(10e3)


def test_rc_cutoff():
    r = cc.rc(10e3, 1e-6)
    assert r["tau_s"] == pytest.approx(0.01)
    assert r["fc_Hz"] == pytest.approx(15.915, rel=1e-3)


def test_wire_drop_and_ldo():
    w = cc.wire_drop(2, 1.5, 22)
    assert w["V_drop_V"] == pytest.approx(2 * 0.05296 * 3, rel=1e-6)
    assert cc.ldo(5, 3.3, 0.5)["P_dissipated_W"] == pytest.approx(0.85)


# --- RF ---
def test_fspl_2g4_1km():
    assert lb.fspl_db(2400, 1) == pytest.approx(100.04, abs=0.05)


def test_lora_sf12_125k_matches_datasheet():
    # Semtech SX1276 datasheet lists about -137 dBm at SF12/125 kHz
    assert lb.lora_sensitivity(12, 125, 6) == pytest.approx(-137, abs=0.5)


def test_budget_and_range_consistent():
    b = lb.budget(923, 2, 14, 2, 2, 3, -137)
    rng = lb.max_range_km(923, 14, 2, 2, 3, -137, b["margin_dB"])
    assert rng == pytest.approx(2, rel=1e-6)


def test_fresnel():
    f = lb.fresnel_radius_m(2400, 1)
    assert f["F1_mid_m"] == pytest.approx(5.59, abs=0.02)


# --- network ---
def test_subnet_info():
    i = sn.info("192.168.10.0/26")
    assert i["mask"] == "255.255.255.192"
    assert i["usable_hosts"] == 62
    assert i["broadcast"] == "192.168.10.63"


def test_prefix_for_hosts():
    assert sn.prefix_for_hosts(2) == 30
    assert sn.prefix_for_hosts(50) == 26
    assert sn.prefix_for_hosts(62) == 26
    assert sn.prefix_for_hosts(63) == 25


def test_vlsm_allocation():
    plan = sn.vlsm("192.168.1.0/24", {"SALES": 50, "IT": 20, "WAN1": 2, "WAN2": 2})
    nets = {p["name"]: f"{p['network']}/{p['prefix']}" for p in plan}
    assert nets == {"SALES": "192.168.1.0/26", "IT": "192.168.1.64/27",
                    "WAN1": "192.168.1.96/30", "WAN2": "192.168.1.100/30"}


def test_vlsm_overflow():
    with pytest.raises(ValueError):
        sn.vlsm("10.0.0.0/28", {"A": 20})


# --- ESP32 ---
def test_esp32_flash_pin_is_error():
    issues = ep.check("esp32", {"LED": 6})
    assert ("ERROR", "LED=GPIO6 is used by SPI flash") in issues


def test_esp32_input_only_output_error():
    assert any(l == "ERROR" and "input-only" in m for l, m in ep.check("esp32", {"RELAY": 34}))


def test_esp32_adc2_warning_and_gpio12():
    issues = ep.check("esp32", {"ADC_SOIL": 4, "X": 12})
    msgs = " ".join(m for _, m in issues)
    assert "ADC2" in msgs and "VDD_SDIO" in msgs


def test_esp32s3_octal_psram():
    issues = ep.check("esp32s3", {"X": 35}, psram_octal=True)
    assert any("octal PSRAM" in m for _, m in issues)
    assert ep.check("esp32s3", {"SDA": 8, "SCL": 9}) == []


def test_duplicate_pin():
    assert any("duplicates" in m for _, m in ep.check("esp32", {"A": 21, "B": 21}))

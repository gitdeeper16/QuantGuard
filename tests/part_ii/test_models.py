"""Part II analytical models: QUIC, TTFB, LoRa, NB-IoT, Capacity, MCU."""
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
P2 = ROOT / "measurements" / "Part_II_Models" / "out" / "p2.json"

from tests.part_ii.fixtures.constants import (
    QUIC, TTFB, ORBIT, LORA, NB, CAP, MCU,
)


@pytest.fixture(scope="module")
def p2():
    with open(P2) as f:
        return json.load(f)


# ═══ QUIC (4 tests) ═══
def test_quic_pk_constants(p2):
    assert p2["quic_pk"]["hdr"] == QUIC["hdr"]
    assert p2["quic_pk"]["cap1"] == QUIC["cap1"]


def test_quic_x25519_clienthello(p2):
    g = p2["quic_pk"]["g"]["X25519"]
    assert g["ch"] == 198
    assert g["dgrams"] == 1
    assert g["budget"] == 3600


def test_quic_hybrid_clienthello(p2):
    g = p2["quic_pk"]["g"]["X25519MLKEM768"]
    assert g["ch"] == 1374
    assert g["dgrams"] == 2
    assert g["budget"] == 7200


def test_quic_rounds_count(p2):
    assert len(p2["quic_rounds"]) == 8


# ═══ TTFB (4 tests) ═══
def test_ttfb_terrestrial(p2):
    t = p2["ttfb"]["Terrestrial WAN"]
    assert t["ECDSA|1"]["tcp_full"] == 150
    assert t["ECDSA|1"]["quic_full"] == 100


def test_ttfb_leo(p2):
    t = p2["ttfb"]["LEO (illustrative)"]
    assert t["ECDSA|1"]["tcp_full"] == 120
    assert t["ECDSA|1"]["quic_full"] == 80


def test_ttfb_meo(p2):
    t = p2["ttfb"]["MEO (illustrative)"]
    assert t["ECDSA|1"]["tcp_full"] == 450
    assert t["ECDSA|1"]["quic_full"] == 300


def test_ttfb_geo(p2):
    t = p2["ttfb"]["GEO (illustrative)"]
    assert t["ECDSA|1"]["tcp_full"] == 1800
    assert t["ECDSA|1"]["quic_full"] == 1200


# ═══ LoRa (4 tests) ═══
def test_lora_dr0_down_16k(p2):
    d = p2["lora"]["down_16000"]["DR0"]
    assert d["frames"] == 309
    assert abs(d["airtime_s"] - 862.04) < 0.1


def test_lora_dr2_down_16k(p2):
    d = p2["lora"]["down_16000"]["DR2"]
    assert d["frames"] == 309
    assert abs(d["airtime_s"] - 215.51) < 0.1


def test_lora_airtime_decreases_with_dr(p2):
    # DR0 > DR2 > DR3 > DR5
    for direction in ("up_1459", "down_1845", "down_16000"):
        d = p2["lora"][direction]
        assert d["DR0"]["airtime_s"] > d["DR2"]["airtime_s"]
        assert d["DR2"]["airtime_s"] > d["DR3"]["airtime_s"]
        assert d["DR3"]["airtime_s"] > d["DR5"]["airtime_s"]


def test_lora_down_16k_worst_case(p2):
    # 862 s > 10 min at DR0 (this is the alarming number from paper)
    assert p2["lora"]["down_16000"]["DR0"]["airtime_s"] > 600


# ═══ NB-IoT (3 tests) ═══
def test_nb_tb_sizes(p2):
    assert p2["nb"]["ul_tb"] == 12
    assert p2["nb"]["dl_tb_1845"] == 22
    assert p2["nb"]["dl_tb_15721"] == 185


def test_nb_ms_positive(p2):
    assert p2["nb"]["ul_ms"] > 0
    assert p2["nb"]["dl_ms_1845"] > 0
    assert p2["nb"]["dl_ms_15721"] > 0


def test_nb_larger_chain_slower(p2):
    assert p2["nb"]["dl_ms_15721"] > p2["nb"]["dl_ms_1845"]


# ═══ Capacity (3 tests) ═══
def test_capacity_x25519_full(p2):
    c = p2["cap"]["X25519|full"]
    assert len(c["srv_us"]) == 3
    assert abs(c["cores"][0] - 21.89) < 0.01


def test_capacity_hybrid_full(p2):
    c = p2["cap"]["X25519MLKEM768|full"]
    assert abs(c["cores"][0] - 29.29) < 0.01


def test_capacity_hybrid_more_than_classical(p2):
    x = p2["cap"]["X25519|full"]["cores"][0]
    h = p2["cap"]["X25519MLKEM768|full"]["cores"][0]
    assert h > x


# ═══ MCU (2 tests) ═══
def test_mcu_cycles(p2):
    m = p2["mcu"]
    assert abs(m["masked_cycles"] - 3_100_000) < 1
    assert abs(m["unmasked_cycles"] - 885_714.29) < 1


def test_mcu_masking_cost(p2):
    m = p2["mcu"]
    ratio = m["masked_cycles"] / m["unmasked_cycles"]
    assert 3.0 < ratio < 4.0, f"masking ratio {ratio:.2f} outside expected 3.5x"


# ═══ Orbit (2 tests) ═══
def test_orbit_altitudes(p2):
    assert p2["orbit"]["LEO 550 km"]["alt"] == 550
    assert p2["orbit"]["MEO 8,062 km"]["alt"] == 8062
    assert p2["orbit"]["GEO 35,786 km"]["alt"] == 35786


def test_orbit_rtt_increases_with_altitude(p2):
    leo = p2["orbit"]["LEO 550 km"]["rtt_ms"]
    meo = p2["orbit"]["MEO 8,062 km"]["rtt_ms"]
    geo = p2["orbit"]["GEO 35,786 km"]["rtt_ms"]
    assert leo < meo < geo
    assert 7.0 < leo < 8.0
    assert 107.0 < meo < 108.0
    assert 477.0 < geo < 478.0

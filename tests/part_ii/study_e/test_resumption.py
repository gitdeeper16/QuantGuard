"""Study E: Resumption + 0-RTT (Part II)."""
import pytest
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[3]
E_JSON = ROOT / "measurements" / "Part_II_Models" / "out" / "p2.json"
E_RAW = ROOT / "measurements" / "Study_E_Resumption_0RTT" / "raw"

from tests.part_ii.fixtures.constants import STUDY_E, STUDY_E_DELTA

# Tolerance: p2.json uses mean of 3 run medians; constants.py uses one run.
# Difference is < 25 µs (session drift, documented in Part II §2).
TOL = 25.0


@pytest.fixture(scope="module")
def p2():
    with open(E_JSON) as f:
        return json.load(f)


# ═══ CSV files exist (2 tests) ═══
def test_csv_files_exist():
    csvs = sorted(E_RAW.glob("E_*.csv"))
    assert len(csvs) == 6, f"Expected 6 CSVs, got {len(csvs)}"


def test_csv_line_counts():
    csvs = sorted(E_RAW.glob("E_*.csv"))
    for c in csvs:
        n = sum(1 for _ in open(c))
        assert n == 9000, f"{c.name}: expected 9000 lines, got {n}"


# ═══ Full mode medians (4 tests) ═══
def test_X25519_full_median(p2):
    assert abs(p2["E"]["X25519"]["full"]["tot"][0] - STUDY_E["X25519"]["full"]["tot_med"]) < TOL


def test_hybrid_full_median(p2):
    assert abs(p2["E"]["X25519MLKEM768"]["full"]["tot"][0] - STUDY_E["X25519MLKEM768"]["full"]["tot_med"]) < TOL


def test_X25519_full_client_median(p2):
    assert abs(p2["E"]["X25519"]["full"]["cli"][0] - STUDY_E["X25519"]["full"]["cli_med"]) < TOL


def test_hybrid_full_client_median(p2):
    assert abs(p2["E"]["X25519MLKEM768"]["full"]["cli"][0] - STUDY_E["X25519MLKEM768"]["full"]["cli_med"]) < TOL


# ═══ Resume mode medians (2 tests) ═══
def test_X25519_resume_total(p2):
    assert abs(p2["E"]["X25519"]["resume"]["tot"][0] - STUDY_E["X25519"]["resume"]["tot_med"]) < TOL


def test_hybrid_resume_total(p2):
    assert abs(p2["E"]["X25519MLKEM768"]["resume"]["tot"][0] - STUDY_E["X25519MLKEM768"]["resume"]["tot_med"]) < TOL


# ═══ 0-RTT mode medians (2 tests) ═══
def test_X25519_zrtt_total(p2):
    assert abs(p2["E"]["X25519"]["zrtt"]["tot"][0] - STUDY_E["X25519"]["zrtt"]["tot_med"]) < TOL


def test_hybrid_zrtt_total(p2):
    assert abs(p2["E"]["X25519MLKEM768"]["zrtt"]["tot"][0] - STUDY_E["X25519MLKEM768"]["zrtt"]["tot_med"]) < TOL


# ═══ Hybrid delta (3 tests) ═══
def test_delta_full_per_run(p2):
    deltas = p2["E_delta"]["full"]["per_run"]
    expected = STUDY_E_DELTA["full"]["per_run"]
    for d, e in zip(deltas, expected):
        assert abs(d - e) < 5.0, f"delta full: {d} vs {e}"


def test_delta_resume_per_run(p2):
    deltas = p2["E_delta"]["resume"]["per_run"]
    expected = STUDY_E_DELTA["resume"]["per_run"]
    for d, e in zip(deltas, expected):
        assert abs(d - e) < 5.0


def test_delta_zrtt_per_run(p2):
    deltas = p2["E_delta"]["zrtt"]["per_run"]
    expected = STUDY_E_DELTA["zrtt"]["per_run"]
    for d, e in zip(deltas, expected):
        assert abs(d - e) < 5.0


# ═══ Bytes (2 tests) ═══
def test_bytes_full(p2):
    b = p2["E_bytes"]
    assert b["X25519"]["full"] == [287, 843]
    assert b["X25519MLKEM768"]["full"] == [1463, 1933]


def test_bytes_resume_zrtt(p2):
    b = p2["E_bytes"]
    assert b["X25519"]["resume"] == [382, 328]
    assert b["X25519"]["zrtt"] == [477, 332]
    assert b["X25519MLKEM768"]["resume"] == [1558, 1416]
    assert b["X25519MLKEM768"]["zrtt"] == [1653, 1420]


# ═══ Sanity checks (2 tests) ═══
def test_resume_cheaper_than_full(p2):
    h_full = p2["E"]["X25519MLKEM768"]["full"]["tot"][0]
    h_resume = p2["E"]["X25519MLKEM768"]["resume"]["tot"][0]
    assert h_resume < h_full


def test_hybrid_resume_cheaper_than_x25519_full(p2):
    h_resume = p2["E"]["X25519MLKEM768"]["resume"]["tot"][0]
    x_full = p2["E"]["X25519"]["full"]["tot"][0]
    assert h_resume < x_full


# ═══ Server medians (2 tests) ═══
def test_X25519_full_server_median(p2):
    assert abs(p2["E"]["X25519"]["full"]["srv"][0] - STUDY_E["X25519"]["full"]["srv_med"]) < TOL


def test_hybrid_full_server_median(p2):
    assert abs(p2["E"]["X25519MLKEM768"]["full"]["srv"][0] - STUDY_E["X25519MLKEM768"]["full"]["srv_med"]) < TOL

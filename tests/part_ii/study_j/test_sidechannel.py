"""Study J: Side-channel dudect test (Part II)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
J_RAW = ROOT / "measurements" / "Study_J_SideChannel" / "raw"


def _parse_float(s):
    """Parse float, return None if not a valid number (e.g. '-nan', '-')."""
    s = s.strip()
    if s in ("-nan", "nan", "-", "undefined", ""):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def _parse(fname):
    """Parse J_dudect_*.txt into dict of {exp_n: {t_values}}."""
    text = (J_RAW / fname).read_text()
    result = {}
    for line in text.splitlines():
        m = re.match(r"exp=(\d)\(.*?N=\d+.*?t\(uncropped\)=([-\d.]+).*?t\(crop<=p50\)=([-\dn\.]+)", line)
        if m:
            exp = f"exp{m.group(1)}"
            t_unc = _parse_float(m.group(2))
            t_crop = _parse_float(m.group(3))
            result[exp] = {"t_uncropped": t_unc, "t_crop_p50": t_crop}
    return result


def test_exp0_run1_no_leak():
    r = _parse("J_dudect_run1.txt")
    assert r["exp0"]["t_uncropped"] is not None
    assert abs(r["exp0"]["t_uncropped"]) < 4.5


def test_exp0_run2_no_leak():
    r = _parse("J_dudect_run2.txt")
    assert r["exp0"]["t_uncropped"] is not None
    assert abs(r["exp0"]["t_uncropped"]) < 4.5


def test_exp1_run1_cropped_exceeds_threshold():
    r = _parse("J_dudect_run1.txt")
    assert r["exp1"]["t_crop_p50"] is not None
    assert abs(r["exp1"]["t_crop_p50"]) > 4.5


def test_exp1_run2_cropped_exceeds_threshold():
    r = _parse("J_dudect_run2.txt")
    assert r["exp1"]["t_crop_p50"] is not None
    assert abs(r["exp1"]["t_crop_p50"]) > 4.5


def test_exp1_run1_uncropped_ok():
    r = _parse("J_dudect_run1.txt")
    assert r["exp1"]["t_uncropped"] is not None
    assert abs(r["exp1"]["t_uncropped"]) < 4.5


def test_exp1_run2_uncropped_ok():
    r = _parse("J_dudect_run2.txt")
    assert r["exp1"]["t_uncropped"] is not None
    assert abs(r["exp1"]["t_uncropped"]) < 4.5


def test_positive_control_detects():
    r1 = _parse("J_dudect_run1.txt")
    r2 = _parse("J_dudect_run2.txt")
    assert r1["exp2"]["t_uncropped"] is not None
    assert r2["exp2"]["t_uncropped"] is not None
    assert r1["exp2"]["t_uncropped"] > 100
    assert r2["exp2"]["t_uncropped"] > 100


def test_exp0_vs_exp1_contrast():
    r = _parse("J_dudect_run1.txt")
    assert abs(r["exp0"]["t_uncropped"]) < 4.5
    assert r["exp1"]["t_crop_p50"] is not None
    assert abs(r["exp1"]["t_crop_p50"]) > 4.5

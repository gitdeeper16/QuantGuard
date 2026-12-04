"""Study F: 0-RTT replay (Part II)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
F_RAW = ROOT / "measurements" / "Study_F_Replay" / "raw"


def _parse(fname):
    """Parse F_replay_*.txt into dict of {config: {field: value}}.

    Format (3 lines per config, order matters):
        stateless tickets, anti-replay ON (default)
        group=X25519... original_accepted=1 replays_accepted=0/10 first_flight=1553B
        stateless tickets, SSL_OP_NO_ANTI_REPLAY
        group=X25519... original_accepted=1 replays_accepted=10/10 first_flight=1729B
        stateful tickets (server cache), anti-replay ON
        group=X25519... original_accepted=1 replays_accepted=0/10 first_flight=1553B
    """
    text = (F_RAW / fname).read_text()
    result = {}
    current = None
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        # Detect config header line
        if "anti-replay ON (default)" in line:
            current = "anti_replay_on"
            result.setdefault(current, {})
        elif "SSL_OP_NO_ANTI_REPLAY" in line:
            current = "anti_replay_off"
            result.setdefault(current, {})
        elif "stateful tickets" in line:
            current = "stateful"
            result.setdefault(current, {})
        # Parse data line
        if current and "replays_accepted=" in line:
            m = re.search(r"replays_accepted=(\d+)/10", line)
            if m:
                result[current]["replays_accepted"] = int(m.group(1))
            m2 = re.search(r"first_flight=(\d+)B", line)
            if m2:
                result[current]["first_flight"] = int(m2.group(1))
    return result


def test_hybrid_anti_replay_on():
    r = _parse("F_replay_hyb.txt")
    assert r["anti_replay_on"]["replays_accepted"] == 0


def test_hybrid_anti_replay_off():
    r = _parse("F_replay_hyb.txt")
    assert r["anti_replay_off"]["replays_accepted"] == 10


def test_hybrid_stateful():
    r = _parse("F_replay_hyb.txt")
    assert r["stateful"]["replays_accepted"] == 0


def test_x25519_anti_replay_on():
    r = _parse("F_replay_x.txt")
    assert r["anti_replay_on"]["replays_accepted"] == 0


def test_x25519_anti_replay_off():
    r = _parse("F_replay_x.txt")
    assert r["anti_replay_off"]["replays_accepted"] == 10


def test_first_flight_sizes():
    r_hyb = _parse("F_replay_hyb.txt")
    r_x = _parse("F_replay_x.txt")
    assert r_hyb["anti_replay_on"]["first_flight"] == 1553
    assert r_hyb["anti_replay_off"]["first_flight"] == 1729
    assert r_x["anti_replay_on"]["first_flight"] == 377
    assert r_x["anti_replay_off"]["first_flight"] == 553

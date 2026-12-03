#!/usr/bin/env python3
"""
Capacity planning from measured deltas.
Paper v0.1.0, §7.2.
"""
import numpy as np

# === Measured deltas (paper §5.4) ===
HYBRID_DELTA_US = 72  # median per handshake
SERVER_SHARE_US = 44
CLIENT_SHARE_US = 29

# === Scenario: N requests per second ===
SCENARIOS = [
    {"name": "Small", "rps": 1_000},
    {"name": "Medium", "rps": 10_000},
    {"name": "Large", "rps": 100_000},
]


def compute_capacity(rps):
    """Return total CPU cost per second for hybrid vs X25519."""
    cpu_sec = rps * HYBRID_DELTA_US / 1e6
    return cpu_sec


def main():
    print("=== Capacity Planning (paper §7.2) ===")
    print(f"Hybrid delta: {HYBRID_DELTA_US} µs/handshake")
    print(f"  Server: {SERVER_SHARE_US} µs, Client: {CLIENT_SHARE_US} µs")
    print()
    print(f"{'Scenario':<10} {'RPS':>10} {'CPU/sec':>12} {'CPU/hour':>12}")
    print("-" * 48)
    for s in SCENARIOS:
        cpu_sec = compute_capacity(s["rps"])
        print(f"{s['name']:<10} {s['rps']:>10,} {cpu_sec:>10.2f} s {cpu_sec * 3600:>10.1f} s")


if __name__ == "__main__":
    main()

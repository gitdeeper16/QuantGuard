#!/usr/bin/env python3
"""Capacity planning from measured deltas."""
import argparse


HYBRID_DELTA_US = 72
SERVER_SHARE_US = 44
CLIENT_SHARE_US = 29


def main():
    parser = argparse.ArgumentParser(description="QuantGuard capacity planning")
    parser.add_argument("--rps", type=int, nargs="+", default=[1000, 10000, 100000])
    args = parser.parse_args()

    print(f"Hybrid delta: {HYBRID_DELTA_US} µs/handshake")
    print(f"  Server: {SERVER_SHARE_US} µs, Client: {CLIENT_SHARE_US} µs")
    print()
    print(f"{'RPS':>10} {'CPU/sec':>12} {'CPU/hour':>12}")
    print("-" * 36)
    for rps in args.rps:
        cpu_sec = rps * HYBRID_DELTA_US / 1e6
        print(f"{rps:>10,} {cpu_sec:>10.2f} s {cpu_sec * 3600:>10.1f} s")


if __name__ == "__main__":
    main()

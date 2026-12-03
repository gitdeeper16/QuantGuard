#!/usr/bin/env python3
"""Study D — Analytical wire-size + TCP-flight model."""
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="QuantGuard Study D model")
    parser.add_argument("--output", type=Path, default=Path("model.json"))
    args = parser.parse_args()

    # Minimal model (full version in analysis/model_study_d.py)
    model = {
        "auth": {
            "ML-DSA-65|2": {"cert": 5510, "S": 15721, "r10": 2, "r3": 3},
            "ECDSA|1": {"cert": 386, "S": 1845, "r10": 1, "r3": 1},
        },
        "tcp_initial_window_b": 14500,
    }

    with open(args.output, "w") as f:
        json.dump(model, f, indent=2)

    print(f"✅ Wrote {args.output}")


if __name__ == "__main__":
    main()

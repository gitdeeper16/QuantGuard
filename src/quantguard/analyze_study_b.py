#!/usr/bin/env python3
"""
Study B — Full TLS 1.3 handshake CPU analysis.

Usage:
    quantguard-analyze --input-dir measurements/Study_B_Handshake_CPU/raw \
                       --output results.json
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy import stats


def main():
    parser = argparse.ArgumentParser(description="QuantGuard Study B analysis")
    parser.add_argument("--input-dir", type=Path, required=True,
                        help="Directory containing {group}_r{round}.csv files")
    parser.add_argument("--output", type=Path, default=Path("results.json"),
                        help="Output JSON file")
    parser.add_argument("--bootstrap", type=int, default=4000,
                        help="Bootstrap resamples (default: 4000)")
    parser.add_argument("--seed", type=int, default=20261203,
                        help="Random seed (default: 20261203)")
    args = parser.parse_args()

    rng = np.random.default_rng(args.seed)
    G = ["X25519", "mlkem768", "X25519MLKEM768"]
    data = {}

    for g in G:
        arrs = []
        for r in (1, 2, 3):
            f = args.input_dir / f"{g}_r{r}.csv"
            if not f.exists():
                print(f"❌ Missing: {f}", file=sys.stderr)
                sys.exit(1)
            arrs.append(np.loadtxt(f, delimiter=","))
        data[g] = arrs

    R = {}
    for g in G:
        allv = np.vstack(data[g])
        d = {}
        for k, name in enumerate(["client", "server", "wall"]):
            x = allv[:, k]
            d[name] = dict(
                mean=float(x.mean()),
                median=float(np.median(x)),
                p5=float(np.percentile(x, 5)),
                p95=float(np.percentile(x, 95)),
                p99=float(np.percentile(x, 99)),
                rounds=[float(np.median(a[:, k])) for a in data[g]],
            )
        tot = allv[:, 0] + allv[:, 1]
        d["total"] = dict(
            mean=float(tot.mean()),
            median=float(np.median(tot)),
            p5=float(np.percentile(tot, 5)),
            p95=float(np.percentile(tot, 95)),
            p99=float(np.percentile(tot, 99)),
            rounds=[float(np.median(a[:, 0] + a[:, 1])) for a in data[g]],
        )
        d["n"] = len(allv)
        R[g] = d

    def boot_med_diff(a, b, B):
        out = np.empty(B)
        for i in range(B):
            out[i] = np.median(rng.choice(a, len(a))) - np.median(rng.choice(b, len(b)))
        return (
            float(np.median(a) - np.median(b)),
            float(np.percentile(out, 2.5)),
            float(np.percentile(out, 97.5)),
        )

    cmp = {}
    for name, idx in [("client", 0), ("server", 1), ("total", None)]:
        for g2 in ["mlkem768", "X25519MLKEM768"]:
            def col(g):
                A = np.vstack(data[g])
                return A[:, 0] + A[:, 1] if idx is None else A[:, idx]

            a, b = col(g2), col("X25519")
            m, lo, hi = boot_med_diff(a, b, args.bootstrap)
            u = stats.mannwhitneyu(a, b, alternative="two-sided")
            cl = float(u.statistic / (len(a) * len(b)))
            cmp[f"{g2}_vs_X25519_{name}"] = dict(
                med_diff=m, lo=lo, hi=hi, p=float(u.pvalue), cles=cl
            )

    R["cmp"] = cmp

    with open(args.output, "w") as f:
        json.dump(R, f, indent=1)

    print(f"✅ Wrote {args.output}")
    for g in G:
        print(f"{g}: total median = {R[g]['total']['median']:.2f} µs")
    for k, v in cmp.items():
        print(f"{k}: med_diff = {v['med_diff']:.2f} µs, "
              f"95% CI = [{v['lo']:.2f}, {v['hi']:.2f}], CLES = {v['cles']:.3f}")


if __name__ == "__main__":
    main()

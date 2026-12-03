#!/usr/bin/env python3
"""
Percentile bootstrap for Study B (paper §5.4).
- 4,000 resamples
- Seed: 20261203
- Reports median difference + 95% CI
"""
import sys
import numpy as np

SEED = 20261203
N_RESAMPLES = 4000
CI = 95


def bootstrap_median_diff(a, b, seed=SEED, n=N_RESAMPLES):
    rng = np.random.default_rng(seed)
    a = np.asarray(a)
    b = np.asarray(b)
    diffs = np.empty(n)
    for i in range(n):
        sa = rng.choice(a, size=len(a), replace=True)
        sb = rng.choice(b, size=len(b), replace=True)
        diffs[i] = np.median(sa) - np.median(sb)
    lo = np.percentile(diffs, (100 - CI) / 2)
    hi = np.percentile(diffs, 100 - (100 - CI) / 2)
    return np.median(diffs), lo, hi


def main():
    if len(sys.argv) < 3:
        print("Usage: bootstrap.py <file_a> <file_b>")
        print("  files contain one numeric value per line")
        sys.exit(1)
    a = np.loadtxt(sys.argv[1])
    b = np.loadtxt(sys.argv[2])
    med, lo, hi = bootstrap_median_diff(a, b)
    print(f"median diff: {med:.2f} µs")
    print(f"95% CI:      [{lo:.2f}, {hi:.2f}] µs")
    print(f"seed:        {SEED}")
    print(f"resamples:   {N_RESAMPLES}")


if __name__ == "__main__":
    main()

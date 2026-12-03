#!/usr/bin/env python3
"""Mosca margin analysis (Figure 4)."""
import argparse
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt


CLASSES = {
    1: {"name": "Session tokens", "X": 0.2, "Y": 2},
    2: {"name": "Public web", "X": 2, "Y": 3.5},
    3: {"name": "Corporate IP", "X": 12, "Y": 4},
    4: {"name": "Health records", "X": 30, "Y": 5},
    5: {"name": "Archived state", "X": 50, "Y": 8},
}

Z_VALUES = [10, 15, 20]


def mosca_margin(X, Y, Z):
    return X + Y - Z


def main():
    parser = argparse.ArgumentParser(description="QuantGuard Mosca margin")
    parser.add_argument("--output", type=Path, default=Path("figure4_mosca_margin.png"))
    args = parser.parse_args()

    fig, axes = plt.subplots(1, 3, figsize=(15, 5), sharey=True)
    for ax, Z in zip(axes, Z_VALUES):
        Y = np.linspace(0, 15, 200)
        X = np.linspace(0, 55, 200)
        Y_grid, X_grid = np.meshgrid(Y, X)
        M = mosca_margin(X_grid, Y_grid, Z)
        contour = ax.contourf(Y_grid, X_grid, M, levels=9, cmap="RdBu_r")
        ax.contour(Y_grid, X_grid, M, levels=[0], colors="k", linewidths=2)
        for k, c in CLASSES.items():
            ax.plot(c["Y"], c["X"], "o", color="navy", markersize=8)
            ax.annotate(str(k), (c["Y"], c["X"]), xytext=(5, 5),
                        textcoords="offset points", fontsize=10)
        ax.set_title(f"Z = {Z} years")
        ax.set_xlabel("Y: migration time (years)")
        if ax is axes[0]:
            ax.set_ylabel("X: confidentiality lifetime (years)")
    plt.colorbar(contour, ax=axes, label="Mosca margin M = X + Y − Z (years)")
    plt.suptitle("Figure 4 — Mosca margin")
    plt.tight_layout()
    plt.savefig(args.output, dpi=150)
    print(f"✅ Wrote {args.output}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Figure 6 — Handshake CPU distribution (paper §5.4)."""
import matplotlib.pyplot as plt
import numpy as np

# [M] medians from Table 4
groups = ["X25519", "ML-KEM-768", "X25519MLKEM768"]
client = [396, 340, 425]
server = [202, 136, 246]
total = [598, 477, 670]

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

for ax, vals, title in zip(
    axes,
    [client, server, total],
    ["Client", "Server", "Client + Server"],
):
    bars = ax.bar(groups, vals, color=["gray", "blue", "purple"])
    ax.set_title(title)
    ax.set_ylabel("µs")
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width() / 2, v, str(v),
                ha="center", va="bottom")

plt.suptitle("Figure 6 — Handshake CPU (paper §5.4)")
plt.tight_layout()
plt.savefig("analysis/plots/figure6_handshake_cpu.png", dpi=150)
print("✅ Figure 6 saved")

#!/usr/bin/env python3
"""Figure 5 — ML-KEM primitive cost (paper §5.3)."""
import matplotlib.pyplot as plt
import numpy as np

# [M] means of two runs
MLKEM512 = [5.8, 6.8, 6.8]
MLKEM768 = [8.1, 9.1, 11.7]
MLKEM1024 = [11.7, 11.9, 13.6]
X25519 = 30.8

labels = ["keygen", "encaps", "decaps"]
x = np.arange(len(labels))
width = 0.25

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(x - width, MLKEM512, width, label="ML-KEM-512", color="navy")
ax.bar(x, MLKEM768, width, label="ML-KEM-768", color="orange")
ax.bar(x + width, MLKEM1024, width, label="ML-KEM-1024", color="teal")
ax.axhline(X25519, color="red", linestyle="--", label=f"X25519 derive ({X25519} µs)")

ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylabel("µs per operation")
ax.set_title("Figure 5 — ML-KEM primitive cost (paper §5.3)")
ax.legend()
plt.tight_layout()
plt.savefig("analysis/plots/figure5_mlkem_primitives.png", dpi=150)
print("✅ Figure 5 saved")

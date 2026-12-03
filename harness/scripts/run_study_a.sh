#!/data/data/com.termux/files/usr/bin/bash
# Study A — ML-KEM primitive costs (paper §5.3)
# Requires: liboqs speed_kem binary

set -e
OUT=../measurements/Study_A_Primitives/raw
mkdir -p "$OUT"

echo "=== Study A: ML-KEM primitives ==="
for kem in ML-KEM-512 ML-KEM-768 ML-KEM-1024; do
    echo "Running $kem..."
    speed_kem --algs "$kem" > "$OUT/${kem}_run1.txt" 2>&1 || true
    speed_kem --algs "$kem" > "$OUT/${kem}_run2.txt" 2>&1 || true
done

echo "=== X25519 baseline ==="
openssl speed -seconds 3 x25519 > "$OUT/x25519_speed.txt" 2>&1 || true

echo "✅ Study A done → $OUT"

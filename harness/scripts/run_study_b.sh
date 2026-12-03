#!/data/data/com.termux/files/usr/bin/bash
# Study B — 30,000 handshakes per group (paper §5.4)
set -e
OUT=../measurements/Study_B_Handshake_CPU/raw
mkdir -p "$OUT"
BIN=./tls13_handshake_bench

if [ ! -x "$BIN" ]; then
    echo "Building harness..."
    make -C .. || exit 1
fi

for round in 1 2 3; do
    for group in X25519 mlkem768 X25519MLKEM768; do
        echo "Round $round — $group"
        "$BIN" --group "$group" --iters 10000 --warmup 200 \
            > "$OUT/${group}_round${round}.txt" 2>&1
    done
done

echo "✅ Study B done → $OUT"

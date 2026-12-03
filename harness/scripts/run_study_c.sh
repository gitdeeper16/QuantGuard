#!/data/data/com.termux/files/usr/bin/bash
# Study C — Negotiation scenarios (paper §5.4)
set -e
OUT=../measurements/Study_C_Negotiation
mkdir -p "$OUT"/Scenario_A_single_group
mkdir -p "$OUT"/Scenario_B_HRR
mkdir -p "$OUT"/Scenario_C_asymmetric

BIN=./tls13_handshake_bench
if [ ! -x "$BIN" ]; then
    make -C .. || exit 1
fi

echo "Scenario A — hybrid both sides"
"$BIN" --group X25519MLKEM768 --iters 3000 --warmup 200 \
    > "$OUT/Scenario_A_single_group/result.txt" 2>&1

echo "Scenario B — hybrid vs X25519 (HRR expected)"
"$BIN" --group X25519MLKEM768 --iters 3000 --warmup 200 \
    > "$OUT/Scenario_B_HRR/result.txt" 2>&1

echo "Scenario C — hybrid or X25519"
"$BIN" --group X25519 --iters 3000 --warmup 200 \
    > "$OUT/Scenario_C_asymmetric/result.txt" 2>&1

echo "✅ Study C done → $OUT"

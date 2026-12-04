"""Expected values from Part II measurement artifacts (out/p2.json + tls/res2/*.txt)."""

# ═══ Study E: Resumption + 0-RTT ═══
# Source: tls/res2/E_*.txt (median of 3000 handshakes, 3 runs)
STUDY_E = {
    "X25519": {
        "full":   {"cli_med": 429.70, "srv_med": 218.89, "tot_med": 650.07,
                   "cli_p5": 324.18, "cli_p95": 733.77,
                   "srv_p5": 165.60, "srv_p95": 368.18,
                   "bytes_c2s": 287, "bytes_s2c": 843, "flights": 4},
        "resume": {"cli_med": 186.71, "srv_med": 186.21, "tot_med": 386.52,
                   "cli_p5": 141.10, "cli_p95": 307.00,
                   "srv_p5": 140.55, "srv_p95": 310.42,
                   "bytes_c2s": 382, "bytes_s2c": 328, "flights": 4},
        "zrtt":   {"cli_med": 202.06, "srv_med": 202.13, "tot_med": 419.18,
                   "cli_p5": 151.91, "cli_p95": 336.89,
                   "srv_p5": 152.85, "srv_p95": 331.92,
                   "bytes_c2s": 477, "bytes_s2c": 332, "flights": 4},
    },
    "X25519MLKEM768": {
        "full":   {"cli_med": 525.85, "srv_med": 292.91, "tot_med": 846.83,
                   "cli_p5": 412.22, "cli_p95": 752.77,
                   "srv_p5": 225.05, "srv_p95": 420.92,
                   "bytes_c2s": 1463, "bytes_s2c": 1933, "flights": 4},
        "resume": {"cli_med": 266.75, "srv_med": 261.02, "tot_med": 547.23,
                   "cli_p5": 206.21, "cli_p95": 383.71,
                   "srv_p5": 202.24, "srv_p95": 360.85,
                   "bytes_c2s": 1558, "bytes_s2c": 1416, "flights": 4},
        "zrtt":   {"cli_med": 284.76, "srv_med": 279.65, "tot_med": 586.37,
                   "cli_p5": 219.38, "cli_p95": 401.26,
                   "srv_p5": 216.25, "srv_p95": 397.29,
                   "bytes_c2s": 1653, "bytes_s2c": 1420, "flights": 4},
    },
}

# Expected hybrid delta (full handshake, from p2.json E_delta)
# per_run = [176.75, 175.99, 195.99], CI = [[170.63, 182.83], [170.90, 180.44], [190.42, 201.58]]
STUDY_E_DELTA = {
    "full":   {"per_run": [176.75, 175.99, 195.99], "srv_delta": [74.02, 80.26, 86.94]},
    "resume": {"per_run": [160.72, 160.71, 177.51], "srv_delta": [74.82, 79.28, 86.46]},
    "zrtt":   {"per_run": [168.10, 167.19, 182.51], "srv_delta": [77.51, 83.04, 90.25]},
}

# ═══ Study F: Replay ═══
# Source: tls/res2/F_replay_*.txt
STUDY_F = {
    "hybrid": {
        "anti_replay_on":   {"replays_accepted": 0, "first_flight": 1553},
        "anti_replay_off":  {"replays_accepted": 10, "first_flight": 1729},
        "stateful":         {"replays_accepted": 0, "first_flight": 1553},
    },
    "x25519": {
        "anti_replay_on":   {"replays_accepted": 0, "first_flight": 377},
        "anti_replay_off":  {"replays_accepted": 10, "first_flight": 553},
        "stateful":         {"replays_accepted": 0, "first_flight": 377},
    },
}

# ═══ Study J: Side-channel (dudect) ═══
# Source: tls/res2/J_dudect_run*.txt
STUDY_J = {
    "exp0_valid":     {"run1_t_uncropped": 0.52, "run2_t_uncropped": -0.06},
    "exp1_invalid":   {"run1_t_crop_p50": -10.45, "run2_t_crop_p50": -4.69,
                       "run1_t_uncropped": 2.09, "run2_t_uncropped": -0.72},
    "exp2_positive":  {"run1_t_uncropped": 179.89, "run2_t_uncropped": 169.62},
}

# ═══ QUIC ═══
QUIC = {
    "hdr": 28,
    "cap1": 1152,
    "g_X25519":        {"ch": 198,  "dgrams": 1, "sent": 1200, "budget": 3600},
    "g_X25519MLKEM":   {"ch": 1374, "dgrams": 2, "sent": 2400, "budget": 7200},
    "rounds": [
        {"cfg": "ECDSA|1",       "S_tcp": 1845,  "S_quic": 1840,  "tcp_rounds": 1, "q_rounds_hyb": 1},
        {"cfg": "ECDSA|2",       "S_tcp": 2236,  "S_quic": 2231,  "tcp_rounds": 1, "q_rounds_hyb": 1},
        {"cfg": "ML-DSA-44|1",   "S_tcp": 7788,  "S_quic": 8018,  "tcp_rounds": 1, "q_rounds_hyb": 2},
        {"cfg": "ML-DSA-44|2",   "S_tcp": 11774, "S_quic": 12192, "tcp_rounds": 1, "q_rounds_hyb": 2},
        {"cfg": "ML-DSA-65|1",   "S_tcp": 10206, "S_quic": 10577, "tcp_rounds": 1, "q_rounds_hyb": 2},
        {"cfg": "ML-DSA-65|2",   "S_tcp": 15721, "S_quic": 16327, "tcp_rounds": 2, "q_rounds_hyb": 2},
        {"cfg": "ML-DSA-87|1",   "S_tcp": 13482, "S_quic": 13994, "tcp_rounds": 1, "q_rounds_hyb": 2},
        {"cfg": "ML-DSA-87|2",   "S_tcp": 20955, "S_quic": 21749, "tcp_rounds": 2, "q_rounds_hyb": 2},
    ],
}

# ═══ TTFB (ms) ═══
TTFB = {
    "Terrestrial WAN":     {"ECDSA|1_tcp_full": 150, "ECDSA|1_quic_full": 100,
                            "ML-DSA-65|2_tcp_full": 200, "ML-DSA-65|2_quic_full": 150},
    "LEO (illustrative)":  {"ECDSA|1_tcp_full": 120, "ECDSA|1_quic_full": 80,
                            "ML-DSA-65|2_tcp_full": 160, "ML-DSA-65|2_quic_full": 120},
    "MEO (illustrative)":  {"ECDSA|1_tcp_full": 450, "ECDSA|1_quic_full": 300,
                            "ML-DSA-65|2_tcp_full": 600, "ML-DSA-65|2_quic_full": 450},
    "GEO (illustrative)":  {"ECDSA|1_tcp_full": 1800, "ECDSA|1_quic_full": 1200,
                            "ML-DSA-65|2_tcp_full": 2400, "ML-DSA-65|2_quic_full": 1800},
}

# ═══ Orbit ═══
ORBIT = {
    "LEO 550 km":   {"alt": 550,   "rtt_ms": 7.34},
    "MEO 8,062 km": {"alt": 8062,  "rtt_ms": 107.57},
    "GEO 35,786 km":{"alt": 35786, "rtt_ms": 477.48},
}

# ═══ LoRa ═══
LORA = {
    "up_1459":  {"DR0": {"frames": 29, "airtime_s": 80.36},  "DR2": {"frames": 29, "airtime_s": 20.09},
                 "DR3": {"frames": 13, "airtime_s": 8.64},   "DR5": {"frames": 7,  "airtime_s": 2.44}},
    "down_1845":{"DR0": {"frames": 37, "airtime_s": 102.05}, "DR2": {"frames": 37, "airtime_s": 25.51},
                 "DR3": {"frames": 17, "airtime_s": 11.02},  "DR5": {"frames": 9,  "airtime_s": 3.09}},
    "down_16000":{"DR0":{"frames": 309, "airtime_s": 862.04},"DR2": {"frames": 309, "airtime_s": 215.51},
                  "DR3":{"frames": 137, "airtime_s": 92.59}, "DR5": {"frames": 71, "airtime_s": 26.13}},
}

# ═══ NB-IoT ═══
NB = {"ul_tb": 12, "dl_tb_1845": 22, "dl_tb_15721": 185,
      "ul_ms": 46.69, "dl_ms_1845": 65.11, "dl_ms_15721": 554.78}

# ═══ Capacity ═══
CAP = {
    "X25519|full":         {"srv_us": [218.89, 223.28, 223.61], "cores": [21.89, 22.33, 22.36]},
    "X25519MLKEM768|full": {"srv_us": [292.91, 303.53, 310.55], "cores": [29.29, 30.35, 31.05]},
}

# ═══ MCU ═══
MCU = {"masked_cycles": 3100000, "unmasked_cycles": 885714.29,
       "ms_at_168_masked": 18.45, "ms_at_168_unmasked": 5.27}

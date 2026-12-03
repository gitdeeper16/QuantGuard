#!/usr/bin/env python3
"""
Wire-size analysis.
Paper v0.1.0, §5.5.
"""
# === Constants from FIPS 203 / 204 / RFC 7748 / RFC 6928 ===
MLKEM768_EK_B = 1184
MLKEM768_CT_B = 1088
X25519_PK_B = 32
MLDSA65_PK_B = 1952
MLDSA65_SIG_B = 3309
TCP_INITIAL_WINDOW_B = 14_500

# === Paper measurements ===
MEASURED_CLIENT_FLIGHT_B = 1379
MEASURED_SERVER_FLIGHT_B = 1845
MLDSA65_TWO_CERT_KB = 15.7


def main():
    print("=== Wire-Size Analysis (paper §5.5) ===")
    print()
    print("Hybrid share sizes [C]:")
    print(f"  Client share: {MLKEM768_EK_B} + {X25519_PK_B} = {MLKEM768_EK_B + X25519_PK_B} B")
    print(f"  Server share: {MLKEM768_CT_B} + {X25519_PK_B} = {MLKEM768_CT_B + X25519_PK_B} B")
    print()
    print("Measured flights [M]:")
    print(f"  Client: {MEASURED_CLIENT_FLIGHT_B} B")
    print(f"  Server: {MEASURED_SERVER_FLIGHT_B} B")
    print()
    print("ML-DSA-65 two-cert chain [A]:")
    print(f"  Computed: {MLDSA65_TWO_CERT_KB} kB")
    print(f"  TCP initial window: {TCP_INITIAL_WINDOW_B / 1000} kB")
    print(f"  Exceeds window: {MLDSA65_TWO_CERT_KB > TCP_INITIAL_WINDOW_B / 1000}")


if __name__ == "__main__":
    main()

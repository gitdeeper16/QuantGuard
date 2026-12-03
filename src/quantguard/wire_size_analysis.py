#!/usr/bin/env python3
"""Wire-size analysis (Section 5.5)."""
import argparse


MLKEM768_EK_B = 1184
MLKEM768_CT_B = 1088
X25519_PK_B = 32
TCP_INITIAL_WINDOW_B = 14500
MLDSA65_TWO_CERT_KB = 15.7


def main():
    parser = argparse.ArgumentParser(description="QuantGuard wire-size analysis")
    parser.parse_args()

    print("=== Wire-Size Analysis ===")
    print(f"Client share: {MLKEM768_EK_B} + {X25519_PK_B} = {MLKEM768_EK_B + X25519_PK_B} B")
    print(f"Server share: {MLKEM768_CT_B} + {X25519_PK_B} = {MLKEM768_CT_B + X25519_PK_B} B")
    print(f"ML-DSA-65 2-cert: {MLDSA65_TWO_CERT_KB} kB")
    print(f"TCP initial window: {TCP_INITIAL_WINDOW_B / 1000} kB")
    print(f"Exceeds: {MLDSA65_TWO_CERT_KB > TCP_INITIAL_WINDOW_B / 1000}")


if __name__ == "__main__":
    main()

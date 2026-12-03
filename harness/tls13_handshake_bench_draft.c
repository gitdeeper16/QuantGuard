/*
 * QuantGuard — TLS 1.3 handshake benchmark harness
 * Paper v0.1.0, Section 5.2 (Table 3), Appendix A
 *
 * Description:
 *   Creates a TLS 1.3 client and server in one process, joins them
 *   with memory BIOs, and drives SSL_do_handshake alternately.
 *   Thread-CPU clock is read around every call. Network, sockets,
 *   and kernel are excluded.
 *
 * Build:
 *   make
 *
 * Run:
 *   ./tls13_handshake_bench --group X25519MLKEM768 --iters 30000
 *
 * Requirements:
 *   OpenSSL 3.0.13 + oqs-provider (commit bad5f86)
 *   liboqs 0.18.0-dev (commit 43f2367)
 *
 * Evidentiary label: [M] (measured)
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <openssl/ssl.h>
#include <openssl/err.h>
#include <openssl/bio.h>
#include <openssl/evp.h>
#include <openssl/x509.h>
#include <openssl/pem.h>

/* === Default configuration (paper Table 3) === */
#define DEFAULT_GROUP   "X25519MLKEM768"
#define DEFAULT_ITERS   30000
#define DEFAULT_WARMUP  200

/* === Utility: thread CPU time (microseconds) === */
static double cpu_time_us(void) {
    struct timespec ts;
    clock_gettime(CLOCK_THREAD_CPUTIME_ID, &ts);
    return ts.tv_sec * 1e6 + ts.tv_nsec / 1e3;
}

/* === Utility: self-signed ECDSA P-256 cert (386 B DER) === */
static int generate_self_signed_cert(SSL_CTX *ctx) {
    EVP_PKEY *pkey = NULL;
    X509 *x509 = NULL;
    X509_NAME *name = NULL;
    int ret = -1;

    pkey = EVP_EC_gen("P-256");
    if (!pkey) goto done;

    x509 = X509_new();
    if (!x509) goto done;

    X509_set_version(x509, 2);
    ASN1_INTEGER_set(X509_get_serialNumber(x509), 1);
    X509_gmtime_adj(X509_get_notBefore(x509), 0);
    X509_gmtime_adj(X509_get_notAfter(x509), 31536000L);
    X509_set_pubkey(x509, pkey);

    name = X509_get_subject_name(x509);
    X509_NAME_add_entry_by_txt(name, "CN", MBSTRING_ASC,
                               (const unsigned char *)"quantguard.local", -1, -1, 0);
    X509_set_issuer_name(x509, name);

    if (!X509_sign(x509, pkey, EVP_sha256())) goto done;

    if (SSL_CTX_use_certificate(ctx, x509) != 1) goto done;
    if (SSL_CTX_use_PrivateKey(ctx, pkey) != 1) goto done;

    ret = 0;
done:
    X509_free(x509);
    EVP_PKEY_free(pkey);
    return ret;
}

/* === Print usage === */
static void usage(const char *prog) {
    fprintf(stderr,
        "Usage: %s [--group GROUP] [--iters N] [--warmup N]\n"
        "  GROUP:  X25519 | mlkem768 | X25519MLKEM768  (default: %s)\n"
        "  N:      number of handshakes (default: %d)\n"
        "  WARMUP: warm-up handshakes discarded (default: %d)\n",
        prog, DEFAULT_GROUP, DEFAULT_ITERS, DEFAULT_WARMUP);
}

int main(int argc, char **argv) {
    const char *group = DEFAULT_GROUP;
    int iters = DEFAULT_ITERS;
    int warmup = DEFAULT_WARMUP;

    /* === Parse args === */
    for (int i = 1; i < argc; i++) {
        if (!strcmp(argv[i], "--group") && i + 1 < argc) {
            group = argv[++i];
        } else if (!strcmp(argv[i], "--iters") && i + 1 < argc) {
            iters = atoi(argv[++i]);
        } else if (!strcmp(argv[i], "--warmup") && i + 1 < argc) {
            warmup = atoi(argv[++i]);
        } else if (!strcmp(argv[i], "--help") || !strcmp(argv[i], "-h")) {
            usage(argv[0]);
            return 0;
        } else {
            usage(argv[0]);
            return 1;
        }
    }

    printf("=== QuantGuard TLS 1.3 Handshake Benchmark ===\n");
    printf("Group:   %s\n", group);
    printf("Iters:   %d\n", iters);
    printf("Warmup:  %d\n", warmup);
    printf("Version: %s\n", OpenSSL_version(OPENSSL_VERSION));
    printf("=============================================\n");

    /* === Initialize OpenSSL === */
    SSL_library_init();
    SSL_load_error_strings();
    OpenSSL_add_all_algorithms();

    /* === Create client and server contexts === */
    SSL_CTX *cctx = SSL_CTX_new(TLS_client_method());
    SSL_CTX *sctx = SSL_CTX_new(TLS_server_method());
    if (!cctx || !sctx) {
        fprintf(stderr, "SSL_CTX_new failed\n");
        return 1;
    }

    /* TLS 1.3 only */
    SSL_CTX_set_min_proto_version(cctx, TLS1_3_VERSION);
    SSL_CTX_set_max_proto_version(cctx, TLS1_3_VERSION);
    SSL_CTX_set_min_proto_version(sctx, TLS1_3_VERSION);
    SSL_CTX_set_max_proto_version(sctx, TLS1_3_VERSION);

    /* Disable session tickets / resumption */
    SSL_CTX_set_options(cctx, SSL_OP_NO_TICKET);
    SSL_CTX_set_options(sctx, SSL_OP_NO_TICKET);
    SSL_CTX_set_session_cache_mode(cctx, SSL_SESS_CACHE_OFF);
    SSL_CTX_set_session_cache_mode(sctx, SSL_SESS_CACHE_OFF);

    /* Group selection */
    if (SSL_CTX_set1_groups_list(cctx, group) != 1) {
        fprintf(stderr, "Failed to set client group list: %s\n", group);
        ERR_print_errors_fp(stderr);
        return 1;
    }
    if (SSL_CTX_set1_groups_list(sctx, group) != 1) {
        fprintf(stderr, "Failed to set server group list: %s\n", group);
        ERR_print_errors_fp(stderr);
        return 1;
    }

    /* Self-signed cert for server */
    if (generate_self_signed_cert(sctx) != 0) {
        fprintf(stderr, "Failed to generate self-signed cert\n");
        ERR_print_errors_fp(stderr);
        return 1;
    }

    /* Disable client verification (paper Table 3) */
    SSL_CTX_set_verify(cctx, SSL_VERIFY_NONE, NULL);

    /* === Run === */
    double total_cpu_us = 0.0;
    int completed = 0;

    for (int i = 0; i < iters + warmup; i++) {
        SSL *client = SSL_new(cctx);
        SSL *server = SSL_new(sctx);
        if (!client || !server) break;

        BIO *cbio = BIO_new(BIO_s_mem());
        BIO *sbio = BIO_new(BIO_s_mem());
        SSL_set_bio(client, cbio, cbio);
        SSL_set_bio(server, sbio, sbio);
        SSL_set_connect_state(client);
        SSL_set_accept_state(server);

        int done = 0;
        int max_iters = 20;
        double cpu_start = cpu_time_us();

        while (!done && max_iters-- > 0) {
            int r1 = SSL_do_handshake(client);
            int r2 = SSL_do_handshake(server);
            if (r1 == 1 && r2 == 1) done = 1;
            if (r1 < 0 || r2 < 0) break;
        }

        double cpu_end = cpu_time_us();

        if (done && i >= warmup) {
            total_cpu_us += cpu_end - cpu_start;
            completed++;
        }

        SSL_free(client);
        SSL_free(server);
    }

    /* === Report === */
    printf("\nCompleted: %d / %d\n", completed, iters);
    if (completed > 0) {
        printf("Mean CPU per handshake: %.2f µs\n", total_cpu_us / completed);
        printf("Total CPU:              %.2f s\n", total_cpu_us / 1e6);
    }

    SSL_CTX_free(cctx);
    SSL_CTX_free(sctx);
    return 0;
}

from p2_base import REFS
import qg_refs, qg_base
keep=["fips203","fips204","ir8547","mosca","curve25519","rfc7748","rfc8446","rfc9000","rfc6928","rfc8879","rfc10024","hybriddesign","sikeridis","cloudflare","kyberslash","liboqs","efron","crockett","kyber","hoefler"]
for k in keep: REFS[k]=qg_base.REFS[k]
REFS["rfc10024"]=qg_base.REFS["rfc10024"]
N={
"partI":("Baladi, S. <i>QuantGuard: Securing Networks via Post-Quantum Hybrid Cryptography and Crypto-Agile Architectures</i>, Part I, v0.1.0. 2026. doi:10.5281/zenodo.24766430. All Part I measurements and models cited here are from this paper.","S"),
"rfc9001":("Thomson, M., Turner, S. <i>Using TLS to Secure QUIC</i>. RFC 9001, IETF, 2021.","R"),
"rfc9002":("Iyengar, J., Swett, I. <i>QUIC Loss Detection and Congestion Control</i>. RFC 9002, IETF, 2021. Section 7.2 text read in this session.","B"),
"rfc8470":("Thomson, M., Nottingham, M., Tiru, W. <i>Using Early Data in HTTP</i>. RFC 8470, IETF, 2018. Sections 3–5 read in this session.","B"),
"rfc8449":("Thomson, M. <i>Record Size Limit Extension for TLS</i>. RFC 8449, IETF, 2018.","R"),
"nawrocki":("Nawrocki, M., Fotouhi Tehrani, P., Hiesgen, R., Mücke, J., Schmidt, T. C., Wählisch, M. On the interplay between TLS certificates and QUIC performance. <i>ACM CoNEXT 2022</i>, Rome. arXiv:2211.02421.","B"),
"aviram":("Aviram, N., Gellert, K., Jager, T. Session resumption protocols and efficient forward security for TLS 1.3 0-RTT. <i>EUROCRYPT 2019</i> (extended: <i>Journal of Cryptology</i> 34, 2021).","R"),
"fischlin":("Fischlin, M., Günther, F. Replay attacks on zero round-trip time: the case of the TLS 1.3 handshake candidates. <i>IEEE European Symposium on Security and Privacy</i>, 2017.","R"),
"dudect":("Reparaz, O., Balasch, J., Verbauwhede, I. Dude, is my code constant time? <i>Design, Automation &amp; Test in Europe (DATE)</i>, 2017. IACR ePrint 2016/1123.","B"),
"botros":("Botros, L., Kannwischer, M. J., Schwabe, P. Memory-efficient high-speed implementation of Kyber on Cortex-M4. <i>AFRICACRYPT 2019</i>. IACR ePrint 2019/489. Abstract read in this session (no stack or cycle figures in the abstract).","B"),
"pqm4":("Kannwischer, M. J., Rijneveld, J., Schwabe, P., Stoffelen, K. pqm4: testing and benchmarking NIST PQC on ARM Cortex-M4. IACR ePrint 2019/844; project at github.com/mupq/pqm4.","R"),
"bos21":("Bos, J. W., Gourjon, M., Renes, J., Schneider, T., van Vredendaal, C. Masking Kyber: first- and higher-order implementations. <i>IACR TCHES</i> 2021 (ePrint 2021/483). Abstract read: first-order masked decapsulation 3.1 million cycles on Cortex-M4F, a factor 3.5 over the unprotected pqm4 code.","B"),
"pessl":("Pessl, P., Prokop, L. Fault attacks on CCA-secure lattice KEMs. <i>IACR TCHES</i> 2021 (ePrint 2021/064). Record located by search; content not re-read.","B"),
"primas":("Primas, R., Pessl, P., Mangard, S. Single-trace side-channel attacks on masked lattice-based encryption. <i>CHES 2017</i>, LNCS 10529 (ePrint 2017/594). Record located by search; content not re-read.","B"),
"wang17":("Wang, Y.-P. E., Lin, X., Adhikary, A., Grövlen, A., Sui, Y., Blankenship, Y., Bergman, J., Razaghi, H. S. A primer on 3GPP narrowband Internet of Things (NB-IoT). arXiv:1606.04171. Read in this session: Release 13 maximum transport block sizes 680 bit (downlink) and 1,000 bit (uplink Format 1); layer-1 peak rates 226.7 and 250 kbit/s.","B"),
"ttn":("The Things Network. LoRaWAN regional parameters, EU868: maximum payload by data rate (51, 51, 51, 115, 222, 222, 222, 222 B for DR0–DR7). thethingsnetwork.org/docs/lorawan/regional-parameters/eu868/, read in this session.","B"),
"semtech":("Semtech. <i>LoRa modem designer's guide</i> (AN1200.13) and SX1272/76 datasheet: time-on-air formula. Formula applied as recalled, not re-fetched.","R"),
"ses":("SES. Medium Earth orbit, ses.com/network-and-technology/meo (states MEO at about 8,000 km). The O3b mPOWER altitude 8,062 km and the Starlink shell altitude 550 km are used as recalled.","B"),
"espressif":("Espressif Systems. <i>ESP32 series datasheet</i> (dual-core Xtensa LX6, up to 240 MHz, 520 kB SRAM). Recalled, not re-fetched.","R"),
"openssl":("OpenSSL project. <i>SSL_CTX_set_options(3)</i> and <i>SSL_read_early_data(3)</i> manual pages, OpenSSL 3.0 (SSL_OP_NO_ANTI_REPLAY; stateless versus stateful tickets). Recalled; behaviour confirmed by Study F.","R"),
}
REFS.update(N)

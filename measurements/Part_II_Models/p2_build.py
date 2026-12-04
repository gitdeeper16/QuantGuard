import sys
sys.path.insert(0, "/home/claude/qg")
import p2_base as B
from p2_base import *
import p2_refs
import p2_c1 as c1, p2_c2 as c2, p2_c3 as c3
ORDER = ["1. Introduction", "2. Part I Inputs Used Here", "3. QUIC: Packetisation of the Hybrid Handshake", "4. Post-Quantum Chains over QUIC and TCP", "5. Resumption and 0-RTT",
         "6. Constrained and Long-Delay Networks", "7. High-Load Servers: 100,000 Handshakes per Second", "8. Side Channels: Four Axes and Their Mitigations", "9. Deployment Decisions",
         "10. Gaps That Need Later Network or Hardware Measurement", "11. Threats to Validity", "12. Conclusion", "References",
         "Appendix A — Reproducibility and Raw Statistics", "Appendix B — Reference Verification Status", "Appendix C — Reconciliation with the Supplied Planning Note", "Appendix D — Figure Provenance", "Appendix E — Open Items for the Author"]
def content():
    B.story.clear()
    c1.cover(); c1.toc(ORDER)
    c1.intro(); c1.recap(); c1.quic(); c2.auth(); c2.ttfb(); c2.constrained(); c2.capacity(); c3.sidechan(); c3.decision(); c3.gaps(); c3.validity(); c3.conclusion()
    c3.references(); c3.appA(); c3.appB(); c3.appC(); c3.appD(); c3.appE()
for n in (1, 2, 3, 4):
    B.reset_pass(1 if n == 1 else 2)
    content()
    d = make_doc(); d.build(B.story)
    print("pass", n, "pages", d.page, "refs", len(B.CN))
print("UNUSED", [k for k in B.REFS if k not in B.CN]); print(B.PAGES)

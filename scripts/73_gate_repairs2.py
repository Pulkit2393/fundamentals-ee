"""73 — Gate repairs for 71: my appended Ch2 problems collide with the
pre-existing P2.20 (Ch2 set already ran to .20); renumber mine to
P2.21/P2.22 in draft + AppC. RC2f gate string updated '-2.0000' -> '-2 V'
to track the rounding-enforced formatting (same value, new typography)."""
import pathlib

def rep(path, old, new):
    p = pathlib.Path(path); t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (path, old[:80], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8"); print("patched", path)

CH02 = "05_MANUSCRIPT_DRAFTS/CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md"
APPC = "05_MANUSCRIPT_DRAFTS/APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"
rep(CH02, "- **P2.20** Terminals at node A: 10 V reaches A through 4 Ω;",
    "- **P2.21** Terminals at node A: 10 V reaches A through 4 Ω;")
rep(CH02, "- **P2.21** T two-port (series 1 Ω, shunt 2 Ω, series 2 Ω)",
    "- **P2.22** T two-port (series 1 Ω, shunt 2 Ω, series 2 Ω)")
rep(APPC, "- **P2.20**: Vth = 5.56 V, Rth = 2.22 Ω, I_load = 0.769 A",
    "- **P2.21**: Vth = 5.56 V, Rth = 2.22 Ω, I_load = 0.769 A")
rep(APPC, "- **P2.21**: Zin = 2.50 Ω, gain = 0.400, V2 = 4.80 V, I1 = 4.80 A",
    "- **P2.22**: Zin = 2.50 Ω, gain = 0.400, V2 = 4.80 V, I1 = 4.80 A")
rep("scripts/39_release_candidate_gates.py",
    "'-2.0000' in seg_of('PA.13')", "'-2 V' in seg_of('PA.13')")
print("73 DONE")

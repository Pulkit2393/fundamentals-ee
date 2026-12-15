"""69 — Glyph repairs: minus-or-plus sign and superscript-T transpose are
missing from the PDF font stack (compiler warnings on the 66 build).
Replace with words/ASCII that render everywhere."""
import pathlib
ROOT = pathlib.Path("05_MANUSCRIPT_DRAFTS")
def rep(name, old, new):
    p = ROOT / name; t = p.read_text(encoding="utf-8")
    assert t.count(old) == 1, (name, old[:80], t.count(old))
    p.write_text(t.replace(old, new), encoding="utf-8"); print("patched", name)
rep("CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md",
    "load current `I2 = I_rated(cosφ ∓ j·sinφ)` (upper sign lagging)",
    "load current `I2 = I_rated(cosφ − j·sinφ)` lagging (`cosφ + j·sinφ` leading)")
rep("CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md",
    "so G loses the symmetry that passive reciprocal networks enjoy (`G = Gᵀ`).",
    "so G loses the symmetry that passive reciprocal networks enjoy (G equals its transpose).")
print("69 DONE")

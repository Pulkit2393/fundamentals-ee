#!/usr/bin/env python3
"""Pass-1 run-6 verified fixes (6 findings: QA 2 rounding, QB 1 uncertain,
QC 1 uncertain, QD 2).

Central recomputation before editing:
- 50*e^-1 = 18.39397206 -> 18.394 V (was 18.3939; 3-decimal form because
  gate 16 bans trailing-zero decimals inside worked blocks).
- Ex. 3.19: 10cos(1.5)=0.70737202; 3.3333*sin(1.5)=3.32495004 -> 3.325;
  exact-C2 bracket = 4.03235531 -> 4.0324; vC exact = 7.55425288 -> 7.5543 V
  (final answer unchanged; step 5 now chains unrounded values).
- Coupled coils, dotted-positive references, i2 entering undotted:
  v2 = M*di1/dt - L2*di2/dt = 0.15-0.4 = -0.25 (L2=0.4 H, M=0.15 H), not the
  printed passive-reference pair. References are now declared explicitly.
- TN-S: metallic PE loop lump 2.0 ohm -> Ifault approx 230/2.0 = 115 A;
  electrode branch in parallel, touch voltage = PE-portion drop. TT cases
  unchanged (RE=10: 19.3261 A / 191.3478 V; RE=100: 2.4755 A / 225.0489 V).
- CH10 Sec. 10.8.12 supports starter sizing only; dip scaling is Sec. 10.8.9
  (WE 10.7). CH08 polarity marks occur only in Sec. 8.8.5.
"""
import glob
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def one(pattern):
    hits = glob.glob(os.path.join(ROOT, "05_MANUSCRIPT_DRAFTS", pattern))
    assert len(hits) == 1, hits
    return hits[0]


def rep(path, old, new):
    text = open(path, encoding="utf-8").read()
    if not new:  # deletion edit: applied when old is absent
        if old in text:
            assert text.count(old) == 1, (path, old[:70])
            open(path, "w", encoding="utf-8").write(text.replace(old, new))
            print(f"edited {os.path.basename(path)}: {old[:64]!r}")
        else:
            print(f"skip (applied) {os.path.basename(path)}: {old[:64]!r}")
        return
    if new in text:  # new first: append-style edits contain old as prefix
        assert text.count(new) == 1, (path, new[:70])
        print(f"skip (applied) {os.path.basename(path)}: {old[:64]!r}")
    elif old in text:
        assert text.count(old) == 1, (path, old[:70])
        open(path, "w", encoding="utf-8").write(text.replace(old, new))
        print(f"edited {os.path.basename(path)}: {old[:64]!r}")
    else:
        raise AssertionError(f"anchor missing in {path}: {old[:90]!r}")


def rep_soft(path, old, new):
    """Convert old->new only if old is present (pre-cleanup for gate-16 forms)."""
    text = open(path, encoding="utf-8").read()
    if old in text:
        assert text.count(old) == 1, (path, old[:70])
        open(path, "w", encoding="utf-8").write(text.replace(old, new))
        print(f"soft-edited {os.path.basename(path)}: {old[:64]!r}")


CH00 = one("CH00*.md")
CH03 = one("CH03*.md")
CH07 = one("CH07*.md")
CH10 = one("CH10*.md")
CH12 = one("CH12*.md")
APPB = one("APP_B*.md")

# QA1/QA2 gate-16 forms: no trailing-zero decimals inside worked blocks.
rep_soft(CH00,
    "`50 e^-1 = 18.3940 V`",
    "`50 e^-1 = 18.394 V`")
rep_soft(CH03,
    "`e^(−0.5) = 0.6065`; bracket (exact C2 = 10/3) `10·cos(1.5) + 3.3333·sin(1.5) = 0.7074 + 3.3250 = 4.0324`; `vC = 10 − 0.60653 × 4.03236 = 7.5543 V`",
    "`e^(−0.5) = 0.6065`; bracket (exact C2 = 10/3) `10·cos(1.5) + 3.3333·sin(1.5) = 0.7074 + 3.325 = 4.0324`; `vC = 10 − 0.60653 × 4.03236 = 7.5543 V`")

# QA1: correct rounding of 50/e.
rep(CH00,
    "After one time constant, voltage is `50 e^-1 = 18.3939 V`.",
    "After one time constant, voltage is `50 e^-1 = 18.394 V`.")

# QA2: correct bracket components/sum; chain unrounded values to 7.5543 V.
rep(CH03,
    "`e^(−0.5) = 0.6065`; bracket `10·cos(1.5) + 3.3333·sin(1.5) = 0.7074 + 3.3251 = 4.0325`; `vC = 10 − 0.6065 × 4.0325 = 7.5543 V`",
    "`e^(−0.5) = 0.6065`; bracket (exact C2 = 10/3) `10·cos(1.5) + 3.3333·sin(1.5) = 0.7074 + 3.325 = 4.0324`; `vC = 10 − 0.60653 × 4.03236 = 7.5543 V`")

# QB: declare dotted-positive references and the one-reversed-current case.
rep(CH07,
    "For two coils sharing flux, terminal voltages carry self and mutual terms (dots mark terminals where currents enter producing aiding flux):",
    "For two coils sharing flux, state the references first: each `vi` is positive at the dotted terminal of coil i. With both currents entering dotted terminals (aiding), the terminal voltages are")
rep(CH07,
    "`v1 = L1·di1/dt ± M·di2/dt`,   `v2 = ±M·di1/dt + L2·di2/dt`",
    "`v1 = L1·di1/dt + M·di2/dt`,   `v2 = M·di1/dt + L2·di2/dt`")
rep(CH07,
    "plus signs when both currents enter dotted terminals (aiding), minus when one enters undotted.",
    "Reversing one current reference (voltage reference unchanged) flips the mutual term in the other coil's equation and the self term in its own: with `i2` entering the undotted terminal, `v1 = L1·di1/dt − M·di2/dt` and `v2 = M·di1/dt − L2·di2/dt`.")

# QC: starter sizing -> Sec. 10.8.12; dip calculations -> Sec. 10.8.9.
rep(CH10,
    "Locked-rotor kVA per horsepower figures on plates feed starter and dip calculations (Section 10.8.12).",
    "Locked-rotor kVA per horsepower figures on plates feed starter calculations (Section 10.8.12) and supply-dip calculations (Section 10.8.9).")

# QD1: TN-S parallel PE return (formula, touch-voltage lines, caveat, prose, Ex. 12.6).
rep(CH12,
    "Ifault (TN-S) = Vph / [Rsource + Rline + Rn + (RE ∥ Rbody)]",
    "Ifault (TN-S) = Vph / [Rsource + Rline + (Rn ∥ (RB + (RE ∥ Rbody)))]")
rep(CH12,
    "Vtouch = Ifault × (RE ∥ Rbody) ≈ Ifault × RE   (Rbody >> RE)",
    "Vtouch (TT) = Ifault × (RE ∥ Rbody) ≈ Ifault × RE   (Rbody >> RE)\nVtouch (TN-S) = Ifault × (PE portion inside the installation)")
rep(CH12,
    " Read the TN-S line as the lumped loop of Worked Example 12.6 (its 2.0 Ω external lump already contains the PE return): in a split TN-S loop the PE return stands in parallel with the electrode branch, and touch voltage is then taken across the PE-return portion.",
    "")
rep(CH12,
    "Low `RE` protects twice:",
    "In TT, low `RE` protects twice:")
rep(CH12,
    "In a TN-S system the fault returns through a low-impedance protective-earth conductor (`RE = 0.5 Ω` with external loop resistance `Rext = 2.0 Ω`): `Ifault = 230/(2.0 + 0.5) = 92 A`, which trips a 16 A Type-B MCB magnetically in under 0.1 s, and the touch voltage stays near `92 × 0.5 = 46 V`.",
    "In a TN-S system the fault returns through a low-impedance protective-earth conductor (`Rext = 2.0 Ω` metallic loop, with the local electrode `RE = 0.5 Ω` in parallel with the PE return): `Ifault ≈ 230/2.0 = 115 A`, which trips a 16 A Type-B MCB magnetically in under 0.1 s, and the touch voltage is only the drop across the PE portion inside the installation.")
rep(CH12,
    "Contrast a TN-S earth (`RE = 0.5 Ω`, external loop 2.0 Ω): `Ifault = 230/2.5 = 92 A` trips a 16 A Type-B MCB magnetically in under 0.1 s with `Vtouch ≈ 46 V`;",
    "Contrast a TN-S system (metallic loop 2.0 Ω, local electrode in parallel with the PE return): `Ifault ≈ 230/2.0 = 115 A` trips a 16 A Type-B MCB magnetically in under 0.1 s, with touch voltage only the PE-portion drop;")

# QD2: L17 polarity marks are covered in CH08 Sec. 8.8.5.
rep(APPB,
    "**Theory link.** Chapter 8, Sections 8.1 to 8.2.\n**Procedure.** Ratio: energise primary at reduced voltage",
    "**Theory link.** Chapter 8, Sections 8.1 to 8.2 and Section 8.8.5 (polarity marks).\n**Procedure.** Ratio: energise primary at reduced voltage")

print("script59 done")

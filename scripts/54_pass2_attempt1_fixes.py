#!/usr/bin/env python3
"""Pass-2 attempt-1 verified fixes (6 reader findings, centrally recomputed).

QA1 App.B L4 decade 0.1-ohm steps cannot dial Rth=0.6667 (V=3.7895/4.0976 V)
QA2 CH12 12.7.21 electrodynamometer instantaneous vs mean torque
QC1 CH01 1.7.9 short-circuit current is determined, not arbitrary
QC2 CH08 8.3 no-load copper loss negligible (I0^2 Req = 0.254 W), not zero
QD1 CH10 10.3 Core Derivation standstill emf E2 -> E20 (symbol collision)
QD2 CH05 Ex 5.10/5.12/5.15 ideal-frequency ratio qualifiers (exact 6.2031/6.3618)
"""
import glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "05_MANUSCRIPT_DRAFTS")
def one(pat):
    f = glob.glob(os.path.join(D, pat)); assert len(f) == 1, f
    return f[0]
def rep(path, old, new, n=1):
    t = open(path, encoding="utf-8").read()
    if old not in t:
        assert new in t, f"{path}: neither old nor new for {old[:70]!r}"
        print(f"skip (applied) {os.path.basename(path)}: {old[:56]!r}")
        return
    c = t.count(old); assert c == n, f"{path}: count {c} for {old[:70]!r}"
    open(path, "w", encoding="utf-8").write(t.replace(old, new))
    print(f"edited {os.path.basename(path)}: {old[:56]!r}")

APPB = one("APP_B*.md"); CH12 = one("CH12*.md"); CH01 = one("CH01*.md")
CH08 = one("CH08*.md"); CH10 = one("CH10*.md"); CH05 = one("CH05*.md")

# QA1: L4 Parts decade resolution + procedure trim wording
rep(APPB, "decade box with 0.1 Ω increments covering 0.5–5 Ω, rated at least 25 W "
          "(the half-voltage point `RL = Rth = 0.6667 Ω` dissipates 24 W)",
    "decade box with 0.01 Ω increments covering 0.5–5 Ω, rated at least 25 W "
    "(the half-voltage point `RL = Rth = 0.6667 Ω` dissipates 24 W; dial 0.67 Ω and trim to exactly `Vth/2` on the voltmeter)")
rep(APPB, "Connect a variable load. Adjust it until terminal voltage falls to `V_th/2`",
    "Connect a variable load. Trim it until terminal voltage falls to `V_th/2`")

# QA2: instantaneous vs mean torque
rep(CH12, "the electrodynamometer wattmeter develops mean torque `i1·i2·dM/dθ` "
          "(Chapter 7 co-energy), hence reads average power directly (Section 12.3.1)",
    "the electrodynamometer wattmeter develops instantaneous torque `i1·i2·dM/dθ` "
    "(Chapter 7 co-energy) whose cycle mean `(dM/dθ)·⟨i1·i2⟩` the movement's inertia "
    "averages, hence reads average power directly (Section 12.3.1)")

# QC1: determined short-circuit current
rep(CH01, "A perfect short circuit is the limiting case: zero resistance, arbitrary current.",
    "A perfect short circuit is the limiting case: zero wire resistance, so the current "
    "is set entirely by the source EMF and the remaining loop resistance "
    "(unbounded for an ideal voltage source shorted directly).")

# QC2: negligible, not vanishing, no-load copper loss
rep(CH08, "Copper loss vanishes at no load because load current is zero.",
    "Copper loss at no load is negligible because the primary draws only the small "
    "no-load current `I0`: open-circuit input power is therefore taken as core loss alone.")

# QD1: standstill emf renamed E20 in the Core Derivation only
rep(CH10, "the rotor sees a per-phase standstill emf E2 through its own impedance `R2 + jsX2`. "
          "Rotor current per phase is therefore `I2 = s·E2/√(R2² + (sX2)²)`.",
    "the rotor sees a per-phase standstill emf `E20` through its own impedance `R2 + jsX2`. "
    "Rotor current per phase is therefore `I2 = s·E20/√(R2² + (sX2)²)`.")
rep(CH10, "`T = k·s·E2²·R2 / (R2² + (sX2)²)`",
    "`T = k·s·E20²·R2 / (R2² + (sX2)²)`")
rep(CH10, "`Tmax = k·E2²/(2·X2)`",
    "`Tmax = k·E20²/(2·X2)`")
rep(CH10, "State that E2 is the standstill per-phase rotor emf. Confusing running E2/s "
          "with standstill E2 is the commonest conceptual error here.",
    "State that `E20` is the standstill per-phase rotor emf and `E2 = s·E20` the running "
    "emf. Confusing the two — applying an extra slip factor — is the commonest conceptual error here.")

# QD2: ideal-frequency qualifiers at the mixed-frequency ratios
rep(CH05, "2. Line current at anti-resonance: `230/394.7841 = 0.5826 A` (Worked Example 5.12).",
    "2. Line current at anti-resonance: `230/394.7841 = 0.5826 A` (Worked Example 5.12; "
    "ideal-frequency value — the exact 100 Hz figure is in step 1 there).")
rep(CH05, "3. Ratio 6.2832 = Q, as duality demands.",
    "3. Ratio 6.2832 = Q under the ideal-frequency convention, as duality demands "
    "(exact single-frequency ratios differ slightly — Worked Example 5.12 step 1; Example 5.11 step 4).")
rep(CH05, "while drawing only `100/394.7841 = 0.2533 A` from the source.",
    "while drawing only `100/394.7841 = 0.2533 A` (ideal-frequency line current; exactly "
    "at 100 Hz step 1 gives `100/399.75 = 0.2502 A`) from the source.")
rep(CH05, "Circulating-to-line ratio ≈ Q = 6.2832, the parallel dual of series voltage magnification (Section 5.3).",
    "Circulating-to-line ratio ≈ Q = 6.2832 (ideal-frequency values), the parallel dual of series voltage magnification (Section 5.3).")
rep(CH05, "133.998 W`-class real power at anti-resonance (resistive component),",
    "133.998 W`-class real power at anti-resonance (resistive component; ideal-frequency "
    "value — the exact 100 Hz line current is `0.5754 A`, Worked Example 5.12 step 1),")

print("script54 done")

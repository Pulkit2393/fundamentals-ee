#!/usr/bin/env python3
"""93: CH00 Pass-2 edits — honest framing, 3x3 Gauss example, quadrant rule, RMS integral, ODE reframe."""
import pathlib

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md")
t = P.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- 1. Honest framing in 0.0 ------------------------------------------------------
rep("Electrical engineering uses a small set of mathematical ideas again and again. This toolkit is an overview of the whole book's mathematics, and the prerequisite base for the electronics bridge in Appendix A.\nThis chapter teaches every one of those ideas, plus the notation later chapters assume without re-teaching: partial derivatives and loop integrals (Section 0.7.2), matrix transpose and 2×2 eigenvalues (Section 0.7.3), and expectation notation such as `⟨x²⟩` (Chapter 8). Nothing later needs mathematics beyond this chapter plus those named extensions, which are flagged where they first bite.",
    """Electrical engineering uses a small set of mathematical ideas again and again. This chapter is a **self-contained survival kit and reference bench** for those ideas: it reviews each tool just before Chapters 1–12 first need it, so no later chapter has to stop and teach mathematics from zero. It does not pretend calculus can be learned in two pages — partial derivatives, line integrals, eigenvalues, expectation notation such as `⟨x²⟩`, and traveling waves are introduced honestly where they first appear (Sections 0.7.2 and 0.7.3, Chapter 8) and used with their meanings stated. Treat this chapter as the bench you return to: every symbol is defined where it first appears, and every later use can be traced back to a definition here.""")

# --- 2. RMS integral definition in 0.1.3 --------------------------------------------
rep("Household supply is quoted as an rms value.\nFor a sine wave, rms value means peak divided by √2.",
    """Household supply is quoted as an rms value.
**Definition (physical):** `V_rms = √[(1/T)·∫₀^T v²(t) dt]` — the *square root of the mean square*. In words: the DC voltage that produces exactly the same average heating in a resistor. That is why rms is the voltage printed on every socket and rating plate: power calculations can treat AC like DC.
**Derivation for a sinusoid (4 lines).** Let `v(t) = V_m·cos(θ)`, `θ = ωt`, period `T` ↔ `2π`:

```
V_rms² = (1/2π)·∫₀^{2π} V_m²·cos²θ dθ = (V_m²/2π)·∫₀^{2π} (1 + cos2θ)/2 dθ   (cos²θ = (1+cos2θ)/2)
       = (V_m²/4π)·[θ + (sin2θ)/2]₀^{2π} = (V_m²/4π)·(2π) = V_m²/2
```

The cosine term integrates to zero over a full period. Hence `V_rms = V_m/√2` — derived, not memorised. Chapter 4 builds phasors on exactly this number.""")

# --- 3. Four-quadrant angle rule in 0.3.2 --------------------------------------------
QUAD = """
**Four-Quadrant Angle Rule (the calculator trap).** `θ = tan⁻¹(b/a)` is blind: a calculator returns only angles in `(-90°, +90°)`, but `b/a` is identical in Quadrants I and III (both components same sign) and in II and IV. Whenever `a < 0` (Quadrants II and III, left half-plane), `tan⁻¹(b/a)` lies by exactly `180°` — add or subtract `180°` to land in the correct half-plane (sign chosen so the result sits in `(-180°, 180°]`).

```
          b (imag)
          ^   QII (-,+)      QI (+,+)
          |      -3+j4 = 5∠126.9°
   -------•------------------> a (real)
          |      -3-j4 = 5∠-126.9°
          v   QIII (-,-)     QIV (+,-)
   tan⁻¹(4/-3) = -53.1° (wrong half)  ->  +180°  ->  126.9° ✓
   tan⁻¹(-4/-3) = +53.1° (wrong half) ->  -180°  -> -126.9° ✓
```

Worked conversions: `-3 + j4`: magnitude `√(9+16) = 5`; `tan⁻¹(4/-3) = -53.1°` points into Quadrant IV but `a = -3 < 0`, so add `180°`: `5∠126.9°` (check: `5cos126.9° = -3.0`, `5sin126.9° = +4.0` ✓). `-3 - j4`: magnitude 5; `tan⁻¹(-4/-3) = +53.1°` points into Quadrant I but `a < 0`, so subtract `180°`: `5∠-126.9°` ✓. Every phasor angle in Chapters 4–12 follows this rule; skipping it flips a phasor by half a turn and silently reverses a current.
"""
rep("Euler's relation links the two forms in one line:",
    QUAD + "\nEuler's relation links the two forms in one line:")

# --- 4. Full 3x3 Gaussian elimination worked example in 0.5.2 -------------------------
GAUSS = """
**Worked Example 0.14 — three unknowns by Gaussian elimination.** Solve

```
 2x +  y -  z =  4
  x + 3y + 2z = 12
 3x -  y +  z =  5
```

**Plan:** Eliminate `x` from equations 2 and 3, then `y` from equation 3; back-substitute. No determinants.

**Solution:**

1. Eliminate `x`: Eq2 − (1/2)·Eq1: `(3 − 1/2)y + (2 + 1/2)z = 12 − 2` → `2.5y + 2.5z = 10`. Eq3 − (3/2)·Eq1: `(-1 − 3/2)y + (1 + 3/2)z = 5 − 6` → `-2.5y + 2.5z = -1`.
2. Eliminate `y`: add the two reduced equations: `5z = 9` → `z = 1.8`.
3. Back-substitute: `2.5y = 10 − 2.5(1.8) = 5.5` → `y = 2.2`. Then Eq1: `2x = 4 − y + z = 4 − 2.2 + 1.8 = 3.6` → `x = 1.8`.

**Engineering check (substitution into the originals):** Eq1: `2(1.8) + 2.2 − 1.8 = 4.0` ✓. Eq2: `1.8 + 3(2.2) + 2(1.8) = 1.8 + 6.6 + 3.6 = 12.0` ✓. Eq3: `3(1.8) − 2.2 + 1.8 = 5.4 − 2.2 + 1.8 = 5.0` ✓.

**Common trap:** row operations must be applied to *both sides* of an equation (right-hand constant included), and swapping or scaling rows is allowed but changing a single entry in isolation destroys the system. Cramer's rule would need four 3×3 determinants here — elimination needs one triangular pass."""
rep("Set up the array correctly, eliminate systematically, and still check by substitution in the original equations.",
    "Set up the array correctly, eliminate systematically, and still check by substitution in the original equations.\n" + GAUSS)

# --- 5. ODE template reframing (0.8.1 opening + 0.9.1) --------------------------------
rep("A circuit with one inductor or one capacitor changes exponentially.\nIts governing equation has the form:",
    "This section is pure mathematics: the *shape* that one-storage-element equations take. No circuit is analysed here.\nA first-order equation has the form:")
rep("A circuit with both an inductor and a capacitor oscillates or settles sluggishly.\nIts equation has the form:",
    "Likewise pure mathematics: the *shape* shared by every two-storage-element equation. A second-order equation has the form:")

P.write_text(t)
print("93 DONE")

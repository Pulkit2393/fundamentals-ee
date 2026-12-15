#!/usr/bin/env python3
"""94: CH07 Pass-2 edits — commutator extrema fix, Ex7.19 dot redraw, Maxwell BC, co-energy diagram + pull force, k<=1 promotion."""
import pathlib, math, cmath

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md")
t = P.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- verify Ex7.19 mesh currents independently --------------------------------------
w = 2 * math.pi * 50
A11, A12, A22 = 5 + 1j * w * 0.1, 1j * w * 0.02, 10 + 1j * w * 0.05
det = A11 * A22 - A12 * A12
i1 = 100 * A22 / det; i2 = -100 * A12 / det
assert abs(i1 - (0.6705 - 3.2363j)) < 1e-3 and abs(i2 - (-0.7773 + 0.7997j)) < 1e-3, (i1, i2)

# --- 1. Fatal commutator claim fix ----------------------------------------------------
rep("in a DC machine the commutator reverses the armature current `i2` as `M(θ)` changes sign each pole pitch, so the cross term stays positive and averages to `T = kΦ·Ia` (Chapter 9, Section 9.1)",
    "in a DC machine torque from the mutual term is `T = i1·i2·(dM/dθ)`, so for the torque to stay unidirectional the commutator must reverse `i2` exactly when **`dM/dθ` changes sign** — at the **extrema (peaks and troughs) of `M(θ)`** (maximum flux linkage, coil in the magnetic neutral zone, induced emf `e = i1·ω·dM/dθ = 0`), **not** where `M(θ) = 0`, where `|dM/dθ|` is *maximum*. Reversing `i2` at `M(θ) = 0` instead would make `i2·(dM/dθ)` average to zero — no net torque at all. With reversal at the extrema, `i2·(dM/dθ)` keeps one sign and averages to `T = kΦ·Ia` (Chapter 9, Section 9.1, where the full `M(θ)` waveform diagram is drawn)")

# --- 2. Maxwell boundary conditions at the air gap -------------------------------------
BC = """

**Why `B` is continuous but `H` jumps (Maxwell boundary conditions).** Shrink a pillbox (`∮B·dA = 0`, no magnetic charge) flat onto the iron–air interface: the side-wall area vanishes, leaving `B_n,iron = B_n,air` — the normal flux density is continuous, always. Shrink an Amperian loop (`∮H·dl =` enclosed current, zero for a loop hugging the interface) the same way and the tangential `H` is continuous only without surface current — but the *magnitudes* here differ wildly because the same `B` needs `H = B/(μ0·μr)` in iron and `H = B/μ0` in air: `H_gap = μr·H_iron`. That factor of ~1000 is the whole air-gap lesson in one line: the gap does not steal flux, it steals *mmf* — 71% of it above — because crossing air at the same `B` costs a thousand times the field intensity."""
rep("Same `B`, thousandfold different `H`.",
    "Same `B`, thousandfold different `H`." + BC)

# --- 3. Ex7.19 schematic redraw (unambiguous dots/polarities/arrows) --------------------
OLD_SCH = """Schematic (one dot per coil, at its top terminal; primary and secondary are galvanically separate loops coupled only by mutual flux `M`; `i2` circulates counter-clockwise in the secondary loop so it enters the dotted terminal of L2 on its way through the load):

```
Primary mesh (i1 clockwise):              Secondary mesh (i2 counter-clockwise):
  source -> 5 ohm -> dot-L1 -> top rail       dot-L2 -> 10 ohm load -> bottom rail
  bottom rail back to source                  bottom rail back to dot-L2
  (dot at top of L1)      <--- M --->         (dot at top of L2)
```"""
NEW_SCH = """Schematic (reference directions drawn once, used everywhere below). Both dots sit at the *top* terminals. `i1` enters the dot of L1. `i2` is defined *entering the dot of L2*, flowing down from the dotted terminal through the 10 Ω load to the bottom rail — note this is the passive direction for the load, so load voltage `Vout` is `+` at the top of the load resistor. Coils are galvanically separate; only mutual flux `M` links the loops. Because both currents enter dotted terminals, the mutual term is `+jωM` in *both* mesh equations (Section 7.6.1 rule):

```
  (+)                              (+)
   |  dot                          |  dot
   +--[5 ohm]--L1--+               +--L2--+
   |               |   <--- M ---> |      |
  [100V src]       |               |   [10 ohm load]
   |               |               |      |  Vout + at top
   +---------------+               +------+--+
   (-)                              (-)  i2 enters dot-L2 (top), exits at bottom rail
  i1: source -> 5 ohm -> INTO dot-L1 (top) -> down through L1 -> back to source (-)
```"""
rep(OLD_SCH, NEW_SCH)
rep("**Problem:** Source 100∠0° V drives primary coil (R1 = 5 Ω series, L1 = 0.1 H); secondary coil L2 = 0.05 H feeds a 10 Ω load; mutual inductance M = 0.02 H with dots aligned (aiding). At 50 Hz, with mesh currents i1 (primary, clockwise) and i2 (secondary, counterclockwise as drawn in the mesh equations), find both mesh currents and the load voltage magnitude.",
    "**Problem:** Source 100∠0° V drives primary coil (R1 = 5 Ω series, L1 = 0.1 H); secondary coil L2 = 0.05 H feeds a 10 Ω load; mutual inductance M = 0.02 H with dots aligned (aiding). At 50 Hz, with `i1` entering the dot of L1 and `i2` defined entering the dot of L2 (down through the load), find both mesh currents and the load voltage magnitude.\n\n**Plan:** Both currents enter dotted terminals, so both mutual terms are `+jωM`; write the two mesh equations and solve the 2×2.")

# --- 4. lambda-i diagram + pull-force derivation before Ex7.20 --------------------------
Bv = 4 * math.pi * 1e-7 * 200 * 2 / 0.002
Fv = Bv ** 2 * 1e-3 / (2 * 4 * math.pi * 1e-7)
assert abs(Fv - 25.13) < 0.01
DIAG = f"""
**Energy vs co-energy on the `λ-i` curve (linear vs saturating).** For a coil at fixed position, `λ(i)` rises through the origin; saturating iron bends it over. Two areas share the rectangle `λ·i`:

```
 λ ^
   |        /‾‾‾‾  <- saturation knee
   |       / |
   |      /  | W'm = ∫λ di  (area UNDER curve, co-energy)
   |     /   |
   |    /    | λ·i
   |   / . . | . . . <- operating point (λ,i)
   |  / W    |         W = ∫i dλ (area LEFT of curve, stored energy)
   | /       |         W + W'm = λ·i  (the rectangle splits exactly)
   +---------•---------> i
   0         i
```

For a *linear* inductor the curve is a straight line and both triangles equal `(1/2)Li²` — which is why Chapters 1–6 never had to distinguish them. For saturating iron they differ, and the held-constant variable decides which derivative gives force: `F = ∂W'm/∂x|i` (current held) or `F = −∂W/∂x|λ` (flux linkage held) — identical results, opposite bookkeeping signs (the balance `i·dλ = dW + F·dx` of the paragraph above).

**Air-gap pull force from co-energy (Maxwell stress).** Electromagnet: `N` turns, pole area `A`, gap `g`, iron reluctance neglected. `L(g) = N²μ0A/g`, so at fixed current `W'm = ½·L·i² = ½·i²N²μ0A/g` and

```
F = ∂W'm/∂g |_i  (sign: force toward larger L, i.e. closing gap)  →  |F| = ½·i²N²μ0A/g² = B²A/(2μ0),  B = μ0·N·i/g
```

**Lifting-magnet check:** `N = 200`, `A = 10 cm² = 10⁻³ m²`, `g = 2 mm`, `i = 2 A`: `B = μ0·200·2/0.002 = {Bv:.3f} T ≈ {Bv:.2f} T`; pull `F = B²A/(2μ0) = {Fv:.1f} N` (≈ weight of 2.56 kg). Halving the gap at fixed current quadruples the pull (`F ∝ 1/g²`) — until iron saturation caps `B` near 2 T. **Common trap:** `F = B²A/(2μ0)` uses gap `B` in tesla and `A` in m²; mixing mm² inflates the answer by 10⁶.

**Coupling bound `k ≤ 1` (promoted from the stored-energy argument).** Stored energy `W = ½L1i1² + ½L2i2² ± Mi1i2` must be non-negative for *every* current pair (a passive field stores no negative energy). Minimising over `i2` at fixed `i1` gives `W_min = ½L1i1²(1 − M²/(L1L2)) ≥ 0`, hence `M² ≤ L1L2`, i.e. `k = M/√(L1L2) ≤ 1`, with equality only for perfect flux linkage. No passive coupled pair can beat this bound — it is energy positivity, not a design rule.
"""
rep("**Worked Example 7.20 — solenoid pull force from co-energy.**",
    DIAG + "\n**Worked Example 7.20 — solenoid pull force from co-energy.**")

P.write_text(t)
print("94 DONE")

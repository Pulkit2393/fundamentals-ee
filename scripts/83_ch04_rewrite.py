#!/usr/bin/env python3
"""83: CH04 master-rewrite edits (anchors use current numbering)."""
import pathlib

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md")
t = P.read_text()

def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- 1. Sine-to-phasor mapping at first appearance (Section 4.1) ----------------
rep("Speed sets frequency: `f = ω/(2π)` hertz.",
    """Speed sets frequency: `f = ω/(2π)` hertz.
Faraday's law naturally hands us a sine, `e(t) = E_m·sin(ωt)`. This book's lock converts it once, immediately: `sin(ωt) = cos(ωt − 90°)`, so the locked cosine-reference RMS phasor is `(E_m/√2)∠−90°`. From Section 4.3 onward every phasor in this book is that locked form — RMS magnitude, cosine reference — with no exceptions and no mid-derivation switches.""")

# --- 2. Eigenfunction proof + stability in Section 4.3 ---------------------------
PROOF = """**Why phasors work (the eigenfunction proof).** Take any linear constant-coefficient circuit equation, schematically `L(d/dt)·i(t) = v(t)` where `L(d/dt)` is a polynomial in the derivative (for example `R + L·d/dt` for a series RL loop). Drive it with the complex exponential form of the source, `v(t) = √2·V·e^(jωt)` (the locked RMS phasor **V** rides on `e^(jωt)`; the real waveform is the real part). Try a particular solution of the same shape, `i_p(t) = √2·I·e^(jωt)`. Differentiation acts on this trial function by pure multiplication:

```
d/dt [ e^(jωt) ] = jω · e^(jωt)        d²/dt² [ e^(jωt) ] = (jω)² · e^(jωt)
```

The exponential is an *eigenfunction* of differentiation: differentiating changes only its complex amplitude (`× jω`), never its shape. Substituting the trial solution therefore replaces every `d/dt` by `jω` identically, and the differential equation collapses to the algebraic phasor equation `L(jω)·I = V`. That collapse is the entire licence for phasor analysis — proved, not postulated.

Element impedances follow immediately. Resistor (`v = R·i`): `Z_R = R`. Inductor (`v = L·di/dt`): `Z_L = jωL`. Capacitor (`i = C·dv/dt`, i.e. `V = I/(jωC)`): `Z_C = 1/(jωC) = −j/(ωC)`.

**Stability requirement (when steady state exists).** The complete response is `i(t) = i_homogeneous(t) + i_particular(t)`: the homogeneous (natural) part dies away only if every natural mode lies strictly in the left half-plane (negative real part), so `i_homogeneous(t) → 0` as `t → ∞`. Sinusoidal steady state is precisely that surviving particular solution. With an unstable or lossless-undamped mode the transient never dies and \"steady-state phasor\" amplitudes are incomplete — the switched-AC example promoted into this chapter shows the homogeneous term explicitly before it decays.

"""
rep("**Derivation (why phasors work).**", PROOF + "**Derivation (why phasors work).**")

# --- 3. Signed susceptance convention ---------------------------------------------
rep("""```
Y = G + j(B_C - B_L)        branch currents add as phasors  (B_C, B_L positive magnitudes; signed branch susceptances are +jB_C and −jB_L)
```""",
    """```
Y = G + jB        signed susceptance:  B_C = +ωC > 0   (capacitor)
                                     B_L = −1/(ωL) < 0  (inductor)
```

Susceptance carries its sign. `1/(jωL) = −j/(ωL)` gives a negative inductive susceptance automatically, so AC nodal matrices (`Y·V = I`) need no manual subtraction and no sign apologies. If a computed `B` is positive, the net susceptance is capacitive; if negative, inductive — the sign *is* the diagnosis.""")

# --- 4. Promote switched-AC + multi-frequency block into main flow ----------------
s = t.index("### 4.8.19 Switching onto AC: the transient term")
e = t.index("## 4.9 Chapter summary")
block = t[s:e].rstrip() + "\n"
t = t[:s] + t[e:]
block = block.replace("### 4.8.19 Switching onto AC: the transient term",
                      "## Switching onto AC: the transient term, multi-frequency drive, and AC dependent sources", 1)
rep("## 4.9 Chapter summary", block + "\n## 4.9 Chapter summary")

# --- 5. P4.21 cosine-locked statement ---------------------------------------------
rep("- **P4.21** Series `R = 20 Ω`, `L = 0.2 H` switched onto 230 V rms 50 Hz at the voltage zero, zero initial current. Find the peak asymmetric current and its instant. `[C]`",
    "- **P4.21** Series `R = 20 Ω`, `L = 0.2 H` is switched at `t = 0` onto `v(t) = 230√2·cos(314.16t − 90°)` V (cosine-reference RMS phasor `230∠−90°` V, zero voltage at switching). Zero initial current. Find the peak asymmetric current and its instant. `[C]`")

P.write_text(t)
print("83 DONE")

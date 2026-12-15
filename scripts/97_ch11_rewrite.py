#!/usr/bin/env python3
"""97: CH11 Pass-2 edits — Xs physical derivation, swing equation + hunting example, salient-pole Ch7 link, stepper master law."""
import pathlib, math

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md")
t = P.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- hunting numbers (verify before embedding) -------------------------------------------
Pmax, d0, J = 3e6, math.radians(30), 200.0
wsm = 2 * math.pi * 50 / 3  # 6-pole mech synchronous speed
Ps = Pmax * math.cos(d0)
wn = math.sqrt((3) * Ps / (J * wsm))
print(f"Ps={Ps:.3e} wn={wn:.2f} rad/s fn={wn/(2*math.pi):.2f} Hz")
assert abs(wn - 19.29) < 0.05

# --- 1. Physical Xs derivation before the power-angle derivation -------------------------
XS = """**Where `Xs` comes from (physical derivation, not a postulate).** Balanced stator currents produce a rotating armature-reaction mmf `F_a` that spins in lockstep with the rotor field `F_f` — locked to it, so their relative angle is the load angle's complement, constant in steady state. At lagging pf, `F_a` opposes `F_f` (demagnetising): net air-gap flux and terminal voltage fall unless field current rises. At leading pf, `F_a` aids `F_f` (magnetising): terminal voltage is boosted. Below saturation flux changes add linearly, so armature reaction is exactly equivalent to an extra inductive drop `−j·Ia·X_ar` in the stator voltage equation, with `X_ar` the armature-reaction reactance. Stator leakage flux (which links only the stator, driven by `Ia` alone, present even at standstill tests) contributes its own `j·Ia·X_l`. Same current, same 90° lag — the two drops merge into one:

```
Xs = X_l + X_ar        Ef = V + j·Xs·Ia   (round-rotor skeleton)
```

`Xs` is therefore not a physical winding reactance you can probe with an ohmmeter: it is leakage (real, local) plus armature reaction (real, but mediated by the rotating field) wearing one phasor. Saturation bends both parts — Section 11.2.4's OCC/SCC method measures the saturated operating value.

"""
rep("Round-rotor skeleton per phase (Figure 11.1):", XS + "Round-rotor skeleton per phase (Figure 11.1):")

# --- 2. Salient-pole Id/Iq + Ch7 reluctance reconnect -------------------------------------
rep("Salient rotors (`Xd ≠ Xq`) add the reluctance term `Prel = (3V²/2)(1/Xq − 1/Xd)·sin2δ` to the power below: torque persists even at `Ef = 0`, peaking at `δ = 45°` rather than 90°. Round-rotor `Xd = Xq` kills it, recovering the formulas above.",
    """Salient rotors (`Xd ≠ Xq`) add the reluctance term `Prel = (3V²/2)(1/Xq − 1/Xd)·sin2δ` to the power below: torque persists even at `Ef = 0`, peaking at `δ = 45°` rather than 90°. Round-rotor `Xd = Xq` kills it, recovering the formulas above. *Why two reactances:* resolve `Ia` along the rotor axes — direct axis `Id` (aligned with the pole face, small air gap, flux passes easily, large `Xd`) and quadrature axis `Iq` (aligned with the interpolar space, large gap, smaller `Xq`). Their different drops produce the `sin2δ` term. *Chapter 7 link:* that term is exactly reluctance torque `(1/2)·i²·dL/dθ` — the iron salient pole aligns itself with the stator flux to minimise reluctance energy, even with the field winding dead (`Ef = 0`). Synchronous reluctance motors (Section 11.3) run on this term alone.""")

# --- 3. Swing equation subsection after 11.2.4 ---------------------------------------------
SWING = """
### Swing equation, hunting frequency and pull-out stability

**Physical picture.** The rotor is a flywheel magnetically geared to the stator field. Disturb the balance (load step, fault) and `δ` oscillates — *hunting* — around its new equilibrium, like a pendulum around vertical.

**Derivation.** Newton's law for the rotor (torque form, electrical angle `δ`, mechanical angle `δ_m = (2/P)·δ` for `P` poles):

```
J_e·(d²δ/dt²) + D·(dδ/dt) = T_m − T_e(δ)        (J_e = J_m·(P/2)² referred inertia; D = damping)
```

Linearise about equilibrium `δ0` with `P_e(δ) ≈ P_e(δ0) + (dP/dδ)|₀·Δδ` and multiplying through by speed to work in power: with synchronising stiffness `P_s = dP/dδ = P_max·cosδ0` (W per electrical radian),

```
J·(d²Δδ_m/dt²) + D·(dΔδ_m/dt) + K_s·Δδ_m = 0,   K_s = P_s/(P/2)  (per mechanical radian)
```

Undamped natural frequency (set `D = 0`): `ω_n = √[(P/2)·P_s / (J·ω_sm)]`. *Dimensional check:* `[(P/2)·P_s]` is W/rad_e; dividing by `J·ω_sm` (kg·m² × rad/s) gives `[W/(kg·m²·rad/s)] = [s⁻²]` ✓ — a squared frequency, as required. Damping `D` is supplied physically by damper (amortisseur) cage bars in the pole faces: any relative motion induces cage currents whose torque opposes the motion (induction braking, Chapter 10 physics in miniature) — the same bars that let the machine self-start asynchronously.

**Worked hunting-frequency check.** 6-pole, 50 Hz machine (`ω_sm = 104.7 rad/s` mechanical, 1000 rpm), `J = 200 kg·m²`, `P_max = 3.0 MW` at operating `δ0 = 30°`: `P_s = 3.0×10⁶·cos30° = 2.60×10⁶ W/rad_e`; `ω_n = √[3×2.60×10⁶/(200×104.7)] = 19.3 rad/s`, i.e. hunting at `f_n ≈ 3.07 Hz` if undamped. **Stability flip:** beyond `δ = 90°`, `cosδ < 0` so `P_s < 0` — the "stiffness" becomes anti-restoring and `Δδ` grows exponentially: pull-out. That sign change is the whole steady-state stability criterion of this chapter in one line.
"""
rep("\n## 11.3 Special motors survey", SWING + "\n## 11.3 Special motors survey")

# --- 4. Stepper master law -------------------------------------------------------------------
OLD_ST = """Variable-reluctance (VR) steppers energise one phase polarity sequence at a time:

```
VR: step angle = 360° / (m × Nr)
```

Hybrid steppers (unipolar or bipolar drive) double the steps per electrical cycle — bipolar drive by energising each phase in both polarities in turn, unipolar drive by sequencing centre-tapped half-windings:

```
Hybrid (unipolar or bipolar): step angle = 360° / (2 × m × Nr)
```

Here `m` is the phase count and `Nr` the rotor tooth count. The standard 2-phase 50-tooth hybrid steps `360/(2×2×50) = 1.8°`; a 5-phase 50-tooth hybrid steps `360/(2×5×50) = 0.72°`."""
NEW_ST = """**Master step-angle law (count states, not phases):**

```
θ_s = 360° / (N_states × N_r)
```

`N_r` = rotor tooth count. `N_states` = number of full-step excitation states per electrical cycle:

- **VR stepper, `m` phases:** `N_states = m` (one phase energised at a time) → `θ_s = 360°/(m·N_r)`.
- **Hybrid, bipolar drive:** each phase is energised in both polarities in turn → `N_states = 2m`.
- **Hybrid, unipolar drive:** centre-tapped half-windings sequence through `N_states = 2m` half-winding states for an `m`-phase motor — BUT the ubiquitous 2-phase bipolar hybrid is also sold as a "4-phase unipolar" motor (four half-windings!). Both name the same machine: `N_states = 4`, `N_r = 50` → `360°/(4×50) = 1.8°`. A 5-phase bipolar hybrid: `N_states = 10` → `360°/(10×50) = 0.72°`.

**Datasheet trap:** "2-phase" (bipolar naming) and "4-phase" (unipolar naming) 1.8° motors are the *same* 200-step/rev machine. Count excitation states and rotor teeth; never trust the phase-count label alone. Microstepping (current-shaped sub-steps between full states) divides `θ_s` further but adds no states of its own."""
rep(OLD_ST, NEW_ST)

P.write_text(t)
print("97 DONE")

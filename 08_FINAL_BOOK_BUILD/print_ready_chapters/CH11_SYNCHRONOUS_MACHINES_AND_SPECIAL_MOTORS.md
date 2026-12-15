# Chapter 11 — Synchronous Machines and Special Motors

Synchronous generator/motor principle and speed-frequency relation. — special motors survey (universal, stepper, reluctance, brushless).

### Why This Matters

Lock a rotor magnetically to the rotating field and speed stops being a choice: synchronous speed is set by grid frequency and pole count alone. That rigidity makes alternators the frequency clocks of the power grid, every machine agreeing on the same electrical speed, and lets synchronous motors supply or absorb reactive power on command. Special machines trade the lock away: steppers, reluctance motors, and brushless permanent-magnet drives chase precise digital motion instead of grid duty. This chapter covers the locked machines first, then the escapees.

## 11.0 Locked to the supply frequency

A synchronous machine rotor locks magnetically to the rotating field. Rotor speed equals field speed exactly, at every load. Speed is set by supply frequency and pole count, never by load. That rigidity makes synchronous machines the grid's reference clocks. Alternators generate at locked speed. Synchronous motors correct power factor while running locked. Special motors in Section 11.3 trade that rigidity for control or simplicity.

## 11.1 Synchronous relation

Frequency, poles and speed obey one identity:

```
f = P N / 120
alternatively N = 120 f / P
```

`f` in hertz, `N` in rpm, `P` pole count. Grid machines therefore run at discrete speeds: 3000, 1500, 1000, 750 rpm and below at 50 Hz.

**Worked Example 11.1 — alternator frequency.**

**Problem:** 6-pole alternator at 1000 rpm. Find the generated frequency.

```
6-pole alternator at 1000 rpm shaft
f = P·N/120
```

Plan: frequency from poles × speed.


**Solution:**

1. `f = 6 × 1000/120 = 50 Hz`.

2. Speed and poles jointly fix generated frequency.

**Engineering check:** Governor speed control is therefore frequency control. ✓

**Common trap:** f = PN/120 needs N in rpm (120 = 2×60 conversion). (See also the Common Errors Clinic, Section 11.4.)

## 11.2 Alternator and synchronous motor

### 11.2.1 Alternator essentials

Most alternators rotate the field and keep armature stationary. DC field current comes through slip rings or a brushless exciter. Armature emf follows the Chapter 8 EMF equation per phase, extended here by the winding factor for distributed or short-pitched windings: `Eph = 4.44·f·Φm·Nph·kw` with `kw = kp·kd` (`kw = 1` recovers the Chapter 8 form). Simplified calculations in this chapter take `kw = 1` (concentrated full-pitch idealisation) and say so where used.

Realistic factors: a coil short-pitched to 5/6 of pole pitch has `kp = sin(75°) = 0.9659`; a winding with 2 slots per pole per phase (`m = 3`, `q = 2`) has `kd = sin(π/6)/[2·sin(π/12)] = 0.9659`; together `kw = 0.9330` — the ceiling Chapter 8's `kw = 1` form overstates by about 7 percent. Fundamental emf scales with `kw`; space harmonics scale differently, which is why short-pitching is used deliberately despite the volt loss. Terminal voltage sags under lagging load by armature reaction. Automatic voltage regulators adjust field current to hold voltage. Prime movers (steam, water, diesel) set speed and hence frequency.

### 11.2.2 Synchronous motor essentials

A synchronous motor pulls into step after starting. Torque depends on load angle between rotor and field. Overexcitation: the motor draws leading current — in passive (absorbed) sign convention it absorbs negative reactive power (`Q < 0`), equivalently it supplies lagging reactive power to the bus (overcompensated operation, synchronous-condenser duty).

Underexcitation: the motor draws lagging current and absorbs positive (inductive) reactive power like an inductive load. V-curves plot armature current against field current at fixed load. Minimum current occurs near unity power factor. Starting needs pony motor, damper cage, or drive assistance. Hunting is small oscillation about steady load angle after disturbances. Damper windings damp hunting and help starting.

**Worked Example 11.2 — shaft torque at locked speed.**

**Problem:** Synchronous motor delivers 5 kW shaft at 1500 rpm. Find the shaft torque.

```
synchronous motor shaft 5 kW at locked 1500 rpm
ωm = 157.08 rad/s; T = P/ωm (no slip ambiguity)
```

Plan: locked speed means shaft power converts directly.


**Solution:**

1. Locked speed angular velocity: `157.0796 rad/s`.

```
Torque: T = 5000/157.0796 = 31.831 N·m
```

**Engineering check:** Speed does not fall under load. Load angle absorbs the change instead. ✓

### 11.2.3 Power-angle relation (derivation)

**Where `Xs` comes from (physical derivation, not a postulate).** Balanced stator currents produce a rotating armature-reaction mmf `F_a` that spins in lockstep with the rotor field `F_f` — locked to it, so their relative angle is the load angle's complement, constant in steady state. At lagging pf, `F_a` opposes `F_f` (demagnetising): net air-gap flux and terminal voltage fall unless field current rises. At leading pf, `F_a` aids `F_f` (magnetising): terminal voltage is boosted. Below saturation flux changes add linearly, so armature reaction is exactly equivalent to an extra inductive drop `−j·Ia·X_ar` in the stator voltage equation, with `X_ar` the armature-reaction reactance. Stator leakage flux (which links only the stator, driven by `Ia` alone, present even at standstill tests) contributes its own `j·Ia·X_l`. Same current, same 90° lag — the two drops merge into one:

```
Xs = X_l + X_ar        Ef = V + j·Xs·Ia   (round-rotor skeleton)
```

`Xs` is therefore not a physical winding reactance you can probe with an ohmmeter: it is leakage (real, local) plus armature reaction (real, but mediated by the rotating field) wearing one phasor. Saturation bends both parts — Section 11.2.4's OCC/SCC method measures the saturated operating value.

Round-rotor skeleton per phase (Figure 11.1): generated emf **Ef** behind synchronous reactance `jXs`, terminal voltage **V** as reference. Generator convention: **Ef** leads **V** by load angle δ, so `Ef = Ef∠δ`, `V = V∠0°`. Armature current (out of the machine): `Ia = (Ef − V)/(jXs)`. Complex power (three-phase, Section 5.1 convention `S = 3V·Ia*`):

`S = 3V·j(Ef∠−δ − V)/Xs = (3VEf/Xs)·sinδ + j(3V/Xs)·(Ef·cosδ − V)`

Reading real and imaginary parts:

`P3φ = (3·V·Ef/Xs)·sinδ`,    `Q3φ = (3V/Xs)·(Ef·cosδ − V)`.

Salient rotors (`Xd ≠ Xq`) add the reluctance term `Prel = (3V^2/2)(1/Xq − 1/Xd)·sin2δ` to the power below: torque persists even at `Ef = 0`, peaking at `δ = 45°` rather than 90°. Round-rotor `Xd = Xq` kills it, recovering the formulas above. *Why two reactances:* resolve `Ia` along the rotor axes — direct axis `Id` (aligned with the pole face, small air gap, flux passes easily, large `Xd`) and quadrature axis `Iq` (aligned with the interpolar space, large gap, smaller `Xq`). Their different drops produce the `sin2δ` term. *Chapter 7 link:* that term is exactly reluctance torque `(1/2)·i^2·dL/dθ` — the iron salient pole aligns itself with the stator flux to minimise reluctance energy, even with the field winding dead (`Ef = 0`). Synchronous reluctance motors (Section 11.3) run on this term alone.

Three consequences structure the rest of the chapter. (1) Pull-out: P peaks at δ = 90° where `sinδ = 1`; beyond it `dP/dδ < 0` and synchronism is lost. (2) Stiffness `dP/dδ = Pmax·cosδ` sets hunting frequency and stability margin. (3) Reactive control: at fixed mechanical load (fixed P), raising Ef (field current) reduces δ and raises Q delivered while P stays put by premise — along the V-curves (Figure 11.4), armature current first falls to the unity-pf minimum then rises leading as excitation grows. Numeric audit on Example 11.9 (leading-pf duty): `Ef = 184.88 V`, `δ = 31.28°`, Xs = 8 Ω gives `P = (3×230×184.88/8)·sin(31.28°) = 8280 W`, matching `3·V·Re(Ia*) = 3 × 230 × 12` directly (leading current: `Re(Ia*)` still 12 A per phase).

### 11.2.4 Measuring Xs: open-circuit and short-circuit tests

`Xs` is measured, not guessed. Open-circuit test: drive the unloaded alternator at rated speed, vary field current, record terminal voltage — the open-circuit characteristic (OCC). Short-circuit test: short the terminals, vary field current, record armature current — rated current is reached at a field current `If,sc`. At that same field current the OCC gives the internal emf `Ef` that the short-circuit current overcomes, so for a star-connected stator `Xs = Voc,ph/Isc,ph = Voc,L/(√3·Isc,L)` per phase (armature resistance Ra, measured separately by a DC millivolt drop test at standstill, is usually a few percent of Xs and is neglected in the power-angle formulas with the neglect stated). Non-linearity of the OCC (saturation) makes synchronous-reactance values test-dependent; the unsaturated value from the initial slope and the saturated value at rated voltage bracket practice, and nameplate `Xs` states which.

This is the alternator counterpart of Chapter 8's open/short-circuit transformer tests: two boundary conditions separate what one equation mixes. Two values must never be conflated. The unsaturated (air-gap-line) reactance `Xs,unsat` comes from the initial OCC slope extended to the test field current — it prices the air-gap mmf per ampere and governs transients. The saturated value `Xs,sat` reads the OCC itself at rated voltage for the same field current — it governs rated-voltage load flow. Illustrative machine: the air-gap line gives internal emf 300 V at the field current where the OCC reads 230 V and short-circuit current is 20 A; then `Xs,unsat = 300/20 = 15 Ω` against `Xs,sat = 230/20 = 11.5 Ω`. Nameplate `Xs` states which value it carries; silently mixing them mis-prices both regulation and fault duty by the saturation gap.

### Swing equation, hunting frequency and pull-out stability

**Physical picture.** The rotor is a flywheel magnetically geared to the stator field. Disturb the balance (load step, fault) and `δ` oscillates — *hunting* — around its new equilibrium, like a pendulum around vertical.

**Derivation.** Newton's law for the rotor (torque form, electrical angle `δ`, mechanical angle `δ_m = (2/P)·δ` for `P` poles):

```
J_e·(d²δ/dt²) + D·(dδ/dt) = T_m − T_e(δ)
        (J_e = J_m·(P/2)² referred inertia; D = damping)
```

Linearise about equilibrium `δ0` with `P_e(δ) ≈ P_e(δ0) + (dP/dδ)|₀·Δδ` and multiplying through by speed to work in power: with synchronising stiffness `P_s = dP/dδ = P_max·cosδ0` (W per electrical radian),

```
J·(d²Δδ_m/dt²) + D·(dΔδ_m/dt) + K_s·Δδ_m = 0,   K_s = P_s/(P/2)  (per
mechanical radian)
```

Undamped natural frequency (set `D = 0`): `ω_n = √[(P/2)·P_s / (J·ω_sm)]`. *Dimensional check:* `[(P/2)·P_s]` is W/rad<sub>e</sub>; dividing by `J·ω_sm` (kg·m<sup>2</sup> × rad/s) gives `[W/(kg·m^2·rad/s)] = [s^-2]` ✓ — a squared frequency, as required. Damping `D` is supplied physically by damper (amortisseur) cage bars in the pole faces: any relative motion induces cage currents whose torque opposes the motion (induction braking, Chapter 10 physics in miniature) — the same bars that let the machine self-start asynchronously.

**Worked hunting-frequency check.** 6-pole, 50 Hz machine (`ω_sm = 104.7 rad/s` mechanical, 1000 rpm), `J = 200 kg·m^2`, `P_max = 3.0 MW` at operating `δ0 = 30°`: `P_s = 3.0×10^6·cos30° = 2.60×10^6 W/rad_e`; `ω_n = √[3×2.60×10^6/(200×104.7)] = 19.3 rad/s`, i.e. hunting at `f_n ≈ 3.07 Hz` if undamped. **Stability flip:** beyond `δ = 90°`, `cosδ < 0` so `P_s < 0` — the "stiffness" becomes anti-restoring and `Δδ` grows exponentially: pull-out. That sign change is the whole steady-state stability criterion of this chapter in one line.

**Common trap:** locked speed: ωm is shaft speed; electrical ωs = (P/2)ωm — torque uses ωm. (See also the Common Errors Clinic, Section 11.4.)

## 11.3 Special motors survey

### 11.3.1 Universal motor

A series DC motor with commutator runs on AC or DC. High speed and compact size suit drills, mixers and vacuum cleaners. Brush wear limits life. Laminated cores (thin insulated sheets, not solid iron) keep eddy loss sane on AC.

### 11.3.2 Stepper motor

A stepper moves one precise angle per pulse.
**Master step-angle law (count states, not phases):**

```
θ_s = 360° / (N_states × N_r)
```

`N_r` = rotor tooth count. `N_states` = number of full-step excitation states per electrical cycle:

- **VR stepper, `m` phases:** `N_states = m` (one phase energised at a time) → `θ_s = 360°/(m·N_r)`.
- **Hybrid, bipolar drive:** each phase is energised in both polarities in turn → `N_states = 2m`.
- **Hybrid, unipolar drive:** centre-tapped half-windings sequence through `N_states = 2m` half-winding states for an `m`-phase motor — BUT the ubiquitous 2-phase bipolar hybrid is also sold as a "4-phase unipolar" motor (four half-windings!). Both name the same machine: `N_states = 4`, `N_r = 50` → `360°/(4×50) = 1.8°`. A 5-phase bipolar hybrid: `N_states = 10` → `360°/(10×50) = 0.72°`.

**Datasheet trap:** "2-phase" (bipolar naming) and "4-phase" (unipolar naming) 1.8° motors are the *same* 200-step/rev machine. Count excitation states and rotor teeth; never trust the phase-count label alone. Microstepping (current-shaped sub-steps between full states) divides `θ_s` further but adds no states of its own.

**Worked Example 11.3 — step angle.**

**Problem:** Hybrid stepper: 24 rotor teeth, 3 phases, bipolar drive. Find the full-step angle and the steps per revolution.

```
hybrid stepper: Nr=24 rotor teeth, 3 phases, bipolar (N_states=6)
θs = 360/(N_states·Nr); steps/rev = N_states·Nr
```

Plan: count excitation states, not phase labels.


**Solution:**

1. Hybrid (bipolar) step angle: `360/(2 × 3 × 24) = 2.5°`.

2. Steps per revolution: `360/2.5 = 144` (2 × 3 × 24 step events per revolution).

3. Open-loop pulse counting gives position without encoder feedback.

**Engineering check:** Missed steps go undetected without feedback. That is the trade-off. ✓

![Figure 11.1: Synchronous machine round-rotor per-phase equivalent circuit](../../06_BOOK_ASSETS/figures/fig38_sync_equivalent.png)



### 11.3.3 Reluctance and brushless motors

A reluctance motor aligns its rotor to minimum reluctance each cycle. No rotor currents or magnets are needed. Synchro-reluctance designs run locked to supply frequency. Brushless DC and permanent-magnet synchronous motors commutate electronically. They dominate modern drives, fans and electric vehicles. Control electronics replace commutator and brushes entirely.



### 11.3.4 Generated emf worked

**Common trap:** VR stepper states = phases m (one at a time), hybrid bipolar states = 2m. (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.4 — generated emf behind synchronous impedance.**

**Problem:** Terminal voltage `230∠0° V` rms. Load current `10∠-36.9° A` (pf 0.8 lagging), synchronous reactance `Xs = 5 Ω`. Find the generated emf phasor Ef.

```
generator: V=230∠0°, Ia=10∠−36.87°A (0.8 lag), Xs=5Ω
Ef = V + jXs·Ia (generator convention, Ia out of machine)
```

Plan: add the synchronous-reactance drop phasor to terminal V.


**Solution:**

1. Synchronous impedance `Z_s = j5 Ω` (illustrative).

2. Generated emf: `Ef = V + I_a Z_s`.

```
I_a Z_s = 10∠-36.9° × 5∠90° = 50∠53.1° = 30 + j40 V
```

```
Ef = 260 + j40 = 263∠8.7462° V
```

3. Internal emf exceeds terminal voltage under lagging load.

**Engineering check:** Field must supply that excess. Regulation calculations start here. ✓

### 11.3.5 Pioneer spotlight: Ferraris and Tesla together

Ferraris in Turin and Tesla in America independently published rotating fields in 1888. Priority disputes aside, industry adopted polyphase synchronously worldwide. Alternators still generate nearly all grid electricity by their principle. Chapter 11 is that principle with governors attached.

### 11.3.6 Hunting and damping

Load steps disturb load angle. Rotor oscillates (hunts) about the new steady angle. Damper cage windings induce braking currents during oscillation. They also provide starting torque asynchronous-style. Without dampers, hunting can pull the machine out of step. Grid codes specify damping and synchronising capability accordingly.

Synchronous steady state admits zero slip by definition; transient hunting oscillates δ around equilibrium, averaging zero. Any "slip" quoted for a synchronous machine signals either starting/asynchronous running on damper windings or an error. Induction counterparts slip continuously (Chapter 10). The contrast is worth stating explicitly. Pull-out margins (Example 11.9 sine ceiling) replace slip as the stability language here. Naming the correct stability variable for the machine family is the point.



### 11.3.7 Concept check

**Q1.** Alternator frequency set by? **Answer:** Poles × speed / 120.
**Q2.** Overexcited synchronous motor pf? **Answer:** Leading.
**Q3.** Stepper steps/rev from step angle? **Answer:** `360/step angle`.
**Q4.** Damper winding purposes? **Answer:** Damping hunting + starting help.


### 11.3.8 V-curves with numbers

**Common trap:** generator convention Ef = V + jXsIa with Ia leaving the machine — motor sign flips it. (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.5 — fixed 5 kW shaft load, varying excitation (compact drill).**

**Problem:** 230 V single-phase equivalent, 5000 W input. Armature current at unity, 0.8 lagging, 0.8 leading pf.

```
230 V, 5000 W input at pf 1 / 0.8 lag / 0.8 lead (single-phase equiv.)
Ia = P/(V·pf); angle from pf; compare excitation implication
```

Plan: same watts, different currents — V-curves in embryo.


**Answer:** Unity `21.7 A` (minimum); 0.8 lagging `27.2 A`, Q = +3750 var absorbed; 0.8 leading `27.2 A`, Qabs = −3750 var (supplies lagging var to bus).

**Engineering check:** Current vs field current traces the V (Section 11.3.8).

![Figure 11.2: Synchronous machine phasors: over-excited and under-excited](../../06_BOOK_ASSETS/figures/fig39_sync_phasors.png)

### 11.3.9 Load angle and power transfer `[Advanced Extension]`

Power transferred across synchronous reactance (simplified): `P ∝ (V·Ef/Xs)·sin δ`. δ is the load angle between generated emf `Ef` and terminal voltage `V`. Generator convention (used in this chapter): `Ef` leads `V` by `+δ`, and output power follows `P ∝ sinδ`. Motor convention: `Ef` lags `V` by `δ` (generator-convention angle `−δ`; rotor lagging the rotating field), so the same sine law reads negative output — power absorbed.

Always state the mode before quoting a δ sign. Maximum at δ = 90°. Stability margin shrinks beyond it. Increasing mechanical input advances δ until synchronising torque balances. Pull-out torque is the δ = 90° ceiling. Rotor swings (hunting, Section 11.3.6) are oscillations in δ. Damper windings and governors damp those swings. Infinite-bus assumptions (fixed V, f) underlie BEE-level analysis. Real grids are stiff but not infinite; stability studies refine the picture.


### 11.3.10 Universal motor on AC

Series-wound commutator motor with laminated core runs on AC or DC. Current reversal accompanies flux reversal each half-cycle; torque direction persists. Core lamination matters: solid iron would eddy-heat uselessly on AC. Brush sparking worsens on AC; compensating windings help larger units. Speed control by voltage triac chopping (drills) or tapped field. Household appliances standardised on it for a century. Power density is high; brushes wear and noise is the tax. Chapter 9 series-motor laws transfer intact, with AC caveats.


### 11.3.11 Servo systems

Servo = motor plus position sensor plus controller closing a follow-up loop. Command angle arrives; encoder reports actual angle; drive corrects error. AC servos use induction or permanent-magnet synchronous motors with VFDs. DC servos survive in education kits and legacy equipment. Steps lose count silently; servos never guess.

Bandwidth (loop speed) limits how violently the shaft tracks commands. Robot joints, antenna positioners, throttle actuators: all servos. BEE scope: block diagram literacy — command, comparator, drive, motor, feedback. An open-loop stepper makes the same point on any bench: commanded steps are assumed, never verified, which is its honesty limit.


### 11.3.12 Brushless DC drives

Brushless DC: stator windings energised electronically in sequence. Hall sensors (or back-EMF sensing) report rotor magnet position. Six-step commutation energises two phases at a time. Torque ripple appears as commutation switches between phase pairs. Field-oriented control sinusoidally drives all three phases for smooth torque. Drone motors, e-bike hubs, computer fans: BLDC everywhere. Sensorless startup infers position from back EMF once spinning. Controller silicon replaces brushes; firmware replaces commutator geometry. BLDC versus brushed comparisons are asked routinely. Build the contrast-table habit.

**Common trap:** same watts at lower pf means larger current and larger vars — excitation follows Q. (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.6 — BLDC back-emf, current and torque from power balance.**

**Problem:** A 24 V BLDC motor (trapezoidal, six-step) has back-emf constant `ke = 0.080 V/(rad/s)` (line-to-line flat-top equivalent) and winding resistance 0.8 Ω in the conducting path. At `ωm = 250 rad/s` with 24 V applied, find the back-emf, line current, electromagnetic torque and torque constant.

```
BLDC 24V six-step: ke=0.080 V·s/rad, R=0.8Ω path, ωm=250 rad/s
E = ke·ωm; I = (V−E)/R; T from power balance P = E·I → T = P/ωm
```

Plan: back-emf first; torque by energy conservation (ke = kt).


**Solution:**

1. Back-emf: `E = ke·ωm = 0.080 × 250 = 20.0 V`. Voltage headroom over winding resistance: `24 − 20 = 4.0 V`.
2. Current: `I = 4.0/0.8 = 5.0 A` (two phases conducting under six-step drive).
3. Converted power `E·I = 100 W` must equal mechanical power `T·ωm`: `T = 100/250 = 0.400 N·m`.
4. Torque constant from the same balance: `kt = T/I = 0.080 N·m/A` — numerically equal to `ke` in SI units (volts per rad/s ↔ newton-metres per ampere), a units identity, not a coincidence. Sinusoidal PMSM drives write the same balance per phase with the `3/2` factor of Section 10.1's MMF sum absorbed into their own constant definitions; the trapezoidal six-step form here absorbs it into the line-to-line `ke`.

**Engineering check:** Stall (`ωm → 0`): `E → 0` and current is resistance-limited — the same standstill lesson as Example 9.5, now without brushes. Sensorless drives use `E` itself as the position signal once spinning. ✓


### 11.3.13 Reluctance torque

Reluctance torque arises from rotor anisotropy: flux prefers low-reluctance axis. Salient rotor aligns its low-reluctance axis with stator field. No rotor currents needed; cage dampers still fitted for starting/damping. Switched reluctance drives pulse stator phases as rotor teeth align. High-speed reliability (no magnets, no rotor conductors) suits aerospace starters/generators. Torque ripple and acoustic noise historically limited adoption. Power electronics maturity revives the family. BEE scope: recognise anisotropy as a torque source distinct from Lorentz force on currents.


### 11.3.14 Motor selection matrix

| Need | Usual choice | Why |
|---|---|---|
| Fixed-speed bulk power | Squirrel-cage induction | Rugged, cheap, brushless |
| Variable speed, industrial | Induction + VFD | Mature control ecosystem |
| Positioning | Stepper or servo | Step honesty vs closed-loop accuracy |
| High speed, compact | Universal or BLDC | Power density |
| Traction legacy | Series DC / induction | Torque character vs maintenance |
| Precision synchronous | Synchronous motor | Exact speed, pf control |

Start from duty (speed class, control class, environment), finish at machine. Nameplate data validates the choice afterwards. Justified selection earns more than memorised lists.


DC shunt: near-constant, field weakening upward (Chapter 9). Induction: slip-dependent, VFD-flexible (Chapter 10). Synchronous: locked to grid; exciter adjusts pf only (this chapter). Universal: series droop, voltage-controlled easily. Stepper: discrete steps; speed is pulse frequency. Servo: whatever the loop commands, within torque/speed envelope. Each family anchors speed to a different physical reference. Confusing references (expecting slip in synchronous machines) is the classic error. State the reference first in every speed-control answer.

Universal motors win handheld tools and appliances where AC supply and speed control matter more than brush life. Steppers win open-loop positioning at modest speeds and torques. Servos win accuracy-critical axes at higher cost. BLDC/PMSM win efficiency-and-life-critical drives (fans, EVs, drones). Reluctance types win extreme-speed reliability niches. Table-reading questions invert the matrix above: given symptoms, name the machine family. Humming induction single-phase (failed capacitor), sparking universal (worn brushes), silent stepper losing counts (overload mid-move): symptom diagnosis is a graduate skill this chapter seeds.



### 11.3.15 Generation mix and inertia

Grid electricity still comes overwhelmingly from synchronous alternators. Hydro, thermal, nuclear and geothermal prime movers all drive them. Wind turbines feed through converters (doubly-fed or full) decoupling shaft speed. Solar PV inverts DC directly; no rotating machine at the panel. Batteries invert likewise. Synchronous inertia from rotating machines historically stabilised frequency. Inverter-dominated grids now synthesise inertia electronically (grid-forming controls). BEE graduates will meet both worlds. Chapter 11 covers the rotating half. Grid codes increasingly specify fault ride-through for converters on par with alternators.

### 11.3.16 Synchronising conditions

Synchronising a generator to a live bus demands: same voltage magnitude, same frequency (with slight slip for phase sweeping), same phase sequence, and phase coincidence at contact closure. Lamp methods (dark-lamp and bright-lamp) visualise phase windows on the bench. Modern synchroscopes automate the approach; automatic synchronisers close breakers at the computed instant.

Mismatched voltage causes circulating reactive surges. Wrong sequence parallels two rotating fields opposed — mechanical destruction. Large grids synchronise continuously through power-system stabilisers and governors sharing droop (Section 11.3.16). BEE practical scope is the four conditions and the lamp method logic. Appendix B does not parallel alternators; the theory questions stand alone.



### 11.3.17 Power versus load angle `[Advanced Extension]`

**Worked Example 11.7 — the sine law in watts.**

**Problem:** Single-phase equivalent of Example 11.4: terminal `V = 230 V`, generated emf `Ef = 263 V`, synchronous reactance `Xs = 5 Ω` (resistance neglected for the power-angle skeleton). Find the power at the given load angle and the pull-out power.

```
single-phase skeleton: V=230V, Ef=263.06V, Xs=5Ω (Ra neglected)
P = V·Ef/Xs · sinδ at operating angle
```

Plan: sine law with the given δ from the operating point.


**Solution:**

1. `Power transferred: P = (V·Ef/Xs)·sinδ = (230 × 263/5)·sinδ = 12100.7094·sinδ W`. At the given load angle δ = 8.7462° (Worked Example 11.4): `P = 12100.7094 × sin(8.7462°) = 1840.0 W` (check: `V·I·pf = 230 × 10 × 0.8 = 1840 W`).

2. δ = 20°: `P = 4140 W`.

3. δ = 30°: `P = 6050 W`.

4. δ = 45°: `P = 8560 W`.

5. δ = 90°: `P = 12100.7094 W` (pull-out ceiling).

6. Normal machines operate at modest δ (20–30°) leaving 2–3× torque margin to pull-out (1.6–2.9× over the wider 20–40° band).

7. Mechanical input surplus advances δ; synchronising torque (the sine slope) restores balance. Hunting (Section 11.3.6) is oscillation about whatever δ equilibrium the load demands.

8. Resistance and saturation refine the skeleton in machines courses, and the sine shape with its 90° ceiling survives those refinements. Saliency (two-reactance model) is different: the reluctance term shifts the pull-out peak below 90°, toward 45° as it grows (Section 11.2.3).

**Engineering check:** P at a given δ and the pull-out value are two substitutions of the sine law. ✓



One table replaces the former ladder drills. With `Pmax = 12100.7094 W`:

| δ | sinδ = P/Pmax | P (W) | dP/dδ = Pmax·cosδ (W/rad) |
|---|---|---|---|
| 20° | 0.3420 | 4138.7 | 11400 |
| 30° | 0.5000 | 6050.4 | 10500 |
| 45° | 0.7071 | 8556.5 | 8556.5 |
| 60° | 0.8660 | 10500 | 6050.4 |
| 75° | 0.9659 | 11700 | 3131.9 |
| 90° | 1.0000 | 12100 | 0 |

Stiffness `dP/dδ` falls to zero at pull-out: the machine is stiffest near δ = 0 and marginal near 90°, which is why operating points sit at modest δ with the margin factor of Worked Example 11.8.

### 11.3.18 Exciters and automatic voltage regulators

Static exciters rectify AC auxiliary power into field DC with fast thyristor control. Brushless exciters mount the rectifier on the shaft, eliminating slip rings at the cost of rotating electronics. Automatic voltage regulators close the loop on terminal voltage, holding schedule against load reactive swings.

Power-system stabilisers inject damping signals into the exciter to suppress hunting oscillations (Section 11.3.6). Field forcing capability (ceiling voltage multiples) determines fault-support depth during grid disturbances. BEE scope: name the blocks (source, rectifier, AVR) and their jobs. Exciter response speed is why synchronous condensers react faster than switched capacitor banks to voltage sags.

### 11.3.19 Pull-out margin worked

**Common trap:** P(θ) uses per-phase V, Ef, Xs consistently (×3 at the end for three-phase). (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.8 — margin at thirty degrees (compact drill).**

**Problem:** Pull-out `12100.7094 W` at δ = 90°; operating point δ = 30° at `6050 W`. Margin factor.

```
pull-out 12100 W at δ=90°; operating 6050.4 W at δ=30°
margin factor = Pmax/Poperating
```

Plan: margin is a ratio — how much headroom to pull-out.


**Answer:** `12100.7094/6050 = 2` — doubling load from this point reaches pull-out exactly; excitation boost raises pull-out with Ef.

**Engineering check:** Steady margin 2× is the healthy selection zone.
### 11.3.20 Black-start awareness

Grid restoration energises blocks from hydro or designated black-start units whose exciters and governors establish voltage/frequency islands. Synchronous condensers and hydro units anchor restoration islands because they synthesise voltage stiffly (Section 11.3.18 exciter note). Inverter-based resources increasingly qualify with grid-forming controls. BEE scope: vocabulary only (island, black start, cranking path).

### 11.3.21 Generated emf behind larger reactance `[Advanced Extension]`

**Common trap:** pull-out margin is Pmax/P at the operating point, not δ alone. (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.9 — eight ohms of synchronous reactance (compact drill).**

**Problem:** `V = 230∠0° V`, `I = 15∠+36.9° A` (0.8 leading), `Xs = 8 Ω`. Ef and δ; contrast lagging.

```
V=230∠0°, I=15∠+36.87°A (0.8 leading), Xs=8Ω
Ef = V + jXs·Ia (generator ref) — leading current rotates drop the other
way
```

Plan: same formula, opposite sign of angle — contrast magnitude/δ.


**Answer:** `Ef = 158 + j96 = 184.88∠31.28° V` (< V, underexcited); check `P = 2760 W`/phase. Lagging inflates Ef above V instead.

**Engineering check:** Leading pf deflates Ef below terminal voltage.

![Figure 11.3: Power-angle curve P(δ) with pull-out at δ = 90°](../../06_BOOK_ASSETS/figures/fig40_power_angle.png)

### 11.3.22 Leading-pf motor duty worked

**Common trap:** leading current rotates jXsIa the other way — Ef deflates below V (underexcited). (See also the Common Errors Clinic, Section 11.4.)

**Worked Example 11.10 — pf 0.9 leading duty (compact drill).**

**Problem:** Three-phase motor, 9200 W, 400 V line, pf 0.9 leading. Line current and absorbed Q; unity-pf comparison.

```
3-phase motor 9200 W, 400 V, pf 0.9 leading
IL = P/(√3·VL·pf); absorbed Q = −P·tanφ (leading => negative)
```

Plan: leading pf absorbs negative vars; unity comparison scales I.


**Answer:** `I = 14.8 A`; `Qabs = −4460 var` (supplies 4.46 kvar lagging to bus). Unity pf: `13.3 A` — var support costs +11% current, +23% I<sup>2</sup>R heating.

**Engineering check:** V-curve right arm: fixed kW, excitation past unity minimum.

![Figure 11.4: Synchronous machine V-curves](../../06_BOOK_ASSETS/figures/fig20_synchronous_vcurve.png)

### 11.3.23 Pull-in to synchronism

Pull-in to synchronism after damper-cage run-up requires load angle capture within the swing energy the field can absorb. Reduced-voltage starting lengthens run-up but weakens pull-in torque (damper run-up torque follows the voltage-squared family, Chapter 10 star ratios; synchronising pull-in torque falls linearly with voltage at fixed field). VFD starting eliminates the hazard class entirely by ramping frequency from standstill (Section 11.3.12 BLDC contrast for PM machines; synchronous drives follow analogous ramps). Nameplate pull-in torque figures guard application selection for compressor duties.

**Common trap:** leading pf absorbs negative Q; current magnitude uses |pf| but vars carry the sign. (See also the Common Errors Clinic, Section 11.4.)

## 11.4 Common errors clinic

- **Slip language on synchronous machines.** No slip in steady state. Load angle moves instead.
- **V-curve inversion.** Overexcited draws leading current. Check axis labels.
- **Stepper missed steps invisible.** Open-loop risk. Feedback or margin required.
- **Universal motor on AC saturation ignored.** Laminated cores mandatory.







## 11.5 Chapter summary

- `f = PN/120`. Synchronous speed depends only on frequency and poles.
- Alternator: rotating field, stationary armature, AVR holds voltage.
- Synchronous motor: locked speed, V-curves for power-factor control.
- Stepper step angle: VR `360°/(m·Nr)`; hybrid (unipolar or bipolar) `360°/(2·m·Nr)`.

## 11.6 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P11.1** Find generated frequency: 4 poles at 1500 rpm. `[A]`
- **P11.2** A round-rotor alternator has `Pmax = 36000 W`. Find the synchronising power coefficient (stiffness) at δ = 30°. `[A]`
- **P11.3** Variable-reluctance stepper: `m = 3` phases (unipolar drive), `Nr = 12` rotor teeth. Find step angle and steps per revolution. `[A]`
- **P11.4** Limiting case: as δ → 90°, what happens to the synchronising stiffness dP/dδ, and what does that mean physically? `[A]`
- **P11.5** Under-excited alternator at fixed load: does it deliver or absorb reactive power? `[A]`

**Section B — standard.**
- **P11.6** Synchronous motor shaft power 3 kW at 1000 rpm. Find torque. `[B]`
### Tier B — Standard university mastery `[B]`

- **P11.7** A three-phase generator delivers 15 kW at 0.8 pf lagging, `Vph = 230∠0° V`, `Xs = 2 Ω/phase`. Find Ef magnitude and angle. `[B]`
- **P11.8** Find frequency: 10 poles at 600 rpm. `[B]`
- **P11.9** Alternator phase: `f = 50 Hz`, peak flux 0.01 Wb, 200 turns, winding factor `kw = 1`. Find generated emf per phase. `[B]`
- **P11.10** Find synchronous angular speed for a 2-pole, 50 Hz machine in rad/s. `[B]`
- **P11.11** Bipolar hybrid stepper: 2 phases, Nr = 50. Find the step angle using the bipolar formula. `[B]`
- **P11.12** Per phase: `V = 230∠0° V`, `Ef = 300∠30° V`, `Xs = 2 Ω`. Find total reactive power Q3φ. `[B]`
- **P11.13** Per phase: `V = 230 V`, `Ef = 280 V`, `Xs = 2 Ω`, δ = 20°. Find total active power. `[B]`

**Section C — extension.**
- **P11.14** (a) Find synchronous speed and rotor mechanical angular speed for a 6-pole generator at 60 Hz. (b) A bipolar hybrid stepper has 24 rotor teeth and 4 phases. Find its step angle. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P11.15** Torque is 20 N·m at 1000 rpm. Find mechanical power in kW. `[C]`
- **P11.16** A bipolar hybrid stepper has 50 rotor teeth and 5 phases. Find the full-step angle. `[C]`
- **P11.17** For P11.11, find steps per revolution. `[C]`
- **P11.18** Derive `P3φ = (3·V·Ef/Xs)·sinδ` from `S = 3·V·I*` with `I = (Ef∠δ − V∠0)/jXs`, and evaluate stiffness at δ = 20° for Pmax = 96600 W. `[C]`
- **P11.19** Design: choose Xs so that Pmax ≥ 150 kW with `V = 230 V`, `Ef = 280 V` per phase. `[C]`

- **P11.20** Per-phase synchronous motor: `V = 230∠0° V`, `Xs = 8 Ω`, draws 3000 W at 0.8 pf. Find |Ef| (motor convention `V = Ef + jXs·Ia`) at 0.8 lagging and at 0.8 leading, same watts. `[C]`
- **P11.21** BLDC drive: 36 V, `ke = kt = 0.12` (SI), winding 1.2 Ω. At what speed does it deliver 0.6 N·m, and what are E, I and converted power there? `[C]`
Answers to all problems are in Appendix C.

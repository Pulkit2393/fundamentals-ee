# Chapter 9 — Electromechanical Energy Conversion and DC Machines

DC machine as generator and motor, EMF/torque relations, back EMF, starter need. — shunt/series/compound types, speed control. `[Advanced Extension]` — armature reaction awareness, power-stage bookkeeping.

### Why This Matters

One equation pair runs both directions of electromechanical conversion: force on a mutually perpendicular conductor, F = Bil, and motional emf, e = Blv. Feed current in and the machine motors; turn the shaft and it generates, the same copper, iron, and flux doing the converse job. DC machines built industry on that reversibility and on speed control no other early machine matched, paying for it with a mechanical commutator and brushes that wear, spark, and demand maintenance. This chapter derives torque and generated emf from the two laws, then confronts commutation honestly.

## 9.0 One machine, two directions

A DC machine converts between electrical and mechanical power. This chapter will identify the parts of the DC machine and what each one does. Driven mechanically, it generates. Driven electrically, it motors. The same windings, core and commutator serve both directions. This chapter starts from conductor physics. Force and motional emf explain both directions with one pair of equations. Machine equations and efficiencies follow.

## 9.1 Force on a conductor and motional emf

A straight conductor carrying current `i`, length `l`, in field `B`, mutually perpendicular, experiences force (in general `F = B·i·l·sinθ`, θ the angle between `i` and `B`):

```
F = B i l        newtons, perpendicular to both B and i
```

A conductor moving at velocity `v` across the field, motion perpendicular to `B`, develops motional emf (in general `e = B·l·v·sinθ`, θ the angle between `v` and `B`):

```
e = B l v        volts
```

Fleming's left-hand rule gives force direction for motors. Fleming's right-hand rule gives induced emf direction for generators. Both rules are worth memorising before the quantitative laws. Here they attach to quantitative laws.

**Worked Example 9.1 — force.**

**Problem:** `B = 0.8 T`, `i = 10 A`, `l = 0.5 m`, mutually perpendicular. Find the force on the conductor.

**Solution:**

1. `F = 0.8 × 10 × 0.5 = 4 N`.

**Engineering check:** Scaling check: force is linear in each of B, i and l, so halving the length to 0.25 m would halve the force to 2 N ✓.

![Figure 9.1: DC machine schematic](../../06_BOOK_ASSETS/figures/fig12_dc_machine_schematic.png)


**Worked Example 9.2 — motional emf.**

**Problem:** `B = 0.5 T`, `v = 20 m/s`, `l = 0.4 m`. Find the motional emf.

**Solution:**

1. `e = 0.5 × 20 × 0.4 = 4 V`.

**Engineering check:** Power audit: mechanical power F·v = B·i·l·v equals electrical power e·i exactly, so energy conservation holds with no term missing ✓.

Power check ties the pair together. Mechanical power `F v` equals electrical power `e i`: `F v = (B i l) v` and `e i = (B l v) i`. Both are `B i l v`. Energy conservation holds exactly. Every DC machine design is this identity repeated over many conductors.

**Torque from co-energy (bridge to Chapter 7).** The `T = kΦ·Ia` law of this chapter is the conductor-level view of `T = ∂W'm/∂θ` at fixed current (Section 7.6.2): slotted iron teeth moving through the air-gap field change the magnetic co-energy with rotor position, and the derivative is the torque — acting on teeth as well as on the conductors in them. The two views agree numerically; the co-energy view explains why torque persists (with ripple) even when conductor force geometry is awkward, and why reluctance machines (Chapter 11) produce torque with no rotor-conductor force at all — the co-energy gradient acts on the salient iron itself.

## 9.2 DC generator

Rotation cuts flux, inducing emf in armature conductors. A commutator rectifies alternating conductor emfs into DC at the brushes. Generated emf for a complete armature is:

```
Eg = (P/A) × Φ × Z × N / 60
```

`P` = poles, `A` = parallel paths, `Φ` = flux per pole (Wb), `Z` = total conductors, `N` = speed in rpm. Wave winding has `A = 2`. Lap winding has `A = P`.

**Worked Example 9.3 — generated emf.**

**Problem:** 4-pole wave-wound machine: `P = 4`, `A = 2`, `Φ = 0.02 Wb`, `Z = 500`, `N = 1500 rpm`. Find the generated emf Eg.

**Solution:**

1. `Eg = (4/2) × 0.02 × 500 × 1500/60 = 500 V`.

2. Doubling speed doubles emf at fixed flux.

**Engineering check:** Load current then demagnetises slightly by armature reaction (extension note). ✓

### 9.2.1 Excitation types

Field excitation classifies generators. Separately excited: independent field supply. Shunt: field parallels the armature, near-constant voltage. Series: field carries load current, voltage rises steeply with load. Compound: field combines shunt and series turns (cumulative or differential). Self-excited machines need residual magnetism to build up voltage. Cumulative compounding flattens the external characteristic for constant-voltage duty.

### Core Derivation — DC generator EMF Eg = (ΦZN/60)·(P/A)

The generated EMF is one conductor's average emf multiplied by the conductors in series per parallel path. Build it in that order.

1. In one revolution, a single armature conductor cuts every pole once, sweeping flux linkage `P·Φ` (P poles, Φ webers per pole).

2. One revolution takes `60/N` seconds at N rpm, so the average emf per conductor is flux linkage over time: `e_avg = P·Φ·N/60` volts.

3. The Z armature conductors are divided into A parallel paths, so each path contains `Z/A` conductors in series.

4. Series emfs add: `Eg = (Z/A)·(P·Φ·N/60) = (Φ·Z·N/60)·(P/A)`.

Wave winding (A = 2) suits high-voltage low-current machines; lap winding (A = P) suits low-voltage high-current machines — naming the application completes the selection reasoning.

### 9.2.2 Self-excitation and critical field resistance

A shunt generator needs no external exciter: residual flux in the poles generates a small emf `E0` at speed, that emf drives current through the parallel field winding, the current strengthens the flux, and the strengthened flux generates more emf — voltage bootstraps itself upward along the open-circuit characteristic (OCC) until the field-resistance line `Eg = If·Rf` meets the saturation curve. Two conditions govern whether buildup happens at all. Polarity must aid the residual flux (reverse the field connections or prime the field briefly if it does not).

And `Rf` must lie below the critical resistance `Rcrit`, the slope of the tangent to the OCC at the origin: above `Rcrit` the resistance line never catches the curve and voltage stalls near `E0`; below it, buildup proceeds to the intersection point, where saturation caps further rise. Higher speed raises the critical resistance in proportion: the OCC stretches vertically with speed at fixed field current, so its initial slope `dE/dIf` steepens and `Rcrit` (that slope) grows with speed — buildup gets easier, not harder, as speed rises, which is why a machine that fails to build up when cranked slowly succeeds at rated speed. Compounding and separate excitation (Section 9.2.1) are arrangements for controlling exactly this equilibrium.

## 9.3 DC motor

Supply voltage drives current into armature conductors. Forces on conductors produce torque. Rotation induces back emf `E_b` opposing the supply. Armature circuit equation becomes:

```
V = E_b + I_a R_a
I_a = (V - E_b)/R_a
```

Power flow has three stages. Electrical input (armature circuit): `P_in = V I_a` (for a shunt motor the overall supply input adds the field power `V·I_f`). Armature copper loss: `P_cu = I_a^2 R_a`. Electromechanical power: `P_m = E_b I_a`. Shaft power subtracts iron, friction and windage losses. Torque follows from `P_m = T ω`.

**Worked Example 9.4 — torque from back-emf power.**

**Problem:** Back emf 200 V, armature current 10 A, speed 1500 rpm. Find the mechanical power developed and the torque.

**Solution:**

1. Mechanical power developed: `P_m = 200 × 10 = 2000 W`.

2. Angular speed: `ω = 1500 × 2π/60 = 157.0796 rad/s`.

```
Torque: T = 2000/157.0796 = 12.7324 N·m
```

**Engineering check:** At doubled speed the same mechanical power would halve the torque, since torque is power divided by angular speed ✓.

### 9.3.1 Why a starter is mandatory

At standstill, `E_b = 0`. Direct switching would draw `V/R_a`, easily ten times rated current. Windings overheat and supply dips. A starter inserts extra resistance at start. Steps are cut out as speed and back emf rise. Modern drives replace the starter rheostat electronically. The physics does not change.

**Worked Example 9.5 — starting current problem.**

**Problem:** Machine data: `V = 250 V`, `R_a = 1.2 Ω`, running back emf `E_b = 244 V`. Find the running armature current and the starting current at standstill.

**Solution:**

1. `Running with E_b = 244 V: I_a = (250 − 244)/1.2 = 5 A`.

2. At standstill without a starter: `I_a = 250/1.2 = 208.3333 A` — over forty times running current, because back emf (the machine's own brake) is zero at `ω = 0`.

3. A fortyfold excess explains the starter requirement: Section 9.3's stepped starter inserts resistance that the back emf progressively replaces as speed rises.

**Engineering check:** Armature copper loss running: `5^2 × 1.2 = 30 W` — a 6 V drop on 250 V, i.e. 2.4 percent of terminal volts in the winding, the realistic scale a `12 Ω` armature (60 V drop at 5 A) would have destroyed. ✓

![Figure 9.2: DC machine equivalent circuits: separately excited, shunt and series](../../06_BOOK_ASSETS/figures/fig34_dc_equivalents.png)


### Core Derivation — DC motor electromagnetic torque T = (1/2π)·Φ·Z·Ia·(P/A)

Torque is generated power divided by angular speed. Substituting the EMF from Section 9.2 makes the speed cancel — that cancellation is the point of the derivation.

1. The electrical power converted in the armature is `Pm = Eg·Ia`, where Ia is the total armature current.

2. Angular speed at N rpm is `ω = 2πN/60` rad/s, and electromagnetic torque is `T = Pm/ω`.

3. Substitute Eg from Section 9.2: `T = [(Φ·Z·N/60)·(P/A)·Ia] / (2πN/60)`.

4. N cancels exactly: `T = (1/2π)·Φ·Z·Ia·(P/A)` newton-metres, with Φ in webers and Ia in amperes.

5. At fixed flux (separately excited or shunt machine below saturation), torque is directly proportional to armature current — the linear control law behind every DC drive.

Show the cancellation explicitly: substituting numbers first hides the ΦZN/60 structure that proves the law.

**Worked Example 9.6 — coupled electromechanical dynamic model.**

**Problem:** Shunt motor: `V = 230 V`, `Ra = 0.2 Ω`, `La = 0.002 H`, constant `kΦ = 1.4069 N·m/A` (Section 9.7.15), inertia `J = 0.5 kg·m^2`, friction coefficient `B = 0.02 N·m·s/rad`, constant load torque `TL = 50 N·m`. The coupled model is `va = La·dia/dt + Ra·ia + kΦ·ω` and `J·dω/dt + B·ω = kΦ·ia − TL`. Find the steady speed and armature current, and both time constants.

**Solution:**

1. Steady state (derivatives zero): `230 = 0.2·Ia + 1.4069·ω` and `1.4069·Ia = 50 + 0.02·ω`.

2. From the mechanical equation: `Ia = (50 + 0.02·ω)/1.4069`. Substitute into the electrical equation: `230 = 0.14216·(50 + 0.02·ω) + 1.4069·ω = 7.1078 + 1.4097·ω`.

3. `ω = (230 − 7.1078)/1.40974 = 158.1084 rad/s` (1509.8 rpm). Then `Ia = (50 + 0.02 × 158.1084)/1.4069 = 37.7867 A`.

4. Electrical time constant: `τe = La/Ra = 0.002/0.2 = 0.01 s`. Mechanical time constant: `τm = J/(B + kΦ^2/Ra) = 0.5/(0.02 + 1.4069^2/0.2) = 0.5/9.917 = 0.0504 s`. The electrical transient is five times faster than the mechanical one (`τe = 0.01 s` against `τm = 0.0504 s`), so the decoupled `τm` formula gives the right order of magnitude — the Engineering check shows it is only rough.

**Engineering check:** Back-emf audit: `kΦ·ω = 1.4069 × 158.1084 = 222.44 V` plus `Ia·Ra = 7.56 V` equals the 230 V supply. The true coupled eigenvalues of `(La·s + Ra)(J·s + B) + (kΦ)^2 = 0` are `s = −27.2465 /s` and `s = −72.7935 /s` (both real): the slow root (−27.25 /s) lies within about 37% of the decoupled mechanical rate `1/τm = 19.84 /s` and the fast root (−72.79 /s) within about 27% of the electrical rate `1/τe = 100 /s`: the separation is real (roots a factor 2.7 apart) but approximate. ✓

## 9.4 Efficiency stages

Generator efficiency: output electrical over input mechanical. Motor efficiency: output shaft over input electrical. Loss separation matters more than the headline percentage. Copper losses vary with load squared. Iron and mechanical losses are near-constant at fixed speed and flux.

**Worked Example 9.7 — motor efficiency.**

**Problem:** Electrical input 2500 W, armature copper loss 150 W, iron plus mechanical loss 100 W. Find the motor efficiency.

**Solution:**

1. Armature copper loss 150 W. Iron plus mechanical loss 100 W.

2. Shaft power: `2500 - 150 - 100 = 2250 W`.

**Engineering check:** Efficiency: `2250/2500 = 90%`. ✓

## 9.5 Speed control

Motor speed obeys `N ∝ E_b/Φ`, and `E_b ≈ V` when resistance drop is small. Three classical methods follow. Armature-resistance control wastes power in a rheostat. Below-rated speeds only. Field-flux control weakens flux for above-rated speeds. Range is limited by commutation. Armature-voltage control is efficient and wide-range. Modern drives use it.

**Worked Example 9.8 — field weakening.**

**Problem:** Flux reduced by 20 percent at fixed armature voltage, starting from a 1000 rpm operating point. Find the new speed at the reduced flux.

**Solution:**

1. Speed factor becomes `1/0.80 = 1.25`.

2. A 1000 rpm operating point moves to about 1250 rpm, resistance drop neglected.

**Engineering check:** Torque capability falls with flux at fixed current. ✓

## 9.6 Armature reaction awareness `[Advanced Extension]`

Armature current creates its own mmf. It distorts main flux under the poles. Net flux falls slightly and shifts. Sparking risk rises at the commutator. Compensating windings and interpoles counteract distortion in large machines. BEE scope needs recognition, not design equations. Appendix-style depth here would exceed first-year syllabus needs.

## 9.7 Deep dives


### 9.7.1 Terminal droop worked

**Worked Example 9.9 — terminal droop.**

**Problem:** Generated emf 250 V (flux and speed fixed), armature resistance 0.1 Ω, brush drop 2 V, load 100 A. Find the terminal voltage under load.

**Solution:**

1. Armature resistance drop: `100 × 0.1 = 10 V`. Brush drop: 2 V.

2. Terminal voltage: `250 - 10 - 2 = 238 V`.

3. Droop from no-load: `(250 - 238)/250 = 4.80%`.

4. Shunt compounding (series field aiding) cancels droop by boosting flux under load.

**Engineering check:** External characteristic flattening is compounding's whole purpose. ✓

![Figure 9.3: DC machine torque-speed characteristics compared](../../06_BOOK_ASSETS/figures/fig35_dc_torque_speed.png)


### 9.7.2 Pioneer spotlight: Gramme and Siemens

Zénobe Gramme's ring armature (early 1870s) made DC generation practical. Werner von Siemens demonstrated the dynamo-electric principle at scale. Reversibility (same machine motors or generates) was shown experimentally within years. Chapter 9 equations are their machines, algebraised.

### 9.7.3 Common errors clinic

- **Starterless switching.** Standstill current is ruinous (Example 9.5).
- **Confusing `E_b` sign.** Back EMF opposes supply in motoring.
- **Torque from shaft speed with electrical power.** Use developed power `Eb·Ia` divided by the actual angular speed `ω`.
- **Field open-circuit on running shunt motor.** Overspeed danger. Appendix B warns again.
- **Efficiency stage mixing.** Separate copper, iron, mechanical losses.




### 9.7.4 Commutation and commutator care

Coils shorted by brushes must reverse current without sparking. Armature reaction distorts flux at the commutator zone. Interpoles add compensating mmf in larger machines. Excessive sparking signals overload, worn brushes or weak fields. BEE scope: recognise causes and remedies qualitatively.

Healthy commutator: smooth, evenly coloured bars, no threading or burning. Threading (grooves) follows abrasive brush dust; burning follows overload or brushgear misalignment. Skimming/undercutting restores geometry in overhaul practice beyond BEE scope. Brush spring pressure sets contact drop stability — the 2 V brush allowance in Example 9.9 droop arithmetic assumes healthy gear.



### 9.7.5 Concept check

**Q1.** Generator emf proportional to? **Answer:** Flux × speed (with machine constant).
**Q2.** Motor torque from? **Answer:** `E_b I_a / ω`.
**Q3.** Shunt motor speed on load? **Answer:** Slight fall (armature drop).
**Q4.** Cumulative compound? **Answer:** Series field aids shunt; flat characteristic.

### 9.7.6 Torque from developed power

**Worked Example 9.10 — electromagnetic torque.**

**Problem:** Motor: back EMF `Eb = 220 V`, armature current `Ia = 50 A`, speed 1500 rpm. Find the developed power and the electromagnetic torque.

**Solution:**

1. Developed (electromagnetic) power: `Pm = Eb·Ia = 11000 W`.

2. Angular speed: `ω = 1500 × 2π/60 = 157.0796 rad/s`.

```
Torque: T = Pm/ω = 11000/157.0796 = 70.0282 N·m
```

3. Shaft torque is slightly less (friction and windage subtracted).

4. Torque formula `T ∝ Φ·Ia` hides inside that division.

5. Double the flux at fixed Ia, Eb also doubles (same speed) — power doubles, torque doubles.

6. Speed is the exchange rate between watts and newton-metres.

7. Never divide electrical input power (V·I) by speed for torque: copper loss is not torque.

8. Use Eb·Ia (developed power) or shaft output power consistently.

**Engineering check:** Appendix B L10 efficiency runs follow this exact chain. ✓

### 9.7.7 Series motor character

Unsaturated series motor: `Φ ∝ Ia`, so `T ∝ Ia^2`. Starting torque is enormous for its frame size — traction and hoists love it. Speed inversely tracks load: unload a series motor and it races dangerously. Never belt-drive a series motor where belt breakage means runaway.

Saturation softens the square law toward linear at high Ia. Universal motors (Chapter 11) are laminated series motors for AC duty. DC traction heritage: tram, trolleybus, early metro stock. Modern metro stock favours induction drives; series knowledge remains core material. Speed control by field diverter or armature resistance parallels shunt methods with reversed effect sizes.


### 9.7.8 Compounding external characteristics

Shunt: droop (Section 9.7.1). Series: rising characteristic, unstable for constant-voltage duty. Cumulative compound: series turns aid shunt — flat or rising terminal curve. Differential compound: series turns oppose — steep droop, suits welding sources. Level compounding trims exactly flat at rated load. Over-compounding raises voltage with load to feed long lines. Welding generators deliberately droop: current limits itself as arc shortens. Each compounding choice is an external-characteristic specification. Read the curve shape, name the compounding.


### 9.7.9 Braking methods

Dynamic braking: disconnect armature from supply, connect braking resistor. Back EMF drives current through resistor; torque reverses; kinetic energy becomes heat. Regenerative braking: raise Eb above supply (overspeed or field boost); power flows back. Plugging: reverse supply polarity while rotating. Violent, effective, rarely used. Modern drives blend regenerative and resistive braking electronically. Aircraft and elevators depend on controlled braking categories. BEE scope: energy path bookkeeping for each method. Stopping energy is never destroyed; it is relocated as heat or returned electricity.


### 9.7.10 Efficiency test methods

Direct loading wastes power in the load bank. Swinburne test (no-load) extrapolates losses to any load: fast, approximate, ignores stray-load variation. Hopkinson test (back-to-back pair) circulates power: economical, needs two identical machines. Brake test measures shaft output directly: definitive, wasteful, small machines only. Retardation test separates friction/windage from iron loss. Each method trades accuracy against energy cost. Appendix B uses direct methods at bench scale. Large-machine acceptance testing still debates these classical methods in standards committees.

### 9.7.11 Speed control methods recap

Three handles exist: armature voltage, field flux, armature resistance. Voltage control: smooth, efficient, needs a variable source (Ward-Leonard historically, electronic drives today). Flux control: weakening raises speed above rated. Shunt machines use a field rheostat; series machines use diverter or tapped field windings (strengthening is thermally limited in both). Resistance control: simple, wasteful, drooping. Legacy crane duty.

Modern practice pairs voltage control (below base speed, constant torque) with flux weakening (above base speed, constant power). The torque-speed envelope becomes rectangular: full torque to base, full power beyond. AC drives (Chapters 10-11) replicate the envelope with frequency and voltage scaling. A complete answer names the handle, direction of effect, and efficiency cost in one breath. Series motors add diverter and tap field windings as extra handles.


### 9.7.12 Starter steps and protection

Starter steps bound current between a safe peak and a torque-sufficient floor. Timing relays or back-EMF contactors advance steps automatically. No-volt release drops the starter on supply failure, preventing surprise restart. Overload relays trip on sustained excess current. Field-discharge resistors guard inductive energy (Chapter 3) when field circuits open under control. Overspeed protection watches shunt motors against field failure (Section 9.7.3 clinic). Appendix B repeats this at bench scale in Experiment L10 precautions and the machine-experiments care points: verify field circuit integrity before energising any running shunt machine. Protection is control philosophy expressed in hardware.

### 9.7.13 Series motor speed-load shape

**Worked Example 9.11 — why series speed collapses under load.**

**Problem:** Unsaturated series motor. Point A: `Ia = 20 A`, flux proportional to 1 unit, `Eb = 200 V`. Point B: `Ia = 40 A`, flux proportional to 2 units, `Eb = 190 V`. Find the speed ratio between the two operating points.

**Solution:**

1. Speed proportional to Eb/Φ: `200/1 = 200` (relative).

2. Point B: `Ia = 40 A`, flux doubles (unsaturated), terminal losses trim `Eb` to 190 V. Speed factor: `190/2 = 95` (relative).

3. Speed ratio B/A: `95/200 = 0.475`. Doubling current roughly halves speed.

4. Torque ratio over the same step: `T ∝ Φ·Ia` gives `2 × 2 = 4` times. Traction character in two ratios: quadruple torque, half speed.

5. Saturation softens both ratios at heavy currents; armature resistance trims Eb further.

6. Unload the machine toward zero current and flux vanishes with it — speed races toward destruction (Section 9.7.7). Series motors are never run unloaded or belt-broken.

**Engineering check:** State the two proportionalities (`T ∝ Ia^2` unsaturated; `N ∝ Eb/Φ`) before numbers. ✓


### 9.7.14 Armature reaction

Load current mmf distorts the main flux pole-to-pole (cross-magnetising) and weakens it net at heavy load (demagnetising component in saturated designs). Consequences stack: flux distortion shifts the neutral axis (brush shift historically compensated), sparking worsens at the commutator (Section 9.7.4), generated EMF falls slightly beyond resistance droop. Interpoles restore local commutating flux in larger machines. Compensating windings cancel armature mmf outright in premium designs. Generator terminal droop (Section 9.7.1) deepens under reaction; compounding (Section 9.7.8) compensates. A complete answer lists four items: distortion, weakening, sparking, remedies.

### 9.7.15 Shunt torque-speed ladder unified

The droop method of Worked Example 9.6 and the torque identity `T = Eb·Ia/ω` together price every load point of a shunt motor. One worked audit first, then the ladder it belongs to — the per-point drills collapse into a single comparative table because flux is constant and only `Eb` sags.

**Worked Example 9.12 — forty-five amperes, droop and torque together.**

**Problem:** Shunt motor of Worked Example 9.6 (230 V, Ra = 0.2 Ω, flux constant) at `Ia = 45 A`, 1500 rpm class (`ω = 157.0796 rad/s`). Find Eb, the speed ratio and the developed torque at 45 A.

**Solution:**

1. Back EMF: `Eb = 230 − 45 × 0.2 = 221 V`; speed ratio to ideal no-load: `221/230 = 0.9609`.

2. Developed power: `221 × 45 = 9945 W`. This operating point sits in the 1500 rpm class (`ω = 157.0796 rad/s` at 45 A), so developed torque is `T = 9945/157.0796 = 63.3118 N·m`.

3. Torque constant: `kΦ = T/Ia = 63.3118/45 = 1.4069 N·m/A`. At any other current the speed sags with back EMF (`ω = ωNL·Eb/V`, with ideal no-load speed `ωNL = 163.4765 rad/s`), so `kΦ` remains exactly 1.4069 N·m/A at every row of the table below — the constant-flux machine has one torque constant, not a falling sequence.

**Engineering check:** Shaft torque subtracts friction and windage (a few percent at this frame size), so a 63 N·m-class load at 1500 rpm sits comfortably inside this operating point; breakaway checks use the starting groups instead. ✓

| Ia (A) | Eb (V) | ω (rad/s) | Speed ratio | Pdev (W) | T (N·m) | kΦ (N·m/A) |
|---|---|---|---|---|---|---|
| 25 | 225 | 159.9227 | 0.9783 | 5625 | 35.1732 | 1.4069 |
| 30 | 224 | 159.2119 | 0.9739 | 6720 | 42.2079 | 1.4069 |
| 45 | 221 | 157.0796 | 0.9609 | 9945 | 63.3118 | 1.4069 |
| 60 | 218 | 154.9473 | 0.9478 | 13080 | 84.4158 | 1.4069 |

Reading the ladder: torque is exactly proportional to armature current — `T = kΦ·Ia` with `kΦ = 1.4069 N·m/A` constant at every row — because the speed at each row is the sagging speed `ω(Ia) = ωNL·Eb(Ia)/V`, not a fixed 157.0796 rad/s. Dividing `Eb·Ia` by one constant speed would invent a shrinking `kΦ` that the physics does not contain: as current rises, back EMF falls, speed falls in the same proportion (159.9227 rad/s at 25 A down to 154.9473 rad/s at 60 A), and the two falls cancel in `T = Eb·Ia/ω`. Torque ratios therefore equal current ratios exactly (`42.2079/35.1732 = 1.20`, `63.3118/42.2079 = 1.50`, `84.4158/63.3118 = 1.3333`). One real second-order effect sits outside this table: armature reaction weakens the flux slightly at heavy load. At fixed `Ia` the back EMF is still fixed by KVL through `Eb = V − Ia·Ra`; the weakened flux then raises the speed directly through `ω = Eb/(kΦ)` with a smaller `kΦ`, letting the speed sit slightly above the pure droop line — a small correction, not the structure of the table.

Voltage balance audits every row in one line — `V = Eb + IaRa` — which is how the table was built: state flux constancy, compute `Eb` and the sagging `ω`, then power and torque in that order. Heating does not follow the same kindness: armature copper loss `Ia^2Ra` grows quadratically along the ladder — `125 W` at 25 A, `180 W` at 30 A, `405 W` at 45 A and `720 W` at 60 A — so efficiency peaks mid-ladder and thermal limits, not torque linearity, bound overloads in practice. Series motors bend the same table the other way: doubled current gave torque ratio 3.20 under saturation (Example 9.13), the family contrast in one comparison. Near-linear through origin: shunt; bending quadratic over: series; saturated flattening: series at work or compound compromise.

Method summary for ladder questions: first declare the flux assumption (constant for a shunt machine at fixed field), then the back EMF from the voltage balance at the stated current, then the sagging speed from `ω ∝ Eb`, and only then developed power and torque from the energy identity. Reversing that order — torque before back EMF, or torque at a fixed speed — smuggles in a constant-speed assumption that the sagging back EMF contradicts.

The copper-loss column climbs quadratically behind the torque column (`125 W` at 25 A to `720 W` at 60 A, from `Ia^2Ra` with `Ra = 0.2 Ω`), so efficiency peaks somewhere mid-ladder where copper loss and the roughly fixed stray losses cross — the staged-losses audit in numbers. Continuous ratings sit near that efficiency peak, not at the thermal edge, and service-factor overloads spend the thermal margin the ladder's top rung has already priced.


### 9.7.16 Saturation softens series torque

**Worked Example 9.13 — flux stops doubling.**

**Problem:** Series motor, illustrative flux values: at `Ia = 20 A`, Φ = 1 (relative units); at `Ia = 40 A`, saturation holds Φ to 1.60 (relative). Find the torque ratio between the two currents.

**Solution:**

1. `Torque ratio: T2/T1 = (Φ2·Ia2)/(Φ1·Ia1) = (1.60 × 40)/(1 × 20) = 3.20`.

2. Unsaturated square law promised 4; saturation trims it to 3.2. Same current doubling, softer torque growth.

3. Speed ratio follows Eb/Φ with Eb trimmed by resistance drops (Example 9.11 method): saturation actually cushions the speed collapse slightly because flux rises less.

4. Design reading: traction motors saturate by intent at working currents for contained torque peaks.

**Engineering check:** Complete answers state the saturation assumption explicitly whenever flux values are given or sketched. ✓

### 9.7.17 Armature circuit voltage balance

Every operating point obeys `V = Eb + IaRa + brush drops`. Example chain at 45 A: `230 = 221 + 9` (brush drop folded into the Eb definition here; Example 9.9 generator accounting showed it explicitly on the generation side). Measuring Eb directly is impossible on a running machine; back-calculation from V, Ia, Ra and brush data is the working method.

Locked-rotor (ω = 0, Eb = 0) and running (Eb ≈ V) points are the same equation at its two extremes (the motor family of Chapter 10 shares the structure). Voltage-balance questions collapse to one-line substitutions; the trap is the Eb sign convention between motor and generator.


The same voltage balance reads `V = Eb + IaRa` motoring and `Eg = V + IaRa` generating (brush drops aside). Sign discipline separates the modes. Reversibility lets one machine be tested in either direction — Hopkinson back-to-back testing (Section 9.7.10 efficiency methods) exploits exactly this symmetry. Mode swaps mid-question are common. Rewrite the balance with mode-appropriate sign before substituting numbers.

## 9.8 Chapter summary

- `F = Bil`, `e = Blv`, and `Fv = ei` (conversion identity).
- Generator: `Eg = (P/A) Φ Z N/60`.
- Motor: `V = E_b + I_a R_a`, `P_m = E_b I_a = Tω`.
- Starting needs a starter because `E_b = 0` at standstill.
- Speed follows `N ∝ E_b/Φ`: rheostat, field, or armature-voltage control.

## 9.9 Problems

**Section A — conceptual.**
- **P9.1** Find force on a conductor: `B = 1.2 T`, `i = 25 A`, `l = 0.3 m`, all perpendicular. `[A]`
- **P9.2** Find motional emf: `B = 0.9 T`, `v = 15 m/s`, `l = 0.25 m`. `[A]`
- **P9.3** Armature current is 5 A through 12 Ω. Find armature copper loss. `[A]`
- **P9.4** A shunt motor at 230 V, `Ra = 0.5 Ω`, constant flux, runs at 1500 rpm drawing 10 A. At what speed does it run drawing 40 A? `[A]`
- **P9.5** Field weakening: if flux falls to 0.8 of rated at the same armature voltage drop pattern, by what factor does speed at fixed Eb rise? `[A]`

**Section B — standard.**
- **P9.6** A generator has `P/A = 1`, `Φ = 0.015 Wb`, `Z = 600`, `N = 1000 rpm`. Find generated emf. `[B]`
- **P9.7** Motor: `E_b = 180 V`, `I_a = 12 A`, speed 1200 rpm. Find torque. `[B]`
- **P9.8** Shaft output 3600 W with losses 250 W and 150 W. Find efficiency. `[B]`
- **P9.9** DC shunt motor running: `V = 230 V`, `Ra = 0.4 Ω`, armature current `Ia = 20 A` at 1200 rpm. Find `Eb`, the flux constant `kΦ`, and the developed torque. `[B]`
- **P9.10** For the motor of P9.9, find the electromechanical (developed) power. `[B]`
- **P9.11** Find force: `B = 0.6 T`, `i = 40 A`, `l = 0.75 m`. `[B]`
- **P9.12** Field rheostat: a shunt motor has total field resistance 460 Ω at 230 V. Find the extra rheostat resistance needed to halve the field current (flux approximately halves). `[B]`
- **P9.13** Shunt motor: `V = 230 V`, `Ra = 0.5 Ω`, `Ia = 40 A` at 1500 rpm. Find Eb and kΦ. `[B]`
- **P9.14** Series motor: `V = 230 V`, `Ra + Rse = 0.8 Ω`, `Ia = 30 A`. Find Eb. `[B]`

**Section C — extension.**
- **P9.15** Flux falls by 25 percent at fixed armature voltage. Find speed factor. `[C]`
- **P9.16** Power developed is 950 W at 1000 rpm. Find torque. If the same developed power is delivered at 900 rpm instead, find the new torque and comment on the control implication. `[C]`
- **P9.17** Speed is 1000 rpm. Flux falls 10 percent. Find new speed (resistance drop neglected). `[C]`
- **P9.18** Derive `T = kΦ·Ia` from co-energy (`T = ∂W′m/∂θ|i`) for a slotted machine, and evaluate T for `kΦ = 1.3369`, `Ia = 40 A`. `[C]`
- **P9.19** Design field control: shunt motor field at 230 V has Rf1 = 230 Ω (field current 1.0 A). Choose total field resistance for 1.10× no-load speed, assuming unsaturated flux proportional to field current, so speed (inversely proportional to flux) is inversely proportional to If. `[C]`

Answers to all problems are in Appendix C.

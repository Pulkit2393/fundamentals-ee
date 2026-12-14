# Chapter 9 — Electromechanical Energy Conversion and DC Machines

DC machine as generator and motor, EMF/torque relations, back EMF, starter need. — shunt/series/compound types, speed control. `[Advanced Extension]` — armature reaction awareness, power-stage bookkeeping.

### Why This Matters

One equation pair runs both directions of electromechanical conversion: force on a conductor, F = Bil, and motional emf, e = Blv. Feed current in and the machine motors; turn the shaft and it generates, the same copper, iron, and flux doing the converse job. DC machines built industry on that reversibility and on speed control no other early machine matched, paying for it with a mechanical commutator and brushes that wear, spark, and demand maintenance. This chapter derives torque and generated emf from the two laws, then confronts commutation honestly.

## 9.0 One machine, two directions

A DC machine converts between electrical and mechanical power. This chapter will identify the parts of the DC machine and what each one does.
Driven mechanically, it generates.
Driven electrically, it motors.
The same windings, core and commutator serve both directions.
This chapter starts from conductor physics.
Force and motional emf explain both directions with one pair of equations.
Machine equations and efficiencies follow.

## 9.1 Force on a conductor and motional emf

A straight conductor carrying current `i`, length `l`, in field `B` experiences force:

```
F = B i l        newtons, perpendicular to both B and i
```

A conductor moving at velocity `v` across the field develops motional emf:

```
e = B l v        volts
```

Fleming's left-hand rule gives force direction for motors.
Fleming's right-hand rule gives induced emf direction for generators.
Chapter 1 introduced both rules as memory hooks.
Here they attach to quantitative laws.

**Worked Example 9.1 — force.**

**Problem:** `B = 0.8 T`, `i = 10 A`, `l = 0.5 m`, mutually perpendicular. Find the force on the conductor.

**Solution:**

1. `F = 0.8 × 10 × 0.5 = 4 N`.

**Engineering check:** Scaling check: force is linear in each of B, i and l, so halving the length to 0.25 m would halve the force to 2 N ✓.

**Worked Example 9.2 — motional emf.**

**Problem:** `B = 0.5 T`, `v = 20 m/s`, `l = 0.4 m`. Find the motional emf.

**Solution:**

1. `e = 0.5 × 20 × 0.4 = 4 V`.

**Engineering check:** Power audit: mechanical power F·v = B·i·l·v equals electrical power e·i exactly, so energy conservation holds with no term missing ✓.

Power check ties the pair together.
Mechanical power `F v` equals electrical power `e i`:
`F v = (B i l) v` and `e i = (B l v) i`.
Both are `B i l v`. Energy conservation holds exactly.
Every DC machine design is this identity repeated over many conductors.

**Torque from co-energy (bridge to Chapter 7).** The `T = kΦ·Ia` law of this chapter is the conductor-level view of `T = ∂W'm/∂θ` at fixed current (Section 7.6.2): slotted iron teeth moving through the air-gap field change the magnetic co-energy with rotor position, and the derivative is the torque — acting on teeth as well as on the conductors in them. The two views agree numerically; the co-energy view explains why torque persists (with ripple) even when conductor force geometry is awkward, and why reluctance machines (Chapter 11) produce torque with no conductor force at all.

## 9.2 DC generator

Rotation cuts flux, inducing emf in armature conductors.
A commutator rectifies alternating conductor emfs into DC at the brushes.
Generated emf for a complete armature is:

```
E_g = (P/A) × Φ × Z × N / 60
```

`P` = poles, `A` = parallel paths, `Φ` = flux per pole (Wb),
`Z` = total conductors, `N` = speed in rpm.
Wave winding has `A = 2`. Lap winding has `A = P`.

**Worked Example 9.3 — generated emf.**

**Problem:** 4-pole wave-wound machine: `P = 4`, `A = 2`, `Φ = 0.02 Wb`, `Z = 500`, `N = 1500 rpm`. Find the generated emf Eg.

**Solution:**

1. `E_g = (4/2) × 0.02 × 500 × 1500/60 = 500 V`.

2. Doubling speed doubles emf at fixed flux.

**Engineering check:** Load current then demagnetises slightly by armature reaction (extension note). ✓

### 9.2.1 Excitation types

Field excitation classifies generators.
Separately excited: independent field supply.
Shunt: field parallels the armature, near-constant voltage.
Series: field carries load current, voltage rises steeply with load.
Compound: field combines shunt and series turns (cumulative or differential).
Self-excited machines need residual magnetism to build up voltage.
Cumulative compounding flattens the external characteristic for constant-voltage duty.

### Exam Derivation — DC generator EMF Eg = (ΦZN/60)·(P/A)

The generated EMF is one conductor's average emf multiplied by the conductors in series per parallel path. Build it in that order.

1. In one revolution, a single armature conductor cuts every pole once, sweeping flux linkage `P·Φ` (P poles, Φ webers per pole).

2. One revolution takes `60/N` seconds at N rpm, so the average emf per conductor is flux linkage over time: `e_avg = P·Φ·N/60` volts.

3. The Z armature conductors are divided into A parallel paths, so each path contains `Z/A` conductors in series.

4. Series emfs add: `Eg = (Z/A)·(P·Φ·N/60) = (Φ·Z·N/60)·(P/A)`.

Exam tip: wave winding (A = 2) suits high-voltage low-current machines; lap winding (A = P) suits low-voltage high-current machines — one sentence naming the application earns the application mark.

## 9.3 DC motor

Supply voltage drives current into armature conductors.
Forces on conductors produce torque.
Rotation induces back emf `E_b` opposing the supply.
Armature circuit equation becomes:

```
V = E_b + I_a R_a        I_a = (V - E_b)/R_a
```

Power flow has three stages.
Electrical input: `P_in = V I_a`.
Armature copper loss: `P_cu = I_a² R_a`.
Electromechanical power: `P_m = E_b I_a`.
Shaft power subtracts iron, friction and windage losses.
Torque follows from `P_m = T ω`.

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

At standstill, `E_b = 0`.
Direct switching would draw `V/R_a`, easily ten times rated current.
Windings overheat and supply dips.
A starter inserts extra resistance at start.
Steps are cut out as speed and back emf rise.
Modern drives replace the starter rheostat electronically.
The physics does not change.

**Worked Example 9.5 — starting current problem.**

**Problem:** Machine data: `V = 250 V`, `R_a = 12 Ω` (textbook-scale example). Find the running armature current and the starting current at standstill.

**Solution:**

1. `Running with E_b = 190 V: I_a = (250 - 190)/12 = 5 A`.

2. At standstill without a starter: `I_a = 250/12 = 20.8333 A`.

3. Fourfold excess explains the starter requirement.

**Engineering check:** Armature copper loss running: `5² × 12 = 300 W`. ✓

### Exam Derivation — DC motor electromagnetic torque T = (1/2π)·Φ·Z·Ia·(P/A)

Torque is generated power divided by angular speed. Substituting the EMF from Section 9.2 makes the speed cancel — that cancellation is the point of the derivation.

1. The electrical power converted in the armature is `Pm = Eg·Ia`, where Ia is the total armature current.

2. Angular speed at N rpm is `ω = 2πN/60` rad/s, and electromagnetic torque is `T = Pm/ω`.

3. Substitute Eg from Section 9.2: `T = [(Φ·Z·N/60)·(P/A)·Ia] / (2πN/60)`.

4. N cancels exactly: `T = (1/2π)·Φ·Z·Ia·(P/A)` newton-metres, with Φ in webers and Ia in amperes.

5. At fixed flux (separately excited or shunt machine below saturation), torque is directly proportional to armature current — the linear control law behind every DC drive.

Exam tip: show the cancellation explicitly. Candidates who substitute numbers first lose the method marks this derivation exists to award.

**Worked Example 9.17 — coupled electromechanical dynamic model.**

**Problem:** Shunt motor: `V = 230 V`, `Ra = 0.2 Ω`, `La = 0.05 H`, constant `kΦ = 1.4069 N·m/A` (Sections 9.3/9.7.21), inertia `J = 0.5 kg·m²`, friction coefficient `B = 0.02 N·m·s/rad`, constant load torque `TL = 50 N·m`. The coupled model is `va = La·dia/dt + Ra·ia + kΦ·ω` and `J·dω/dt + B·ω = kΦ·ia − TL`. Find the steady speed and armature current, and both time constants.

**Solution:**

1. Steady state (derivatives zero): `230 = 0.2·Ia + 1.4069·ω` and `1.4069·Ia = 50 + 0.02·ω`.

2. From the mechanical equation: `Ia = (50 + 0.02·ω)/1.4069`. Substitute into the electrical equation: `230 = 0.1421·(50 + 0.02·ω) + 1.4069·ω = 7.1065 + 1.4097·ω`.

3. `ω = (230 − 7.1065)/1.4097 = 158.1084 rad/s` (1509.9 rpm). Then `Ia = (50 + 0.02 × 158.1084)/1.4069 = 37.7867 A`.

4. Electrical time constant: `τe = La/Ra = 0.05/0.2 = 0.25 s`. Mechanical time constant: `τm = J/(B + kΦ²/Ra) = 0.5/(0.02 + 1.4069²/0.2) = 0.5/9.917 = 0.0504 s`.

**Engineering check:** Back-emf audit: `kΦ·ω = 1.4069 × 158.1084 = 222.44 V` plus `Ia·Ra = 7.56 V` equals the 230 V supply. ✓

## 9.4 Efficiency stages

Generator efficiency: output electrical over input mechanical.
Motor efficiency: output shaft over input electrical.
Loss separation matters more than the headline percentage.
Copper losses vary with load squared.
Iron and mechanical losses are near-constant at fixed speed and flux.

**Worked Example 9.6 — motor efficiency.**

**Problem:** Electrical input 2500 W. Find the motor efficiency.

**Solution:**

1. Armature copper loss 150 W. Iron plus mechanical loss 100 W.

2. Shaft power: `2500 - 150 - 100 = 2250 W`.

**Engineering check:** Efficiency: `2250/2500 = 90%`. ✓

## 9.5 Speed control

Motor speed obeys `N ∝ E_b/Φ`, and `E_b ≈ V` when resistance drop is small.
Three classical methods follow.
Armature-resistance control wastes power in a rheostat. Below-rated speeds only.
Field-flux control weakens flux for above-rated speeds. Range is limited by commutation.
Armature-voltage control is efficient and wide-range. Modern drives use it.

**Worked Example 9.7 — field weakening.**

**Problem:** Flux reduced by 20 percent at fixed armature voltage. Find the new speed at the reduced flux.

**Solution:**

1. Speed factor becomes `1/0.80 = 1.25`.

2. A 1000 rpm operating point moves to about 1250 rpm, resistance drop neglected.

**Engineering check:** Torque capability falls with flux at fixed current. ✓

## 9.6 Armature reaction awareness `[Advanced Extension]`

Armature current creates its own mmf.
It distorts main flux under the poles.
Net flux falls slightly and shifts.
Sparking risk rises at the commutator.
Compensating windings and interpoles counteract distortion in large machines.
BEE scope needs recognition, not design equations.
Appendix-style depth here would exceed first-year syllabus needs.

## 9.7 Deep dives

### 9.7.1 Shunt generator droop worked

**Worked Example 9.8 — terminal droop.**

**Problem:** Generated emf 250 V (flux and speed fixed). Load 100 A. Find the terminal voltage under load.

**Solution:**

1. Armature resistance drop: `100 × 0.1 = 10 V`. Brush drop: 2 V.

2. Terminal voltage: `250 - 10 - 2 = 238 V`.

3. Droop from no-load: `(250 - 238)/250 = 4.80%`.

4. Shunt compounding (series field aiding) cancels droop by boosting flux under load.

**Engineering check:** External characteristic flattening is compounding's whole purpose. ✓

### 9.7.2 Starter steps logic

A starter cuts resistance in steps as back EMF rises.
Each step keeps current within a band: high enough for torque, low enough for safety.
Too few steps cause current surges. Too many waste cost.
Three-point and four-point starters differ in field-circuit protection.
Modern electronic drives ramp voltage smoothly instead.
The constraint is identical: current versus rising back EMF.

### 9.7.3 Commutation awareness `[Advanced Extension]`

Coils shorted by brushes must reverse current without sparking.
Armature reaction distorts flux at the commutator zone.
Interpoles add compensating mmf in larger machines.
Excessive sparking signals overload, worn brushes or weak fields.
BEE scope: recognise causes and remedies qualitatively.

### 9.7.4 Pioneer spotlight: Gramme and Siemens

Zénobe Gramme's ring armature (early 1870s) made DC generation practical.
Werner von Siemens demonstrated the dynamo-electric principle at scale.
Reversibility (same machine motors or generates) was shown experimentally within years.
Chapter 9 equations are their machines, algebraised.

### 9.7.5 Common errors clinic

- **Starterless switching.** Standstill current is ruinous (Example 9.5).
- **Confusing `E_b` sign.** Back EMF opposes supply in motoring.
- **Torque from shaft speed with electrical power.** Use developed power/synchronous-consistent speed pairs carefully.
- **Field open-circuit on running shunt motor.** Overspeed danger. Appendix B warns again.
- **Efficiency stage mixing.** Separate copper, iron, mechanical losses.

### 9.7.6 Concept check

**Q1.** Generator emf proportional to? *Answer:* Flux × speed (with machine constant).
**Q2.** Motor torque from? *Answer:* `E_b I_a / ω`.
**Q3.** Shunt motor speed on load? *Answer:* Slight fall (armature drop).
**Q4.** Cumulative compound? *Answer:* Series field aids shunt; flat characteristic.

### Extended study: torque from developed power

**Worked Example 9.9 — electromagnetic torque.**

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

**Engineering check:** Appendix B L6 efficiency runs follow this exact chain. ✓

### Extended study: shunt speed droop quantified

Shunt motor: supply 230 V, armature resistance 0.2 Ω, flux constant.
At `Ia = 20 A`: `Eb = 230 − 4 = 226 V`. Speed proportional to Eb (flux fixed): take 1500 rpm.
At `Ia = 60 A`: `Eb = 230 − 12 = 218 V`.
Speed ratio: `218/226 = 0.9646`.
New speed: `1500 × 0.9646 = 1446.9 rpm`.
Droop is under 3.6 percent from quarter to three-quarter load. "Constant speed" earned.
Series motors droop far more (flux collapses with current).
Field weakening raises speed inversely with flux: half flux, roughly double speed, until commutation and centrifugal limits intervene.
Armature voltage control (modern drives) varies speed smoothly without strength loss.
Classic Ward-Leonard sets did the same with a motor-generator pair.

### Extended study: series motor character

Unsaturated series motor: `Φ ∝ Ia`, so `T ∝ Ia²`.
Starting torque is enormous for its frame size — traction and hoists love it.
Speed inversely tracks load: unload a series motor and it races dangerously.
Never belt-drive a series motor where belt breakage means runaway.
Saturation softens the square law toward linear at high Ia.
Universal motors (Chapter 11) are laminated series motors for AC duty.
DC traction heritage: tram, trolleybus, early metro stock.
Modern metro stock favours induction drives; series knowledge remains examination core.
Speed control by field diverter or armature resistance parallels shunt methods with reversed effect sizes.

### Extended study: generator compounding choices

Shunt: droop (Section 9.7.1). Series: rising characteristic, unstable for constant-voltage duty.
Cumulative compound: series turns aid shunt — flat or rising terminal curve.
Differential compound: series turns oppose — steep droop, suits welding sources.
Level compounding trims exactly flat at rated load.
Over-compounding raises voltage with load to feed long lines.
Welding generators deliberately droop: current limits itself as arc shortens.
Each compounding choice is an external-characteristic specification.
Read the curve shape, name the compounding. Examinations ask precisely this.

### Extended study: brakes and plugging `[Advanced Extension]`

Dynamic braking: disconnect armature from supply, connect braking resistor.
Back EMF drives current through resistor; torque reverses; kinetic energy becomes heat.
Regenerative braking: raise Eb above supply (overspeed or field boost); power flows back.
Plugging: reverse supply polarity while rotating. Violent, effective, rarely used.
Modern drives blend regenerative and resistive braking electronically.
Aircraft and elevators depend on controlled braking categories.
BEE scope: energy path bookkeeping for each method.
Stopping energy is never destroyed; it is relocated as heat or returned electricity.

### Extended study: efficiency test methods `[Advanced Extension]`

Direct loading wastes power in the load bank.
Swinburne test (no-load) extrapolates losses to any load: fast, approximate, ignores stray-load variation.
Hopkinson test (back-to-back pair) circulates power: economical, needs two identical machines.
Brake test measures shaft output directly: definitive, wasteful, small machines only.
Retardation test separates friction/windage from iron loss.
Each method trades accuracy against energy cost.
Appendix B uses direct methods at bench scale.
Large-machine acceptance testing still debates these classical methods in standards committees.

### Extended study: efficiency chain worked

**Worked Example 9.10 — staged losses.**

**Problem:** DC generator test: mechanical input (prime mover shaft) 12 kW; electrical output 10.8 kW. Find the overall efficiency of the generator test.

**Solution:**

1. Overall efficiency: `η = 10.8/12 × 100 = 90%`.

2. Loss budget assignment (illustrative split): copper losses respond to current (measure via resistance and currents), iron losses persist at no load (measure by retardation or no-load run), friction/windage follow speed.

3. Swinburne extrapolation (Section 9.6 extended study) separates constant (iron + mechanical) from load-varying (copper) terms using the no-load point alone. Its constants are exactly the Chapter 3-style steady values.

4. Efficiency peaks where variable losses equal constant losses — the same condition as transformer maximum efficiency (Chapter 8). One theorem, two machine families.

5. Loading beyond the peak wastes input as heat at increasing marginal cost.

**Engineering check:** Appendix B L6 efficiency runs impose load-bank losses safely at bench scale. ✓

### Extended study: speed control methods recap

Three handles exist: armature voltage, field flux, armature resistance.
Voltage control: smooth, efficient, needs a variable source (Ward-Leonard historically, electronic drives today).
Flux control: weakening raises speed above rated; strengthening is thermally limited. Shunt machines only (series flux follows current automatically).
Resistance control: simple, wasteful, drooping. Legacy crane duty.
Modern practice pairs voltage control (below base speed, constant torque) with flux weakening (above base speed, constant power). The torque-speed envelope becomes rectangular: full torque to base, full power beyond.
AC drives (Chapters 10-11) replicate the envelope with frequency and voltage scaling.
Examination answers should name the handle, direction of effect, and efficiency cost in one breath.
Series motors add diverter and tap field windings as extra handles.

### Extended study: starting and protection recap

Starter steps bound current between a safe peak and a torque-sufficient floor (Section 9.7.2). Timing relays or back-EMF contactors advance steps automatically.
No-volt release drops the starter on supply failure, preventing surprise restart. Overload relays trip on sustained excess current.
Field-discharge resistors guard inductive energy (Chapter 3) when field circuits open under control.
Overspeed protection watches shunt motors against field failure (Section 9.7.5 clinic).
Appendix B safety section repeats these at bench scale: verify field circuit integrity before energising any running shunt machine.
Protection is control philosophy expressed in hardware.

### Extended study: series motor speed-load shape

**Worked Example 9.11 — why series speed collapses under load.**

**Problem:** Unsaturated series motor. Point A: `Ia = 20 A`, flux proportional to 1 unit, `Eb = 200 V`. Find the speed ratio between the two operating points.

**Solution:**

1. Speed proportional to Eb/Φ: `200/1 = 200` (relative).

2. Point B: `Ia = 40 A`, flux doubles (unsaturated), terminal losses trim `Eb` to 190 V. Speed factor: `190/2 = 95` (relative).

3. Speed ratio B/A: `95/200 = 0.475`. Doubling current roughly halves speed.

4. Torque ratio over the same step: `T ∝ Φ·Ia` gives `2 × 2 = 4` times. Traction character in two ratios: quadruple torque, half speed.

5. Saturation softens both ratios at heavy currents; armature resistance trims Eb further.

6. Unload the machine toward zero current and flux vanishes with it — speed races toward destruction (Section 9.7.5 clinic). Series motors are never run unloaded or belt-broken.

**Engineering check:** Examinations expect the two proportionalities (`T ∝ Ia²` unsaturated; `N ∝ Eb/Φ`) stated before numbers. ✓

### Extended study: armature reaction effects recap `[Advanced Extension]`

Load current mmf distorts the main flux pole-to-pole (cross-magnetising) and weakens it net at heavy load (demagnetising component in saturated designs).
Consequences stack: flux distortion shifts the neutral axis (brush shift historically compensated), sparking worsens at the commutator (Section 9.7.3), generated EMF falls slightly beyond resistance droop.
Interpoles restore local commutating flux in larger machines. Compensating windings cancel armature mmf outright in premium designs.
Generator terminal droop (Section 9.7.1) deepens under reaction; compounding (Section 9.6 extended study) compensates.
Well-designed BEE answers list: distortion, weakening, sparking, remedies. Four nouns, full marks.

### Extended study: field weakening speed boost

**Worked Example 9.12 — flux lever arithmetic.**

**Problem:** Shunt motor running at 1500 rpm with Eb essentially fixed by supply minus small drops. Find the new speed and the torque available at the same current.

**Solution:**

1. Weaken field so flux falls to 0.8 of rated (diverter or reduced field current).

2. Speed inversely tracks flux: `N2 = 1500/0.8 = 1875 rpm`.

3. Torque capability at fixed armature current falls proportionally with flux: constant-power region (Section 9.6 extended study speed-control recap).

4. Commutation worsens as weakening deepens; brush zone and reaction effects (Section 9.7.3) bound practical weakening to roughly 2:1 speed range in classic machines.

5. Overspeed mechanical limits (centrifugal stresses on armature banding) impose the absolute ceiling.

6. Modern drives implement the same lever electronically in DC and AC machines alike.

**Engineering check:** Examiners pair the speed ratio with the torque penalty in one answer. State both. ✓

### Extended study: speed ratio under load

**Worked Example 9.13 — shunt droop ratio.**

**Problem:** Shunt motor, 230 V, armature resistance 0.2 Ω, flux constant. Find Eb at 30 A and the speed ratio to ideal no-load.

**Solution:**

1. No-load (idealised Eb = 230 V reference). At `Ia = 30 A`: `Eb = 230 − 30×0.2 = 224 V`.

2. Speed ratio (flux fixed): `224/230 = 0.9739`.

3. From ideal no-load to a working load costs under 3 percent speed — "constant speed" quantified.

4. At Ia = 60 A (Example 9.6 extended study conditions): ratio `218/226` between loadings, same method.

5. Armature reaction trims flux slightly at heavy load, clawing back a little speed (demagnetising component) — second-order here.

**Engineering check:** Examiners accept the Eb-ratio method with flux constancy stated. ✓

### Extended study: torque-constant viewpoint `[Advanced Extension]`

Machine constant ties Eb = kΦω and T = kΦIa with the SAME k in consistent units — energy conservation in algebraic disguise.
Developed power `Eb·Ia = T·ω` is therefore identity, not coincidence (Example 9.9 route).
kΦ is the torque constant (N·m/A) and back-EMF constant (V·s/rad) simultaneously. Servo datasheets quote one number serving both.
Unit conversions between rpm-based and rad/s-based constants generate more errors than physics does. Convert once, declare units.
Permanent-magnet machines fix Φ, making k a machine constant outright (Chapter 11 PMSM).

### Extended study: shunt torque-speed ladder unified

The droop method of Example 9.13 and the torque identity `T = Eb·Ia/ω` together price every load point of a shunt motor. One worked audit first, then the ladder it belongs to — the per-point drills collapse into a single comparative table because flux is constant and only `Eb` sags.

**Worked Example 9.14 — forty-five amperes, droop and torque together.**

**Problem:** Shunt motor of Example 9.13 (230 V, Ra = 0.2 Ω, flux constant) at `Ia = 45 A`, 1500 rpm class (`ω = 157.0796 rad/s`). Find Eb, the speed ratio and the shaft torque at 45 A.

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

Reading the ladder: torque is exactly proportional to armature current — `T = kΦ·Ia` with `kΦ = 1.4069 N·m/A` constant at every row — because the speed at each row is the sagging speed `ω(Ia) = ωNL·Eb(Ia)/V`, not a fixed 157.0796 rad/s. Dividing `Eb·Ia` by one constant speed would invent a shrinking `kΦ` that the physics does not contain: as current rises, back EMF falls, speed falls in the same proportion (159.9227 rad/s at 25 A down to 154.9484 rad/s at 60 A), and the two falls cancel in `T = Eb·Ia/ω`. Torque ratios therefore equal current ratios exactly (`42.2079/35.1732 = 1.20`, `63.3118/42.2079 = 1.50`, `84.4158/63.3118 = 1.3333`). One real second-order effect sits outside this table: armature reaction weakens the flux slightly at heavy load, which lowers `Eb` a little and lets the speed sit slightly above the pure `IaRa` droop line — a small correction, not the structure of the table.
Voltage balance audits every row in one line — `V = Eb + IaRa` — which is how the table was built: state flux constancy, compute `Eb` and the sagging `ω`, then power and torque in that order.
Heating does not follow the same kindness: armature copper loss `Ia²Ra` grows quadratically along the ladder — `125 W` at 25 A, `180 W` at 30 A, `405 W` at 45 A and `720 W` at 60 A — so efficiency peaks mid-ladder and thermal limits, not torque linearity, bound overloads in practice. Series motors bend the same table the other way: doubled current gave torque ratio 3.20 under saturation (Example 9.15), the family contrast in one comparison. Near-linear through origin: shunt; bending quadratic over: series; saturated flattening: series at work or compound compromise.

Method summary for ladder questions: first declare the flux assumption (constant for a shunt machine at fixed field), then the back EMF from the voltage balance at the stated current, then the sagging speed from `ω ∝ Eb`, and only then developed power and torque from the energy identity. Reversing that order — torque before back EMF, or torque at a fixed speed — smuggles in a constant-speed assumption that the sagging back EMF contradicts. The copper-loss column climbs quadratically behind the torque column (`125 W` at 25 A to `720 W` at 60 A, from `Ia²Ra` with `Ra = 0.2 Ω`), so efficiency peaks somewhere mid-ladder where copper loss and the roughly fixed stray losses cross — the staged-losses audit in numbers. Continuous ratings sit near that efficiency peak, not at the thermal edge, and service-factor overloads spend the thermal margin the ladder's top rung has already priced.


### Extended study: commutator maintenance signals

Healthy commutator: smooth, evenly coloured bars, no threading or burning.
Threading (grooves) follows abrasive brush dust; burning follows overload or brushgear misalignment (Section 9.8 extended study identification).
Skimming/undercutting restores geometry in overhaul practice beyond BEE scope.
Brush spring pressure sets contact drop stability — the 2 V brush allowance in Example 9.8 droop arithmetic assumes healthy gear.

### Extended study: saturation softens series torque

**Worked Example 9.15 — flux stops doubling.**

**Problem:** Series motor, illustrative flux values: at `Ia = 20 A`, Φ = 1 (relative units); at `Ia = 40 A`, saturation holds Φ to 1.60 (relative). Find the torque ratio between the two currents.

**Solution:**

1. `Torque ratio: T2/T1 = (Φ2·Ia2)/(Φ1·Ia1) = (1.60 × 40)/(1 × 20) = 3.20`.

2. Unsaturated square law promised 4; saturation trims it to 3.2. Same current doubling, softer torque growth.

3. Speed ratio follows Eb/Φ with Eb trimmed by resistance drops (Example 9.11 method): saturation actually cushions the speed collapse slightly because flux rises less.

4. Design reading: traction motors saturate by intent at working currents for contained torque peaks.

**Engineering check:** Examination answers state the saturation assumption explicitly whenever flux values are given or sketched. ✓

### Extended study: brush drop accounting `[Advanced Extension]`

Example 9.8 generator droop included a 2 V brush allowance. Carbon brushes present a near-constant contact drop (iron-graphite grades differ), unlike ohmic resistance.
Efficiency audits that omit brush drop overstate terminal voltage under load — a measurable 1–2 percent at 230 V class.
Commutator condition (Section 9.7 extended study maintenance signals) moves this drop; healthy gear keeps it stable.

### Extended study: armature circuit voltage balance

Every operating point obeys `V = Eb + IaRa + brush drops`. Example chain at 45 A: `230 = 221 + 9 + brush allowance` (brush drop folded into the Eb definition here; Example 9.8 generator accounting showed it explicitly on the generation side).
Measuring Eb directly is impossible on a running machine; back-calculation from V, Ia, Ra and brush data is the working method.
Locked-rotor and running points are the same equation at s extremes (motor family Chapter 10 shares the structure).
Examiners set voltage-balance questions as one-line substitutions with the trap being Eb sign convention between motor and generator.

### Extended study: generator terminal voltage drill

**Worked Example 9.18 — droop at eighty amperes.**

**Problem:** Shunt generator: generated emf 250 V (flux/speed fixed), Ra = 0.1 Ω, brush drop 2 V (Example 9.8 family). Find the terminal voltage at 80 A load.

**Solution:**

1. At `Ia = 80 A`: armature drop `= 80 × 0.1 = 8 V`.

2. Terminal voltage: `V = 250 − 8 − 2 = 240 V`.

3. Droop from no-load: `(250 − 240)/250 × 100 = 4%`.

4. At 40 A: `V = 250 − 4 − 2 = 244 V` (2.40% droop) — linear with current in this resistance-only model.

5. Armature reaction (Section 9.8 extended study) deepens real droop beyond resistance arithmetic at heavy load; compounding compensates (Example 9.8 curve design).

**Engineering check:** External characteristic plotting (V versus Ia) is this drill graphed: straight line slope −Ra in the simple model. ✓

### Extended study: motor-generator symmetry

The same voltage balance reads `V = Eb + IaRa` motoring and `Eg = V + IaRa` generating (brush drops aside). Sign discipline separates the modes.
Reversibility lets one machine be tested in either direction — Hopkinson back-to-back testing (Section 9.6 extended study efficiency methods) exploits exactly this symmetry.
Examiners swap modes mid-question. Rewrite the balance with mode-appropriate sign before substituting numbers.

## 9.8 Chapter summary

- `F = Bil`, `e = Blv`, and `Fv = ei` (conversion identity).
- Generator: `E_g = (P/A) Φ Z N/60`.
- Motor: `V = E_b + I_a R_a`, `P_m = E_b I_a = Tω`.
- Starting needs a starter because `E_b = 0` at standstill.
- Speed follows `N ∝ E_b/Φ`: rheostat, field, or armature-voltage control.

## 9.9 Problems

**Section A — conceptual.**
- **P9.1** Find force on a conductor: `B = 1.2 T`, `i = 25 A`, `l = 0.3 m`, all perpendicular. `[A]`
- **P9.2** Find motional emf: `B = 0.9 T`, `v = 15 m/s`, `l = 0.25 m`. `[A]`
- **P9.10** Armature current is 5 A through 12 Ω. Find armature copper loss. `[A]`

**Section B — standard.**
- **P9.3** A generator has `P/A = 1`, `Φ = 0.015 Wb`, `Z = 600`, `N = 1000 rpm`. Find generated emf. `[B]`
- **P9.4** Motor: `E_b = 180 V`, `I_a = 12 A`, speed 1200 rpm. Find torque. `[B]`
- **P9.5** Shaft output 3600 W with losses 250 W and 150 W. Find efficiency. `[B]`
- **P9.7** Motor: `V = 250 V`, `E_b = 190 V`, `R_a = 12 Ω`. Find armature current. `[B]`
- **P9.8** For P9.7 running condition, find electromechanical power. `[B]`
- **P9.12** Find force: `B = 0.6 T`, `i = 40 A`, `l = 0.75 m`. `[B]`

**Section C — extension.**
- **P9.6** Flux falls by 25 percent at fixed armature voltage. Find speed factor. `[C]`
- **P9.9** Power developed is 950 W at 1000 rpm. Find torque. `[C]`
- **P9.11** Speed is 1000 rpm. Flux falls 10 percent. Find new speed (resistance drop neglected). `[C]`

Answers to all problems are in Appendix C.

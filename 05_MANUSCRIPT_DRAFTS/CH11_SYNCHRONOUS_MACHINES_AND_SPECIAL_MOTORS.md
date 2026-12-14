# Chapter 11 — Synchronous Machines and Special Motors

Synchronous generator/motor principle and speed-frequency relation. — special motors survey (universal, stepper, reluctance, brushless).

### Why This Matters

Lock a rotor magnetically to the rotating field and speed stops being a choice: synchronous speed is set by grid frequency and pole count alone. That rigidity makes alternators the frequency clocks of the power grid, every machine agreeing on the same electrical speed, and lets synchronous motors supply or absorb reactive power on command. Special machines trade the lock away: steppers, reluctance motors, and brushless permanent-magnet drives chase precise digital motion instead of grid duty. This chapter covers the locked machines first, then the escapees.

## 11.0 Locked to the supply frequency

A synchronous machine rotor locks magnetically to the rotating field.
Rotor speed equals field speed exactly, at every load.
Speed is set by supply frequency and pole count, never by load.
That rigidity makes synchronous machines the grid's reference clocks.
Alternators generate at locked speed.
Synchronous motors correct power factor while running locked.
Special motors in Section 11.3 trade that rigidity for control or simplicity.

## 11.1 Synchronous relation

Frequency, poles and speed obey one identity:

```
f = P N / 120        alternatively N = 120 f / P
```

`f` in hertz, `N` in rpm, `P` pole count.
Grid machines therefore run at discrete speeds: 3000, 1500, 1000, 750 rpm and below at 50 Hz.

**Worked Example 11.1 — alternator frequency.**

**Problem:** 6-pole alternator at 1000 rpm. Find the generated frequency.

**Solution:**

1. `f = 6 × 1000/120 = 50 Hz`.

2. Speed and poles jointly fix generated frequency.

**Engineering check:** Governor speed control is therefore frequency control. ✓

## 11.2 Alternator and synchronous motor

### 11.2.1 Alternator essentials

Most alternators rotate the field and keep armature stationary.
DC field current comes through slip rings or a brushless exciter.
Armature emf follows the Chapter 8 EMF equation per phase, including the winding factor for distributed or short-pitched windings: `Eph = 4.44·f·Φm·Nph·kw` with `kw = kp·kd`. Simplified calculations in this chapter take `kw = 1` (concentrated full-pitch idealisation) and say so where used.
Terminal voltage sags under lagging load by armature reaction.
Automatic voltage regulators adjust field current to hold voltage.
Prime movers (steam, water, diesel) set speed and hence frequency.

### 11.2.2 Synchronous motor essentials

A synchronous motor pulls into step after starting.
Torque depends on load angle between rotor and field.
Overexcitation supplies lagging vars (overcompensated operation).
Underexcitation absorbs lagging vars like an inductive load.
V-curves plot armature current against field current at fixed load.
Minimum current occurs near unity power factor.
Starting needs pony motor, damper cage, or drive assistance.
Hunting is small oscillation about steady load angle after disturbances.
Damper windings damp hunting and help starting.

**Worked Example 11.2 — shaft torque at locked speed.**

**Problem:** Synchronous motor delivers 5 kW shaft at 1500 rpm. Find the shaft torque.

**Solution:**

1. Locked speed angular velocity: `157.0796 rad/s`.

```
Torque: T = 5000/157.0796 = 31.831 N·m
```

**Engineering check:** Speed does not fall under load. Load angle absorbs the change instead. ✓

### 11.2.3 Power-angle relation (derivation)

Round-rotor skeleton per phase (Figure 11.1): generated emf **Ef** behind synchronous reactance `jXs`, terminal voltage **V** as reference. Generator convention: **Ef** leads **V** by load angle δ, so `**Ef** = Ef∠δ`, `**V** = V∠0°`. Armature current (out of the machine): `**Ia** = (**Ef** − **V**)/(jXs)`. Complex power (three-phase, Section 5.1 convention `**S** = 3**V**·**Ia***`):

`**S** = 3V·j(Ef∠−δ − V)/Xs = (3VEf/Xs)·sinδ + j(3V/Xs)·(Ef·cosδ − V)`

Reading real and imaginary parts:

`P3φ = (3·V·Ef/Xs)·sinδ`,    `Q3φ = (3V/Xs)·(Ef·cosδ − V)`.

Three consequences structure the rest of the chapter. (1) Pull-out: P peaks at δ = 90° where `sinδ = 1`; beyond it `dP/dδ < 0` and synchronism is lost. (2) Stiffness `dP/dδ = Pmax·cosδ` sets hunting frequency and stability margin. (3) Reactive control: at fixed δ (fixed mechanical load), raising Ef (field current) raises Q delivered — the vertical axis of the V-curves (Figure 11.4) — while P stays put. Numeric audit on Example 11.13: `Ef = 316.8912 V`, `δ = 17.6345°`, Xs = 8 Ω gives `P = (3×230×316.8912/8)·sin(17.6345°) = 8280 W`, matching `3·V·Re(**Ia***) = 3 × 230 × 12` directly.

## 11.3 Special motors survey

### 11.3.1 Universal motor

A series DC motor with commutator runs on AC or DC.
High speed and compact size suit drills, mixers and vacuum cleaners.
Brush wear limits life. Solid core laminations keep eddy loss sane on AC.

### 11.3.2 Stepper motor

A stepper moves one precise angle per pulse.
Variable-reluctance (VR) and unipolar drives energise one polarity sequence at a time:

```
VR / unipolar: step angle = 360° / (m × Nr)
```

Bipolar hybrid drives energise each phase in both polarities in turn, doubling the steps per electrical cycle:

```
Hybrid (bipolar): step angle = 360° / (2 × m × Nr)
```

Here `m` is the phase count and `Nr` the rotor tooth count. The standard 2-phase 50-tooth hybrid steps `360/(2×2×50) = 1.8°`; a 5-phase 50-tooth hybrid steps `360/(2×5×50) = 0.72°`.

**Worked Example 11.3 — step angle.**

**Problem:** Hybrid stepper: 24 rotor teeth, 3 phases, bipolar drive. Find the full-step angle and the steps per revolution.

**Solution:**

1. Hybrid (bipolar) step angle: `360/(2 × 3 × 24) = 2.5°`.

2. Steps per revolution: `360/2.5 = 144` (2 × 3 × 24 step events per revolution).

3. Open-loop pulse counting gives position without encoder feedback.

**Engineering check:** Missed steps go undetected without feedback. That is the trade-off. ✓


### 11.3.3 Reluctance and brushless motors

A reluctance motor aligns its rotor to minimum reluctance each cycle.
No rotor currents or magnets are needed.
Synchro-reluctance designs run locked to supply frequency.
Brushless DC and permanent-magnet synchronous motors commutate electronically.
They dominate modern drives, fans and electric vehicles.
Control electronics replace commutator and brushes entirely.

## 11.4 Deep dives

### 11.4.1 Synchronous impedance drop worked `[Advanced Extension]`

**Worked Example 11.4 — generated emf behind synchronous impedance.**

**Problem:** Terminal voltage `230∠0° V` rms. Load current `10∠-36.8699° A` (pf 0.8 lagging). Find the generated emf phasor Eg.

**Solution:**

1. Synchronous impedance `Z_s = j5 Ω` (illustrative).

2. Generated emf: `E_g = V + I_a Z_s`.

```
I_a Z_s = 10∠-36.8699° × 5∠90° = 50∠53.1301° = 30 + j40 V
```

```
E_g = 260 + j40 = 263.0589∠8.7462° V
```

3. Internal emf exceeds terminal voltage under lagging load.

**Engineering check:** Field must supply that excess. Regulation calculations start here. ✓

### 11.4.2 Hunting and damping

Load steps disturb load angle.
Rotor oscillates (hunts) about the new steady angle.
Damper cage windings induce braking currents during oscillation.
They also provide starting torque asynchronous-style.
Without dampers, hunting can pull the machine out of step.
Grid codes specify damping and synchronising capability accordingly.

### 11.4.3 BLDC and PMSM awareness

Brushless DC motors commutate electronically with position sensing.
Permanent-magnet synchronous motors lock rotor magnets to stator field.
Both eliminate brushes and commutator wear.
Electric vehicles, drones and fans standardised on them.
Control complexity replaces mechanical complexity.
BEE scope: recognise the architecture and its drive requirements.

### 11.4.4 Pioneer spotlight: Ferraris and Tesla together

Ferraris in Turin and Tesla in America independently published rotating fields in 1888.
Priority disputes aside, industry adopted polyphase synchronously worldwide.
Alternators still generate nearly all grid electricity by their principle.
Chapter 11 is that principle with governors attached.

### 11.4.5 Common errors clinic

- **Slip language on synchronous machines.** No slip in steady state. Load angle moves instead.
- **V-curve inversion.** Overexcited draws leading current. Check axis labels.
- **Stepper missed steps invisible.** Open-loop risk. Feedback or margin required.
- **Universal motor on AC saturation ignored.** Laminated cores mandatory.

### 11.4.6 Concept check

**Q1.** Alternator frequency set by? *Answer:* Poles × speed / 120.
**Q2.** Overexcited synchronous motor pf? *Answer:* Leading.
**Q3.** Stepper steps/rev from step angle? *Answer:* `360/step angle`.
**Q4.** Damper winding purposes? *Answer:* Damping hunting + starting help.

### Extended study: alternator frequency and speed

**Worked Example 11.5 — poles fix the prime mover.**

**Problem:** Required: 50 Hz output. Machine has 8 poles. Find the required synchronous speed.

**Solution:**

1. `Speed: N = 120f/P = 120 × 50/8 = 750 rpm`.

2. Grid-parallel alternators lock to that speed exactly (no slip).

3. Hydro units with many poles turn slowly: 50 Hz at 24 poles needs `120×50/24 = 250 rpm`.

4. Steam turbo-alternators run 2-pole at 3000 rpm for 50 Hz.

5. Pole count is chosen jointly by turbine economics and frequency law.

6. Governor droop shares load changes among paralleled units without fighting.

7. Frequency deviations in a grid signal generation-load imbalance instantly.

**Engineering check:** Chapter 6 sequence and Chapter 10 rotation both descend from this machine. ✓

### Extended study: V-curves with numbers

**Worked Example 11.6 — fixed 5 kW shaft load, varying excitation.**

**Problem:** Terminal voltage held at 230 V. Output power 5000 W. Find the armature current at unity, 0.8 lagging and 0.8 leading pf.

**Solution:**

1. Unity pf: `I = 5000/230 = 21.7391 A`.

2. pf 0.8 lagging (underexcited): `I = 5000/(230 × 0.8) = 27.1739 A`; Q = `5000 × 0.75 = 3750 var` absorbed inductive.

3. pf 0.8 leading (overexcited): same 27.1739 A, but 3750 var delivered capacitive.

4. Armature current is minimum at unity pf for a given kW.

5. Overexcitation past unity raises current again while pf turns leading.

6. Plotting current against field current gives the V shape.

7. Synchronous condensers run unloaded (zero shaft power) purely for var support.

8. Grid operators dispatch excitation like a reactive-power throttle.

**Engineering check:** Draw the V, mark unity, label lagging/leading halves; examinations end there. ✓

### Extended study: load angle and power transfer `[Advanced Extension]`

Power transferred across synchronous reactance (simplified): `P ∝ (V·E/Xs)·sin δ`.
δ is the load angle between generated emf `Eg` and terminal voltage `V`. Generator convention (used in this chapter): `Eg` leads `V` by `+δ`, and output power follows `P ∝ sinδ`. Motor convention: `Eg` lags `V` by `−δ` (rotor lagging the rotating field), the same sine law reads negative output — power absorbed. Always state the mode before quoting a δ sign.
Maximum at δ = 90°. Stability margin shrinks beyond it.
Increasing mechanical input advances δ until synchronising torque balances.
Pull-out torque is the δ = 90° ceiling.
Rotor swings (hunting, Section 11.4.2) are oscillations in δ.
Damper windings and governors damp those swings.
Infinite-bus assumptions (fixed V, f) underlie BEE-level analysis.
Real grids are stiff but not infinite; stability studies refine the picture.

### Extended study: stepper motors resolved

**Worked Example 11.7 — step angle arithmetic.**

**Problem:** Step angle 1.8°. Find the steps per revolution.

**Solution:**

1. Step angle 1.8°: steps per revolution `= 360/1.8 = 200 steps/rev`.

2. Microstepping (16× drive division) interpolates 3200 commanded positions per rev.

3. Commanded position is not guaranteed position: missed steps accumulate silently.

4. Holding torque resists external disturbance at standstill.

5. Detent torque (permanent-magnet types) exists unpowered.

6. Pull-in rate vs pull-out rate curves bound usable pulsing speeds.

7. Printers, scanners, textile indexing and CNC axes standardised on steppers.

8. Closed-loop steppers add encoders and close the honesty gap.

**Engineering check:** BEE scope: resolution arithmetic, open-loop risk, application recognition. ✓

### Extended study: universal motor deep look

Series-wound commutator motor with laminated core runs on AC or DC.
Current reversal accompanies flux reversal each half-cycle; torque direction persists.
Core lamination matters: solid iron would eddy-heat uselessly on AC.
Brush sparking worsens on AC; compensating windings help larger units.
Speed control by voltage triac chopping (drills) or tapped field.
Household appliances standardised on it for a century.
Power density is high; brushes wear and noise is the tax.
Chapter 9 series-motor laws transfer intact, with AC caveats.

### Extended study: servo systems concept

Servo = motor plus position sensor plus controller closing a follow-up loop.
Command angle arrives; encoder reports actual angle; drive corrects error.
AC servos use induction or permanent-magnet synchronous motors with VFDs.
DC servos survive in education kits and legacy equipment.
Steps lose count silently; servos never guess.
Bandwidth (loop speed) limits how violently the shaft tracks commands.
Robot joints, antenna positioners, throttle actuators: all servos.
BEE scope: block diagram literacy — command, comparator, drive, motor, feedback.
Your laboratory meets an open-loop stepper (Appendix B); contrast its honesty limits.

### Extended study: BLDC commutation walk-through

Brushless DC: stator windings energised electronically in sequence.
Hall sensors (or back-EMF sensing) report rotor magnet position.
Six-step commutation energises two phases at a time.
Torque ripple appears as commutation switches between phase pairs.
Field-oriented control sinusoidally drives all three phases for smooth torque.
Drone motors, e-bike hubs, computer fans: BLDC everywhere.
Sensorless startup infers position from back EMF once spinning.
Controller silicon replaces brushes; firmware replaces commutator geometry.
Examinations now ask BLDC vs brushed comparisons routinely. Reward the contrast table habit.

### Extended study: reluctance and synchronous reluctance motors `[Advanced Extension]`

Reluctance torque arises from rotor anisotropy: flux prefers low-reluctance axis.
Salient rotor aligns its low-reluctance axis with stator field.
No rotor currents needed; cage dampers still fitted for starting/damping.
Switched reluctance drives pulse stator phases as rotor teeth align.
High-speed reliability (no magnets, no rotor conductors) suits aerospace starters/generators.
Torque ripple and acoustic noise historically limited adoption.
Power electronics maturity revives the family.
BEE scope: recognise anisotropy as a torque source distinct from Lorentz force on currents.

### Extended study: motor selection matrix

| Need | Usual choice | Why |
|---|---|---|
| Fixed-speed bulk power | Squirrel-cage induction | Rugged, cheap, brushless |
| Variable speed, industrial | Induction + VFD | Mature control ecosystem |
| Positioning | Stepper or servo | Step honesty vs closed-loop accuracy |
| High speed, compact | Universal or BLDC | Power density |
| Traction legacy | Series DC / induction | Torque character vs maintenance |
| Precision synchronous | Synchronous motor | Exact speed, pf control |

Start from duty (speed class, control class, environment), finish at machine.
Nameplate data (Appendix B L11) validates the choice afterwards.
Examinations reward justified selection over memorised lists.

### Extended study: speed families compared

DC shunt: near-constant, field weakening upward (Chapter 9).
Induction: slip-dependent, VFD-flexible (Chapter 10).
Synchronous: locked to grid; exciter adjusts pf only (this chapter).
Universal: series droop, voltage-controlled easily.
Stepper: discrete steps; speed is pulse frequency.
Servo: whatever the loop commands, within torque/speed envelope.
Each family anchors speed to a different physical reference.
Confusing references (expecting slip in synchronous machines) is the classic error.
State the reference first in every speed-control answer.

### Extended study: generation mix awareness

Grid electricity still comes overwhelmingly from synchronous alternators.
Hydro, thermal, nuclear and geothermal prime movers all drive them.
Wind turbines feed through converters (doubly-fed or full) decoupling shaft speed.
Solar PV inverts DC directly; no rotating machine at the panel.
Batteries invert likewise.
Synchronous inertia from rotating machines historically stabilised frequency.
Inverter-dominated grids now synthesise inertia electronically (grid-forming controls).
BEE graduates will meet both worlds. Chapter 11 covers the rotating half.
Grid codes increasingly specify fault ride-through for converters on par with alternators.

### Extended study: synchronous motor worked numbers

**Worked Example 11.8 — unity-power-factor current.**

**Problem:** Three-phase synchronous motor: 9.2 kW shaft output input basis simplified as electrical input 9200 W at 400 V line, unity pf. Find the line current at unity pf.

**Solution:**

1. `Line current: I = 9200/(√3 × 400 × 1.0) = 13.2791 A`.

2. At pf 0.8 leading (overexcited, compensating duty): `I = 9200/(√3 × 400 × 0.8) = 16.5989 A`, delivering `9200 × 0.75 = 6900 var` capacitive.

3. Extra current heats windings without extra watts — the price of var support, exactly as Section 11.6 extended study reasoned.

4. Starting requires pony motor, damper-cage induction start, or VFD ramp. Damper windings (Section 11.4.2) double as the starting cage.

5. Once synchronised, speed is schedule-locked to grid frequency irrespective of load (within pull-out).

6. Large compressors and mills still specify synchronous drives for pf correction plus exact speed.

**Engineering check:** Unity-pf sizing exercises like this one appear verbatim in university papers. ✓

### Extended study: alternator paralleling conditions

Synchronising a generator to a live bus demands: same voltage magnitude, same frequency (with slight slip for phase sweeping), same phase sequence, and phase coincidence at contact closure.
Lamp methods (dark-lamp and bright-lamp) visualise phase windows on the bench.
Modern synchroscopes automate the approach; automatic synchronisers close breakers at the computed instant.
Mismatched voltage causes circulating reactive surges. Wrong sequence parallels two rotating fields opposed — mechanical destruction.
Large grids synchronise continuously through power-system stabilisers and governors sharing droop (Section 11.5 extended study).
BEE practical scope is the four conditions and the lamp method logic.
Appendix B does not parallel alternators; the theory questions stand alone.

### Extended study: special motors selection recap

Universal motors win handheld tools and appliances where AC supply and speed control matter more than brush life.
Steppers win open-loop positioning at modest speeds and torques.
Servos win accuracy-critical axes at higher cost.
BLDC/PMSM win efficiency-and-life-critical drives (fans, EVs, drones).
Reluctance types win extreme-speed reliability niches.
Table-reading examinations invert the matrix in Section 11.5 extended study: given symptoms, name the machine family.
Humming induction single-phase (failed capacitor), sparking universal (worn brushes), silent stepper losing counts (overload mid-move): symptom diagnosis is a graduate skill this chapter seeds.

### Extended study: power versus load angle `[Advanced Extension]`

**Worked Example 11.9 — the sine law in watts.**

**Problem:** Single-phase equivalent of Example 11.4: terminal `V = 230 V`, generated emf `E = 263.0589 V`, synchronous reactance `Xs = 5 Ω` (resistance neglected for the power-angle skeleton). Find the power at the given load angle and the pull-out power.

**Solution:**

1. `Power transferred: P = (V·E/Xs)·sinδ = (230 × 263.0589/5)·sinδ = 12100.7094·sinδ W`.

2. δ = 20°: `P = 4138.6864 W`.

3. δ = 30°: `P = 6050.3547 W`.

4. δ = 45°: `P = 8556.4937 W`.

5. δ = 90°: `P = 12100.7094 W` (pull-out ceiling).

6. Normal machines operate at modest δ (20–40°) leaving 2–3× torque margin to pull-out.

7. Mechanical input surplus advances δ; synchronising torque (the sine slope) restores balance. Hunting (Section 11.4.2) is oscillation about whatever δ equilibrium the load demands.

8. Resistance, saliency (two-reactance model) and saturation refine the skeleton in machines courses. The sine shape and its 90° ceiling survive every refinement.

**Engineering check:** Examiners ask for P at a δ and the pull-out value. Two substitutions; method marks secured. ✓

### Extended study: excitation systems survey

Static exciters rectify AC auxiliary power into field DC with fast thyristor control. Brushless exciters mount the rectifier on the shaft, eliminating slip rings at the cost of rotating electronics.
Automatic voltage regulators close the loop on terminal voltage, holding schedule against load reactive swings.
Power-system stabilisers inject damping signals into the exciter to suppress hunting oscillations (Section 11.4.2).
Field forcing capability (ceiling voltage multiples) determines fault-support depth during grid disturbances.
BEE scope: name the blocks (source, rectifier, AVR) and their jobs.
Exciter response speed is why synchronous condensers react faster than switched capacitor banks to voltage sags.

### Extended study: microstepping resolution

**Worked Example 11.10 — finer commanded steps.**

**Problem:** Stepper of Example 11.7: 1.8° full steps, 200 steps/rev. Find the microstep angle and the steps per revolution at 16 microsteps.

**Solution:**

1. Drive set to 16 microsteps per full step: commanded positions `= 200 × 16 = 3200 per rev`.

2. Commanded angle per microstep: `360/3200 = 0.1125°`.

3. Microstepping smooths motion and reduces resonance excitation; it does not multiply true positioning accuracy proportionally, because detent torque wells and load torque distort intermediate equilibria.

4. Open-loop honesty limits (Section 11.4.6 clinic) apply at every subdivision.

5. Encoder-closed steppers report true position and alarm on lost steps.

6. Printer and CNC specifications quote microstep settings as smoothness features, not accuracy guarantees.

**Engineering check:** Examinations test the division `360/(steps × microsteps)`. One line, then the caveat sentence. ✓

### Extended study: synchronous reactance drop

**Worked Example 11.11 — volts behind the reactance.**

**Problem:** Machine of Example 11.4: `Xs = 5 Ω` (illustrative), armature current 20 A at 0.8 pf lagging, terminal voltage 230 V. Find the reactance drop phasor and the generated emf `Eg`.

**Solution:**

1. Reactance drop magnitude: `IXs = 20 × 5 = 100 V`.

2. Current phasor at 0.8 pf lagging: `I = 20∠−36.8699° = 16 − j12 A`. The drop `jXs·I` sits 90° ahead of the current: `j5 × (16 − j12) = 60 + j80 V` (magnitude `√(60² + 80²) = 100 V`).

3. Generated emf (generator convention): `Eg = V + jXs·I = 230 + 60 + j80 = 290 + j80 V`, so `|Eg| = 300.83 V` at `tan⁻¹(80/290) = 15.42°` ahead of terminal voltage — load angle δ = 15.42°.

4. At twice Example 11.4's current the emf headroom roughly doubles: field excitation must supply terminal voltage plus this rotating-headroom drop, or the regulator ceiling limits lagging loads.

**Engineering check:** The 90°-ahead rule turns 20 A at 0.8 lagging into a 100 V drop at 53.13°, lifting Eg to 300.83 V. ✓


### Extended study: nowhere-slip discipline

Synchronous steady state admits zero slip by definition; transient hunting (Section 11.4.2) oscillates δ around equilibrium, averaging zero.
Any "slip" quoted for a synchronous machine signals either starting/asynchronous running on damper windings or an error.
Induction counterparts slip continuously (Chapter 10). The contrast is a favourite viva trap.
Pull-out margins (Example 11.9 sine ceiling) replace slip as the stability language here.
Examiners reward candidates who name the correct stability variable for the machine family.

### Extended study: pull-out margin factor `[Advanced Extension]`

**Worked Example 11.12 — margin at thirty degrees.**

**Problem:** Machine of Example 11.9: pull-out power `12100.7094 W` at δ = 90°; operating point δ = 30° delivers `6050.3547 W`. Find the margin factor at δ = 30°.

**Solution:**

1. Margin factor: `12100.7094/6050.3547 = 2`.

2. Doubling load power from this point needs δ → 90° exactly; beyond it, synchronism is lost.

3. Transient disturbances (faults, switching) swing δ dynamically; equal-area stability criteria (later courses) judge whether swing energy returns.

4. Steady margin 2× is the healthy synchronous-motor selection zone.

**Engineering check:** Excitation boost raises E and therefore the whole sine curve (Example 11.9 formula) — pull-out grows with field current until saturation. ✓

### Extended study: black-start awareness

Grid restoration energises blocks from hydro or designated black-start units whose exciters and governors establish voltage/frequency islands.
Synchronous condensers and hydro units anchor restoration islands because they synthesise voltage stiffly (Section 11.6 extended study exciter note).
Inverter-based resources increasingly qualify with grid-forming controls.
BEE scope: vocabulary only (island, black start, cranking path).

### Extended study: generated emf behind larger reactance `[Advanced Extension]`

**Worked Example 11.13 — eight ohms of synchronous reactance.**

**Problem:** Terminal `V = 230∠0° V`; load current `I = 15∠−36.8699° A` (pf 0.8 lagging); `Xs = 8 Ω` (illustrative). Find the generated emf phasor Eg and the load angle δ.

**Solution:**

1. Current rectangular: `12 − j9 A`.

```
Reactance drop: I·jXs = (12 − j9)(j8) = 72 + j96 V
```

```
Generated emf: Eg = 230 + 72 + j96 = 302 + j96 V
```

```
Magnitude: |Eg| = √(302² + 96²) = 316.8912 V. Angle: atan(96/302) = 17.6345°
```

2. Compare Example 11.4 (Xs = 5 Ω, I = 10 A): Eg = 263.0589∠8.7462° V. Heavier current through larger reactance inflates Eg far above terminal voltage.

3. Field system must sustain that emf at rated lagging load — excitation ceiling sizing starts here.

**Engineering check:** Load angle δ here reads 17.6345° (Eg ahead of V), still on the stable sine slope (Section 11.9 extended study). ✓

### Extended study: pole-count speed table

Synchronous speeds at 50 Hz by pole count: 2P → 3000 rpm; 4P → 1500; 6P → 1000; 8P → 750 (Example 11.5); 12P → 500.0000 rpm (`120 × 50/12`).
Hydro turbines favour high pole counts for low-speed water wheels; steam turbines favour 2-pole simplicity.
Gearboxes decouple prime-mover speed from pole count where economics prefer (wind turbines, Section 11.6 extended study generation mix).
Examiners reverse the formula freely: given rpm and frequency, solve poles. `P = 120f/N` must be reflexive.

### Extended study: leading-pf motor current

**Worked Example 11.14 — pf 0.9 leading duty.**

**Problem:** Synchronous motor of Example 11.8 (9200 W input class, 400 V three-phase) operated overexcited at pf 0.9 leading. Find the line current at pf 0.9 leading.

**Solution:**

1. `Line current: I = 9200/(√3 × 400 × 0.9) = 14.7545 A`.

2. Reactive power delivered: `Q = P·tan(acos 0.9) = 9200 × 0.4843 = 4455.7634 var` capacitive.

3. Compare unity pf (Example 11.8): 13.2791 A. var support costs +1.4754 A of line current (~11 percent more heating at same watts).

4. Plant compensation economics: synchronous motors at part load often run overexcited as rotating compensators, trading copper heat for avoided capacitor-bank cost.

**Engineering check:** V-curve reading (Section 11.6 extended study): fixed kW, excitation rises through unity minimum into leading territory; current follows the V's right arm. ✓

### Extended study: starting pull-in conditions

Pull-in to synchronism after damper-cage run-up requires load angle capture within the swing energy the field can absorb.
Reduced-voltage starting lengthens run-up but weakens pull-in torque (voltage-squared family, Chapter 10 star ratios).
VFD starting eliminates the hazard class entirely by ramping frequency from standstill (Section 11.5 extended study BLDC contrast for PM machines; synchronous drives follow analogous ramps).
Nameplate pull-in torque figures guard application selection for compressor duties.

### Extended study: load angle for a target power `[Advanced Extension]`

**Worked Example 11.15 — inverting the sine law.**

**Problem:** Machine of Example 11.9: `P = 12100.7094·sinδ W`. Find the load angle δ for P = 8000 W.

**Solution:**

1. Target P = 8000 W: `sinδ = 8000/12100.7094 = 0.6612`.

2. Load angle: `δ = asin(0.6612) = 41.3852°`.

3. Stable root chosen below 90° (Example 11.9 operating zone); the supplementary 138.6148° root is the unstable equilibrium examiners expect candidates to reject explicitly.

4. Margin check: pull-out ratio `12100.7094/8000 = 1.5126` remaining.

**Engineering check:** Excitation raise (E up) steepens the sine amplitude (Section 11.9 extended study), pulling δ back for the same watts — the AVR's operating mechanism in one substitution. ✓

### Extended study: synchronising power coefficient `[Advanced Extension]`

Near an operating point, synchronising stiffness `dP/dδ = Pmax·cosδ` (from the sine law derivative, Chapter 0 calculus).
At δ = 41.3852°: `dP/dδ = 12100.7094 × cos(41.3852°) = 12100.7094 × 0.7502 = 9077.3 W/rad`.
Stiffness falls as δ → 90° (cos → 0): hunting oscillations slow and deepen near pull-out — physics behind margin discipline.
Heavy excitation (high Pmax) stiffens the lock. Damper windings dissipate the resulting oscillation energy (Section 11.4.2).

### Extended study: light-load load angle `[Advanced Extension]`

**Worked Example 11.16 — four kilowatts on the sine curve.**

**Problem:** Machine of Example 11.9: `P = 12100.7094·sinδ W`. Find the load angle δ for P = 4000 W.

**Solution:**

1. `Target P = 4000 W: sinδ = 4000/12100.7094 = 0.3306`.

2. Load angle: `δ = asin(0.3306) = 19.3027°`.

3. Synchronising stiffness here: `dP/dδ = Pmax·cosδ = 12100.7094 × cos(19.3027°) = 12100.7094 × 0.9438 = 11420.6 W/rad`.

4. At δ = 30° (Example 11.10 extended study): stiffness `12100.7094 × cos30° = 10479.5217 W/rad`.

5. Stiffness declines monotonically toward pull-out (δ = 90°, stiffness → 0). Light-load operation is therefore the stiffest, best-damped regime.

**Engineering check:** Hunting frequency scales with √stiffness/inertia in later courses; the trend already visible here is the BEE payload. ✓

### Extended study: excitation and stiffness

Raising field current raises E, hence Pmax, hence stiffness at every δ (Section 11.15 extended study).
Overexcited synchronous condensers (Section 11.14 extended study leading duty) present stiff voltage support by the same mechanism.
Underexcitation softens the lock and invites pull-out — AVR ceiling settings guard this boundary.

### Extended study: load-angle ladder `[Advanced Extension]`

**Worked Example 11.17 — three rungs on the sine curve.**

**Problem:** Machine of Examples 11.9/11.15/11.16: `P = 12100.7094·sinδ W`. Find the load angle and synchronising stiffness at each rung of the ladder.

**Solution:**

1. P = 4000 W: δ = 19.3027° (Example 11.16).

```
- P = 6000 W: sinδ = 6000/12100.7094 = 0.4958; δ = asin(0.4958) = 29.7251°
```

2. P = 8000 W: δ = 41.3852° (Example 11.15). Pull-out at 90°.

3. Stiffness ladder (`Pmax·cosδ`): δ = 19.3027° → ≈11420.6 W/rad (Example 11.16); δ = 29.7251° → `12100.7094 × cos(29.7251°) = 12100.7094 × 0.8685 = 10509 W/rad`; δ = 41.3852° → ≈9077.3 W/rad (Example 11.10 extended study).

**Engineering check:** Operating points climb the sine while stiffness drains away. Margin discipline (Section 11.12 extended study factor 2 at δ = 30°) keeps machines on the stiff, safe rungs. ✓

### Extended study: sixty-degree power point `[Advanced Extension]`

**Worked Example 11.18 — deep on the sine curve.**

**Problem:** Machine of Examples 11.9–11.17: `P = 12100.7094·sinδ W`. Find the power at δ = 60° and the margin factor there.

**Solution:**

1. `At δ = 60°: P = 12100.7094 × sin60° = 12100.7094 × 0.866 = 10479.5217 W`.

2. Ladder so far: 4000 W at 19.3027°, 6000 W at 29.7251°, 8000 W at 41.3852°, 10479.5217 W at 60°, pull-out 12100.7094 W at 90°.

3. Increments shrink per degree as the sine flattens — equal power steps demand growing angle steps beyond 45°.

4. Synchronising stiffness at 60°: `Pmax·cos60° = 12100.7094 × 0.50 = 6050.3547 W/rad` — half the δ = 0 value.

**Engineering check:** Operating this deep leaves margin factor `12100.7094/10479.5217 = 1.1547`. Protection and AVR forcing guard such territory in practice; BEE scope is reading the ladder. ✓

### Extended study: seventy-five-degree rung `[Advanced Extension]`

**Worked Example 11.19 — near the ceiling.**

**Problem:** Ladder of Example 11.18 extended to δ = 75°. Find the power at δ = 75° and the remaining margin.

**Solution:**

1. Ladder of Example 11.18 extended to δ = 75°: `P = 12100.7094 × sin75° = 11688.3877 W`.

2. Margin factor: `12100.7094/11688.3877 = 1.0353` — barely 3.5 percent of power headroom remains.

3. Synchronising stiffness: `Pmax·cos75° = 3131.8941 W/rad`, a quarter of the δ = 0 value.

4. Hunting at this depth is slow, wide and poorly damped: the practical prohibition zone long before true pull-out at 90°.

5. Grid codes and AVR forcing ceilings exist to keep operating angles in the stiff zone (δ ≲ 40–50° class duties).

**Engineering check:** The ladder's lesson compresses to one sentence: power proximity to pull-out is measured by angle, not watts. ✓

Reading operating points off the V-curves deserves the same discipline: fix the mechanical load, then move along excitation and watch armature current pass through its minimum at unity power factor. Over-excitation beyond that minimum buys leading reactive current the installation may not want; under-excitation invites lagging current and a shrinking stability margin together. The load-angle ladder therefore reads in two directions at once — rising load swings the rotor back and consumes synchronising margin, while falling excitation flattens the power-angle peak exactly when the swing needs it most. Examiners reward answers that state both effects in one breath: angle for the mechanical balance, excitation for the reactive balance, and the curve family that couples them.

## 11.5 Chapter summary

- `f = PN/120`. Synchronous speed depends only on frequency and poles.
- Alternator: rotating field, stationary armature, AVR holds voltage.
- Synchronous motor: locked speed, V-curves for power-factor control.
- Stepper step angle: `360/(teeth × phases)`.

## 11.6 Problems

**Section A — conceptual.**
- **P11.1** Find generated frequency: 4 poles at 1500 rpm. `[A]`
- **P11.2** Find synchronous speed: 8 poles at 50 Hz. `[A]`
- **P11.3** A variable-reluctance stepper has 12 rotor teeth and 2 phases (unipolar drive). Find the step angle and steps per revolution. `[A]`

**Section B — standard.**
- **P11.4** Synchronous motor shaft power 3 kW at 1000 rpm. Find torque. `[B]`
- **P11.5** The stepper of Worked Example 11.3 (5 degrees per step): find steps per revolution. `[B]`
- **P11.6** Find frequency: 10 poles at 600 rpm. `[B]`
- **P11.11** Alternator phase: `f = 50 Hz`, peak flux 0.01 Wb, 200 turns. Find generated emf per phase. `[B]`
- **P11.12** Find synchronous angular speed for a 2-pole, 50 Hz machine in rad/s. `[B]`

**Section C — extension.**
- **P11.7** Find synchronous speed: 6 poles at 60 Hz. `[C]`
- **P11.8** Torque is 20 N·m at 1000 rpm. Find mechanical power in kW. `[C]`
- **P11.9** A bipolar hybrid stepper has 50 rotor teeth and 5 phases. Find the full-step angle. `[C]`
- **P11.10** For P11.9, find steps per revolution. `[C]`

Answers to all problems are in Appendix C.

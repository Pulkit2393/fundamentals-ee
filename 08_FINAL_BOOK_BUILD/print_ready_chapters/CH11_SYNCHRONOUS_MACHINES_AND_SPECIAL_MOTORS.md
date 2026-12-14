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

**Solution:**

1. `f = 6 × 1000/120 = 50 Hz`.

2. Speed and poles jointly fix generated frequency.

**Engineering check:** Governor speed control is therefore frequency control. ✓

## 11.2 Alternator and synchronous motor

### 11.2.1 Alternator essentials

Most alternators rotate the field and keep armature stationary. DC field current comes through slip rings or a brushless exciter. Armature emf follows the Chapter 8 EMF equation per phase, extended here by the winding factor for distributed or short-pitched windings: `Eph = 4.44·f·Φm·Nph·kw` with `kw = kp·kd` (`kw = 1` recovers the Chapter 8 form).

Simplified calculations in this chapter take `kw = 1` (concentrated full-pitch idealisation) and say so where used. Terminal voltage sags under lagging load by armature reaction. Automatic voltage regulators adjust field current to hold voltage. Prime movers (steam, water, diesel) set speed and hence frequency.

### 11.2.2 Synchronous motor essentials

A synchronous motor pulls into step after starting. Torque depends on load angle between rotor and field. Overexcitation supplies leading (capacitive) vars (overcompensated operation). Underexcitation absorbs lagging vars like an inductive load. V-curves plot armature current against field current at fixed load. Minimum current occurs near unity power factor. Starting needs pony motor, damper cage, or drive assistance. Hunting is small oscillation about steady load angle after disturbances. Damper windings damp hunting and help starting.

**Worked Example 11.2 — shaft torque at locked speed.**

**Problem:** Synchronous motor delivers 5 kW shaft at 1500 rpm. Find the shaft torque.

**Solution:**

1. Locked speed angular velocity: `157.0796 rad/s`.

```
Torque: T = 5000/157.0796 = 31.831 N·m
```

**Engineering check:** Speed does not fall under load. Load angle absorbs the change instead. ✓

### 11.2.3 Power-angle relation (derivation)

Round-rotor skeleton per phase (Figure 11.1): generated emf **Ef** behind synchronous reactance `jXs`, terminal voltage **V** as reference. Generator convention: **Ef** leads **V** by load angle δ, so `Ef = Ef∠δ`, `V = V∠0°`. Armature current (out of the machine): `Ia = (Ef − V)/(jXs)`. Complex power (three-phase, Section 5.1 convention `S = 3V·Ia*`):

`S = 3V·j(Ef∠−δ − V)/Xs = (3VEf/Xs)·sinδ + j(3V/Xs)·(Ef·cosδ − V)`

Reading real and imaginary parts:

`P3φ = (3·V·Ef/Xs)·sinδ`,    `Q3φ = (3V/Xs)·(Ef·cosδ − V)`.

Salient rotors (`Xd ≠ Xq`) add the reluctance term `Prel = (3V^2/2)(1/Xq − 1/Xd)·sin2δ` to the power below: torque persists even at `Ef = 0`, peaking at `δ = 45°` rather than 90°. Round-rotor `Xd = Xq` kills it, recovering the formulas above. Three consequences structure the rest of the chapter. (1) Pull-out: P peaks at δ = 90° where `sinδ = 1`; beyond it `dP/dδ < 0` and synchronism is lost. (2) Stiffness `dP/dδ = Pmax·cosδ` sets hunting frequency and stability margin.

(3) Reactive control: at fixed mechanical load (fixed P), raising Ef (field current) reduces δ and raises Q delivered while P stays put by premise — along the V-curves (Figure 11.4), armature current first falls to the unity-pf minimum then rises leading as excitation grows. Numeric audit on Example 11.13: `Ef = 316.8912 V`, `δ = 17.6345°`, Xs = 8 Ω gives `P = (3×230×316.8912/8)·sin(17.6345°) = 8280 W`, matching `3·V·Re(Ia*) = 3 × 230 × 12` directly.

### 11.2.4 Measuring Xs: open-circuit and short-circuit tests

`Xs` is measured, not guessed. Open-circuit test: drive the unloaded alternator at rated speed, vary field current, record terminal voltage — the open-circuit characteristic (OCC). Short-circuit test: short the terminals, vary field current, record armature current — rated current is reached at a field current `If,sc`. At that same field current the OCC gives the internal emf `Ef` that the short-circuit current overcomes, so for a star-connected stator `Xs = Voc,ph/Isc,ph = Voc,L/(√3·Isc,L)` per phase (armature resistance Ra, measured separately by a DC millivolt drop test at standstill, is usually a few percent of Xs and is neglected in the power-angle formulas with the neglect stated).

Non-linearity of the OCC (saturation) makes synchronous-reactance values test-dependent; the unsaturated value from the initial slope and the saturated value at rated voltage bracket practice, and nameplate `Xs` states which. This is the alternator counterpart of Chapter 8's open/short-circuit transformer tests: two boundary conditions separate what one equation mixes.

## 11.3 Special motors survey

### 11.3.1 Universal motor

A series DC motor with commutator runs on AC or DC. High speed and compact size suit drills, mixers and vacuum cleaners. Brush wear limits life. Laminated cores (thin insulated sheets, not solid iron) keep eddy loss sane on AC.

### 11.3.2 Stepper motor

A stepper moves one precise angle per pulse. Variable-reluctance (VR) steppers energise one phase polarity sequence at a time:

```
VR: step angle = 360° / (m × Nr)
```

Hybrid steppers (unipolar or bipolar drive) double the steps per electrical cycle — bipolar drive by energising each phase in both polarities in turn, unipolar drive by sequencing centre-tapped half-windings:

```
Hybrid (unipolar or bipolar): step angle = 360° / (2 × m × Nr)
```

Here `m` is the phase count and `Nr` the rotor tooth count. The standard 2-phase 50-tooth hybrid steps `360/(2×2×50) = 1.8°`; a 5-phase 50-tooth hybrid steps `360/(2×5×50) = 0.72°`.

**Worked Example 11.3 — step angle.**

**Problem:** Hybrid stepper: 24 rotor teeth, 3 phases, bipolar drive. Find the full-step angle and the steps per revolution.

**Solution:**

1. Hybrid (bipolar) step angle: `360/(2 × 3 × 24) = 2.5°`.

2. Steps per revolution: `360/2.5 = 144` (2 × 3 × 24 step events per revolution).

3. Open-loop pulse counting gives position without encoder feedback.

**Engineering check:** Missed steps go undetected without feedback. That is the trade-off. ✓

![Figure 11.1: Synchronous machine round-rotor per-phase equivalent circuit](../../06_BOOK_ASSETS/figures/fig38_sync_equivalent.png)



### 11.3.3 Reluctance and brushless motors

A reluctance motor aligns its rotor to minimum reluctance each cycle. No rotor currents or magnets are needed. Synchro-reluctance designs run locked to supply frequency. Brushless DC and permanent-magnet synchronous motors commutate electronically. They dominate modern drives, fans and electric vehicles. Control electronics replace commutator and brushes entirely.

## 11.4 Deep dives


### 11.4.1 Generated emf worked

**Worked Example 11.4 — generated emf behind synchronous impedance.**

**Problem:** Terminal voltage `230∠0° V` rms. Load current `10∠-36.8699° A` (pf 0.8 lagging), synchronous reactance `Xs = 5 Ω`. Find the generated emf phasor Ef.

**Solution:**

1. Synchronous impedance `Z_s = j5 Ω` (illustrative).

2. Generated emf: `Ef = V + I_a Z_s`.

```
I_a Z_s = 10∠-36.8699° × 5∠90° = 50∠53.1301° = 30 + j40 V
```

```
Ef = 260 + j40 = 263.0589∠8.7462° V
```

3. Internal emf exceeds terminal voltage under lagging load.

**Engineering check:** Field must supply that excess. Regulation calculations start here. ✓

### 11.4.2 Pioneer spotlight: Ferraris and Tesla together

Ferraris in Turin and Tesla in America independently published rotating fields in 1888. Priority disputes aside, industry adopted polyphase synchronously worldwide. Alternators still generate nearly all grid electricity by their principle. Chapter 11 is that principle with governors attached.

### 11.4.3 Common errors clinic

- **Slip language on synchronous machines.** No slip in steady state. Load angle moves instead.
- **V-curve inversion.** Overexcited draws leading current. Check axis labels.
- **Stepper missed steps invisible.** Open-loop risk. Feedback or margin required.
- **Universal motor on AC saturation ignored.** Laminated cores mandatory.






### 11.4.4 Hunting and damping

Load steps disturb load angle. Rotor oscillates (hunts) about the new steady angle. Damper cage windings induce braking currents during oscillation. They also provide starting torque asynchronous-style. Without dampers, hunting can pull the machine out of step. Grid codes specify damping and synchronising capability accordingly.

Synchronous steady state admits zero slip by definition; transient hunting oscillates δ around equilibrium, averaging zero. Any "slip" quoted for a synchronous machine signals either starting/asynchronous running on damper windings or an error. Induction counterparts slip continuously (Chapter 10). The contrast is worth stating explicitly. Pull-out margins (Example 11.9 sine ceiling) replace slip as the stability language here. Naming the correct stability variable for the machine family is the point.



### 11.4.5 Concept check

**Q1.** Alternator frequency set by? **Answer:** Poles × speed / 120.
**Q2.** Overexcited synchronous motor pf? **Answer:** Leading.
**Q3.** Stepper steps/rev from step angle? **Answer:** `360/step angle`.
**Q4.** Damper winding purposes? **Answer:** Damping hunting + starting help.


### 11.4.6 Synchronous speed by pole count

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

Synchronous speeds at 50 Hz by pole count: 2P → 3000 rpm; 4P → 1500; 6P → 1000; 8P → 750; 12P → 500 rpm (`120 × 50/12`). Hydro turbines favour high pole counts for low-speed water wheels; steam turbines favour 2-pole simplicity. Gearboxes decouple prime-mover speed from pole count where economics prefer (wind turbines, Section 11.4.15 generation mix). The formula reverses freely: given rpm and frequency, solve poles. `P = 120f/N` must be reflexive.

![Figure 11.2: Synchronous machine phasors: over-excited and under-excited](../../06_BOOK_ASSETS/figures/fig39_sync_phasors.png)



### 11.4.7 V-curves with numbers

**Worked Example 11.6 — fixed 5 kW shaft load, varying excitation.**

**Problem:** Terminal voltage held at 230 V (single-phase equivalent, losses neglected; 5000 W electrical input). Find the armature current at unity, 0.8 lagging and 0.8 leading pf.

**Solution:**

1. Unity pf: `I = 5000/230 = 21.7391 A`.

2. pf 0.8 lagging (underexcited): `I = 5000/(230 × 0.8) = 27.1739 A`; Q = `5000 × 0.75 = 3750 var` absorbed inductive.

3. pf 0.8 leading (overexcited): same 27.1739 A, but 3750 var delivered capacitive.

4. Armature current is minimum at unity pf for a given kW.

5. Overexcitation past unity raises current again while pf turns leading.

6. Plotting current against field current gives the V shape.

7. Synchronous condensers run unloaded (zero shaft power) purely for var support.

8. Grid operators dispatch excitation like a reactive-power throttle.

**Engineering check:** Draw the V, mark unity, label lagging/leading halves; the method ends there. ✓

### 11.4.8 Load angle and power transfer `[Advanced Extension]`

Power transferred across synchronous reactance (simplified): `P ∝ (V·Ef/Xs)·sin δ`. δ is the load angle between generated emf `Ef` and terminal voltage `V`. Generator convention (used in this chapter): `Ef` leads `V` by `+δ`, and output power follows `P ∝ sinδ`. Motor convention: `Ef` lags `V` by `δ` (generator-convention angle `−δ`; rotor lagging the rotating field), so the same sine law reads negative output — power absorbed.

Always state the mode before quoting a δ sign. Maximum at δ = 90°. Stability margin shrinks beyond it. Increasing mechanical input advances δ until synchronising torque balances. Pull-out torque is the δ = 90° ceiling. Rotor swings (hunting, Section 11.4.4) are oscillations in δ. Damper windings and governors damp those swings. Infinite-bus assumptions (fixed V, f) underlie BEE-level analysis. Real grids are stiff but not infinite; stability studies refine the picture.


### 11.4.9 Stepper steps worked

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


### 11.4.10 Universal motor on AC

Series-wound commutator motor with laminated core runs on AC or DC. Current reversal accompanies flux reversal each half-cycle; torque direction persists. Core lamination matters: solid iron would eddy-heat uselessly on AC. Brush sparking worsens on AC; compensating windings help larger units. Speed control by voltage triac chopping (drills) or tapped field. Household appliances standardised on it for a century. Power density is high; brushes wear and noise is the tax. Chapter 9 series-motor laws transfer intact, with AC caveats.


### 11.4.11 Servo systems

Servo = motor plus position sensor plus controller closing a follow-up loop. Command angle arrives; encoder reports actual angle; drive corrects error. AC servos use induction or permanent-magnet synchronous motors with VFDs. DC servos survive in education kits and legacy equipment. Steps lose count silently; servos never guess.

Bandwidth (loop speed) limits how violently the shaft tracks commands. Robot joints, antenna positioners, throttle actuators: all servos. BEE scope: block diagram literacy — command, comparator, drive, motor, feedback. An open-loop stepper makes the same point on any bench: commanded steps are assumed, never verified, which is its honesty limit.


### 11.4.12 Brushless DC drives

Brushless DC: stator windings energised electronically in sequence. Hall sensors (or back-EMF sensing) report rotor magnet position. Six-step commutation energises two phases at a time. Torque ripple appears as commutation switches between phase pairs. Field-oriented control sinusoidally drives all three phases for smooth torque. Drone motors, e-bike hubs, computer fans: BLDC everywhere. Sensorless startup infers position from back EMF once spinning. Controller silicon replaces brushes; firmware replaces commutator geometry. BLDC versus brushed comparisons are asked routinely. Build the contrast-table habit.


### 11.4.13 Reluctance torque

Reluctance torque arises from rotor anisotropy: flux prefers low-reluctance axis. Salient rotor aligns its low-reluctance axis with stator field. No rotor currents needed; cage dampers still fitted for starting/damping. Switched reluctance drives pulse stator phases as rotor teeth align. High-speed reliability (no magnets, no rotor conductors) suits aerospace starters/generators. Torque ripple and acoustic noise historically limited adoption. Power electronics maturity revives the family. BEE scope: recognise anisotropy as a torque source distinct from Lorentz force on currents.


### 11.4.14 Motor selection matrix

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



### 11.4.15 Generation mix and inertia

Grid electricity still comes overwhelmingly from synchronous alternators. Hydro, thermal, nuclear and geothermal prime movers all drive them. Wind turbines feed through converters (doubly-fed or full) decoupling shaft speed. Solar PV inverts DC directly; no rotating machine at the panel. Batteries invert likewise. Synchronous inertia from rotating machines historically stabilised frequency. Inverter-dominated grids now synthesise inertia electronically (grid-forming controls). BEE graduates will meet both worlds. Chapter 11 covers the rotating half. Grid codes increasingly specify fault ride-through for converters on par with alternators.

### 11.4.16 Synchronous motor worked numbers

**Worked Example 11.8 — unity-power-factor current.**

**Problem:** Three-phase synchronous motor: 9.2 kW shaft output input basis simplified as electrical input 9200 W at 400 V line, unity pf. Find the line current at unity pf.

**Solution:**

1. `Line current: I = 9200/(√3 × 400 × 1.0) = 13.2791 A`.

2. At pf 0.8 leading (overexcited, compensating duty): `I = 9200/(√3 × 400 × 0.8) = 16.5989 A`, delivering `9200 × 0.75 = 6900 var` capacitive.

3. Extra current heats windings without extra watts — the price of var support, exactly as Section 11.4.7 reasoned.

4. Starting requires pony motor, damper-cage induction start, or VFD ramp. Damper windings (Section 11.4.4) double as the starting cage.

5. Once synchronised, speed is schedule-locked to grid frequency irrespective of load (within pull-out).

6. Large compressors and mills still specify synchronous drives for pf correction plus exact speed.

**Engineering check:** Unity-pf sizing exercises like this one repay a stated assumption line. ✓


### 11.4.17 Synchronising conditions

Synchronising a generator to a live bus demands: same voltage magnitude, same frequency (with slight slip for phase sweeping), same phase sequence, and phase coincidence at contact closure. Lamp methods (dark-lamp and bright-lamp) visualise phase windows on the bench. Modern synchroscopes automate the approach; automatic synchronisers close breakers at the computed instant.

Mismatched voltage causes circulating reactive surges. Wrong sequence parallels two rotating fields opposed — mechanical destruction. Large grids synchronise continuously through power-system stabilisers and governors sharing droop (Section 11.4.6). BEE practical scope is the four conditions and the lamp method logic. Appendix B does not parallel alternators; the theory questions stand alone.



### 11.4.18 Power versus load angle `[Advanced Extension]`

**Worked Example 11.9 — the sine law in watts.**

**Problem:** Single-phase equivalent of Example 11.4: terminal `V = 230 V`, generated emf `Ef = 263.0589 V`, synchronous reactance `Xs = 5 Ω` (resistance neglected for the power-angle skeleton). Find the power at the given load angle and the pull-out power.

**Solution:**

1. `Power transferred: P = (V·Ef/Xs)·sinδ = (230 × 263.0589/5)·sinδ = 12100.7094·sinδ W`. At the given load angle δ = 8.7462° (Worked Example 11.4): `P = 12100.7094 × sin(8.7462°) = 1840.0 W` (check: `V·I·pf = 230 × 10 × 0.8 = 1840 W`).

2. δ = 20°: `P = 4138.6864 W`.

3. δ = 30°: `P = 6050.3547 W`.

4. δ = 45°: `P = 8556.4937 W`.

5. δ = 90°: `P = 12100.7094 W` (pull-out ceiling).

6. Normal machines operate at modest δ (20–30°) leaving 2–3× torque margin to pull-out (1.6–2.9× over the wider 20–40° band).

7. Mechanical input surplus advances δ; synchronising torque (the sine slope) restores balance. Hunting (Section 11.4.4) is oscillation about whatever δ equilibrium the load demands.

8. Resistance and saturation refine the skeleton in machines courses, and the sine shape with its 90° ceiling survives those refinements. Saliency (two-reactance model) is different: the reluctance term shifts the pull-out peak below 90°, toward 45° as it grows (Section 11.2.3).

**Engineering check:** P at a given δ and the pull-out value are two substitutions of the sine law. ✓



One table replaces the former ladder drills. With `Pmax = 12100.7094 W`:

| δ | sinδ = P/Pmax | P (W) | dP/dδ = Pmax·cosδ (W/rad) |
|---|---|---|---|
| 20° | 0.3420 | 4138.7 | 11371.0 |
| 30° | 0.5000 | 6050.4 | 10479.5 |
| 45° | 0.7071 | 8556.5 | 8556.5 |
| 60° | 0.8660 | 10479.5 | 6050.4 |
| 75° | 0.9659 | 11688.4 | 3131.9 |
| 90° | 1.0000 | 12100.7 | 0 |

Stiffness `dP/dδ` falls to zero at pull-out: the machine is stiffest near δ = 0 and marginal near 90°, which is why operating points sit at modest δ with the margin factor of Worked Example 11.12.

![Figure 11.3: Power-angle curve P(δ) with pull-out at δ = 90°](../../06_BOOK_ASSETS/figures/fig40_power_angle.png)


### 11.4.19 Exciters and automatic voltage regulators

Static exciters rectify AC auxiliary power into field DC with fast thyristor control. Brushless exciters mount the rectifier on the shaft, eliminating slip rings at the cost of rotating electronics. Automatic voltage regulators close the loop on terminal voltage, holding schedule against load reactive swings.

Power-system stabilisers inject damping signals into the exciter to suppress hunting oscillations (Section 11.4.4). Field forcing capability (ceiling voltage multiples) determines fault-support depth during grid disturbances. BEE scope: name the blocks (source, rectifier, AVR) and their jobs. Exciter response speed is why synchronous condensers react faster than switched capacitor banks to voltage sags.

### 11.4.20 Microstepping resolution

**Worked Example 11.10 — finer commanded steps.**

**Problem:** Stepper of Example 11.7: 1.8° full steps, 200 steps/rev. Find the microstep angle and the steps per revolution at 16 microsteps.

**Solution:**

1. Drive set to 16 microsteps per full step: commanded positions `= 200 × 16 = 3200 per rev`.

2. Commanded angle per microstep: `360/3200 = 0.1125°`.

3. Microstepping smooths motion and reduces resonance excitation; it does not multiply true positioning accuracy proportionally, because detent torque wells and load torque distort intermediate equilibria.

4. Open-loop honesty limits (Section 11.4.3 clinic) apply at every subdivision.

5. Encoder-closed steppers report true position and alarm on lost steps.

6. Printer and CNC specifications quote microstep settings as smoothness features, not accuracy guarantees.

**Engineering check:** The division `360/(steps × microsteps)` is one line; the caveat sentence follows it. ✓

### 11.4.21 Synchronous reactance drop

**Worked Example 11.11 — volts behind the reactance.**

**Problem:** Machine of Example 11.4: `Xs = 5 Ω` (illustrative), armature current 20 A at 0.8 pf lagging, terminal voltage 230 V. Find the reactance drop phasor and the generated emf `Ef`.

**Solution:**

1. Reactance drop magnitude: `IXs = 20 × 5 = 100 V`.

2. Current phasor at 0.8 pf lagging: `I = 20∠−36.8699° = 16 − j12 A`. The drop `jXs·I` sits 90° ahead of the current: `j5 × (16 − j12) = 60 + j80 V` (magnitude `√(60^2 + 80^2) = 100 V`).

3. Generated emf (generator convention): `Ef = V + jXs·I = 230 + 60 + j80 = 290 + j80 V`, so `|Ef| = 300.83 V` at `tan^-1(80/290) = 15.42°` ahead of terminal voltage — load angle δ = 15.42°.

4. At twice Example 11.4's current the emf headroom roughly doubles: field excitation must supply terminal voltage plus this rotating-headroom drop, or the regulator ceiling limits lagging loads.

**Engineering check:** The 90°-ahead rule turns 20 A at 0.8 lagging into a 100 V drop at 53.13°, lifting Ef to 300.83 V. ✓





### 11.4.22 Pull-out margin worked

**Worked Example 11.12 — margin at thirty degrees.**

**Problem:** Machine of Example 11.9: pull-out power `12100.7094 W` at δ = 90°; operating point δ = 30° delivers `6050.3547 W`. Find the margin factor at δ = 30°.

**Solution:**

1. Margin factor: `12100.7094/6050.3547 = 2`.

2. Doubling load power from this point needs δ → 90° exactly; beyond it, synchronism is lost.

3. Transient disturbances (faults, switching) swing δ dynamically; equal-area stability criteria (later courses) judge whether swing energy returns.

4. Steady margin 2× is the healthy synchronous-motor selection zone.

**Engineering check:** Excitation boost raises Ef and therefore the whole sine curve (Example 11.9 formula) — pull-out grows with field current until saturation. ✓


### 11.4.23 Black-start awareness

Grid restoration energises blocks from hydro or designated black-start units whose exciters and governors establish voltage/frequency islands. Synchronous condensers and hydro units anchor restoration islands because they synthesise voltage stiffly (Section 11.4.19 exciter note). Inverter-based resources increasingly qualify with grid-forming controls. BEE scope: vocabulary only (island, black start, cranking path).

### 11.4.24 Generated emf behind larger reactance `[Advanced Extension]`

**Worked Example 11.13 — eight ohms of synchronous reactance.**

**Problem:** Terminal `V = 230∠0° V`; load current `I = 15∠−36.8699° A` (pf 0.8 lagging); `Xs = 8 Ω` (illustrative). Find the generated emf phasor Ef and the load angle δ.

**Solution:**

1. Current rectangular: `12 − j9 A`.

```
Reactance drop: I·jXs = (12 − j9)(j8) = 72 + j96 V
```

```
Generated emf: Ef = 230 + 72 + j96 = 302 + j96 V
```

```
Magnitude: |Ef| = √(302² + 96²) = 316.8912 V. Angle: atan(96/302) = 17.6345°
```

2. Compare Example 11.4 (Xs = 5 Ω, I = 10 A): Ef = 263.0589∠8.7462° V. Heavier current through larger reactance inflates Ef far above terminal voltage.

3. Field system must sustain that emf at rated lagging load — excitation ceiling sizing starts here.

**Engineering check:** Load angle δ here reads 17.6345° (Ef ahead of V), still on the stable sine slope (Section 11.4.4 hunting and damping). ✓




### 11.4.25 Leading-pf motor duty worked

**Worked Example 11.14 — pf 0.9 leading duty.**

**Problem:** Synchronous motor of Example 11.8 (9200 W input class, 400 V three-phase) operated overexcited at pf 0.9 leading. Find the line current at pf 0.9 leading.

**Solution:**

1. `Line current: I = 9200/(√3 × 400 × 0.9) = 14.7545 A`.

2. Reactive power delivered: `Q = P·tan(acos 0.9) = 9200 × 0.4843 = 4455.7634 var` capacitive.

3. Compare unity pf (Example 11.8): 13.2791 A. var support costs +1.4754 A of line current (~11 percent more current, ~23 percent more I<sup>2</sup>R heating at same watts).

4. Plant compensation economics: synchronous motors at part load often run overexcited as rotating compensators, trading copper heat for avoided capacitor-bank cost.

**Engineering check:** V-curve reading (Section 11.4.7): fixed kW, excitation rises through unity minimum into leading territory; current follows the V's right arm. ✓

![Figure 11.4: Synchronous machine V-curves](../../06_BOOK_ASSETS/figures/fig20_synchronous_vcurve.png)



### 11.4.26 Pull-in to synchronism

Pull-in to synchronism after damper-cage run-up requires load angle capture within the swing energy the field can absorb. Reduced-voltage starting lengthens run-up but weakens pull-in torque (damper run-up torque follows the voltage-squared family, Chapter 10 star ratios; synchronising pull-in torque falls linearly with voltage at fixed field). VFD starting eliminates the hazard class entirely by ramping frequency from standstill (Section 11.4.12 BLDC contrast for PM machines; synchronous drives follow analogous ramps). Nameplate pull-in torque figures guard application selection for compressor duties.

## 11.5 Chapter summary

- `f = PN/120`. Synchronous speed depends only on frequency and poles.
- Alternator: rotating field, stationary armature, AVR holds voltage.
- Synchronous motor: locked speed, V-curves for power-factor control.
- Stepper step angle: VR `360°/(m·Nr)`; hybrid (unipolar or bipolar) `360°/(2·m·Nr)`.

## 11.6 Problems

**Section A — conceptual.**
- **P11.1** Find generated frequency: 4 poles at 1500 rpm. `[A]`
- **P11.2** A round-rotor alternator has `Pmax = 36000 W`. Find the synchronising power coefficient (stiffness) at δ = 30°. `[A]`
- **P11.3** Variable-reluctance stepper: `m = 3` phases (unipolar drive), `Nr = 12` rotor teeth. Find step angle and steps per revolution. `[A]`
- **P11.4** Limiting case: as δ → 90°, what happens to the synchronising stiffness dP/dδ, and what does that mean physically? `[A]`
- **P11.5** Under-excited alternator at fixed load: does it deliver or absorb reactive power? `[A]`

**Section B — standard.**
- **P11.6** Synchronous motor shaft power 3 kW at 1000 rpm. Find torque. `[B]`
- **P11.7** A three-phase generator delivers 15 kW at 0.8 pf lagging, `Vph = 230∠0° V`, `Xs = 2 Ω/phase`. Find Ef magnitude and angle. `[B]`
- **P11.8** Find frequency: 10 poles at 600 rpm. `[B]`
- **P11.9** Alternator phase: `f = 50 Hz`, peak flux 0.01 Wb, 200 turns, winding factor `kw = 1`. Find generated emf per phase. `[B]`
- **P11.10** Find synchronous angular speed for a 2-pole, 50 Hz machine in rad/s. `[B]`
- **P11.11** Bipolar hybrid stepper: 2 phases, Nr = 50. Find the step angle using the bipolar formula. `[B]`
- **P11.12** Per phase: `V = 230∠0° V`, `Ef = 300∠30° V`, `Xs = 2 Ω`. Find total reactive power Q3φ. `[B]`
- **P11.13** Per phase: `V = 230 V`, `Ef = 280 V`, `Xs = 2 Ω`, δ = 20°. Find total active power. `[B]`

**Section C — extension.**
- **P11.14** (a) Find synchronous speed and rotor mechanical angular speed for a 6-pole generator at 60 Hz. (b) A bipolar hybrid stepper has 24 rotor teeth and 4 phases. Find its step angle. `[C]`
- **P11.15** Torque is 20 N·m at 1000 rpm. Find mechanical power in kW. `[C]`
- **P11.16** A bipolar hybrid stepper has 50 rotor teeth and 5 phases. Find the full-step angle. `[C]`
- **P11.17** For P11.11, find steps per revolution. `[C]`
- **P11.18** Derive `P3φ = (3·V·Ef/Xs)·sinδ` from `S = 3·V·I*` with `I = (Ef∠δ − V∠0)/jXs`, and evaluate stiffness at δ = 20° for Pmax = 96600 W. `[C]`
- **P11.19** Design: choose Xs so that Pmax ≥ 150 kW with `V = 230 V`, `Ef = 280 V` per phase. `[C]`

Answers to all problems are in Appendix C.

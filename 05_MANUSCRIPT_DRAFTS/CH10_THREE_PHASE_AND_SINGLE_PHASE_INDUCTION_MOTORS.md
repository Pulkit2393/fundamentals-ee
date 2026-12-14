# Chapter 10 — Three-Phase and Single-Phase Induction Motors

Rotating field, slip, torque power flow, cage/wound rotors. — star-delta starting, single-phase starting problem.

### Why This Matters

Tesla's brushless squirrel-cage induction motor conquered industry by deleting its own weakest part: there is no electrical connection to the rotor, so nothing sparks, wears, or needs servicing. Rotation is induced across the air gap by slip, the small speed lag that makes torque possible, bought at the price of high starting inrush and a speed fixed by supply frequency and pole count. Star-delta starters and modern drives manage the inrush; the rugged cage does the rest. This chapter builds slip, rotating field, and torque from first principles.

## 10.0 A motor with no electrical connection to the rotor

Stator windings create a magnetic field that rotates. Engineers utilize the concepts of slip and starting to identify each rotating machine's application from its nameplate alone.
Currents induced in the rotor chase that field.
Rotor and field never quite move together.
That small lag is slip, and slip makes torque possible.
No brushes feed the rotor in a squirrel-cage motor.
Durability and low cost follow from that single fact.
This chapter explains field speed, slip, power flow and starting.
Single-phase induction behaviour closes the chapter.

## 10.1 The rotating magnetic field

Three stator windings sit 120 degrees apart.
Balanced currents in them sum to a field of constant magnitude
rotating at synchronous speed:

```
n_s = 120 f / P        rpm, with P = number of poles
```

**Worked Example 10.1 — synchronous speeds.**

**Problem:** 50 Hz supply. Find the synchronous speed for 4, 6 and 8 poles.

**Solution:**

1. 4 poles: `n_s = 120 × 50/4 = 1500 rpm`. Angular speed `157.0796 rad/s`.

2. 6 poles: `n_s = 1000 rpm`.

3. 2 poles: `n_s = 3000 rpm`.

4. More poles mean slower field.

**Engineering check:** Pole count is chosen at manufacture and never changes. ✓

**Derivation (traveling MMF wave).** Three stator windings displaced 120° electrically carry balanced currents `im·cos(ωt − k·120°)`. Each winding's fundamental MMF is a standing wave `Fk(θ,t) = Fm·cos(θ − k·120°)·cos(ωt − k·120°)` (θ = electrical angle around the air gap, Fm the peak MMF of one phase). Sum the three with product-to-sum identities: the backward waves cancel and the forward waves add, leaving `F(θ,t) = (3/2)·Fm·cos(θ − ωt)` — a wave of constant amplitude `1.5·Fm` traveling at synchronous speed ω. That 3/2 factor and the single traveling wave are the whole reason the per-phase Steinmetz circuit (Section 10.3) can represent a three-phase machine as one single-phase equivalent.

## 10.2 Induction and slip

Rotor conductors cut the rotating field.
Emf is induced; rotor currents flow.
Rotor frequency is slip frequency:

```
s = (n_s - n_r)/n_s        f_r = s × f
```

Rotor speed `n_r` is always below `n_s` under load.
At `n_r = n_s`, relative motion vanishes.
Induction vanishes. Torque vanishes.
A loaded induction motor must slip to work.

**Worked Example 10.2 — slip and rotor frequency.**

**Problem:** `n_s = 1500 rpm`, `n_r = 1440 rpm`. Find the slip and the rotor frequency.

**Solution:**

1. Slip: `s = (1500 - 1440)/1500 = 0.04` (4 percent).

2. Rotor frequency: `0.04 × 50 = 2 Hz`.

**Engineering check:** Rotor currents pulsate slowly at 2 Hz under load. ✓

## 10.3 Power flow and torque

Power crosses the air gap magnetically.
Call it gap power `P_g`.
Its split is fixed by slip:

```
rotor copper loss   P_cu,r = s × P_g
mechanical power    P_m = (1 - s) × P_g
torque              T = P_g / ω_s
```

Torque uses synchronous angular speed, not rotor speed.
That division is exact and worth memorising.

**Worked Example 10.3 — gap-power split.**

**Problem:** `P_g = 10 kW`, `n_s = 1500 rpm`, slip 4 percent. Find the rotor copper loss, the developed power and the torque.

**Solution:**

1. `ω_s = 157.0796 rad/s`.

2. `Torque: T = 10000/157.0796 = 63.662 N·m`.

3. Mechanical power: `0.96 × 10000 = 9600 W`.

4. Rotor copper loss: `0.04 × 10000 = 400 W`.

**Engineering check:** `T × ω_r` with `ω_r = 0.96 × 157.0796 = 150.7964` gives `63.662 × 150.7964 = 9600 W` ✓

**Derivation (Steinmetz circuit, torque, breakdown slip).** Per phase, stator resistance `R1` and leakage `jX1` feed a parallel magnetising branch (`Rc` for core loss, `jXm`), then the rotor branch `jX2' + R2'/s` (Figure 10.2). Thevenin-reducing everything left of the rotor branch (voltage **Vth**, impedance `Rth + jXth`) gives air-gap power `Pg = 3·|I2'|²·R2'/s` and torque

`T(s) = (3/ωs)·|Vth|²·(R2'/s) / [(Rth + R2'/s)² + (Xth + X2')²]`.

Setting `dT/ds = 0` yields the exact breakdown slip `sm = R2'/√(Rth² + (Xth + X2')²)`. Letting stator impedance vanish (`Rth, Xth → 0`, the rotor-only textbook limit) collapses this to `sm = R2'/X2'` — a limit, not the general result. Figure 10.3 plots T(s) with starting torque (s = 1), breakdown (s = sm), the rated running region, and synchronous speed (s = 0, T = 0).

### Exam Derivation — induction motor torque and maximum-torque slip

One rotor equation, one power step, one differentiation. Together they explain running torque, starting torque, and breakdown.

1. At slip s, the rotor sees a per-phase standstill emf E2 through its own impedance `R2 + jsX2`. Rotor current per phase is therefore `I2 = s·E2/√(R2² + (sX2)²)`.

2. Air-gap power crosses to the rotor as `Pg = 3·I2²·(R2/s)`, and torque is air-gap power over synchronous angular speed: `T = Pg/ωs`.

3. Substituting I2 and collecting constants into `k` (which absorbs the factor 3/ωs and winding factors): `T = k·s·E2²·R2 / (R2² + (sX2)²)`.

4. Maximum torque: differentiate T with respect to s and set the result to zero. The condition reduces to `sm = R2/X2`.

5. Substituting sm back gives `Tmax = k·E2²/(2·X2)`, independent of R2 — rotor resistance moves the slip at which the peak occurs, never its height. That independence is why deep-bar and wound-rotor starting (high apparent R2 at standstill) raises starting torque without changing breakdown torque.

Exam tip: state that E2 is the standstill per-phase rotor emf. Confusing running E2/s with standstill E2 is the commonest lost-mark error here.

**Worked Example 10.15 — no-load and blocked-rotor parameter extraction.**

**Problem:** Three-phase motor, 400 V star, 50 Hz. No-load test at 400 V: line current 6 A, total power 900 W. Blocked-rotor test: 120 V line, 30 A line, 2400 W total; stator resistance R1 = 0.4 Ω/phase known. Extract Rc, Xm, R2', and the split of total leakage reactance (assume X1 = X2').

**Solution:**

1. Per-phase no-load voltage: `Vph = 400/√3 = 230.9401 V`. Core-loss resistance (stator copper at 6 A neglected against the stated 900 W, an approximation to declare): `Rc = Vph²/(900/3) = 53333.3/300 = 177.7778 Ω`.

2. Magnetising current: core component `Ic = 230.9401/177.7778 = 1.2990 A`; magnetising component `Imag = √(6² − 1.2990²) = 5.8577 A`; `Xm = 230.9401/5.8577 = 39.4251 Ω`.

3. Blocked rotor (s = 1): per-phase power `800 W` at 30 A gives `Req = 800/30² = 0.8889 Ω = R1 + R2'`, so `R2' = 0.8889 − 0.4 = 0.4889 Ω`.

4. Blocked-rotor per-phase voltage `120/√3 = 69.2820 V`; `Zeq = 69.2820/30 = 2.3094 Ω`; `Xeq = √(2.3094² − 0.8889²) = 2.1315 Ω = X1 + X2'`, split evenly: `X1 = X2' = 1.0657 Ω`.

**Engineering check:** With `sm = R2'/√(Rth² + (Xth + X2')²)` from the Section 10.3 derivation, these extracted values place breakdown in the usual 15–25% slip band — a plausibility audit on the test arithmetic. ✓

## 10.4 Cage and wound rotors

A squirrel-cage rotor carries shorted bars in slots.
End rings connect the bars at both ends.
The cage is rugged, cheap and nearly maintenance-free.
It cannot be started differently from the stator side.
A wound rotor brings three slip rings to the terminals.
External resistance can then improve starting torque.
Cage motors dominate general industry.
Wound rotors persist where controlled starting matters.

## 10.5 Starting

At standstill slip is unity.
Rotor impedance is low and current demand is high.
Direct-on-line (DOL) starting draws five to seven times full-load current.
Star-delta starting reconnects windings:
star during acceleration, delta for running.
Starting line current falls to one third of DOL.
Starting torque also falls to one third.
Autotransformer starting trades cost for smoother taps.
Electronic soft starters and drives supersede both in new plants.

**Worked Example 10.4 — star-delta starting.**

**Problem:** Full-load current 20 A. DOL inrush taken as six times: 120 A. Find the star starting line current and the starting torque.

**Solution:**

1. Star starting line current: `120/3 = 40 A`.

2. Starting torque ratio to DOL torque: `1/3 = 0.3333`.

3. Supply sees one third current and one third torque.

**Engineering check:** Loads needing high breakaway torque must start in delta or by drive. ✓

## 10.6 Single-phase induction motors

A single stator winding makes a pulsating field, not a rotating one.
Pulsation equals two counter-rotating fields.
At standstill their torques cancel exactly.
Net starting torque is zero.
Capacitor-start and split-phase designs unbalance the fields at starting.
A second winding displaced in space and phase creates genuine rotation.
A centrifugal switch removes the starting winding near full speed.
Shaded-pole motors accept weak starting for tiny loads.
Fans, pumps and refrigerators rely on these machines daily.
Once rotating, the dominant forward field sustains operation.

## 10.7 Speed control awareness `[Advanced Extension]`

Classical cage-motor speed options are pole changing and voltage variation.
Both are coarse or lossy.
Variable-frequency drives vary supply frequency electronically.
Synchronous speed follows frequency directly.
Modern plant practice is drive-first.
BEE scope needs the frequency principle and starting awareness.

## 10.8 Deep dives

### 10.8.1 Torque-slip shape (model-based) `[Advanced Extension]`

For a cage rotor with resistance `R2 = 0.5 Ω` and standstill reactance `X2 = 3 Ω` (illustrative model),
torque follows `T ∝ s·R2 / (R2² + (s·X2)²)`.
Normalising to slip 0.04:
slip 0.10 gives 1.9441 times the torque.
Slip 0.50 gives 1.3220 times.
Slip 1.00 (standstill) gives 0.7146 times.
Torque peaks between rated slip and standstill.
That peak (breakdown torque) caps overload capability.
Full equivalent-circuit theory belongs to machines courses.
BEE takeaway: small slip changes cause large torque changes near rating. Speed is stiff.

### 10.8.2 Starting methods compared

| Method | Line current | Torque | Complexity |
|---|---|---|---|
| DOL | Highest (5-7× FL) | Full | Simplest |
| Star-delta | 1/3 DOL | 1/3 DOL | Switchgear only |
| Autotransformer | Intermediate taps | Scaled by tap² | Costly, smooth |
| Soft starter / VFD | Controlled ramp | Controlled | Electronics |

Choose by supply stiffness and load breakaway need.
Fans tolerate star-delta. Loaded conveyors may not.

### 10.8.3 Single-phase starting methods

Split-phase uses a resistive auxiliary winding (phase lag by resistance difference).
Capacitor-start uses capacitive auxiliary winding (near 90° shift, strong torque).
Capacitor-run keeps capacitance in circuit for balanced running fields.
Shaded-pole uses a shorted ring for tiny shaded flux lag (fans).
All four manufacture rotating-field asymmetry from one supply.
Appendix B L11 observes cage behaviour; starting-winding inspection is visual there.

### 10.8.4 Pioneer spotlight: Dolivo-Dobrovolsky

Mikhail Dolivo-Dobrovolsky built practical three-phase cage motors in the late 1880s.
His Lauffen-to-Frankfurt transmission (1891) proved polyphase power at distance.
Cage rotor simplicity descends directly from that programme.
Chapter 6 waves plus Chapter 10 rotors equal modern industry.

### 10.8.5 Common errors clinic

- **Slip at no load near zero makes torque vanish.** Correct physics, not a fault.
- **Using rotor speed for gap torque division.** Torque uses synchronous speed (Section 10.3).
- **Star-delta on delta-rated-only motors.** Windings must tolerate delta running.
- **Expecting single-phase self-start.** Neutral by design.
- **Confusing synchronous with rotor speed in `120f/P`.** That formula gives field speed.

### 10.8.6 Concept check

**Q1.** Rotor frequency at s=0.04, f=50? *Answer:* 2 Hz.
**Q2.** Breakdown torque meaning? *Answer:* Peak torque before stall-side collapse.
**Q3.** Cage rotor external resistance possible? *Answer:* No (wound rotor only).
**Q4.** Star start ratios? *Answer:* Current 1/3, torque 1/3 of DOL.

### Extended study: slip and rotor frequency worked

**Worked Example 10.5 — from shaft speed to rotor hertz.**

**Problem:** Four-pole motor, 50 Hz supply. Find the slip and rotor frequency at 1440 rpm.

**Solution:**

1. Synchronous speed `Ns = 120×50/4 = 1500 rpm`.

2. Measured shaft speed `Nr = 1440 rpm`.

3. Slip: `s = (1500 − 1440)/1500 = 0.04` (4.00 percent).

4. Rotor frequency: `f2 = s·f1 = 0.04 × 50 = 2 Hz`.

5. Rotor currents alternate at 2 Hz: slow enough to image thermally.

6. At standstill s = 1 and rotor frequency equals supply frequency (50 Hz).

7. Rotor reactance at standstill is therefore 25 times its running value — starting torque physics in one line.

8. Deep-bar rotors exploit that scaling: current crowds to bar tops at 50 Hz (high resistance, high starting torque), spreads evenly at 2 Hz (low resistance, efficient running).

9. Speed measurement by stroboscope or tachometer closes the loop on slip.

**Engineering check:** Nameplate full-load speed exists precisely so students can compute s. ✓

### Extended study: air-gap power split

**Worked Example 10.6 — where gap power goes.**

**Problem:** Air-gap power `Pg = 10 kW` at slip 0.04 (the Example 10.5 operating point, heavier load). Find the rotor copper loss and the developed power.

**Solution:**

1. Rotor copper loss: `s·Pg = 0.04 × 10000 = 400 W`.

2. Mechanical developed power: `Pm = (1 − s)·Pg = 9600 W`.

```
Torque check: T = Pg/ωs = 10000/157.0796 = 63.662 N·m
```

3. Shaft torque is a little less after friction/windage.

4. Efficiency chain: stator copper + iron → Pg → rotor copper → Pm → shaft.

5. Every induction-motor efficiency question is this chain with numbers attached.

6. Slip doubling at fixed Pg doubles rotor heating at once.

**Engineering check:** Thermal overload protection watches exactly that balance. ✓

### Extended study: star-delta starting quantified

**Worked Example 10.7 — starter arithmetic.**

**Problem:** Motor full-load line current 20 A (delta running). DOL starting line current ≈ 6 × 20 = 120 A. Find the star and DOL starting line currents.

**Solution:**

1. Star start: line current `= 120/3 = 40 A` (2× FL instead of 6×).

2. Starting torque: `1/3` of DOL torque.

3. Supply voltage dip on a stiff bus falls roughly proportionally to starting kVA.

4. Weak rural feeders demand star-delta for this reason alone.

5. Changeover at about 70 percent speed; open transition brief torque interruption accepted.

6. Modern closed-transition starters overlap windings during changeover.

7. VFD starting replaces the whole table with controlled ramps.

**Engineering check:** Examination expectations: state 1/3 ratios with both current and torque. ✓

### Extended study: wound-rotor control `[Advanced Extension]`

Slip rings bring rotor resistance variation to external rheostats.
Added rotor resistance: starting torque rises, speed droops more with load.
Torque peak (breakdown) occurs at higher slip. Maximum torque magnitude unchanged.
Efficiency falls because slip loss `s·Pg` grows.
Slip-ring motors once dominated cranes and mills needing high breakaway torque.
Cage motors with deep bars or double cages now cover most such duties cheaper.
Cascade drives recover slip energy electrically (Kramer/Scherbius schemes).
All are variations on managing the `s·Pg` heat term.
That single term explains a century of motor design choices.

### Extended study: single-phase motor selection

Induction single-phase types (Section 10.8.3) differ in starting hardware, not running principle.
Capacitor-start: highest starting torque per ampere; compressor duty.
Split-phase: cheapest; fans, pumps with light breakaway.
Capacitor-run: smooth, quiet; ceiling fans, blowers.
Shaded-pole: simplest, weakest; tiny fans and toys.
Repulsion-start induction-run hybrids survive in niche hoists.
Universal motors (Chapter 11) win where speed control and compactness dominate.
Selection table examinations expect: application → type → reason.
Wrong selection symptoms: humming without start (failed capacitor), slow reverse spin (wiring).

### Extended study: protection and thermal limits

Thermal overload relays emulate motor heating through bimetal strips.
Phase-loss protection trips on single-phasing: remaining phases overheat fast.
Undervoltage releases drop contactors on supply failure (no-volt protection).
Earth-fault protection guards cable damage paths.
Locked-rotor protection covers stalled shaft conditions.
Motor datasheets state locked-rotor kVA per hp for starter sizing.
Appendix B L11 covers nameplate reading and direction verification.
Protection settings start from full-load current plus the factors tabulated there.

### Extended study: variable-frequency operation

**Worked Example 10.8 — half-frequency running.**

**Problem:** Four-pole motor fed at 30 Hz instead of 50 Hz (V/f kept constant by the drive). Find the synchronous speed at 30 Hz and state the torque capability.

**Solution:**

1. Synchronous speed: `Ns = 120 × 30/4 = 900 rpm`.

2. At slip 0.03 the rotor frequency is `0.03 × 30 = 0.90 Hz`, and shaft speed sits at `900 × 0.97 = 873 rpm`.

3. Fan and pump loads follow affinity laws: torque demand scales with speed squared, power with speed cubed. Running at 0.6× speed therefore needs roughly 0.216× power — the celebrated energy-saving region of drive retrofits.

4. Below about 15 Hz, shaft-mounted fans undercool the motor; forced ventilation or derating applies.

5. Flux remains near rated under constant V/f, preserving torque capability until voltage ceilings bite at base frequency.

6. Above base frequency, voltage cannot rise proportionally; flux weakens and torque falls as 1/f. That is the constant-power region, mirroring DC flux weakening (Chapter 9).

**Engineering check:** Drives implement the whole envelope in firmware. The physics is this chapter plus Chapter 4 reactances at variable frequency. ✓

### Extended study: double-cage and deep-bar rotors

Skin effect (Section 10.5 extended study) concentrates standstill rotor current at bar tops where resistance is high. High starting resistance gives high starting torque. At running slip, rotor frequency collapses to a few hertz, current distributes through the whole bar, resistance falls, efficiency rises.
Deep-bar design exploits geometry alone. Double-cage design adds a deliberate high-resistance outer cage over a low-resistance inner cage, sharpening the same effect.
Both give cage motors wound-rotor starting character without slip rings.
Cost: slightly higher running losses and more complex castings. Power quality (lower starting current) is the usual justification.
Examinations ask: why does rotor resistance appear high at starting? Answer: frequency, therefore skin effect. One sentence carries full marks.

### Extended study: crawl and cogging awareness `[Advanced Extension]`

Torque-slip curves show a saddle near one-seventh speed from seventh-harmonic fields; motors can crawl stably there under light load instead of accelerating through. Rotor/stator slot count combinations producing tooth alignment lock (cogging) refuse to start.
Skewed rotor slots average cogging torques over a slot pitch and quiet the motor.
Harmonic-conscious winding distribution suppresses the offending space harmonics at design time.
Bench symptom: motor hums at crawl speed and never reaches rating. Cause is electromagnetic, not supply.
BEE scope: name both phenomena and the skew remedy in one line each.

### Extended study: power-split drill at heavier load

**Worked Example 10.9 — twenty kilowatts across the gap.**

**Problem:** Air-gap power `Pg = 20 kW` at slip `s = 0.05`. Find the rotor copper loss, the shaft speed and the shaft power.

**Solution:**

1. Rotor copper loss: `s·Pg = 1000 W`.

2. Mechanical developed power: `(1 − s)·Pg = 19000 W`.

3. Synchronous angular speed (4-pole, 50 Hz): `ωs = 157.0796 rad/s`.

4. Electromagnetic torque: `T = Pg/ωs = 20000/157.0796 = 127.324 N·m`.

5. That cancellation is the most-checked algebra in this chapter. Examiners award the method mark for either route, provided Pg (not stator input) divides by ωs.

6. Rotor heating at this slip is 5 percent of gap power — the thermal signature protection relays watch (Section 10.8 extended study).

**Engineering check:** Shaft speed: `1500 × 0.95 = 1425 rpm`; shaft angular speed `149.2257 rad/s`; developed-power torque rechecked as `19000/149.2257 = 127.324 N·m`. ✓ Two routes agree because `Pm = (1−s)Pg` and `ωr = (1−s)ωs` cancel identically. ✓

### Extended study: efficiency mapping awareness

Induction efficiency peaks near 70–80 percent load for most frames, sagging at light load where magnetising losses dominate. Part-load operation is therefore doubly wasteful: pf falls and efficiency falls with it.
Oversized motors loafing at 30 percent load draw magnetising current almost undiminished while delivering little shaft power. Correct sizing is an energy measure before it is a capital measure.
Premium-efficiency classes (IE3/IE4 style designations) shave stator/rotor copper and stray losses at every load point.
Drive retrofits (Section 10.8 extended study) attack the load-profile side; premium motors attack the loss side. Both appear in Indian energy-audit practice.
Nameplate efficiency states full-load value at rated pf; partial-load curves live in manufacturer data.
BEE scope: peak region, part-load penalties, sizing moral.

### Extended study: star-delta changeover point

**Worked Example 10.10 — when to switch.**

**Problem:** Four-pole motor, synchronous speed 1500 rpm. Star-delta starters conventionally change over near 70 percent of synchronous speed. Find the conventional star-delta changeover speed.

**Solution:**

1. Changeover speed: `0.70 × 1500 = 1050 rpm`.

2. Below changeover the motor accelerates on one-third torque; the load must break away and accelerate within that budget or the motor stalls in star.

3. Fans and centrifugal pumps suit star starting because their torque demand grows with speed squared — light at low speed where star torque is weak.

4. Constant-torque loads (conveyors, positive-displacement pumps) may need DOL, autotransformer or drive starting instead (table in Section 10.8.2).

5. Open-transition changeover inserts a brief torque gap; closed-transition starters overlap windings to erase it.

6. Timer-based changeover assumes run-up completes predictably; current-based relays adapt to actual load.

**Engineering check:** State the 70 percent convention with its load-type condition. Unconditional star-delta recommendations lose marks. ✓

### Extended study: mid-size gap-power split

**Worked Example 10.11 — fifteen kilowatts across the gap.**

**Problem:** `Pg = 15 kW` at slip 0.04 (Example 10.5 operating slip). Find the rotor copper loss and the torque.

**Solution:**

1. Rotor copper loss: `0.04 × 15000 = 600 W`.

2. Developed mechanical power: `15000 × 0.96 = 14400 W`.

3. Torque (4-pole, 50 Hz): `T = 15000/157.0796 = 95.493 N·m`.

4. Shaft speed 1440 rpm (Example 10.5). Shaft torque a shade lower after friction/windage.

5. Compare Example 10.9 (20 kW, s = 0.05): rotor heating doubled by both Pg and s growth. Thermal design follows the product.

**Engineering check:** Slip is thus simultaneously a speed measurement, a frequency ratio (Rotor Hz) and a loss fraction. Teach all three readings as one concept. ✓

### Extended study: starting current signatures

DOL inrush of 5–7× full-load current decays as speed rises and slip falls (rotor reactance collapses with frequency, Section 10.5 extended study).
Star-delta caps line inrush at one-third (Example 10.7) with one-third torque.
Soft starters ramp voltage: current and torque both follow voltage trajectory.
VFDs start at low frequency under full flux: rated torque at near-rated current.
Supply dip studies multiply starting kVA by source impedance — the utility cares about kVA, the motor about torque. Both views decide starter choice.

### Extended study: torque-power consistency audit

**Worked Example 10.12 — two routes, one torque.**

**Problem:** Example 10.11 results: `Pg = 15000 W`, `T = 95.493 N·m`, shaft speed 1440 rpm. Find the torque by both routes (Pg/ωs and Pm/ωr) and compare.

**Solution:**

1. Rotor angular speed: `ωr = 1440 × 2π/60 = 150.7964 rad/s`.

2. Developed power recheck: `T × ωr = 95.493 × 150.7964 = 14400 W` — matching `(1−s)Pg` exactly (14400.0051 with rounded torque).

3. The cancellation `Pm = (1−s)Pg` is why both routes agree; any disagreement in examination answers signals an arithmetic slip.

4. Audit habit: compute torque once from Pg/ωs and once from Pm/ωr (Example 10.9 pattern) whenever data allows.

**Engineering check:** Reports presenting both routes earn method marks even under rounding drift. ✓

### Extended study: nameplate speed reading

Full-load speed on the plate (1440 rpm class) minus synchronous speed (1500) yields rated slip instantly (Example 10.5).
Locked-rotor kVA per horsepower figures on plates feed starter and dip calculations (Section 10.6 extended study).
Insulation class, duty type (S1 continuous), enclosure codes complete the plate literacy set.
Appendix B L11 reads plates before running machines. So should every examination candidate.

### Extended study: slip ladder at fixed gap power

At fixed air-gap power the whole slip story is one proportionality: rotor copper loss `Pcu,r = s·Pg`. One worked point first, then the ladder it sits on — the per-slip drills collapse into a single comparative table because torque at fixed `Pg` does not move.

**Worked Example 10.13 — the nameplate point.**

**Problem:** Four-pole motor, 50 Hz, `Pg = 12 kW` at slip `s = 0.04` (the nameplate class of Example 10.5). Find the rotor copper loss and the developed power.

**Solution:**

1. Rotor copper loss: `0.04 × 12000 = 480 W`.

2. Developed mechanical power: `12000 × 0.96 = 11520 W`.

3. Shaft speed: `1500 × 0.96 = 1440 rpm`; rotor frequency `0.04 × 50 = 2 Hz`.

```
Torque: T = 12000/157.0796 = 76.3944 N·m
```

**Engineering check:** Slip audit: rotor copper loss (480 W) plus developed power (11520 W) returns the full 12 kW gap power, confirming the slip power split ✓.

| s | Rotor copper sPg (W) | Developed Pm (W) | Nr (rpm) | Rotor frequency (Hz) |
|---|---|---|---|---|
| 0.02 | 240 | 11760 | 1470 | 1 |
| 0.03 | 360 | 11640 | 1455 | 1.50 |
| 0.04 | 480 | 11520 | 1440 | 2 |
| 0.05 | 600 | 11400 | 1425 | 2.50 |
| 0.06 | 720 | 11280 | 1410 | 3 |

Torque is invariant down the ladder — same `Pg`, same synchronous speed, `T = Pg/ωs = 76.3944 N·m` in every row — so slip selection by rotor design trades losses and speed, never torque capability at fixed gap power. Rotor heating is exactly proportional to slip: the ladder is arithmetic, yet thermally decisive, because every watt in the loss column is heat the cage must shed continuously at that operating point, while every watt of developed power in the next column must still carry the load. Slip as a design variable, not merely an operating outcome: premium-efficiency rotors (cast copper cages, optimised bar shapes) buy the low-slip end of this ladder with conductor material — less heating, stiffer speed, higher efficiency — and nameplate speed reveals which end a competing motor purchased, since rated slip is printed there for anyone who computes `s` from `Ns` and `Nr`.
Slip measurement by speed reading doubles as a loading gauge in experienced hands: sag below nameplate speed under known load signals approaching thermal limits, and tachometer slip benchmarks the diagnostics subsection that follows. The ladder ends at locked rotor (`s = 1`), where the entire gap power becomes rotor heat and developed power vanishes — why stalled motors burn rotors first, and why protection clears locked-rotor heating in seconds.

Thermal reading of the ladder: cage heating per unit torque rises in direct proportion to slip, so two motors delivering the same gap power at different slips are different thermal machines. The low-slip row sheds its `240 W` of rotor heat at 1470 rpm, where the shaft fan is strongest; the heavy-slip row sheds three times the heat at 1410 rpm, where fan delivery has already fallen with speed. Duty selection therefore reads the ladder twice — once for torque capability, which is invariant, and once for heat rejection, which is not. Locked-rotor withstand times of seconds, not minutes, are this same column extrapolated to `s = 1`.

### Extended study: torque ratio audits

Starting-to-rated torque ratios on datasheets answer breakaway questions before purchase.
Deep-bar transient torque curves (Section 10.8 extended study skin effect) raise starting torque without external resistance.
Pull-up torque minima between standstill and breakdown can strand loads mid-acceleration; starter selection must clear the saddle (crawl region, Section 10.8 extended study).
Load torque-speed curves (fan quadratic versus constant) decide acceleration adequacy against motor curves graphically.
BEE scope: sketch both curves, mark intersections, state stability.

### Extended study: forty-hertz drive point

**Worked Example 10.14 — V/f scaling below base.**

**Problem:** Four-pole motor on a drive at 40 Hz (constant V/f, Section 10.8 extended study). Find the synchronous speed at 40 Hz and the flux and torque there.

**Solution:**

1. Synchronous speed: `Ns = 120 × 40/4 = 1200 rpm`.

2. At slip 0.04: shaft speed `= 1200 × 0.96 = 1152 rpm`; rotor frequency `= 0.04 × 40 = 1.60 Hz`.

3. Torque capability near rated (flux held by V/f), fan-load power falling with speed cubed affinity (0.8³ = 0.512 of full-speed fan power).

4. Cooling: shaft fan delivery falls with speed; sustained low-speed full-torque duty needs forced ventilation review.

**Engineering check:** Drive parameterisation mirrors this arithmetic: base frequency, base voltage, slip compensation gain all quote these landmarks. ✓

### Extended study: acceleration time intuition `[Advanced Extension]`

Run-up time follows inertia times speed change divided by average accelerating torque: `t ≈ J·Δω/Tacc`.
Flywheel-heavy loads (presses, shears, crushers) stretch star-delta acceleration beyond timer settings — current-relay changeover (Section 10.9 extended study) protects against premature delta transfer.
Locked-rotor heating during prolonged acceleration is the failure mode timers miss.
BEE scope: the J·Δω/Tacc estimate with units discipline (kg·m² · rad/s / (N·m) = s).

### Extended study: slip-pooling intuition `[Advanced Extension]`

At fixed torque, slip tracks rotor resistance (wound-rotor rheostat practice). At fixed Pg, slip tracks the loss share directly (the slip-ladder table above).
Confusing the held quantity is the standard slip-question trap. State "at constant Pg" or "at constant torque" before computing.
Cage motors fix resistance by construction; only load moves their slip. Wound rotors move resistance deliberately (Section 10.8 extended study wound-rotor control).

Held-quantity discipline restated with the ladder in view: at constant torque, added rotor resistance (wound-rotor rheostat practice) raises slip proportionally and the operating point slides down the speed axis at unchanged torque; at constant gap power, slip and rotor copper loss move together as the table shows, torque untouched. Examination traps swap the held quantity mid-sentence, so the first line of any slip answer should name what is held — gap power, torque, or load curve. Cage motors fix rotor resistance by construction and only load moves their slip; wound rotors move resistance deliberately, turning the ladder from a diagnostic into a control lever. Nameplate slip comparisons across rival motors remain the fastest field check of which lever a given frame was built around.

### Extended study: speed reading as diagnostics

Nameplate slip (Example 10.5: 4.0000 percent at full load) benchmarks field tachometer readings.
Speed sag beyond nameplate under known load indicts supply voltage, overload, or rotor damage — in that diagnostic order.
Belt-drive slip masquerades as motor slip on coupled trains; measure shaft speed at the motor, not the load.

### Extended study: locked-rotor endpoint

At s = 1 the ladder ends: entire Pg becomes rotor heat and developed power vanishes. Locked-rotor tests measure starting quantities at this endpoint under reduced voltage for safety.
Standstill reactance at 50 Hz rotor frequency (Section 10.5 extended study, 25× running reactance) governs starting current magnitude.
Protection must clear locked-rotor heating within rotor thermal time constants — seconds, not minutes.

## 10.9 Chapter summary

- `n_s = 120f/P`. Rotor runs slower: `s = (n_s-n_r)/n_s`.
- `P_cu,r = s P_g`, `P_m = (1-s) P_g`, `T = P_g/ω_s`.
- Star start: line current and torque each one third of DOL.
- Single-phase motors need an auxiliary starting arrangement. Net standstill torque is otherwise zero.

## 10.10 Problems

**Section A — conceptual.**
- **P10.1** Find synchronous speed for a 2-pole, 50 Hz motor. `[A]`
- **P10.2** `n_s = 1000 rpm`, `n_r = 960 rpm`. Find slip. `[A]`
- **P10.8** Find synchronous speed for 8 poles at 50 Hz. `[A]`

**Section B — standard.**
- **P10.3** Slip is 0.05 on a 50 Hz system. Find rotor frequency. `[B]`
- **P10.4** Gap power is 15 kW at `n_s = 1000 rpm`. Find torque. `[B]`
- **P10.5** Gap power 15 kW, slip 0.04. Find mechanical power developed. `[B]`
- **P10.6** Gap power 15 kW, slip 0.04. Find rotor copper loss. `[B]`
- **P10.9** Slip is 0.03 with `n_s = 1500 rpm`. Find rotor speed. `[B]`
- **P10.11** `n_s = 1500 rpm`, `n_r = 1455 rpm`. Find slip. `[B]`

**Section C — extension.**
- **P10.7** DOL inrush is six times a 15 A full-load current. Find star-start line current. `[C]`
- **P10.10** Gap power is 5 kW at `n_s = 1500 rpm`. Find torque. `[C]`
- **P10.12** Gap power 10000 W, stator losses 1000 W, mechanical/friction losses 400 W, slip 0.04. Find shaft power and overall efficiency. `[C]`

Answers to all problems are in Appendix C.

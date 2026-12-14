# Chapter 10 — Three-Phase and Single-Phase Induction Motors

Rotating field, slip, torque power flow, cage/wound rotors. — star-delta starting, single-phase starting problem.

### Why This Matters

Tesla's brushless squirrel-cage induction motor conquered industry by deleting its own weakest part: there is no electrical connection to the rotor, so nothing sparks, wears, or needs servicing. Rotation is induced across the air gap by slip, the small speed lag that makes torque possible, bought at the price of high starting inrush and a speed fixed by supply frequency and pole count. Star-delta starters and modern drives manage the inrush; the rugged cage does the rest. This chapter builds slip, rotating field, and torque from first principles.

## 10.0 A motor with no electrical connection to the rotor

Stator windings create a magnetic field that rotates. Engineers utilize the concepts of slip and starting to identify each rotating machine's application from its nameplate alone. Currents induced in the rotor chase that field. Rotor and field never quite move together. That small lag is slip, and slip makes torque possible. No brushes feed the rotor in a squirrel-cage motor. Durability and low cost follow from that single fact. This chapter explains field speed, slip, power flow and starting. Single-phase induction behaviour closes the chapter.

## 10.1 The rotating magnetic field

Three stator windings sit 120 degrees apart. Balanced currents in them sum to a field of constant magnitude rotating at synchronous speed:

```
n_s = 120 f / P
rpm, with P = number of poles
```

**Worked Example 10.1 — synchronous speeds.**

**Problem:** 50 Hz supply. Find the synchronous speed for 4, 6 and 8 poles.

**Solution:**

1. 4 poles: `n_s = 120 × 50/4 = 1500 rpm`. Angular speed `157.0796 rad/s`.

2. 6 poles: `n_s = 1000 rpm`.

3. 8 poles: `n_s = 120 × 50/8 = 750 rpm`.

4. More poles mean slower field.

**Engineering check:** Pole count is chosen at manufacture and never changes. ✓

**Derivation (traveling MMF wave).** Three stator windings displaced 120° electrically carry balanced currents `im·cos(ωt − k·120°)`. Each winding's fundamental MMF is a standing wave `Fk(θ,t) = Fm·cos(θ − k·120°)·cos(ωt − k·120°)` (θ = electrical angle around the air gap, Fm the peak MMF of one phase). Sum the three with product-to-sum identities: the backward waves cancel and the forward waves add, leaving `F(θ,t) = (3/2)·Fm·cos(θ − ωt)` — a wave of constant amplitude `1.5·Fm` traveling at synchronous speed ω. That 3/2 factor and the single traveling wave are the whole reason the per-phase Steinmetz circuit (Section 10.3) can represent a three-phase machine as one single-phase equivalent.

![Figure 10.1: Induction motor rotor and field](../../06_BOOK_ASSETS/figures/fig13_induction_rotor.png)


## 10.2 Induction and slip

Rotor conductors cut the rotating field. Emf is induced; rotor currents flow. Rotor frequency is slip frequency:

```
s = (n_s - n_r)/n_s
f_r = s × f
```

Rotor speed `n_r` is below `n_s` in motoring operation under load (a prime-moved induction generator runs above `n_s`, with negative slip). At `n_r = n_s`, relative motion vanishes. Induction vanishes. Torque vanishes. A loaded induction motor must slip to work.

**Worked Example 10.2 — slip and rotor frequency.**

**Problem:** Full-load nameplate point on a 50 Hz supply (4-pole): `n_s = 1500 rpm`, `n_r = 1440 rpm`. Find the slip and the rotor frequency.

**Solution:**

1. Slip: `s = (1500 - 1440)/1500 = 0.04` (4 percent).

2. Rotor frequency: `0.04 × 50 = 2 Hz`.

**Engineering check:** Rotor currents pulsate slowly at 2 Hz under load. ✓

## 10.3 Power flow and torque

**Derivation (why the rotor branch is `R2'/s`).** At rotor frequency `sf` the rotor loop obeys `E2 = I2(R2 + jsX2)` with rotational emf `E2 = s·E20` proportional to slip, because the field sweeps past the rotor conductors at relative speed `s·ωs` (`E ∝ relative speed × flux`). Divide the whole equation by `s`: `E20 = I2(R2/s + jX2)`. One slip-frequency ampere produces the same rotating MMF as one stator-frequency ampere, so refer by `a^2` (Chapter 8 referral): the stator sees `E20'` behind `R2'/s + jX2'`. Resistance divides by `s` because emf and reactance both scale with `s` while rotor resistance does not. Split `R2'/s = R2' + R2'(1−s)/s`: the first term, dissipating `3|I2'|^2R2' = s·Pg`, is rotor copper loss; the second, delivering `3|I2'|^2R2'(1−s)/s = (1−s)·Pg`, is the mechanical power. Air-gap power `Pg = 3|I2'|^2R2'/s` thus divides in the exact ratio `s: (1−s)` under the fence below — derived, not asserted.

Power crosses the air gap magnetically. Call it gap power `P_g`. Its split is fixed by slip:

```
rotor copper loss   P_cu,r = s × P_g
mechanical power    P_m = (1 - s) × P_g
torque              T = P_g / ω_s
```

Torque uses synchronous angular speed, not rotor speed. That division is exact and worth memorising.

**Worked Example 10.3 — gap-power split.**

**Problem:** `P_g = 10 kW`, `n_s = 1500 rpm`, slip 4 percent. Find the rotor copper loss, the developed power and the torque.

**Solution:**

1. `ω_s = 157.0796 rad/s`.

2. `Torque: T = 10000/157.0796 = 63.662 N·m`.

3. Mechanical power: `0.96 × 10000 = 9600 W`.

4. Rotor copper loss: `0.04 × 10000 = 400 W`.

**Engineering check:** `T × ω_r` with `ω_r = 0.96 × 157.0796 = 150.7964` gives `63.662 × 150.7964 = 9600 W` ✓

**Derivation (Steinmetz circuit, torque, breakdown slip).** Per phase, stator resistance `R1` and leakage `jX1` feed a parallel magnetising branch (`Rc` for core loss, `jXm`), then the rotor branch `jX2' + R2'/s` (Figure 10.2). Thevenin-reducing everything left of the rotor branch (voltage **Vth**, impedance `Rth + jXth`) gives air-gap power `Pg = 3·|I2'|^2·R2'/s` and torque

`T(s) = (3/ωs)·|Vth|^2·(R2'/s) / [(Rth + R2'/s)^2 + (Xth + X2')^2]`.

Setting `dT/ds = 0` yields the exact breakdown slip `sm = R2'/√(Rth^2 + (Xth + X2')^2)`. Letting stator impedance vanish (`Rth, Xth → 0`, the rotor-only textbook limit) collapses this to `sm = R2'/X2'` — a limit, not the general result. Figure 10.3 plots T(s) with starting torque (s = 1), breakdown (s = sm), the rated running region, and synchronous speed (s = 0, T = 0).

### Core Derivation — induction motor torque and maximum-torque slip

One rotor equation, one power step, one differentiation. This is the rotor-only, lossless-stator special case (`Z1 → 0`, so `Rth = Xth = 0` and the exact Steinmetz slip `sm = R2'/√(Rth^2+(Xth+X2')^2)` collapses to `sm = R2/X2`) of the Steinmetz derivation above. Together they explain running torque, starting torque, and breakdown.

1. At slip s, the rotor sees a per-phase standstill emf `E20` through its own impedance `R2 + jsX2`. Rotor current per phase is therefore `I2 = s·E20/√(R2^2 + (sX2)^2)`.

2. Air-gap power crosses to the rotor as `Pg = 3·I2^2·(R2/s)`, and torque is air-gap power over synchronous angular speed: `T = Pg/ωs`.

3. Substituting I2 and collecting constants into `k` (which absorbs the factor 3/ωs and winding factors): `T = k·s·E20^2·R2 / (R2^2 + (sX2)^2)`.

4. Maximum torque: differentiate T with respect to s and set the result to zero. The condition reduces to `sm = R2/X2`.

5. Substituting sm back gives `Tmax = k·E20^2/(2·X2)`, independent of R2 — rotor resistance moves the slip at which the peak occurs, never its height. That independence is why deep-bar and wound-rotor starting (high apparent R2 at standstill) raises starting torque without changing breakdown torque.

State that `E20` is the standstill per-phase rotor emf and `E2 = s·E20` the running emf. Confusing the two — applying an extra slip factor — is the commonest conceptual error here.

**Worked Example 10.4 — no-load and blocked-rotor parameter extraction.**

**Problem:** Three-phase motor, 400 V star, 50 Hz. No-load test at 400 V: line current 6 A, total power 900 W. Blocked-rotor test: 120 V line, 30 A line, 2400 W total; stator resistance R1 = 0.4 Ω/phase known. Find Rc, Xm, R2', and the split of total leakage reactance (assume X1 = X2').

**Solution:**

1. Per-phase no-load voltage: `Vph = 400/√3 = 230.9401 V`. The 900 W no-load input is not all core loss: stator copper takes `3 × 6^2 × 0.4 = 43.2 W`, leaving `856.8 W` of core loss plus friction and windage lumped together, so the extracted `Rc = Vph^2/(856.8/3) = 186.7414 Ω` is an apparent (core + rotational) resistance, declared as such. Separating the two needs the standard two-voltage no-load test (core loss ∝ V<sup>2</sup>, friction roughly constant) — one test alone cannot.

2. Magnetising current from the apparent `Rc`: core component `Ic = 230.9401/186.7414 = 1.2367 A`; magnetising component `Imag = √(6^2 − 1.2367^2) = 5.8712 A`; `Xm = 230.9401/5.8712 = 39.3346 Ω` (slightly overstated because friction inflates the `Ic` share, understating `Imag` — the declared approximation of step 1).

3. Blocked rotor (s = 1): per-phase power `800 W` at 30 A gives `Req = 800/30^2 = 0.8889 Ω = R1 + R2'`, so `R2' = 0.8889 − 0.4 = 0.4889 Ω`.

4. Blocked-rotor per-phase voltage `120/√3 = 69.282 V`; `Zeq = 69.282/30 = 2.3094 Ω`; `Xeq = √(2.3094^2 − 0.8889^2) = 2.1315 Ω = X1 + X2'`, split evenly: `X1 = X2' = 1.0657 Ω`.

**Engineering check:** With `sm = R2'/√(Rth^2 + (Xth + X2')^2)` from the Section 10.3 derivation, these extracted values place breakdown in the usual 15–25% slip band — a plausibility audit on the test arithmetic. ✓

## 10.4 Cage and wound rotors

A squirrel-cage rotor carries shorted bars in slots. End rings connect the bars at both ends. The cage is rugged, cheap and nearly maintenance-free. Starting can be varied only from the stator side; no external rotor resistance is possible. A wound rotor brings three slip rings to the terminals. External resistance can then improve starting torque. Cage motors dominate general industry. Wound rotors persist where controlled starting matters.

## 10.5 Starting

At standstill slip is unity. Rotor impedance is low and current demand is high. Direct-on-line (DOL) starting draws five to seven times full-load current. Star-delta starting reconnects windings: star during acceleration, delta for running. Starting line current falls to one third of DOL. Starting torque also falls to one third. Autotransformer starting trades cost for smoother taps. Electronic soft starters and drives supersede both in new plants.

**Worked Example 10.5 — star-delta starting.**

**Problem:** Full-load current 20 A. DOL inrush taken as six times: 120 A. Find the star starting line current and the starting torque.

**Solution:**

1. Star starting line current: `120/3 = 40 A`.

2. Starting torque ratio to DOL torque: `1/3 = 0.3333`.

3. Supply sees one third current and one third torque.

**Engineering check:** Loads needing high breakaway torque must start in delta or by drive. ✓

![Figure 10.2: Induction motor per-phase Steinmetz equivalent circuit](../../06_BOOK_ASSETS/figures/fig36_induction_steinmetz.png)


## 10.6 Single-phase induction motors

A single stator winding makes a pulsating field, not a rotating one. Pulsation equals two counter-rotating fields. At standstill their torques cancel exactly. Net starting torque is zero. Capacitor-start and split-phase designs unbalance the fields at starting. A second winding displaced in space and phase creates genuine rotation. A centrifugal switch removes the starting winding near full speed. Shaded-pole motors accept weak starting for tiny loads. Fans, pumps and refrigerators rely on these machines daily. Once rotating, the dominant forward field sustains operation. Quantitatively this is the double-revolving-field decomposition: a pulsating MMF of amplitude `F` equals two rotating MMFs of amplitude `F/2` travelling in opposite directions.

The rotor therefore sees slip `s` against the forward field and slip `2−s` against the backward field, and the single-phase equivalent circuit is the series sum of the two directional rotor branches (`Z = Zf + Zb`, each directional branch a halved magnetising reactance `jXm/2` in parallel with its halved slip-scaled rotor branch — `R2'/(2s) + jX2'/2` forward, `R2'/(2(2−s)) + jX2'/2` backward, the halves matching the F/2 split). At standstill `s = 2−s = 1`: the torques cancel exactly and net starting torque is zero, as stated above. Running near `s ≈ 0`, the backward branch sits near blocked-rotor impedance and contributes loss without useful torque — the intrinsic efficiency penalty of single-phase operation, removed only by the auxiliary-winding tricks named above.

## 10.7 Speed control awareness `[Advanced Extension]`

Classical cage-motor speed options are pole changing and voltage variation. Both are coarse or lossy. Variable-frequency drives vary supply frequency electronically. Synchronous speed follows frequency directly. Modern plant practice is drive-first. BEE scope needs the frequency principle and starting awareness.

## 10.8 Deep dives


### 10.8.1 Torque-slip shape and breakdown

For a cage rotor with resistance `R2 = 0.5 Ω` and standstill reactance `X2 = 3 Ω` (illustrative model), torque follows `T ∝ s·R2 / (R2^2 + (s·X2)^2)`. Normalising to slip 0.04: slip 0.10 gives 1.9441 times the torque. Slip 0.50 gives 1.3220 times. Slip 1.00 (standstill) gives 0.7146 times. Torque peaks between rated slip and standstill.

With deep-bar or double-cage rotors the curve can sag between standstill and breakdown (the pull-up minimum, or crawl saddle): a load demanding more torque there stalls mid-acceleration, so starter selection must clear the saddle (Section 10.8.18). That peak (breakdown torque) caps overload capability. Full equivalent-circuit theory belongs to machines courses. BEE takeaway: small slip changes cause large torque changes near rating. Speed is stiff.


### 10.8.2 Starting methods compared

| Method | Line current | Torque | Complexity |
|---|---|---|---|
| DOL | Highest (5-7× FL) | Full | Simplest |
| Star-delta | 1/3 DOL | 1/3 DOL | Switchgear only |
| Autotransformer | Intermediate taps | Scaled by tap<sup>2</sup> | Costly, smooth |
| Soft starter / VFD | Controlled ramp | Controlled | Electronics |

Choose by supply stiffness and load breakaway need. Fans tolerate star-delta. Loaded conveyors may not.

DOL inrush of 5–7× full-load current decays as speed rises and slip falls (rotor reactance collapses with frequency, Worked Example 10.6, Section 10.8.13). Star-delta caps line inrush at one-third (Example 10.8) with one-third torque. Soft starters ramp voltage: current and torque both follow voltage trajectory. VFDs start at low frequency under full flux: rated torque at near-rated current. Supply dip studies multiply starting kVA by source impedance — the utility cares about kVA, the motor about torque. Both views decide starter choice.

Run-up time follows inertia times speed change divided by average accelerating torque: `t ≈ J·Δω/Tacc`. Flywheel-heavy loads (presses, shears, crushers) stretch star-delta acceleration beyond timer settings — current-relay changeover (Section 10.8.9) protects against premature delta transfer. Locked-rotor heating during prolonged acceleration is the failure mode timers miss. BEE scope: the J·Δω/Tacc estimate with units discipline (kg·m<sup>2</sup> · rad/s / (N·m) = s).



### 10.8.3 Pioneer spotlight: Dolivo-Dobrovolsky

Mikhail Dolivo-Dobrovolsky built practical three-phase cage motors in the late 1880s. His Lauffen-to-Frankfurt transmission (1891) proved polyphase power at distance. Cage rotor simplicity descends directly from that programme. Chapter 6 waves plus Chapter 10 rotors equal modern industry.

### 10.8.4 Common errors clinic

- **Slip at no load near zero makes torque vanish.** Correct physics, not a fault.
- **Using rotor speed for gap torque division.** Torque uses synchronous speed (Section 10.3).
- **Star-delta on delta-rated-only motors.** Windings must tolerate delta running.
- **Expecting single-phase self-start.** Neutral by design.
- **Confusing synchronous with rotor speed in `120f/P`.** That formula gives field speed.




### 10.8.5 Speed reading as diagnostics

Nameplate slip (Example 10.2: 4.0000 percent at full load) benchmarks field tachometer readings. Speed sag beyond nameplate under known load indicts supply voltage, overload, or rotor damage — in that diagnostic order. Belt-drive slip masquerades as motor slip on coupled trains; measure shaft speed at the motor, not the load.

Full-load speed on the plate (1440 rpm class) minus synchronous speed (1500) yields rated slip instantly (Example 10.2). Locked-rotor kVA per horsepower figures on plates feed starter calculations (Section 10.8.12) and supply-dip calculations (Section 10.8.9). Insulation class, duty type (S1 continuous), enclosure codes complete the plate literacy set. Appendix B L11 measures slip and starting currents, and its care points verify rotation sequence before first run. So should every practitioner.



### 10.8.6 Concept check

**Q1.** Rotor frequency at s=0.04, f=50? **Answer:** 2 Hz.
**Q2.** Breakdown torque meaning? **Answer:** Peak torque before stall-side collapse.
**Q3.** Cage rotor external resistance possible? **Answer:** No (wound rotor only).
**Q4.** Star start ratios? **Answer:** Current 1/3, torque 1/3 of DOL.

### 10.8.7 Slip and rotor frequency worked

**Worked Example 10.6 — from shaft speed to rotor hertz.**

**Problem:** Six-pole motor, 50 Hz supply. Find the slip and rotor frequency at 970 rpm.

**Solution:**

1. Synchronous speed `Ns = 120×50/6 = 1000 rpm`.

2. Measured shaft speed `Nr = 970 rpm`.

3. Slip: `s = (1000 − 970)/1000 = 0.03` (3.00 percent).

4. Rotor frequency: `f2 = s·f1 = 0.03 × 50 = 1.5 Hz`.

5. Rotor currents alternate at 1.5 Hz: slow enough to image thermally. (The equivalent circuit of Section 10.3 is exactly this `s`-scaling made algebraic.)

6. At standstill s = 1 and rotor frequency equals supply frequency (50 Hz).

7. Rotor reactance at standstill is therefore about 33 times its running value (50/1.5) — starting torque physics in one line.

8. Deep-bar rotors exploit that scaling: current crowds to bar tops at 50 Hz (high resistance, high starting torque), spreads evenly at 1.5 Hz (low resistance, efficient running).

9. Speed measurement by stroboscope or tachometer closes the loop on slip.

**Engineering check:** Nameplate full-load speed exists precisely so students can compute s. ✓

### 10.8.8 Air-gap power split

**Worked Example 10.7 — where gap power goes.**

**Problem:** Air-gap power `Pg = 7.5 kW` at slip 0.03 (the Worked Example 10.6 operating point on a 6-pole, 1000 rpm machine). Find the rotor copper loss, the developed power and the torque.

**Solution:**

1. Rotor copper loss: `s·Pg = 0.03 × 7500 = 225 W`.

2. Mechanical developed power: `Pm = (1 − s)·Pg = 0.97 × 7500 = 7275 W`.

```
Torque check: T = Pg/ωs = 7500/104.7198 = 71.6197 N·m
```

3. Shaft torque is a little less after friction/windage.

4. Efficiency chain: stator copper + iron → Pg → rotor copper → Pm → shaft.

5. Every induction-motor efficiency question is this chain with numbers attached.

6. Slip doubling at fixed Pg doubles rotor heating at once.

**Engineering check:** Thermal overload protection watches exactly that balance. ✓

### 10.8.9 Star-delta starting quantified

**Worked Example 10.8 — starter arithmetic.**

**Problem:** Motor full-load line current 24 A (delta running) on a 400 V supply. DOL starting line current ≈ 6 × 24 = 144 A. Find the DOL and star starting line currents and input kVA in each case.

**Solution:**

1. Star start: line current `= 144/3 = 48 A` (2× FL instead of 6×). Input kVA: DOL `√3 × 400 × 144 = 99.77 kVA`; star `√3 × 400 × 48 = 33.26 kVA` — the supply dip scales with these.

2. Starting torque: `1/3` of DOL torque.

3. Supply voltage dip on a stiff bus falls roughly proportionally to starting kVA.

4. Weak rural feeders demand star-delta for this reason alone.

5. Changeover at about 70 percent speed (a current relay sensing the falling starting current makes the transfer, protecting against premature delta transfer on flywheel-heavy loads); open transition brief torque interruption accepted.

6. Modern closed-transition starters overlap windings during changeover.

7. VFD starting replaces the whole table with controlled ramps.

**Engineering check:** Standard expectations: state 1/3 ratios with both current and torque. ✓

![Figure 10.3: Induction motor torque-speed curve with breakdown and rated region](../../06_BOOK_ASSETS/figures/fig37_induction_torque_speed.png)



### 10.8.10 Slip-ring rotor control

Slip rings bring rotor resistance variation to external rheostats. Added rotor resistance: starting torque rises, speed droops more with load. Torque peak (breakdown) occurs at higher slip. Maximum torque magnitude unchanged. Efficiency falls because slip loss `s·Pg` grows. Slip-ring motors once dominated cranes and mills needing high breakaway torque. Cage motors with deep bars or double cages now cover most such duties cheaper. Cascade drives recover slip energy electrically (Kramer/Scherbius schemes). All are variations on managing the `s·Pg` heat term. That single term explains a century of motor design choices.


### 10.8.11 Single-phase starting methods

Induction single-phase types differ in starting hardware, not running principle. Capacitor-start: highest starting torque per ampere; compressor duty. Split-phase: cheapest; fans, pumps with light breakaway. Capacitor-run: smooth, quiet; ceiling fans, blowers. Shaded-pole: simplest, weakest; tiny fans and toys. Repulsion-start induction-run hybrids survive in niche hoists. Universal motors (Chapter 11) win where speed control and compactness dominate. Selection tables answer directly: application → type → reason. Wrong selection symptoms: humming without start (failed capacitor), slow reverse spin (wiring).


### 10.8.12 Motor protection functions

Thermal overload relays emulate motor heating through bimetal strips. Phase-loss protection trips on single-phasing: remaining phases overheat fast. Undervoltage releases drop contactors on supply failure (no-volt protection). Earth-fault protection guards cable damage paths. Locked-rotor protection covers stalled shaft conditions. Motor datasheets state locked-rotor kVA per hp for starter sizing. Appendix B L11 covers slip and starting-current measurement, with rotation-sequence verification in its care points. Protection settings start from full-load current scaled by the starter factors of Section 10.5 and the fuse/MCB sizing of Chapter 12.


### 10.8.13 Skin effect and deep-bar rotors

Skin effect (Worked Example 10.6) concentrates standstill rotor current at bar tops where resistance is high. High starting resistance gives high starting torque. At running slip, rotor frequency collapses to a few hertz, current distributes through the whole bar, resistance falls, efficiency rises. Deep-bar design exploits geometry alone.

Double-cage design adds a deliberate high-resistance outer cage over a low-resistance inner cage, sharpening the same effect. Both give cage motors wound-rotor starting character without slip rings. Cost: slightly higher running losses and more complex castings. Power quality (lower starting current) is the usual justification. Why does rotor resistance appear high at starting? Frequency, therefore skin effect. That one sentence is the complete answer.




### 10.8.14 Part-load efficiency and motor sizing

Induction efficiency peaks near 70–80 percent load for most frames, sagging at light load where magnetising losses dominate. Part-load operation is therefore doubly wasteful: pf falls and efficiency falls with it. Oversized motors loafing at 30 percent load draw magnetising current almost undiminished while delivering little shaft power. Correct sizing is an energy measure before it is a capital measure.

Premium-efficiency classes (IE3/IE4 style designations) shave stator/rotor copper and stray losses at every load point. Drive retrofits attack the load-profile side; premium motors attack the loss side. Both appear in Indian energy-audit practice. Nameplate efficiency states full-load value at rated pf; partial-load curves live in manufacturer data. BEE scope: peak region, part-load penalties, sizing moral.

### 10.8.15 Mid-size gap-power split

**Worked Example 10.9 — fifteen kilowatts across the gap.**

**Problem:** `Pg = 15 kW` at slip 0.04 (Example 10.2 operating slip). Find the rotor copper loss and the torque.

**Solution:**

1. Rotor copper loss: `0.04 × 15000 = 600 W`.

2. Developed mechanical power: `15000 × 0.96 = 14400 W`.

3. Torque (4-pole, 50 Hz): `T = 15000/157.0796 = 95.493 N·m`.

4. Shaft speed 1440 rpm (Example 10.2). Shaft torque a shade lower after friction/windage.

5. Rotor heating grows with both Pg and s together (a 20 kW drive at s = 0.05 would dissipate `0.05 × 20000 = 1000 W` in the rotor, against 600 W here). Thermal design follows the product.

**Engineering check:** Slip is thus simultaneously a speed measurement, a frequency ratio (Rotor Hz) and a loss fraction. Teach all three readings as one concept. ✓



### 10.8.16 Torque-power consistency audit

**Worked Example 10.10 — two routes, one torque.**

**Problem:** Example 10.9 results: `Pg = 15000 W`, `T = 95.493 N·m`, shaft speed 1440 rpm. Find the torque by both routes (Pg/ωs and Pm/ωr) and compare.

**Solution:**

1. Rotor angular speed: `ωr = 1440 × 2π/60 = 150.7964 rad/s`.

2. Developed power recheck: `T × ωr = 95.493 × 150.7964 = 14400 W` — matching `(1−s)Pg` exactly (14400.0051 with rounded torque).

3. The cancellation `Pm = (1−s)Pg` is why both routes agree; any disagreement signals an arithmetic slip.

4. Audit habit: compute torque once from Pg/ωs and once from Pm/ωr (Worked Example 10.3 pattern) whenever data allows.

**Engineering check:** Reports presenting both routes remain correct even under rounding drift. ✓



### 10.8.17 Slip ladder at fixed gap power

At fixed air-gap power the whole slip story is one proportionality: rotor copper loss `Pcu,r = s·Pg`. One worked point first, then the ladder it sits on — the per-slip drills collapse into a single comparative table because torque at fixed `Pg` does not move.

**Worked Example 10.11 — the nameplate point.**

**Problem:** Four-pole motor, 50 Hz, `Pg = 12 kW` at slip `s = 0.04` (the nameplate class of Example 10.2). Find the rotor copper loss and the developed power.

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

Torque is invariant down the ladder — same `Pg`, same synchronous speed, `T = Pg/ωs = 76.3944 N·m` in every row — so slip selection by rotor design trades losses and speed, never torque capability at fixed gap power. Rotor heating is exactly proportional to slip: the ladder is arithmetic, yet thermally decisive, because every watt in the loss column is heat the cage must shed continuously at that operating point, while every watt of developed power in the next column must still carry the load.

Slip as a design variable, not merely an operating outcome: premium-efficiency rotors (cast copper cages, optimised bar shapes) buy the low-slip end of this ladder with conductor material — less heating, stiffer speed, higher efficiency — and nameplate speed reveals which end a competing motor purchased, since rated slip is printed there for anyone who computes `s` from `Ns` and `Nr`. Slip measurement by speed reading doubles as a loading gauge in experienced hands: sag below nameplate speed under known load signals approaching thermal limits, and tachometer slip benchmarks the diagnostics subsection (Section 10.8.5). The ladder ends at locked rotor (`s = 1`), where the entire gap power becomes rotor heat and developed power vanishes — why stalled motors burn rotors first, and why protection clears locked-rotor heating in seconds.

Thermal reading of the ladder: cage heating per unit torque rises in direct proportion to slip, so two motors delivering the same gap power at different slips are different thermal machines. The low-slip row sheds its `240 W` of rotor heat at 1470 rpm, where the shaft fan is strongest; the heavy-slip row sheds three times the heat at 1410 rpm, where fan delivery has already fallen with speed.

Duty selection therefore reads the ladder twice — once for torque capability, which is invariant, and once for heat rejection, which is not. Locked-rotor withstand times of seconds, not minutes, are this same column extrapolated to `s = 1`.

Locked-rotor tests measure starting quantities at the locked-rotor endpoint under reduced voltage for safety. Standstill reactance at 50 Hz rotor frequency (Worked Example 10.2, 25× running reactance) governs starting current magnitude.




### 10.8.18 Breakaway and pull-up torque

Starting-to-rated torque ratios on datasheets answer breakaway questions before purchase. Deep-bar transient torque curves (Section 10.8.13 skin effect) raise starting torque without external resistance. Pull-up torque minima between standstill and breakdown can strand loads mid-acceleration; starter selection must clear the saddle (crawl region, Section 10.8.1). Load torque-speed curves (fan quadratic versus constant) decide acceleration adequacy against motor curves graphically. BEE scope: sketch both curves, mark intersections, state stability.

### 10.8.19 Forty-hertz drive point

**Worked Example 10.12 — V/f scaling below base.**

**Problem:** Four-pole motor on a drive at 40 Hz (constant V/f), slip `s = 0.04`. Find the synchronous speed at 40 Hz and the flux and torque there.

**Solution:**

1. Synchronous speed: `Ns = 120 × 40/4 = 1200 rpm`.

2. At slip 0.04: shaft speed `= 1200 × 0.96 = 1152 rpm`; rotor frequency `= 0.04 × 40 = 1.60 Hz`.

3. Torque capability near rated (flux held by V/f), fan-load power falling with speed cubed affinity (0.8<sup>3</sup> = 0.512 of full-speed fan power).

4. Cooling: shaft fan delivery falls with speed; sustained low-speed full-torque duty needs forced ventilation review.

**Engineering check:** Drive parameterisation mirrors this arithmetic: base frequency, base voltage, slip compensation gain all quote these landmarks. ✓





## 10.9 Chapter summary

- `n_s = 120f/P`. Rotor runs slower: `s = (n_s-n_r)/n_s`.
- `P_cu,r = s P_g`, `P_m = (1-s) P_g`, `T = P_g/ω_s`.
- Star start: line current and torque each one third of DOL.
- Single-phase motors need an auxiliary starting arrangement. Net standstill torque is otherwise zero.

## 10.10 Problems

**Section A — conceptual.**
- **P10.1** Find synchronous speed for a 2-pole, 50 Hz motor. `[A]`
- **P10.2** `n_s = 1000 rpm`, `n_r = 960 rpm`. Find slip. `[A]`
- **P10.3** Find synchronous speed for 8 poles at 50 Hz. `[A]`
- **P10.4** A 4-pole 50 Hz induction motor runs at 1450 rpm. Find slip and rotor frequency. `[A]`
- **P10.5** A 50 Hz motor has synchronous speed 1000 rpm. How many poles? `[A]`

**Section B — standard.**
- **P10.6** Slip is 0.05 on a 50 Hz system. Find rotor frequency. `[B]`
- **P10.7** Gap power is 15 kW at `n_s = 1000 rpm`. Find torque. `[B]`
- **P10.8** Gap power 15 kW, slip 0.04. Find mechanical power developed. `[B]`
- **P10.9** Gap power 15 kW, slip 0.04. Find rotor copper loss. `[B]`
- **P10.10** Slip is 0.03 with `n_s = 1500 rpm`. Find rotor speed. `[B]`
- **P10.11** `n_s = 1500 rpm`, `n_r = 1455 rpm`. Find slip. `[B]`
- **P10.12** Find breakdown slip for `R2' = 0.5 Ω`, `Rth = 0.3 Ω`, `Xth + X2' = 2.236 Ω`. `[B]`
- **P10.13** Torque at s = 0.03 for `Vth = 200 V`, `Rth = 0.5 Ω`, `Xth = 1.2 Ω`, `R2' = 0.4 Ω`, `X2' = 1.0 Ω`, ωs = 157.0796 rad/s. `[B]`
- **P10.14** Blocked-rotor test referred to primary: 100 V applied gives 40 A at 32° lag. Find the series impedance components. `[B]`

**Section C — extension.**
- **P10.15** A 400 V motor takes 15 A full-load; DOL inrush is six times full-load current. Find (a) the star-start line current, (b) the input kVA at full load and at star starting, and (c) why starting torque and starting line current both fall to one-third of their DOL values. `[C]`
- **P10.16** Gap power is 5 kW at `n_s = 1500 rpm`. Find torque. `[C]`
- **P10.17** Gap power 10000 W, stator losses 1000 W, mechanical/friction losses 400 W, slip 0.04. Find shaft power and overall efficiency. `[C]`
- **P10.18** Derive `sm = R2'/√(Rth^2 + (Xth + X2')^2)` by differentiating the Thevenin torque expression with respect to s. `[C]`
- **P10.19** Design rotor resistance for breakdown (maximum torque) at standstill: `Rth = 0.5 Ω`, `Xth + X2' = 2.2 Ω`. Find R2'. `[C]`

**Reading the speed–torque curve at a glance.** Three landmarks organise every induction-motor graph: the starting point at standstill, where torque is high but current is much higher; the pull-out peak, the largest torque the machine can develop before stalling; and the shallow running region near synchronous speed, where the curve flattens and small load changes cause small speed changes. Sketching these three points first prevents most errors in load-matching questions.


Answers to all problems are in Appendix C.

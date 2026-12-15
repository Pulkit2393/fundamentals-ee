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

```
50 Hz supply: ns = 120f/P for P = 4, 6, 8 poles
synchronous speed from pole count alone
```

Plan: ns = 120·50/P rpm for each pole count.


**Solution:**

1. 4 poles: `n_s = 120 × 50/4 = 1500 rpm`. Angular speed `157.0796 rad/s`.

2. 6 poles: `n_s = 1000 rpm`.

3. 8 poles: `n_s = 120 × 50/8 = 750 rpm`.

4. More poles mean slower field.

**Engineering check:** Pole count is chosen at manufacture and never changes. ✓

**Derivation (traveling MMF wave).** Three stator windings displaced 120° electrically carry balanced currents `im·cos(ωt − k·120°)`. Each winding's fundamental MMF is a standing wave `Fk(θ,t) = Fm·cos(θ − k·120°)·cos(ωt − k·120°)` (θ = electrical angle around the air gap, Fm the peak MMF of one phase). Sum the three with product-to-sum identities: the backward waves cancel and the forward waves add, leaving `F(θ,t) = (3/2)·Fm·cos(θ − ωt)` — a wave of constant amplitude `1.5·Fm` traveling at synchronous speed ω. That 3/2 factor and the single traveling wave are the whole reason the per-phase Steinmetz circuit (Section 10.3) can represent a three-phase machine as one single-phase equivalent.

**Common trap:** ns = 120f/P with f in Hz, N in rpm — mixing rad/s here costs 2π. (See also the Common Errors Clinic, Section 10.8.)

![Figure 10.1: Induction motor rotor and field](../../06_BOOK_ASSETS/figures/fig13_induction_rotor.png)


## 10.2 Induction and slip

Rotor conductors cut the rotating field. Emf is induced; rotor currents flow. Rotor frequency is slip frequency:

```
s = (n_s - n_r)/n_s
f_r = s × f
```

Rotor speed `n_r` is below `n_s` in motoring operation under load (a prime-moved induction generator runs above `n_s`, with negative slip). At `n_r = n_s`, relative motion vanishes. Induction vanishes. Torque vanishes. A loaded induction motor must slip to work.

**Derivation (why the rotor MMF rotates at synchronous speed).** Rotor currents flow at slip frequency `sf`, so the rotor's own MMF wave travels relative to the rotor iron at slip speed `s·ωs`. Add the rotor's mechanical speed: `ωr + s·ωs = (1 − s)ωs + s·ωs = ωs`. In the stator frame the rotor MMF therefore rotates at exactly synchronous speed — locked to the stator traveling wave (Section 10.1), which is why it can exchange power through the air gap continuously instead of averaging to zero. Referring the rotor branch to stator frequency (`R2′/s`, Section 10.3) is this speed addition written as a circuit.

**Worked Example 10.2 — slip and rotor frequency.**

**Problem:** Full-load nameplate point on a 50 Hz supply (4-pole): `n_s = 1500 rpm`, `n_r = 1440 rpm`. Find the slip and the rotor frequency.

```
4-pole 50Hz: ns=1500, nr=1440 rpm
slip s = (ns−nr)/ns; rotor frequency = s·f
```

Plan: slip is relative speed over synchronous speed.


**Solution:**

1. Slip: `s = (1500 - 1440)/1500 = 0.04` (4 percent).

2. Rotor frequency: `0.04 × 50 = 2 Hz`.

**Engineering check:** Rotor currents pulsate slowly at 2 Hz under load. ✓

**Common trap:** slip uses synchronous speed in the denominator, not rotor speed. (See also the Common Errors Clinic, Section 10.8.)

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

```
Pg = 10 kW at s = 0.04, ns = 1500 rpm
split Pg by s : (1−s); torque = Pg/ωs
```

Plan: gap-power split ratio, torque via synchronous speed.


**Solution:**

1. `ω_s = 157.0796 rad/s`.

2. `Torque: T = 10000/157.0796 = 63.662 N·m`.

3. Mechanical power: `0.96 × 10000 = 9600 W`.

4. Rotor copper loss: `0.04 × 10000 = 400 W`.

**Engineering check:** `T × ω_r` with `ω_r = 0.96 × 157.0796 = 150.7964` gives `63.662 × 150.7964 = 9600 W` ✓


**Slip ladder at fixed gap power (one table replaces the per-slip drills).** At fixed `Pg = 10 kW`, `ns = 1500 rpm` (`ωs = 157.08 rad/s`): rotor copper loss `s·Pg`, mechanical power `(1−s)·Pg`, torque `T = Pg/ωs = 63.7 N·m` — constant, because torque divides gap power by *synchronous* speed at every slip:

| slip `s` | `P_cu,r = s·Pg` (W) | `P_m = (1−s)Pg` (W) | rotor efficiency `1−s` | `T = Pg/ωs` (N·m) |
|---|---|---|---|---|
| 0.02 | 200 | 9800 | 0.98 | 63.7 |
| 0.04 | 400 | 9600 | 0.96 | 63.7 |
| 0.08 | 800 | 9200 | 0.92 | 63.7 |
| 0.20 | 2000 | 8000 | 0.80 | 63.7 |
| 1.00 | 10000 | 0 | 0.00 | 63.7 |

At standstill every watt of gap power heats the rotor (`P_m = 0`) yet torque is full — starting-duty heating in one row. Past breakdown (`s > sm`) the same table at fixed `Pg` is hypothetical (the machine cannot deliver that `Pg` there); the ladder's job is the running region and the `s = 1` heating extreme.

**Derivation (Steinmetz circuit, torque, breakdown slip).** Per phase, stator resistance `R1` and leakage `jX1` feed a parallel magnetising branch (`Rc` for core loss, `jXm`), then the rotor branch `jX2' + R2'/s` (Figure 10.2). Thevenin-reducing everything left of the rotor branch (voltage **Vth**, impedance `Rth + jXth`) gives air-gap power `Pg = 3·|I2'|^2·R2'/s` and torque

`T(s) = (3/ωs)·|Vth|^2·(R2'/s) / [(Rth + R2'/s)^2 + (Xth + X2')^2]`.

Setting `dT/ds = 0` yields the exact breakdown slip `sm = R2'/√(Rth^2 + (Xth + X2')^2)`, and substituting back gives exact breakdown torque

`T_max = 3·|Vth|^2 / (2·ωs·[Rth + √(Rth^2 + (Xth + X2')^2)])`.

Two facts follow immediately. (1) **`T_max` is independent of `R2'`** — rotor resistance appears in `T(s)` only through the combination that the differentiation eliminates; changing `R2'` (deep bars, wound-rotor rheostat) moves *where* the peak sits, never its height. (2) Letting stator impedance vanish (`Rth, Xth → 0`, the rotor-only textbook limit) collapses `sm` to `R2'/X2'` — a limit, not the general result.

The older rotor-only derivation of the same limit is folded into this one paragraph; there is a single torque derivation in this chapter. Figure 10.3 plots T(s) with starting torque (s = 1), breakdown (s = sm), the rated running region, and synchronous speed (s = 0, T = 0).

**Common trap:** torque = Pg/ωs (synchronous), never Pg/ωr. (See also the Common Errors Clinic, Section 10.8.)

**Worked Example 10.4 — no-load and blocked-rotor parameter extraction.**

**Problem:** Three-phase motor, 400 V star, 50 Hz. No-load test at 400 V: line current 6 A, total power 900 W. Blocked-rotor test: 120 V line, 30 A line, 2400 W total; stator resistance R1 = 0.4 Ω/phase known. Find Rc, Xm, R2', and the split of total leakage reactance (assume X1 = X2').

```
no-load (400V: 6A, 900W) + blocked-rotor (120V: 30A, 2400W) tests
Rc/Xm from no-load phasor split; R2'/Xeq from blocked-rotor per phase
```

Plan: subtract stator copper first; split leakage evenly.


**Solution:**

1. Per-phase no-load voltage: `Vph = 400/√3 = 231 V`. The 900 W no-load input is not all core loss: stator copper takes `3 × 6^2 × 0.4 = 43.2 W`, leaving `856.8 W` of core loss plus friction and windage lumped together, so the extracted `Rc = Vph^2/(856.8/3) = 187 Ω` is an apparent (core + rotational) resistance, declared as such. Separating the two needs the standard two-voltage no-load test (core loss ∝ V<sup>2</sup>, friction roughly constant) — one test alone cannot.

2. Magnetising current from the apparent `Rc`: core component `Ic = 231/187 = 1.2367 A`; magnetising component `Imag = √(6^2 − 1.2367^2) = 5.8712 A`; `Xm = 231/5.8712 = 39.3 Ω` (slightly overstated because friction inflates the `Ic` share, understating `Imag` — the declared approximation of step 1).

3. Blocked rotor (s = 1): per-phase power `800 W` at 30 A gives `Req = 800/30^2 = 0.8889 Ω = R1 + R2'`, so `R2' = 0.8889 − 0.4 = 0.4889 Ω`.

4. Blocked-rotor per-phase voltage `120/√3 = 69.282 V`; `Zeq = 69.282/30 = 2.3094 Ω`; `Xeq = √(2.3094^2 − 0.8889^2) = 2.1315 Ω = X1 + X2'`, split evenly: `X1 = X2' = 1.0657 Ω`.

**Engineering check:** With `sm = R2'/√(Rth^2 + (Xth + X2')^2)` from the Section 10.3 derivation, these extracted values place breakdown in the usual 15–25% slip band — a plausibility audit on the test arithmetic. ✓

**Common trap:** blocked-rotor watts include stator copper — subtract I<sup>2</sup>R1 before R2′. (See also the Common Errors Clinic, Section 10.8.)

## 10.4 Cage and wound rotors

A squirrel-cage rotor carries shorted bars in slots. End rings connect the bars at both ends. The cage is rugged, cheap and nearly maintenance-free. Starting can be varied only from the stator side; no external rotor resistance is possible. A wound rotor brings three slip rings to the terminals. External resistance can then improve starting torque. Cage motors dominate general industry. Wound rotors persist where controlled starting matters.

## 10.5 Starting

At standstill slip is unity. Rotor impedance is low and current demand is high. Direct-on-line (DOL) starting draws five to seven times full-load current. Star-delta starting reconnects windings: star during acceleration, delta for running. Starting line current falls to one third of DOL. Starting torque also falls to one third. Autotransformer starting trades cost for smoother taps. Electronic soft starters and drives supersede both in new plants.

**Worked Example 10.5 — star-delta starting.**

**Problem:** Full-load current 20 A. DOL inrush taken as six times: 120 A. Find the star starting line current and the starting torque.

```
20 A full-load (delta run): DOL inrush 6× = 120 A
star start: line current ÷3, torque ÷3 vs DOL
```

Plan: star/delta starting scales current and torque by 1/3.


**Solution:**

1. Star starting line current: `120/3 = 40 A`.

2. Starting torque ratio to DOL torque: `1/3 = 0.3333`.

3. Supply sees one third current and one third torque.

**Engineering check:** Loads needing high breakaway torque must start in delta or by drive. ✓

**Common trap:** star-start torque is 1/3 DOL torque (current division hits flux too). (See also the Common Errors Clinic, Section 10.8.)

![Figure 10.2: Induction motor per-phase Steinmetz equivalent circuit](../../06_BOOK_ASSETS/figures/fig36_induction_steinmetz.png)


## 10.6 Single-phase induction motors

A single stator winding makes a pulsating field, not a rotating one. Pulsation equals two counter-rotating fields. At standstill their torques cancel exactly. Net starting torque is zero. Capacitor-start and split-phase designs unbalance the fields at starting. A second winding displaced in space and phase creates genuine rotation. A centrifugal switch removes the starting winding near full speed. Shaded-pole motors accept weak starting for tiny loads. Fans, pumps and refrigerators rely on these machines daily. Once rotating, the dominant forward field sustains operation. Quantitatively this is the double-revolving-field decomposition: a pulsating MMF of amplitude `F` equals two rotating MMFs of amplitude `F/2` travelling in opposite directions.

The rotor therefore sees slip `s` against the forward field and slip `2−s` against the backward field, and the single-phase equivalent circuit is the series sum of the two directional rotor branches (`Z = Zf + Zb`, each directional branch a halved magnetising reactance `jXm/2` in parallel with its halved slip-scaled rotor branch — `R2'/(2s) + jX2'/2` forward, `R2'/(2(2−s)) + jX2'/2` backward, the halves matching the F/2 split). At standstill `s = 2−s = 1`: the torques cancel exactly and net starting torque is zero, as stated above. Running near `s ≈ 0`, the backward branch sits near blocked-rotor impedance and contributes loss without useful torque — the intrinsic efficiency penalty of single-phase operation, removed only by the auxiliary-winding tricks named above.

**Double-revolving-field equivalent circuit.** A pulsating MMF of amplitude `F` equals two rotating MMFs of amplitude `F/2` travelling in opposite directions. Referred to the stator, each half-field sees the rotor at its own slip (`s` forward, `2−s` backward), giving two series branches between the stator impedance and the return; the magnetising reactance `Xm` splits in half because each rotating field carries half the pulsating mmf:

```
        R1 + jX1          Zf (forward, slip s)   Zb (slip 2-s)
  o---^^^^---+---+-----------------+-----------------+
             |  jXm/2 ∥ (R2'/(2s) + jX2'/2)   jXm/2 ∥ (R2'/(2(2-s)) +
             jX2'/2)
  o----------+---+-----------------+-----------------+
  Stator current I1 flows through R1+jX1 into (Zf + Zb) in series.
  Pgf = |I1|²·Re(Zf)   Pgb = |I1|²·Re(Zb)   Tnet = (Pgf − Pgb)/ωs
```

**Worked Example 10.6 — single-phase motor at running slip and at standstill.** `V = 230 V`, `R1 = 4 Ω`, `X1 = 6 Ω`, `Xm = 60 Ω` (halves of 30 Ω), `X2' = 6 Ω` (halves of 3 Ω), `R2' = 4 Ω` (halves of 2 Ω), 4-pole 50 Hz (`ωs = 157.08 rad/s`). Find `Zf`, `Zb`, `I1`, `Pgf`, `Pgb`, `Tnet` at `s = 0.05`, and the net torque at `s = 1`.

```
R1+jX1 in series with Zf = jXm/2 ∥ (R2'/(2s)+jX2'/2) and Zb = jXm/2 ∥
(R2'/(2(2−s))+jX2'/2)
Tnet = (Pgf − Pgb)/ωs; at s = 1 branches identical -> Tnet = 0
```


**Plan:** Each half-field branch is `jXm/2` in parallel with its slip-scaled rotor branch; the two branches and stator impedance are in series. At standstill symmetry must give zero net torque — use it as the check.

**Solution (s = 0.05):**

1. Forward: `R2'/(2s) = 2/0.05 = 40 Ω`; `Zf = j30 ∥ (40 + j3) = 13.4 + j19.0 Ω`.
2. Backward: `R2'/(2(2−s)) = 2/1.95 = 1.03 Ω`; `Zb = j30 ∥ (1.03 + j3) = 0.85 + j2.75 Ω`.
3. `Zin = 4 + j6 + Zf + Zb`; `I1 = 230/Zin = 6.93 A` (magnitude).
4. `Pgf = |I1|^2·Re(Zf) = 0.64 kW`; `Pgb = |I1|^2·Re(Zb) = 41 W`. Net torque `Tnet = (Pgf − Pgb)/ωs = 3.84 N·m`.

**Standstill check (s = 1):** forward and backward branches are identical (`R2'/2 = 2 Ω` each), so `Pgf = Pgb` exactly and `Tnet = 0` — a single-winding single-phase motor cannot start itself, however large the current. **Common trap:** quoting `Pgf` as shaft power. Shaft (developed) power is `Pgf − Pgb` minus rotational losses; the backward field always subtracts, which is why single-phase motors run hotter and weaker than their three-phase cousins at the same frame size.

## 10.7 Speed control awareness `[Advanced Extension]`

Classical cage-motor speed options are pole changing and voltage variation. Both are coarse or lossy. Variable-frequency drives vary supply frequency electronically. Synchronous speed follows frequency directly. Modern plant practice is drive-first. BEE scope needs the frequency principle and starting awareness.



### 10.7.1 Torque-slip shape and breakdown

For a cage rotor with resistance `R2 = 0.5 Ω` and standstill reactance `X2 = 3 Ω` (illustrative model), torque follows `T ∝ s·R2 / (R2^2 + (s·X2)^2)`. Normalising to slip 0.04: slip 0.10 gives 1.9441 times the torque. Slip 0.50 gives 1.3220 times. Slip 1.00 (standstill) gives 0.7146 times. Torque peaks between rated slip and standstill.

With deep-bar or double-cage rotors the curve can sag between standstill and breakdown (the pull-up minimum, or crawl saddle): a load demanding more torque there stalls mid-acceleration, so starter selection must clear the saddle (Section 10.7.11). That peak (breakdown torque) caps overload capability. Full equivalent-circuit theory belongs to machines courses. BEE takeaway: small slip changes cause large torque changes near rating. Speed is stiff.


### 10.7.2 Starting methods compared

| Method | Line current | Torque | Complexity |
|---|---|---|---|
| DOL | Highest (5-7× FL) | Full | Simplest |
| Star-delta | 1/3 DOL | 1/3 DOL | Switchgear only |
| Autotransformer | Intermediate taps | Scaled by tap<sup>2</sup> | Costly, smooth |
| Soft starter / VFD | Controlled ramp | Controlled | Electronics |

Choose by supply stiffness and load breakaway need. Fans tolerate star-delta. Loaded conveyors may not.

DOL inrush of 5–7× full-load current decays as speed rises and slip falls (rotor reactance collapses with frequency, Section 10.7.10). Star-delta caps line inrush at one-third (Example 10.7) with one-third torque. Soft starters ramp voltage: current and torque both follow voltage trajectory. VFDs start at low frequency under full flux: rated torque at near-rated current. Supply dip studies multiply starting kVA by source impedance — the utility cares about kVA, the motor about torque. Both views decide starter choice.

Run-up time follows inertia times speed change divided by average accelerating torque: `t ≈ J·Δω/Tacc`. Flywheel-heavy loads (presses, shears, crushers) stretch star-delta acceleration beyond timer settings — current-relay changeover (Section 10.7.6) protects against premature delta transfer. Locked-rotor heating during prolonged acceleration is the failure mode timers miss. BEE scope: the J·Δω/Tacc estimate with units discipline (kg·m<sup>2</sup> · rad/s / (N·m) = s).



### 10.7.3 Pioneer spotlight: Dolivo-Dobrovolsky

Mikhail Dolivo-Dobrovolsky built practical three-phase cage motors in the late 1880s. His Lauffen-to-Frankfurt transmission (1891) proved polyphase power at distance. Cage rotor simplicity descends directly from that programme. Chapter 6 waves plus Chapter 10 rotors equal modern industry.

### 10.7.4 Concept check

**Q1.** Rotor frequency at s=0.04, f=50? **Answer:** 2 Hz.
**Q2.** Breakdown torque meaning? **Answer:** Peak torque before stall-side collapse.
**Q3.** Cage rotor external resistance possible? **Answer:** No (wound rotor only).
**Q4.** Star start ratios? **Answer:** Current 1/3, torque 1/3 of DOL.

### 10.7.5 Air-gap power split

**Worked Example 10.7 — where gap power goes (compact drill).**

**Problem:** 6-pole 50 Hz, slip 0.03, `Pg = 7.5 kW`; stator loss 1000 W, friction/windage 275 W. Rotor Cu, developed/shaft power, η, torque.

```
6-pole, s=0.03, Pg=7.5kW; stator loss 1kW, rot. loss 275W
rotor Cu = sPg; shaft = (1−s)Pg − rot.loss; η from input
```

Plan: follow power stage by stage from input to shaft.


**Answer:** Rotor Cu `225 W`; `Pm = 7275 W`; `T = Pg/ωs = 71.6197 N·m`; shaft `7000 W` from `8500 W` in → `η = 82.35%`.

**Engineering check:** Price each chain deduction from the data; never net in advance.
### 10.7.6 Star-delta starting quantified

**Common trap:** shaft power subtracts rotational loss after the (1−s)Pg split — order stages correctly. (See also the Common Errors Clinic, Section 10.8.)

**Worked Example 10.8 — starter arithmetic (compact drill).**

**Problem:** FL line current 24 A (delta), DOL ≈ 6× = 144 A on 400 V. DOL vs star line currents, kVA, torque.

```
24 A delta FL, DOL ≈ 6× = 144 A at 400 V
compare DOL vs star: line current, kVA, torque ratios
```

Plan: star start divides both current and torque by three.


**Answer:** Star line `48 A` (2× FL); kVA: DOL `99.77`, star `33.26`; starting torque `1/3` of DOL. Changeover ≈70% speed.

**Engineering check:** State 1/3 ratios with both current and torque.

![Figure 10.3: Induction motor torque-speed curve with breakdown and rated region](../../06_BOOK_ASSETS/figures/fig37_induction_torque_speed.png)

### 10.7.7 Slip-ring rotor control

Slip rings bring rotor resistance variation to external rheostats. Added rotor resistance: starting torque rises, speed droops more with load. Torque peak (breakdown) occurs at higher slip. Maximum torque magnitude unchanged. Efficiency falls because slip loss `s·Pg` grows. Slip-ring motors once dominated cranes and mills needing high breakaway torque. Cage motors with deep bars or double cages now cover most such duties cheaper. Cascade drives recover slip energy electrically (Kramer/Scherbius schemes). All are variations on managing the `s·Pg` heat term. That single term explains a century of motor design choices.


### 10.7.8 Single-phase starting methods

Induction single-phase types differ in starting hardware, not running principle. Capacitor-start: highest starting torque per ampere; compressor duty. Split-phase: cheapest; fans, pumps with light breakaway. Capacitor-run: smooth, quiet; ceiling fans, blowers. Shaded-pole: simplest, weakest; tiny fans and toys. Repulsion-start induction-run hybrids survive in niche hoists. Universal motors (Chapter 11) win where speed control and compactness dominate. Selection tables answer directly: application → type → reason. Wrong selection symptoms: humming without start (failed capacitor), slow reverse spin (wiring).


### 10.7.9 Motor protection functions

Thermal overload relays emulate motor heating through bimetal strips. Phase-loss protection trips on single-phasing: remaining phases overheat fast. Undervoltage releases drop contactors on supply failure (no-volt protection). Earth-fault protection guards cable damage paths. Locked-rotor protection covers stalled shaft conditions. Motor datasheets state locked-rotor kVA per hp for starter sizing. Appendix B L11 covers slip and starting-current measurement, with rotation-sequence verification in its care points. Protection settings start from full-load current scaled by the starter factors of Section 10.5 and the fuse/MCB sizing of Chapter 12.


### 10.7.10 Skin effect and deep-bar rotors

Skin effect concentrates standstill rotor current at bar tops where resistance is high. High starting resistance gives high starting torque. At running slip, rotor frequency collapses to a few hertz, current distributes through the whole bar, resistance falls, efficiency rises. Deep-bar design exploits geometry alone. Double-cage design adds a deliberate high-resistance outer cage over a low-resistance inner cage, sharpening the same effect.

Both give cage motors wound-rotor starting character without slip rings. Cost: slightly higher running losses and more complex castings. Power quality (lower starting current) is the usual justification. Why does rotor resistance appear high at starting? Frequency, therefore skin effect. That one sentence is the complete answer.




### 10.7.11 Breakaway and pull-up torque

Starting-to-rated torque ratios on datasheets answer breakaway questions before purchase. Deep-bar transient torque curves (Section 10.7.10 skin effect) raise starting torque without external resistance. Pull-up torque minima between standstill and breakdown can strand loads mid-acceleration; starter selection must clear the saddle (crawl region, Section 10.7.1). Load torque-speed curves (fan quadratic versus constant) decide acceleration adequacy against motor curves graphically. BEE scope: sketch both curves, mark intersections, state stability.

### 10.7.12 Forty-hertz drive point

**Common trap:** DOL inrush ≈ 6× FL is a nameplate rule of thumb, not a measurement. (See also the Common Errors Clinic, Section 10.8.)

**Worked Example 10.9 — V/f scaling below base (compact drill).**

**Problem:** 4-pole drive at 40 Hz, slip 0.04. Synchronous/shaft speed, rotor frequency, flux/torque; low-frequency boost and above-base behaviour.

```
4-pole drive at 40 Hz, s = 0.04, V/f held (below base)
ns from f; flux ∝ V/f constant; boost IR1 at low f
```

Plan: synchronous speed tracks frequency; flux tracks V/f.


**Answer:** `Ns = 1200 rpm`, shaft `1152 rpm`, rotor `1.60 Hz`; flux held by V/f (fan power ×0.512). Stator IR drop does not scale with f — boost `≈ I·R1` under heavy load at low f (fixed boost over-fluxes at small current). Above base: flux `∝ 1/f`, breakdown torque `∝ (V/f)^2` (constant-power region).

**Engineering check:** V/f is a below-base-speed law only.

**Common trap:** above base speed flux falls as 1/f at capped voltage (weakening), below base V/f holds flux. (See also the Common Errors Clinic, Section 10.8.)

## 10.8 Common errors clinic

- **Slip at no load near zero makes torque vanish.** Correct physics, not a fault.
- **Using rotor speed for gap torque division.** Torque uses synchronous speed (Section 10.3).
- **Star-delta on delta-rated-only motors.** Windings must tolerate delta running.
- **Expecting single-phase self-start.** Neutral by design.
- **Confusing synchronous with rotor speed in `120f/P`.** That formula gives field speed.





## 10.9 Chapter summary

- `n_s = 120f/P`. Rotor runs slower: `s = (n_s-n_r)/n_s`.
- `P_cu,r = s P_g`, `P_m = (1-s) P_g`, `T = P_g/ω_s`.
- Star start: line current and torque each one third of DOL.
- Single-phase motors need an auxiliary starting arrangement. Net standstill torque is otherwise zero.

## 10.10 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P10.1** Find synchronous speed for a 2-pole, 50 Hz motor. `[A]`
- **P10.2** `n_s = 1000 rpm`, `n_r = 960 rpm`. Find slip. `[A]`
- **P10.3** Find synchronous speed for 8 poles at 50 Hz. `[A]`
- **P10.4** A 4-pole 50 Hz induction motor runs at 1450 rpm. Find slip and rotor frequency. `[A]`
- **P10.5** A 50 Hz motor has synchronous speed 1000 rpm. How many poles? `[A]`

**Section B — standard.**
- **P10.6** Slip is 0.05 on a 50 Hz system. Find rotor frequency. `[B]`
### Tier B — Standard university mastery `[B]`

- **P10.7** Gap power is 15 kW at `n_s = 1000 rpm`. Find torque. `[B]`
- **P10.8** Gap power 15 kW, slip 0.04. Find mechanical power developed. `[B]`
- **P10.9** Gap power 15 kW, slip 0.04. Find rotor copper loss. `[B]`
- **P10.10** Slip is 0.03 with `n_s = 1500 rpm`. Find rotor speed. `[B]`
- **P10.11** `n_s = 1500 rpm`, `n_r = 1455 rpm`. Find slip. `[B]`
- **P10.12** Find breakdown slip for `R2' = 0.5 Ω`, `Rth = 0.3 Ω`, `Xth + X2' = 2.236 Ω`. `[B]`
- **P10.13** Torque at s = 0.03 for `Vth = 200 V`, `Rth = 0.5 Ω`, `Xth = 1.2 Ω`, `R2' = 0.4 Ω`, `X2' = 1.0 Ω`, ωs = 157.0796 rad/s. `[B]`
- **P10.14** Blocked-rotor test referred to primary: 100 V per phase applied gives 40 A per phase at 32° lag. Find the series impedance components per phase. `[B]`

**Section C — extension.**
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P10.15** A 400 V motor takes 15 A full-load; DOL inrush is six times full-load current. Find (a) the star-start line current, (b) the input kVA at full load and at star starting, and (c) why starting torque and starting line current both fall to one-third of their DOL values. `[C]`
- **P10.16** Gap power is 5 kW at `n_s = 1500 rpm`. Find torque. `[C]`
- **P10.17** Gap power 10000 W, stator losses 1000 W, mechanical/friction losses 400 W, slip 0.04. Find shaft power and overall efficiency. `[C]`
- **P10.18** Derive `sm = R2'/√(Rth^2 + (Xth + X2')^2)` by differentiating the Thevenin torque expression with respect to s. `[C]`
- **P10.19** Design rotor resistance for breakdown (maximum torque) at standstill: `Rth = 0.5 Ω`, `Xth + X2' = 2.2 Ω`. Find R2'. `[C]`

- **P10.20** 400 V/50 Hz motor, stator resistance 0.8 Ω/phase, drawing 20 A/phase at 25 Hz full torque. Find the V/f voltage per phase and the IR boost needed; then flux and breakdown-torque pu at 75 Hz (voltage capped). `[C]`
- **P10.21** Blocked-rotor test (per phase): `V_br = 100 V`, `I_br = 50 A`, `P_br = 2.00 kW` per phase at standstill. Stator resistance `R1 = 0.4 Ω`, magnetising reactance `Xm = 30 Ω`; assume `X1 = X2'` (half each of total leakage). Supply 400 V star, 50 Hz, 4-pole. Find `R2'`, `X1`, `X2'`, the exact Thevenin equivalent (`Vth`, `Rth`, `Xth`) at the rotor branch, exact breakdown slip `s_m = R2'/√(Rth^2 + (Xth + X2')^2)` and exact breakdown torque `T_max = 3|Vth|^2/(2ω_s[Rth + √(Rth^2 + (Xth + X2')^2)])`. `[C]`
**Reading the speed–torque curve at a glance.** Three landmarks organise every induction-motor graph: the starting point at standstill, where torque is high but current is much higher; the pull-out peak, the largest torque the machine can develop before stalling; and the shallow running region near synchronous speed, where the curve flattens and small load changes cause small speed changes. Sketching these three points first prevents most errors in load-matching questions.


Answers to all problems are in Appendix C.

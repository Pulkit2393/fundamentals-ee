# Chapter 8 — Single-Phase and Three-Phase Transformers

Principle, EMF equation, OC/SC tests, equivalent circuit, regulation, efficiency. — losses, autotransformer, three-phase connections.

### Why This Matters

The transformer settled the AC-versus-DC grid debate with physics: alternating current can be stepped up for efficient transmission, then stepped back down for safe use, while direct current cannot change voltage at all. That one stationary, brushless device made today's grid topology possible. Two bench tests, open-circuit and short-circuit, characterise any unit completely enough to predict voltage regulation, efficiency at any load, and prospective fault current. This chapter derives the equivalent circuit from those tests, then applies it to regulation, efficiency curves, parallel operation, and autotransformer savings.

## 8.0 A stationary AC voltage changer

A transformer has two windings on one iron core. Engineers utilize the fundamental concepts of the equivalent circuit to identify which transformer model fits each application before computing regulation or efficiency. No part moves. Alternating flux in the core links both windings. Voltage in each winding follows Faraday's law. Power crosses by magnetic coupling, with no electrical connection. Frequency never changes. Voltage magnitude changes by turns ratio. That one trick enables long-distance transmission at high voltage and safe utilisation at low voltage. This chapter builds the ideal machine first, then adds losses step by step.

## 8.1 Principle and EMF equation

Apply sinusoidal voltage to the primary (`N1` turns). Flux `Φ(t) = Φ_m sin(ωt)` circulates in the core. Induced primary emf is `e1 = -N1 dΦ/dt`. Its rms value is the emf equation:

```
E = 4.44 f Φ_m N        volts, hertz, weber, turns
```

The same flux links the secondary (`N2` turns). Secondary emf obeys the same form with `N2`. Voltage ratio therefore equals turns ratio:

```
E1/E2 = N1/N2 = a (transformation ratio)
```

Cores are built from thin insulated laminations. Laminations cut eddy-current paths (Chapter 7). Core-type construction wraps windings around the core limbs. Shell-type construction surrounds windings by core. Both serve the same magnetic circuit.

**Worked Example 8.1 — EMF equation and ratio.**

**Problem:** Supply 50 Hz, peak flux 0.01 Wb, `N1 = 500`. Find E1 and, for N2 = 100, E2 and the turns ratio.

**Solution:**

1. `E1 = 4.44 × 50 × 0.01 × 500 = 1110 V`.

2. `With N2 = 100, E2 = 4.44 × 50 × 0.01 × 100 = 222 V`.

**Engineering check:** Ratio `a = 5`. Step-down by five, frequency unchanged. ✓

![Figure 8.1: Transformer schematic (ideal EMF ratio E1/E2 = N1/N2)](../../06_BOOK_ASSETS/figures/fig11_transformer_schematic.png)


### Core Derivation — transformer EMF equation

One line of Faraday's law plus one RMS conversion. Label each named step; the derivation is short enough to show every move.

1. The core flux is sinusoidal: `Φ(t) = Φm·sin(ωt)`, with Φm the peak flux in webers and `ω = 2πf`.

2. Faraday's law for N turns: `e = −N·dΦ/dt = −N·Φm·ω·cos(ωt)`. The peak induced emf is therefore `em = N·Φm·ω = 2πf·N·Φm` volts.

3. A sine's RMS value is its peak divided by √2: `E = em/√2 = (2π/√2)·f·Φm·N`.

4. The constant evaluates to `2π/√2 = 4.4429 ≈ 4.44`.

5. Hence `E = 4.44·f·Φm·N` volts, with f in hertz, Φm in webers and N the turn count of the winding concerned. The secondary obeys the same equation with its own N2, which is why `E1/E2 = N1/N2`.

Derive the 4.44 from 2π/√2 in the answer; never quote it as a memorised constant.

## 8.2 Ideal transformer behaviour

An ideal transformer has no losses and infinite core permeability. Magnetising current vanishes. Ampere-turns balance: `N1 I1 = N2 I2`. Input VA equals output VA. Reflected load impedance scales with `a^2`:

```
Z_seen_at_primary = a² × Z_load_secondary
```

**Worked Example 8.2 — ideal currents.**

**Problem:** A 2300/230 V ideal unit (a = 10) delivers 10 A at 230 V. Find the primary current.

**Solution:**

1. Primary current is `230 × 10/2300 = 1 A`.

2. Power in equals power out: 2300 VA both sides.

3. Real units draw magnetising current and dissipate losses.

**Engineering check:** Sections 8.3 to 8.5 measure both effects. ✓

## 8.3 No-load behaviour and core loss

With secondary open, primary draws only no-load current `I0`. `I0` has two components. Magnetising component `Im` lags flux voltage by 90 degrees. Core-loss component `Iw = Pc/V` is in phase with voltage. `Ic` (core-loss, sometimes written `Iw`) plus `Im` gives `I0` by phasor sum:

```
I0² = Im² + Iw²
Pc = V × Iw
```

Core loss `Pc` is hysteresis plus eddy loss at rated flux. It is present whenever the transformer is energised. Copper loss vanishes at no load because load current is zero.

## 8.4 Equivalent circuit

The standard per-phase equivalent circuit has four elements:

```
R_c  (core-loss resistance, parallel)     X_m  (magnetising reactance, parallel)
R_eq (winding resistance, series)         X_eq (leakage reactance, series)
```

**Derivation (coupled coils to T-equivalent).** Refer the secondary to the primary (`a = N1/N2`, primed quantities, `I2'` flowing out of the positive secondary terminal). Chapter 7's coupled-coil equations, at angular frequency `ω`:
`V1 = R1I1 + jωL1I1 − jωM·I2'` and `V2' = jωM·I1 − jωL2'I2' − R2'I2'`. Name the magnetising inductance `Lm = M^2/L2` (primary reference) and split each self-inductance as magnetising plus leakage: `L1 = (L1 − Lm) + Lm`, `L2' = (L2' − a^2Lm) + a^2Lm`. With `Im = I1 − I2'` the equations regroup into `V1 = R1I1 + jX1I1 + jXm·Im` and `V2' = jXm·Im − jX2'I2' − R2'I2'`, where `X1 = ω(L1 − Lm)`, `X2' = ω(L2' − a^2Lm)`, `Xm = ωLm`.

Read as a circuit: leakage arms `R1 + jX1` and `R2' + jX2'` in series with the shunt branch `jXm` between them — the T-equivalent, derived rather than narrated. (Moving the shunt branch to the primary terminals, neglecting the small drops across it, gives the cantilever approximate circuit of most hand calculations.) Refer all values to one side by `a^2` scaling. Series elements `R_eq, X_eq` cause regulation and copper loss. Shunt elements `R_c, X_m` cause no-load current and core loss. Open-circuit and short-circuit tests measure the pairs separately. That separation is why two tests suffice for a four-element model.

**Worked Example 8.3 — open-circuit test (LV side).**

**Problem:** 5 kVA, 2300/230 V unit. OC test on LV at rated voltage: `V0 = 230 V`, `I0 = 1.0 A`, `P0 = 80 W` (core loss). Find Rc and Xm referred to the LV side from the open-circuit test.

**Solution:**

1. `R_c (LV) = V0^2/P0 = 230^2/80 = 661.25 Ω`.

2. Referred to HV: `661.25 × 100 = 66125 Ω`.

3. Core-loss component: `Iw = 80/230 = 0.3478 A`.

4. Magnetising component: `Im = √(1^2 - 0.3478^2) = 0.9376 A`.

```
X_m (LV) = 230/0.9376 = 245.3179 Ω; referred HV: 24531.7876 Ω
```

**Engineering check:** No-load phase angle: `cos^-1(80/(230×1)) = 69.6456°`. ✓

**Worked Example 8.4 — short-circuit test (HV side).**

**Problem:** Short the LV side. Raise HV voltage until rated HV current flows. Find the equivalent resistance and reactance from the short-circuit test, and the full-load copper loss.

**Solution:**

1. Rated current: `5000/2300 = 2.1739 A`.

2. Readings: `V_sc = 115 V`, `P_sc = 120 W`.

3. Equivalent impedance: `Z_eq = 115/2.1739 = 52.90 Ω`.

4. Equivalent resistance: `R_eq = P_sc/I_sc^2 = 120/2.1739^2 = 25.392 Ω`.

5. Leakage reactance: `X_eq = √(52.9^2 - 25.392^2) = 46.4075 Ω`.

6. Per-unit on rating (rated current and rated voltage both enter): `Z% = I_rated·Z_eq/V_rated × 100 = V_sc/V_rated × 100 = 115/2300 × 100 = 5.00%`; `R% = P_sc/S_rated × 100 = 120/5000 × 100 = 2.40%`; `X% = √(Z%^2 − R%^2) = √(25 − 5.76) = 4.3863%`.

**Engineering check:** `P_sc` at rated current is full-load copper loss: 120 W. ✓

**Derivation (equivalent circuits from coupled coils).** Start from the Chapter 7 terminal equations with secondary current referred by the turns ratio. Split each self-inductance into a magnetising part (common flux) and a leakage part (flux not linking the other winding): `L1 = Lm1 + Ll1`, `L2' = Lm2 + Ll2'`, with `M = √(Lm1·Lm2')` for the ideal core. The terminal equations then separate physically: leakage terms stay in series with each winding (the `R1, jX1` and `R2', jX2'` arms), while the common magnetising inductance appears once, as a shunt branch across the internal node — that is the exact T equivalent (Figure 8.2), completed by `Rc` in parallel for core loss. Sliding the shunt branch to the supply end (neglecting the small drop it causes in the primary series arm) gives the cantilever approximation: one series arm `Req = R1 + R2'`, `Xeq = X1 + X2'`, shunt `Rc ∥ jXm` at the far end. Tests in Section 8.4 measure exactly these grouped quantities.

## 8.5 Voltage regulation

Regulation compares no-load and full-load secondary voltage at fixed primary voltage:

```
% regulation = (V2_no-load - V2_full-load)/V2_full-load × 100
```

Approximate formula at load power factor `cos φ`:

```
%R ≈ R% cos φ ± X% sin φ      (+ lagging, − leading)
```

**Worked Example 8.5 — regulation at 0.8 pf.**

**Problem:** Unit of Examples 8.3-8.4 at full load, pf 0.8 lagging. Find %R, %X and the full-load regulation at pf 0.8 lagging.

**Solution:**

1. `%R ≈ R%·cosφ + X%·sinφ = 2.40 × 0.8 + 4.3863 × 0.6 = 4.5518%` (lagging: plus sign).

2. Secondary voltage falls about 4.55 percent from no-load to full load.

**Engineering check:** Leading loads can give negative regulation (voltage rise). ✓

### Core Derivation — approximate voltage regulation %R ≈ R%cosφ ± X%sinφ

Regulation is the no-load-to-full-load voltage rise. The approximate formula drops only second-order terms, and the derivation shows exactly which terms and why the sign flips for leading loads.

1. Refer everything to one side. Let V2<sub>0</sub> be the no-load secondary voltage (fixed by the applied primary voltage) and let the load draw I2 at power factor cosφ.

2. On load, the internal drops subtract phasorially: `V2 = V2_0 − I2·(R2 + jX2)` for lagging current, so the magnitude falls by approximately the in-phase component of the drops.

3. Resolving the drop along the voltage axis: `V2_0 − V2 ≈ I2·R2·cosφ + I2·X2·sinφ` for lagging power factor. For leading power factor the reactive term changes sign: `I2·R2·cosφ − I2·X2·sinφ`.

4. Divide by the full-load secondary voltage `V2` and multiply by 100, defining `R% = I_rated·R2/V2,rated × 100` and `X% = I_rated·X2/V2,rated × 100` on the rated (full-load) base of Section 8.5: `%R ≈ R%·cosφ ± X%·sinφ`, plus for lagging, minus for leading. The rated base is the full-load voltage by definition — it is not the no-load voltage `V2_0`, which is higher by roughly the regulation itself. Replacing `V2_0` by `V2` in the denominator of step 3 changes the result only at second order (the same order already discarded), so the full-load base costs nothing and matches the definition used throughout this chapter.

The ± sign carries the physics. State that the approximation neglects the quadrature drop's second-order effect on magnitude, exact by phasor geometry when needed.

## 8.6 Efficiency and maximum efficiency

Efficiency is output over input:

```
η = P_out / (P_out + P_core + P_cu)
P_cu(x) = x² × P_cu_full-load
```

`x` is load fraction. Core loss is constant at rated voltage. Copper loss varies with current squared. Differentiate before asserting: with `x` the load fraction, output `x·S·pf` (writing `S` for rated throughput), `η(x) = x·S·pf/(x·S·pf + Pcore + x^2·Pcu,FL)`. The quotient derivative collapses to numerator proportional to `Pcore − x^2·Pcu,FL`, vanishing exactly when `x^2·Pcu,FL = Pcore`. Maximum efficiency occurs when copper loss equals core loss:

```
x² P_cu,FL = P_core
x = √(P_core / P_cu,FL)
```

**Worked Example 8.6 — efficiency figures.**

**Problem:** Unit of Examples 8.3-8.5. Losses: core 80 W, full-load copper 120 W. Find the full-load efficiency at pf 0.8.

**Solution:**

1. Full load at pf 0.8: output 4000 W.

```
η = 4000/(4000 + 80 + 120) = 95.2381%
```

2. Maximum-efficiency load fraction: `x = √(80/120) = 0.8165`.

3. At that load (pf 0.8): output `0.8165 × 4000 = 3265.9863 W`.

```
Losses: 80 + 0.8165² × 120 = 160 W
```

```
η_max = 3265.9863/(3265.9863 + 160) = 95.3298%
```

4. Distribution transformers are designed for peak near half load.

**Engineering check:** They stay energised all day but load heavily only briefly. ✓

![Figure 8.2: Transformer T-equivalent and cantilever equivalent circuits](../../06_BOOK_ASSETS/figures/fig32_transformer_equivalents.png)


## 8.7 Autotransformer and three-phase units

An autotransformer shares one winding between input and output. Only the differing turns transform power magnetically. Winding VA rating is `S × (1 - V_lower/V_higher)`. Copper saving is large for ratios near unity. Isolation is lost: primary and secondary share a conductor. Short-circuit currents rise. Protection must respect that.

**Worked Example 8.7 — autotransformer saving.**

**Problem:** A 2500 VA, 2300/2000 V autotransformer winding. Find the VA handled magnetically (the autotransformer saving).

**Solution:**

1. A 2500 VA, 2300/2000 V autotransformer winding handles: `2500 × (1 - 2000/2300) = 326.087 VA` magnetically.

2. The remaining power transfers conductively.

**Engineering check:** Same throughput, far less winding copper. ✓

Three single-phase units, or one three-phase core with three limb pairs, form three-phase transformers.
*star-star, star-delta, delta-delta* choice sets phase shift and neutral access.
Chapter 6 relations apply per phase. Rating is `√3 V_L I_L` exactly as for loads.

**Worked Example 8.8 — three-phase Y–Δ transformer currents.**

**Problem:** A three-phase transformer has a delta HV winding (400 V line) and a star LV winding (230 V line). The LV star delivers 20 A line current. Find the per-phase turns ratio, the HV phase current, and the HV line current; verify power balance.

**Solution:**

1. Per-phase voltages: HV delta phase voltage equals line voltage, `400 V`. LV star phase voltage `230/√3 = 132.7906 V`.

2. Per-phase turns ratio: `a = 400/132.7906 = 3.0123`.

3. LV star: phase current equals line current, `20 A`. Referred HV phase current: `20/3.0123 = 6.6395 A`.

4. HV delta: line current is √3 times phase current: `√3 × 6.6395 = 11.5 A`.

5. Power audit: HV side `√3 × 400 × 11.5 = 7967.4 W`; LV side `√3 × 230 × 20 = 7967.4 W`. Equal, as an ideal transformer demands.

**Engineering check:** The √3 from the delta line/phase relation and the √3 inside the star ratio conspire to make the line ratio exactly `400:230` while phase quantities differ — always convert to per-phase before applying turns ratios. ✓

## 8.8 Deep dives


### 8.8.1 All-day efficiency

Distribution transformers stay energised 24 hours. Core loss runs all day. Copper loss follows load. Example unit (Examples 8.3-8.6): core 80 W always; copper 120 W at full load. Suppose average load is 40 percent (x<sup>2</sup> = 0.16): average copper loss `120 × 0.16 = 19.2000 W`. Average output at pf 0.8: `0.4 × 4000 = 1600 W`. All-day efficiency: `1600/(1600 + 80 + 19.2) = 94.1620%`. Designers therefore bias peak efficiency toward light load for distribution duty. Power transformers peak near full load instead. Duty decides design.

### 8.8.2 Pioneer spotlight: Gibbs and Stanley

Willard Gibbs mathematically founded transformer theory in 1884. William Stanley built practical units and demonstrated AC distribution. Together they made Chapter 8 testable technology within a decade. OC and SC tests in Appendix B are their programme reduced to bench practice.

### 8.8.3 Common errors clinic

- **OC test at rated current.** Wrong. OC is rated voltage; SC is rated current.
- **Referring impedances without `a^2`.** HV referral multiplies ohms by `a^2`.
- **Efficiency with VA instead of W.** Output must be watts (VA × pf).
- **Maximum efficiency at full load always.** Only when losses happen to match there.
- **Autotransformer isolation assumed.** Shared winding means no isolation.

### 8.8.4 Percent impedance as voltage

Percent impedance restated as voltage: the short-circuit test voltage (40.0000 V on 400 V base) IS the percent impedance readout (Sections 8.8.8 and 8.8.17). Regulation estimates (Example 8.10: 9.1962 percent lagging) and fault division (Sections 8.8.9 and 8.8.17 coupling) both consume this single number. Utilities specify %Z in procurement because it prices protection, regulation and stability in one datum. BEE scope: fluent conversion between the three statements (ohms, volts at test, percent).

Percent impedance is simultaneously a regulation figure and a fault-current divider: prospective short-circuit current ≈ rated current ÷ (%Z/100). The Example 8.12 unit at 8 percent passes about 12.5 times rated current into a bolted LV fault. Utility transformers specify low %Z for regulation; industrial units may specify higher %Z to limit fault duty on switchgear. Impedance is therefore an economic safety valve printed on the nameplate. Inrush (Section 8.8.6) and through-fault mechanical forces (Section 7.7.13) complete the short-circuit story. Regulation and fault division pair naturally in single questions. Answer both from %Z without re-deriving.







### 8.8.5 Parallel operation conditions `[Advanced Extension]`

Transformers in parallel must share load stably. Requirements: same voltage ratio, same polarity marks, similar percent impedance, same phase group (three-phase). Ratio mismatch circulates current even at no load. Impedance mismatch unbalances sharing. Polarity errors short the secondaries. Appendix B polarity experiment (L17) exists for this reason.


### 8.8.6 Magnetising inrush awareness `[Advanced Extension]`

Energising a transformer can saturate the core transiently. Magnetising inrush peaks many times rated current for cycles. Protection must ride through inrush without tripping on genuine faults. Harmonic restraint in relays distinguishes the two. BEE scope needs awareness, not relay settings.


### 8.8.7 Concept check

**Q1.** Core loss depends mainly on? **Answer:** Voltage (flux), present whenever energised.
**Q2.** Copper loss depends on? **Answer:** Current squared.
**Q3.** Regulation sign for leading load? **Answer:** Can be negative (rise).
**Q4.** Ideal transformer magnetising current? **Answer:** Zero (infinite permeability idealisation).

### 8.8.8 OC and SC tests with numbers

**Worked Example 8.9 — separations from nameplate tests.**

**Problem:** Unit: 4000 VA, 400/400 V isolation (a = 1 for arithmetic clarity; referral identical). Find %R and %X from the nameplate tests.

**Solution:**

1. Open-circuit test at 400 V: `I0 = 1.50 A`, `P0 = 120 W`.

2. Core-loss resistance: `Rc = V^2/P0 = 160000/120 = 1333.3333 Ω`.

3. Magnetising component (vector subtraction, exact): core-loss component `Iw = P0/V = 120/400 = 0.3 A`; magnetising component `Im = √(1.50^2 − 0.3^2) = 1.4697 A`; `Xm = V/Im = 400/1.4697 = 272.1655 Ω`.

4. The crude `V/I0 = 266.6667 Ω` (ignoring the core-loss component) understates `Xm` by 2 percent; the vector subtraction above is the subtraction to quote.

5. Short-circuit test at rated current 10 A: `Vsc = 40 V`, `Psc = 200 W`.

6. Equivalent impedance: `Zeq = 40/10 = 4 Ω`.

7. Equivalent resistance: `Req = Psc/Isc^2 = 200/100 = 2 Ω`.

8. Leakage reactance: `Xeq = √(16 − 4) = 3.4641 Ω`.

9. Percent impedance: `4 × 10/400 × 100 = 10%`.

**Engineering check:** Percent resistance 5%, percent reactance 8.6603%. ✓

### 8.8.9 Regulation from percent values

Approximate regulation at load fraction x, pf cos φ: `regulation ≈ x·(%R·cosφ ± %X·sinφ) %` with lagging positive.
**Worked Example 8.10 — regulation from percent values.**

**Problem:** Full load, pf 0.8 lagging, %R = 5, %X = 8.6603. Find the full-load voltage regulation at pf 0.8 lagging.

**Solution:**

1. Full load, pf 0.8 lagging, %R = 5, %X = 8.6603: `regulation ≈ 5×0.8 + 8.6603×0.6 = 4 + 5.1962 = 9.1962%`.

2. Terminal voltage falls about 9.2 percent from no-load to full-load at that pf.

3. Leading pf 0.8: `4 − 5.1962 = −1.1962%` (voltage rises).

4. Exact phasor methods refine these approximations slightly.

5. Regulation worsens with load angle because reactance drop adds in quadrature components.

6. Low-impedance transformers regulate better but pass harsher fault currents.

**Engineering check:** That trade-off is a design choice printed on every nameplate as %Z. ✓

![Figure 8.3: Transformer phasor diagram at lagging power factor](../../06_BOOK_ASSETS/figures/fig33_transformer_phasor.png)


### 8.8.10 Efficiency curve points

Losses: core 120 W constant; copper 200 W at full load (Worked Examples 8.9-8.10 basis, rescaled here for one consistent unit). Let x = fraction of full load, pf = 0.8, full-load output = 4000 VA × 0.8 = 3200 W.
- x = 0.25: copper `0.0625×200 = 12.5000 W`; output 800 W; η = `800/932.5 = 85.79%`.
- x = 0.50: copper 50.0000 W; output 1600 W; η = `1600/1770 = 90.3955%`.
- Maximum-efficiency load: `xmax = √(120/200) = 0.7746` (77.46 percent of full load).
At xmax losses are equal (120 W each side near enough): output `0.7746×3200 = 2478.7 W`; η = `2478.7/(2478.7+240) = 91.17%`. Distribution transformers peak near 50 percent load (all-day duty, Section 8.8.1). Generator step-up units peak near full load. Duty profile, not elegance, sets the design point.


### 8.8.11 Three-phase connections and vector groups

Three-phase units connect windings star, delta, or zigzag per side. Group numbers encode phase displacement between HV and LV line voltages. Parallel operation demands identical groups (Section 8.8.5). Star-star needs three-limbed cores or 5-limb designs for zero-sequence flux paths. Delta windings trap triplen harmonics in the mesh. Earthing transformers deliberately create neutral points for protection. BEE scope: read connection symbols (Dyn11, Yy0) and state why groups must match. Full vector-group theory belongs to power-systems courses. Nameplate reading skill, however, is tested everywhere.


### 8.8.12 Cooling classes and insulation life

Insulation life halves roughly every 8-10°C of extra hotspot temperature. ONAN (oil natural, air natural) suits distribution ratings. ONAF adds fans. OFAF forces oil circulation for large power units. Rating plates state kVA at a declared temperature rise over ambient. Overloading beyond plate kVA spends insulation life, not just efficiency. Buchholz relays gas-protect oil units against internal faults. Silica-gel breathers keep moisture out of conservator air. BEE awareness suffices: cooling codes, life-temperature law, protection names.

Nameplate kVA assumes declared ambient and cooling class. Cyclic overloads within thermal time constants are permissible where standards allow; sustained overload spends insulation life by the halving law (8–10°C per halving). Emergency ratings exist for restoration duty with defined life expenditure. Transformers loafing below rating age gracefully. Cool is kind to insulation. Monitoring (winding temperature indicators, dissolved gas) converts ratings from paper to supervised practice. BEE scope: nameplate literacy plus the life-temperature law.


### 8.8.13 Autotransformer economics

**Worked Example 8.11 — copper saving.**

**Problem:** 400 V to 360 V, 10 kVA throughput. Find the copper saving of the autotransformer over a two-winding unit.

**Solution:**

1. Two-winding unit handles full 10 kVA magnetically.

2. Autotransformer: only the 40 V section (fraction `(400−360)/400 = 0.1`) is newly wound.

3. Magnetic rating handled: `0.1 × 10 kVA = 1 kVA` of new copper/iron duty.

4. Conductively transferred 9 kVA bypasses magnetics entirely.

5. Copper saving approaches 90 percent for close ratios.

6. Price paid: no galvanic isolation; faults pass straight through.

7. Motor starting autotransformers (Chapter 10) use taps for exactly this thrift.

**Engineering check:** Ratio extremes (400→40 V) erase the advantage and forbid most autotransformer use. ✓

### 8.8.14 Three-phase transformer currents

**Worked Example 8.12 — nameplate arithmetic.**

**Problem:** Unit: 100 kVA, 11 kV / 400 V, three-phase. Find the HV and LV full-load line currents.

**Solution:**

1. HV line current at full load: `IHV = 100000/(√3 × 11000) = 5.2486 A`.

2. LV line current: `ILV = 100000/(√3 × 400) = 144.3376 A`.

3. Voltage ratio (line): `11000/400 = 27.50`.

4. If HV is star and LV is delta (Dyn), phase currents split differently on each side while line currents obey the formulas above. That distinction is exact and worth stating.

5. Cable and busbar sizing start from line currents; winding heating follows phase currents.

6. Short-circuit current at LV terminals with 8 percent impedance: `144.3376/0.08 = 1804.22 A` prospective (before source impedance). Protection and busbar bracing (Section 7.7.13) size against this figure, not load current.

7. Nameplate kVA, voltages and %Z are therefore a complete protection-sizing dataset in miniature.

**Engineering check:** Appendix B L17 measures ratio on the bench directly, closing the loop between paper and hardware. ✓


### 8.8.15 Tap changers

Transformers slightly misset ratio leave bus voltages high or low across load cycles. Off-circuit tap changers adjust ratio in ±2.5 percent steps with the unit de-energised. On-load tap changers (OLTC) switch taps under load via diverter switches and reactors, regulating voltage continuously. OLTC maintenance is specialised: contact wear, oil carbonisation and diverter timing all need care.

Distribution-level voltage complaints often trace to a stuck tap position rather than a fault. Regulation curves (Section 8.8.9) quantify why taps compensate inherent load droop. BEE scope: purpose, step size order, maintenance caution. Electromechanical design belongs elsewhere. Smart regulators increasingly automate OLTC under SCADA supervision.



### 8.8.16 Efficiency at three load points

**Worked Example 8.13 — the curve in numbers.**

**Problem:** Unit of Worked Examples 8.9-8.10: core loss 120 W constant, full-load copper loss 200 W, full-load output 3200 W at pf 0.8. Find the efficiency at quarter, three-quarter and full load.

**Solution:**

1. Quarter load (x = 0.25): output 800 W; copper `200 × 0.0625 = 12.50 W`; η = `800/(800 + 120 + 12.5) = 85.7909%`.

2. Three-quarter load (x = 0.75): output 2400 W; copper `200 × 0.5625 = 112.50 W`; η = `2400/(2400 + 120 + 112.5) = 91.1681%`.

3. Full load (x = 1.0): output 3200 W; copper 200 W; η = `3200/3520 = 90.9091%`.

4. Peak sits between three-quarter and full load, consistent with `xmax = 0.7746` from Section 8.8.10 (peak η ≈ 91.17%).

5. The curve's flat top means modest overloads cost little efficiency but spend thermal life (Section 8.8.12 cooling classes).

6. Compute η at two loads plus xmax; the set cross-validates itself.

**Engineering check:** All-day efficiency (8.8.1) weights points by duty histogram. ✓





### 8.8.17 Single-phase rating currents

**Worked Example 8.14 — fifty kilovolt-amperes, one phase.**

**Problem:** Unit: 50 kVA, 400/230 V single-phase. Find the primary and secondary full-load currents.

**Solution:**

1. Primary full-load current: `I1 = 50000/400 = 125 A`.

2. Secondary full-load current: `I2 = 50000/230 = 217.3913 A`.

3. Winding copper sections size from these currents with current-density practice (2–3 A/mm<sup>2</sup> class for distribution windings as a rule of thumb).

4. Short-circuit prospective at 6 percent impedance: `217.3913/0.06 = 3623.1883 A` — protection and bracing territory (Sections 8.7–8.8 extended studies).

5. Three-phase counterpart currents divide by √3 (Example 8.12). State the phase count before quoting any rating current.

**Engineering check:** Ratio check: `217.3913/125 = 1.7391 = 400/230`. ✓ Currents invert the voltage ratio exactly (ideal machine). ✓


**Worked Example 8.15 — eight percent impedance unit.**

**Problem:** 100 kVA unit of Example 8.12: LV full-load current 144.3376 A at 400 V. Find the prospective LV fault current at 8 percent impedance.

**Solution:**

1. At 8 percent impedance: prospective LV fault current `≈ 144.3376/0.08 = 1804.22 A` (source impedance neglected; real values sit lower).

2. Busbar bracing forces scale with current squared (Section 7.7.13 force law): a 10 percent current excess adds 21 percent force. Margins are squared quantities.

**Engineering check:** Protection pickup settings coordinate between load current (144.3376 A class) and fault floor (1804.22 A class): a wide, forgiving window — the practical gift of percent impedance. ✓


**Worked Example 8.16 — standing loss percentage.**

**Problem:** Unit of Worked Examples 8.9-8.10: core loss 120 W on a 4000 VA rating. Find the standing core loss as a percentage of rated VA.

**Solution:**

1. Share: `120/4000 × 100 = 3%` of rated VA burned whenever energised, at any load including zero.

2. All-day energy consequence (Section 8.8.1 method): `120 W × 24 h = 2.88 kWh/day` standing consumption before any load copper loss.

3. Distribution procurement therefore caps no-load loss by tender class; loss capitalisation prices each watt of standing loss over decades of service.

**Engineering check:** Efficiency curves (91.1723% crest efficiency under load) must never hide this always-on term from energy accounting. ✓

## 8.9 Chapter summary

- `E = 4.44 f Φ_m N`. Ratio `E1/E2 = N1/N2`.
- OC test gives `R_c, X_m` (HV referral ×a<sup>2</sup>). SC test gives `R_eq, X_eq`.
- Regulation ≈ `R% cos φ ± X% sin φ`.
- `η = P_out/(P_out + P_core + x^2P_cu,FL)`. Maximum when `x^2P_cu,FL = P_core`.

## 8.10 Problems

**Section A — conceptual.**
- **P8.1** Find induced emf for `f = 60 Hz`, `Φ_m = 8 mWb`, `N = 300`. `[A]`
- **P8.2** Find turns ratio for 11000/110 V. `[A]`
- **P8.3** Full-load copper loss is 120 W. Find copper loss at half load. `[A]`
- **P8.4** Why is the magnetising branch determined by an open-circuit test rather than a short-circuit test? `[A]`
- **P8.5** A transformer has core loss 800 W and full-load copper loss 3200 W. At what load fraction is efficiency maximum? Find ηmax at unity pf when full-load output is 50 kW. `[A]`

**Section B — standard.**
- **P8.6** A step-down unit (ratio 100) draws 2 A at 11000 V. Find secondary current. `[B]`
- **P8.7** An OC test reads 230 V and 115 W. Find core-loss resistance. `[B]`
- **P8.8** An SC test on a 5 kVA, 2300 V unit dissipates 150 W at rated current. Find `R_eq` referred to HV. `[B]`
- **P8.9** Output is 4500 W (5 kVA at pf 0.9). Core loss 90 W, full-load copper loss 110 W. Find full-load efficiency. `[B]`
- **P8.10** Primary has 1000 turns at 2300 V. Secondary has 100 turns. Find secondary voltage (ideal). `[B]`
- **P8.11** Two 230 V secondary transformers, `%Z = 5%`, are paralleled with a 0.5% voltage-ratio mismatch. Estimate the circulating current as a percentage of rated. `[B]`
- **P8.12** Open-circuit test: 230 V applied to LV, no-load current 1 A at 0.2 pf. Find Rc and Xm. `[B]`
- **P8.13** Short-circuit test: rated 5 A needs only 20 V applied (400 V rated); input 80 W. Find Zeq, Req, Xeq and %Z. `[B]`

**Section C — extension.**
- **P8.14** For P8.9 losses, find load fraction for maximum efficiency. `[C]`
- **P8.15** For P8.9 at pf 0.9, find maximum efficiency. `[C]`
- **P8.16** A transformer has `%R = 2.40%` and `%X = 4.3863%`. Find the approximate full-load voltage regulation at 0.8 lagging and at 0.8 leading power factor. `[C]`
- **P8.17** Find autotransformer winding VA for a 5000 VA, 230/200 V unit. `[C]`
- **P8.18** Derive that regulation is maximum (largest voltage drop) when `tanφ = %X/%R` (lagging pf), and explain why a low-`%R` transformer shows maximum voltage drop at lagging pf but negative regulation (voltage rise) at leading pf. `[C]`
- **P8.19** Design: choose primary turns for a 2300/230 V, 50 Hz transformer with Φmax = 0.004 Wb. `[C]`

Answers to all problems are in Appendix C.

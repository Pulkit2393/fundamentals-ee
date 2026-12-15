# Chapter 8 — Single-Phase and Three-Phase Transformers

Principle, EMF equation, OC/SC tests, equivalent circuit, regulation, efficiency. — losses, autotransformer, three-phase connections.

### Why This Matters

The transformer settled the AC-versus-DC grid debate with physics: alternating current can be stepped up for efficient transmission, then stepped back down for safe use, while direct current cannot be transformed at all. That one stationary, brushless device made today's grid topology possible. Two bench tests, open-circuit and short-circuit, characterise any unit completely enough to predict voltage regulation, efficiency at any load, and prospective fault current. This chapter derives the equivalent circuit from those tests, then applies it to regulation, efficiency curves, parallel operation, and autotransformer savings.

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

```
primary N1=500 turns linking peak flux Φm=0.01 Wb at 50 Hz
E1 = 4.44·f·N1·Φm (Faraday averaged over cycle); E2 by turns ratio
```

Plan: EMF equation from flux peak; secondary scales by N2/N1.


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

**Common trap:** 4.44 factor already contains √2·(2/π)·... — do not multiply by √2 again. (See also the Common Errors Clinic, Section 8.8.)

## 8.2 Ideal transformer behaviour

An ideal transformer has no losses and infinite core permeability. Magnetising current vanishes. Ampere-turns balance: `N1 I1 = N2 I2`. Input VA equals output VA. Reflected load impedance scales with `a^2`:

```
Z_seen_at_primary = a² × Z_load_secondary
```

**Worked Example 8.2 — ideal currents.**

**Problem:** A 2300/230 V ideal unit (a = 10) delivers 10 A at 230 V. Find the primary current.

```
ideal 2300/230 V unit (a=10) delivering 10 A at 230 V
ampere-turns balance: N1I1 = N2I2 -> I1 = I2/a
```

Plan: ideal transformer conserves VA (and ampere-turns).


**Solution:**

1. Primary current is `230 × 10/2300 = 1 A`.

2. Power in equals power out: 2300 VA both sides.

3. Real units draw magnetising current and dissipate losses.

**Engineering check:** Sections 8.3 to 8.5 measure both effects. ✓

**Common trap:** ideal current ratio inverts the voltage ratio (I1 = I2/a). (See also the Common Errors Clinic, Section 8.8.)

## 8.3 No-load behaviour and core loss

With secondary open, primary draws only no-load current `I0`. `I0` has two components. Magnetising component `Im` lags flux voltage by 90 degrees. Core-loss component `Iw = Pc/V` is in phase with voltage. `Ic` (core-loss, sometimes written `Iw`) plus `Im` gives `I0` by phasor sum:

```
I0² = Im² + Iw²
Pc = V × Iw
```

Core loss `Pc` is hysteresis plus eddy loss at rated flux.

**Why the magnetising current is peaked (saturation harmonics).** The supply voltage fixes the flux: by Faraday's law (`v1 ≈ N1·dΦ/dt`, winding drop small at no load), sinusoidal voltage forces sinusoidal flux `Φ(t)`. But `i_m` is not proportional to `Φ` — it is read off the saturating `B-H` curve. Near the flux peaks the curve flattens, so a disproportionate current spike is needed to push `B` through the knee:

```
 Φ(t) sinusoidal            i_m(t) peaked (3rd-harmonic rich)
    _-Φm-                 _          _
   /     \                 _            _
  /       \               / \        /   \
  \       /             \   /      \   /
   ‾-Φm-                 ‾ ‾        ‾ ‾
```

The peaked wave contains odd harmonics, dominated by the 3rd. Two consequences: (1) the phasor-circuit branch `Xm` represents **only the fundamental component** of `i_m` — harmonic distortion is invisible to the linear model and appears only in measurements (sound, neutral currents in three-phase banks). (2) A delta winding traps the third-harmonic mmf in its mesh (Section 8.7), which is one reason delta connections keep flux (and voltage) clean.

At rated flux the distortion is a few percent; push flux 10% over rating and `i_m` distortion explodes — the same knee the inrush derivation below slams into. It is present whenever the transformer is energised. Copper loss at no load is negligible because the primary draws only the small no-load current `I0`: open-circuit input power is therefore taken as core loss alone.

## 8.4 Equivalent circuit

The standard per-phase equivalent circuit has four elements:

```
R_c  (core-loss resistance, parallel)     X_m  (magnetising reactance,
parallel)
R_eq (winding resistance, series)         X_eq (leakage reactance,
series)
```

**Derivation (coupled coils to T-equivalent).** Refer the secondary to the primary (`a = N1/N2`, `L2' = a^2L2`, `I2' = I2/a` flowing out of the positive secondary terminal, primed voltage `V2' = a·V2`). Chapter 7's coupled-coil equations become `V1 = R1I1 + jωL1I1 − jω(aM)I2'` and `V2' = jω(aM)I1 − jωL2'I2' − R2'I2'`. Name the magnetising inductance `Lm = aM` and the leakages `Ll1 = L1 − aM`, `Ll2' = L2' − aM`. With magnetising current `Im = I1 − I2'` the equations regroup exactly:
`V1 = (R1 + jωLl1)I1 + jωLm(I1 − I2')` `V2' = jωLm(I1 − I2') − (R2' + jωLl2')I2'` Read as a circuit: series arms `R1 + jωLl1` and `R2' + jωLl2'` with shunt branch `jωLm` between them carrying `Im` — the T-equivalent, derived rather than narrated.

(Moving the shunt branch to the primary terminals, neglecting the small drop across the primary series arm `R1 + jωLl1` that the move bypasses, gives the cantilever approximate circuit of most hand calculations.) Refer all values to one side by `a^2` scaling. Series elements `R_eq, X_eq` cause regulation and copper loss. Shunt elements `R_c, X_m` cause no-load current and core loss. Open-circuit and short-circuit tests measure the pairs separately. That separation is why two tests suffice for a four-element model.

**Worked Example 8.3 — open-circuit test (LV side).**

**Problem:** 5 kVA, 2300/230 V unit. OC test on LV at rated voltage: `V0 = 230 V`, `I0 = 1.0 A`, `P0 = 80 W` (core loss). Find Rc and Xm referred to the LV side from the open-circuit test.

```
OC test on LV side: 230 V applied LV, HV open
wattmeter reads core loss; I0 phasor splits into Iw (in phase) + Im
(lagging)
```

Plan: Rc from P0, Xm from the quadrature current component.


**Solution:**

1. `R_c (LV) = V0^2/P0 = 230^2/80 = 661.25 Ω`.

2. Referred to HV: `661.25 × 100 = 66125 Ω`.

3. Core-loss component: `Iw = 80/230 = 0.3478 A`.

4. Magnetising component: `Im = √(1^2 - 0.3478^2) = 0.9376 A`.

```
X_m (LV) = 230/0.9376 = 245 Ω; referred HV: 24500 Ω
```

**Engineering check:** No-load phase angle: `cos^-1(80/(230×1)) = 69.6°`. ✓

**Common trap:** OC test on LV with HV open (never OC from HV at rated volts on a step-up misuse). (See also the Common Errors Clinic, Section 8.8.)

**Worked Example 8.4 — short-circuit test (HV side).**

**Problem:** 5 kVA, 2300/230 V unit of Worked Example 8.3. Short the LV side. Raise HV voltage until rated HV current flows. Readings at rated current: `V_sc = 115 V`, `P_sc = 120 W`. Find the equivalent resistance and reactance from the short-circuit test, and the full-load copper loss.

```
SC test: LV shorted, HV raised only to 115 V for rated current
wattmeter reads full-load copper loss; Zeq from V/I at this reduced
voltage
```

Plan: at rated current, Psc/I<sup>2</sup> = Req; Xeq by quadrature subtraction.


**Solution:**

1. Rated current: `5000/2300 = 2.1739 A`.

2. Readings: `V_sc = 115 V`, `P_sc = 120 W`.

3. Equivalent impedance: `Z_eq = 115/2.1739 = 52.90 Ω`.

4. Equivalent resistance: `R_eq = P_sc/I_sc^2 = 120/2.1739^2 = 25.392 Ω`.

5. Leakage reactance: `X_eq = √(52.9^2 - 25.392^2) = 46.4 Ω`.

6. Per-unit on rating (rated current and rated voltage both enter): `Z% = I_rated·Z_eq/V_rated × 100 = V_sc/V_rated × 100 = 115/2300 × 100 = 5.00%`; `R% = P_sc/S_rated × 100 = 120/5000 × 100 = 2.40%`; `X% = √(Z%^2 − R%^2) = √(25 − 5.76) = 4.3863%`.

**Engineering check:** `P_sc` at rated current is full-load copper loss: 120 W. ✓



**Exact T vs cantilever approximation (checked on the 5 kVA running unit).** Moving the shunt branch (`Rc ∥ Xm`) to the supply terminals (cantilever model) drops the voltage drop across `R1 + jX1` acting on the magnetising current — a second-order error. On the Section 8.3/8.4 unit at full load, 0.8 pf lagging: exact T-circuit supply current `|I| = 2.160 A`; cantilever model gives `2.165 A` — a difference of **0.22%**, far below nameplate tolerance. Use the cantilever for hand work; use the exact T when magnetising current is a large fraction of load current (small units, overload). *Remark on ratios:* the T-equivalent derived from coupled coils uses the physical turns ratio `a = N1/N2`, which guarantees both leakage inductances positive. An arbitrary mathematical referral ratio (e.g. matching rated voltages of dissimilar units) can split total leakage so one side goes negative — algebraically equivalent at the terminals, non-physical inside. Negative leakage in a model is a referral choice, not a discovery.

**Common trap:** SC voltage is a few percent of rated — applying rated volts on short circuit destroys the unit. (See also the Common Errors Clinic, Section 8.8.)

## 8.5 Voltage regulation

Regulation compares no-load and full-load secondary voltage at fixed primary voltage:

```
% regulation = (V2_no-load - V2_full-load)/V2_full-load × 100
```

Approximate formula at load power factor `cos φ`:

```
%Reg ≈ R% cos φ ± X% sin φ      (+ lagging, − leading)
```

**Worked Example 8.5 — regulation at 0.8 pf.**

**Problem:** Unit of Examples 8.3–8.4 at full load, pf 0.8 lagging. Find R%, X% and the full-load regulation %Reg at pf 0.8 lagging.

```
percent impedances R%=2.4, X%=4.39 (from Ex 8.4) at pf 0.8 lagging
regulation ≈ R%cosφ + X%sinφ (linearised), then exact phasor check (Ex
8.10)
```

Plan: linearised formula first; know its error domain.


**Solution:**

1. `%Reg ≈ R%·cosφ + X%·sinφ = 2.40 × 0.8 + 4.3863 × 0.6 = 4.5518%` (lagging: plus sign).

2. Secondary voltage falls about 4.55 percent from no-load to full load.

**Engineering check:** Leading loads can give negative regulation (voltage rise). ✓

### Core Derivation — approximate voltage regulation %Reg ≈ R%cosφ ± X%sinφ

Regulation is the no-load-to-full-load voltage rise. The approximate formula drops only second-order terms, and the derivation shows exactly which terms and why the sign flips for leading loads.

1. Refer everything to one side. Let V2<sub>0</sub> be the no-load secondary voltage (fixed by the applied primary voltage) and let the load draw I2 at power factor cosφ.

2. On load, the internal drops subtract phasorially: `V2 = V2_0 − I2·(R2 + jX2)` for lagging current, so the magnitude falls by approximately the in-phase component of the drops.

3. Resolving the drop along the voltage axis: `V2_0 − V2 ≈ I2·R2·cosφ + I2·X2·sinφ` for lagging power factor. For leading power factor the reactive term changes sign: `I2·R2·cosφ − I2·X2·sinφ`.

4. Divide by the full-load secondary voltage `V2` and multiply by 100, defining `R% = I_rated·R2/V2,rated × 100` and `X% = I_rated·X2/V2,rated × 100` on the rated (full-load) base of Section 8.5: `%Reg ≈ R%·cosφ ± X%·sinφ`, plus for lagging, minus for leading. The rated base is the full-load voltage by definition — it is not the no-load voltage `V2_0`, which is higher by roughly the regulation itself. Replacing `V2_0` by `V2` in the denominator of step 3 changes the result only at second order (the same order already discarded), so the full-load base costs nothing and matches the definition used throughout this chapter.

The ± sign carries the physics. The approximation neglects the quadrature drop's second-order effect on magnitude. Exact form, whenever percent impedance is large: with full-load secondary phasor `V2` as reference and load current `I2 = I_rated(cosφ − j·sinφ)` lagging (`cosφ + j·sinφ` leading), the no-load voltage is `V20 = V2 + I2(R2 + jX2)` and `%Reg_exact = (|V20|/|V2| − 1) × 100`. Worked Example 8.10 carries the exact-versus-approximate comparison at 10 percent impedance, where the approximation error reaches half a percentage point on leading loads.

**Common trap:** linearised regulation at high X% drifts from exact phasor regulation. (See also the Common Errors Clinic, Section 8.8.)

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

**Problem:** Unit of Examples 8.3–8.5. Losses: core 80 W, full-load copper 120 W. Find the full-load efficiency at pf 0.8.

```
core loss 80 W (constant) + copper loss 120 W at full load
output 5000×0.8 = 4000 W; η = Pout/(Pout + losses)
```

Plan: efficiency from loss split at the stated load.


**Solution:**

1. Full load at pf 0.8: output 4000 W.

```
η = 4000/(4000 + 80 + 120) = 95.2%
```

2. Maximum-efficiency load fraction: `x = √(80/120) = 0.8165`.

3. At that load (pf 0.8): output `0.8165 × 4000 = 3270 W`.

```
Losses: 80 + 0.8165² × 120 = 160 W
```

```
η_max = 3270/(3270 + 160) = 95.3%
```

4. Distribution transformers are designed for peak near half load.

**Engineering check:** They stay energised all day but load heavily only briefly. ✓

**Common trap:** copper loss scales as x<sup>2</sup>, core loss constant — max-efficiency load is √(Pc/Pcu,FL). (See also the Common Errors Clinic, Section 8.8.)

![Figure 8.2: Transformer T-equivalent and cantilever equivalent circuits](../../06_BOOK_ASSETS/figures/fig32_transformer_equivalents.png)


## 8.7 Autotransformer and three-phase units

An autotransformer shares one winding between input and output. Only the differing turns transform power magnetically. Winding VA rating is `S × (1 - V_lower/V_higher)`. Copper saving is large for ratios near unity. Isolation is lost: primary and secondary share a conductor. Short-circuit currents rise. Protection must respect that.

**Worked Example 8.7 — autotransformer saving.**

**Problem:** A 2500 VA, 2300/2000 V autotransformer winding. Find the VA handled magnetically (the transformed VA).

```
autotransformer 2500 VA, 2300/2000 V: common winding section
transformed VA = VL·(VH−VL)/VH fraction of throughput VA
```

Plan: only the voltage-difference VA is magnetically handled.


**Solution:**

1. A 2500 VA, 2300/2000 V autotransformer winding handles: `2500 × (1 - 2000/2300) = 326 VA` magnetically.

2. The remaining power transfers conductively.

**Engineering check:** Same throughput, far less winding copper. ✓

Three single-phase units, or one three-phase core with three wound limbs (one HV/LV winding pair per limb), form three-phase transformers.
*star-star, star-delta, delta-delta* choice sets phase shift and neutral access.
Chapter 6 relations apply per phase. Rating is `√3 V_L I_L` exactly as for loads.

**Common trap:** autotransformer VA handled magnetically is only the transformed fraction. (See also the Common Errors Clinic, Section 8.8.)

**Worked Example 8.8 — three-phase Y–Δ transformer currents.**

**Problem:** A three-phase transformer has a delta HV winding (400 V line) and a star LV winding (230 V line). The LV star delivers 20 A line current. Find the per-phase turns ratio, the HV phase current, and the HV line current; verify power balance.

```
delta HV (400 V line) -> star LV (230 V line), LV line current 20 A
per-phase ratio from phase voltages; delta phase current = line/√3
```

Plan: convert to per-phase first — ratios live on phases, currents on lines.


**Solution:**

1. Per-phase voltages: HV delta phase voltage equals line voltage, `400 V`. LV star phase voltage `230/√3 = 133 V`.

2. Per-phase turns ratio: `a = 400/133 = 3.0123`.

3. LV star: phase current equals line current, `20 A`. Referred HV phase current: `20/3.0123 = 6.6395 A`.

4. HV delta: line current is √3 times phase current: `√3 × 6.6395 = 11.5 A`.

5. Power audit: HV side `√3 × 400 × 11.5 = 7967.4 W`; LV side `√3 × 230 × 20 = 7967.4 W`. Equal, as an ideal transformer demands.

**Engineering check:** The √3 from the delta line/phase relation and the √3 inside the star ratio conspire to make the line ratio exactly `400:230` while phase quantities differ — always convert to per-phase before applying turns ratios. ✓



### 8.7.1 All-day efficiency

Distribution transformers stay energised 24 hours. Core loss runs all day. Copper loss follows load — as `x(t)^2`, not as the square of the average load. Example unit (Examples 8.3–8.6): core 80 W always; copper 120 W at full load (`x = 1`); full-load output 4000 W at pf 0.8. Take a stated 24-hour schedule: 8 h at `x = 0.8`, 8 h at `x = 0.4`, 8 h at no load. Mean load fraction: `x̄ = (0.8 + 0.4 + 0)/3 = 0.40`. Mean squared load fraction: `⟨x^2⟩ = (0.64 + 0.16 + 0)/3 = 0.2667`. The two differ — by Jensen's inequality `⟨x^2⟩ ≥ ⟨x⟩^2` always, with equality only for a perfectly flat load.

Energy audit over 24 h: output `0.40 × 4000 W × 24 h = 38.4 kWh`; core `80 × 24 = 1.92 kWh`; copper `120 × ⟨x^2⟩ × 24 = 0.768 kWh` (equivalently `120 × (0.64×8 + 0.16×8) Wh`). All-day efficiency: `38.4/(38.4 + 1.92 + 0.768) = 93.46%`. (Short-cutting copper loss as `120 × x̄^2 = 19.2 W` would understate it here by a third — and by a factor of two on a 12 h-at-80-percent/12 h-off schedule: `⟨x^2⟩ = 0.32` against `x̄^2 = 0.16`, average copper 38.4 W against 19.2 W at the same mean load.) Designers therefore bias peak efficiency toward light load for distribution duty. Power transformers peak near full load instead. Duty decides design — integrated as `∫x(t)^2dt`, never as `(∫x dt)^2`.

### 8.7.2 Pioneer spotlight: Gibbs and Stanley

John Dixon Gibbs — not his Yale namesake Josiah Willard Gibbs, the thermodynamics physicist — with Lucien Gaulard built the first practical transformer distribution system, shown at Turin in 1884. William Stanley, working for Westinghouse, turned that demonstration into efficient manufacturable units and the first commercial AC distribution networks. Together they made Chapter 8 testable technology within a decade. OC and SC tests in Appendix B are that programme reduced to bench practice.

### 8.7.3 Percent impedance as voltage

Percent impedance restated as voltage: the short-circuit test voltage (40 V on 400 V base) IS the percent impedance readout (Section 8.7.7). Regulation estimates (Section 8.7.8; Example 8.8: 9.1962 percent lagging) and fault division (Section 8.7.13) both consume this single number. Utilities specify %Z in procurement because it prices protection, regulation and stability in one datum. BEE scope: fluent conversion between the three statements (ohms, volts at test, percent).

Percent impedance is simultaneously a regulation figure and a fault-current divider: prospective short-circuit current ≈ rated current ÷ (%Z/100). An 8-percent-impedance unit passes about 12.5 times rated current into a bolted LV fault. Utility transformers specify low %Z for regulation; industrial units may specify higher %Z to limit fault duty on switchgear. Impedance is therefore an economic safety valve printed on the nameplate. Inrush (Section 8.7.5) and through-fault mechanical forces (Section 7.6.13) complete the short-circuit story. Regulation and fault division pair naturally in single questions. Answer both from %Z without re-deriving.







### 8.7.4 Parallel operation conditions `[Advanced Extension]`

Transformers in parallel must share load stably. Requirements: same voltage ratio, same polarity marks, similar percent impedance, same phase group (three-phase). Ratio mismatch circulates current even at no load. Impedance mismatch unbalances sharing. Polarity errors short the secondaries. Appendix B polarity experiment (L17) exists for this reason.


### 8.7.5 Magnetising inrush awareness `[Advanced Extension]`

Energising a transformer can saturate the core transiently. Magnetising inrush peaks many times rated current for cycles. Protection must ride through inrush without tripping on genuine faults. Harmonic restraint in relays distinguishes the two. BEE scope needs awareness, not relay settings.

**Flux-doubling derivation (why inrush happens).** Switch the primary onto `v(t) = V_m·sin(ωt)` at `t = 0`. Faraday: `N1·dΦ/dt = V_m·sin(ωt)`. Integrate:

```
Φ(t) = Φ_rem + (V_m/(N1·ω))·(1 − cos ωt) = Φ_rem + Φ_m·(1 − cos ωt)
```

At `ωt = π` (half a cycle later): `Φ = Φ_rem + 2Φ_m` — up to **twice rated peak flux**, deep past the saturation knee. Inductance collapses there, so magnetising current spikes to **6–10× rated current**, decaying over cycles as losses damp the offset (`Φ_rem` is remanent flux left from previous energisation; worst case it aids the doubling).

Contrast switching at voltage peak (`v = V_m·cos(ωt)`): `Φ(t) = Φ_rem + Φ_m·sin(ωt)` — peak flux `Φ_rem + Φ_m`, no doubling. **Common trap:** inrush is a flux-offset problem, not a load problem — it occurs at no load too, and its first peak arrives half a cycle after energisation, before any relay can mistake it for a fault discriminatorily without harmonic restraint.


### 8.7.6 Concept check

**Q1.** Core loss depends mainly on? **Answer:** Voltage (flux), present whenever energised.
**Q2.** Copper loss depends on? **Answer:** Current squared.
**Q3.** Regulation sign for leading load? **Answer:** Can be negative (rise).
**Q4.** Ideal transformer magnetising current? **Answer:** Zero (infinite permeability idealisation).

### 8.7.7 OC and SC tests with numbers

**Worked Example 8.9 — separations from nameplate tests (compact drill).**

**Problem:** 4000 VA, 400/400 V. OC at 400 V: `I0 = 1.50 A`, `P0 = 120 W`. SC at 10 A: `Vsc = 40 V`, `Psc = 200 W`. Find R% and X%.

```
4000 VA 400/400 V unit: OC (400 V, 1.5 A, 120 W) + SC (10 A, 40 V, 200
W)
same vector splits as Ex 8.3/8.4 -> R%, X%
```

Plan: two tests, two splits: shunt branch from OC, series from SC.


**Answer:** `Rc = 1330 Ω`; vector split `Iw = 0.3 A`, `Im = 1.4697 A` → `Xm = 272.17 Ω` (crude V/I0 understates 2%). SC: `Zeq = 4 Ω`, `Req = 2 Ω`, `Xeq = 3.4641 Ω` → `%Z = 10`, `R% = 5`, `X% = 8.6603`.

**Engineering check:** Quote the vector-subtraction Xm, not V/I0.
### 8.7.8 Regulation from percent values

Approximate regulation at load fraction x, pf cos φ: `regulation ≈ x·(R%·cosφ ± X%·sinφ) %` with lagging positive.

**Common trap:** mixing OC (shunt) and SC (series) splits — Req from SC watts, Rc from OC watts. (See also the Common Errors Clinic, Section 8.8.)

**Worked Example 8.10 — regulation from percent values.**

**Problem:** Full load, pf 0.8 lagging, R% = 5, X% = 8.6603. Find the full-load voltage regulation at pf 0.8 lagging.

```
R%=5, X%=8.66 at pf 0.8 lagging, full load
linearised %Reg vs exact phasor regulation compared (Ex 8.5 check)
```

Plan: linearise, then verify exactly — watch the gap at high %Z.


**Solution:**

1. Full load, pf 0.8 lagging, R% = 5, X% = 8.6603: `regulation ≈ 5×0.8 + 8.6603×0.6 = 4 + 5.1962 = 9.1962%`.

2. Terminal voltage falls about 9.2 percent from no-load to full-load at that pf.

3. Leading pf 0.8: `4 − 5.1962 = −1.1962%` (voltage rises).

4. Exact phasor methods refine these approximations slightly.

5. Regulation worsens with load angle because reactance drop adds in quadrature components.

6. Low-impedance transformers regulate better but pass harsher fault currents.

7. Exact phasor check (this unit: R% = 5, X% = 8.6603, i.e. 10 percent impedance). Lagging: `Δ = (0.05 + j0.086603)(0.8 − j0.6) = 0.091962 + j0.039282 pu`, `|V20| = 1.09 pu`, exact regulation 9.2668 percent against 9.1962 percent approximate. Leading: `Δ = (0.05 + j0.086603)(0.8 + j0.6) = −0.011962 + j0.099282 pu`, `|V20| = 0.993 pu`, exact regulation −0.6986 percent against −1.1962 percent approximate — the linear formula overstates the voltage rise by half a percentage point at 10 percent impedance. At the 5 percent impedance of Examples 8.3–8.5 the error stays under about 0.12 percentage points and the approximation is safe.

**Engineering check:** That trade-off is a design choice printed on every nameplate as %Z. ✓

![Figure 8.3: Transformer phasor diagram at lagging power factor](../../06_BOOK_ASSETS/figures/fig33_transformer_phasor.png)


### 8.7.9 Efficiency curve points

Losses: core 120 W constant; copper 200 W at full load (Worked Examples 8.20-8.8 basis, rescaled here for one consistent unit). Let x = fraction of full load, pf = 0.8, full-load output = 4000 VA × 0.8 = 3200 W.
- x = 0.25: copper `0.0625×200 = 12.5 W`; output 800 W; η = `800/932.5 = 85.79%`.
- x = 0.50: copper 50 W; output 1600 W; η = `1600/1770 = 90.3955%`.
- Maximum-efficiency load: `xmax = √(120/200) = 0.7746` (77.46 percent of full load).
At xmax losses are equal (120 W each side near enough): output `0.7746×3200 = 2478.7 W`; η = `2478.7/(2478.7+240) = 91.17%`. Distribution transformers peak near 50 percent load (all-day duty, Section 8.7.1). Generator step-up units peak near full load. Duty profile, not elegance, sets the design point.


### 8.7.10 Three-phase connections and vector groups

Three-phase units connect windings star, delta, or zigzag per side. Group numbers encode phase displacement between HV and LV line voltages. Parallel operation demands identical groups (Section 8.7.4). Star-star needs five-limb cores for an iron zero-sequence flux path; three-limbed units close zero-sequence flux only through air, tank and oil (high reluctance, stray heating — see the Chapter 7 core-loss discussion). Delta windings trap triplen harmonics in the mesh. Earthing transformers deliberately create neutral points for protection.
**Vector groups and the clock convention.** The group number is the clock-face position of the LV line-voltage phasor when the HV line-voltage phasor is drawn at 12 o'clock; each hour is 30°. `11` therefore means LV leads HV by `12 − 11 = 1 hour = +30°`; `1` means lag by 30°. Where does the 30° come from? Line voltage is a *difference* of phase voltages:

```
star HV:   V_RY = V_R − V_Y = √3·Vph∠+30° (Section 6.1: line leads phase
by 30°)
delta LV:  LV line voltage = LV phase voltage directly (no √3∠30°
rotation)
→ Δ–Y (Dyn) shifts line voltages by −30° class; Y–Δ (Yd) shifts by +30°
class.
Yy0 / Yy12: both sides star — no line/phase conversion difference, 0°
shift (Yy0).
```

`Dyn11` = HV delta, LV star WITH neutral brought out, LV leading HV by 30° (11 o'clock). `Yy0` = both star, neutral-to-neutral (0°). `Yd1` = HV star, LV delta, lagging 30° (1 o'clock). **Why groups must match in parallel:** connect two units whose LV phasors differ by 30° and the mismatch voltage is `2·V·sin(15°) ≈ 0.52·V` driving a circulating current through only leakage impedances (a few percent) — a dead short by transformer standards, tripping or burning the bank before any load flows. Identical group *number* (same displacement, including 0 vs 12) is mandatory.


### 8.7.11 Cooling classes and insulation life

Insulation life halves roughly every 8-10°C of extra hotspot temperature. ONAN (oil natural, air natural) suits distribution ratings. ONAF adds fans. OFAF forces oil circulation for large power units. Rating plates state kVA at a declared temperature rise over ambient. Overloading beyond plate kVA spends insulation life, not just efficiency. Buchholz relays gas-protect oil units against internal faults. Silica-gel breathers keep moisture out of conservator air. BEE awareness suffices: cooling codes, life-temperature law, protection names.

Nameplate kVA assumes declared ambient and cooling class. Cyclic overloads within thermal time constants are permissible where standards allow; sustained overload spends insulation life by the halving law (8–10°C per halving). Emergency ratings exist for restoration duty with defined life expenditure. Transformers loafing below rating age gracefully. Cool is kind to insulation. Monitoring (winding temperature indicators, dissolved gas) converts ratings from paper to supervised practice. BEE scope: nameplate literacy plus the life-temperature law.


### 8.7.12 Tap changers

Transformers slightly misset ratio leave bus voltages high or low across load cycles. Off-circuit tap changers adjust ratio in ±2.5 percent steps with the unit de-energised. On-load tap changers (OLTC) switch taps under load via diverter switches and reactors, regulating voltage continuously. OLTC maintenance is specialised: contact wear, oil carbonisation and diverter timing all need care.

Distribution-level voltage complaints often trace to a stuck tap position rather than a fault. Regulation curves (Section 8.7.8) quantify why taps compensate inherent load droop. BEE scope: purpose, step size order, maintenance caution. Electromechanical design belongs elsewhere. Smart regulators increasingly automate OLTC under SCADA supervision.



### 8.7.13 Single-phase rating currents

**Worked Example 8.11 — fifty kilovolt-amperes, one phase (compact drill).**

**Problem:** 50 kVA, 400/230 V single-phase, 6% impedance. Full-load currents and prospective short-circuit current.

```
50 kVA 400/230 V single-phase, 6% impedance
full-load currents both sides; fault current = FL/|Zpu|
```

Plan: %Z converts directly to fault-current multiple.


**Answer:** `I1 = 125 A`, `I2 = 217 A`; prospective SC `217/0.06 = 3620 A`. Ratio check `217/125 = 400/230` ✓.

**Engineering check:** State phase count before quoting any rating current.

**Common trap:** fault current = rated current / pu impedance (5% → 20×). (See also the Common Errors Clinic, Section 8.8.)

**Worked Example 8.12 — eight percent impedance unit (compact drill).**

**Problem:** 100 kVA, 144 A LV full-load at 400 V, 8% transformer impedance plus 2% source impedance (common base). Prospective fault current and bracing relief.

```
100 kVA unit: 8% transformer + 2% source impedance (common base)
prospective fault = rated/|Ztotal|; bracing relief vs 8% alone
```

Plan: impedances add on a common base before inverting.


**Answer:** Total 10% → `1440 A` (1800 A transformer alone). Force `∝ I^2`: relief `1 − (1440/1800)^2 = 36.0%`.

**Engineering check:** Quote the impedance basis with every fault figure.

**Common trap:** percent impedances add only on a common VA base. (See also the Common Errors Clinic, Section 8.8.)

## 8.8 Common errors clinic

- **OC test at rated current.** Wrong. OC is rated voltage; SC is rated current.
- **Referring impedances without `a^2`.** HV referral multiplies ohms by `a^2`.
- **Efficiency with VA instead of W.** Output must be watts (VA × pf).
- **Maximum efficiency at full load always.** Only when losses happen to match there.
- **Autotransformer isolation assumed.** Shared winding means no isolation.


## 8.9 Chapter summary

- `E = 4.44 f Φ_m N`. Ratio `E1/E2 = N1/N2`.
- OC test gives `R_c, X_m` (HV referral ×a<sup>2</sup>). SC test gives `R_eq, X_eq`.
- Regulation ≈ `R% cos φ ± X% sin φ`.
- `η = P_out/(P_out + P_core + x^2P_cu,FL)`. Maximum when `x^2P_cu,FL = P_core`.

## 8.10 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P8.1** Find induced emf for `f = 60 Hz`, `Φ_m = 8 mWb`, `N = 300`. `[A]`
- **P8.2** Find turns ratio for 11000/110 V. `[A]`
- **P8.3** Full-load copper loss is 120 W. Find copper loss at half load. `[A]`
- **P8.4** Why is the magnetising branch determined by an open-circuit test rather than a short-circuit test? `[A]`
- **P8.5** A transformer has core loss 800 W and full-load copper loss 3200 W. At what load fraction is efficiency maximum? Find ηmax at unity pf when full-load output is 50 kW. `[A]`

**Section B — standard.**
- **P8.6** A step-down unit (ratio 100) draws 2 A at 11000 V. Find secondary current. `[B]`
### Tier B — Standard university mastery `[B]`

- **P8.7** An OC test reads 230 V and 115 W. Find core-loss resistance. `[B]`
- **P8.8** An SC test on a 5 kVA, 2300 V unit dissipates 150 W at rated current. Find `R_eq` referred to HV. `[B]`
- **P8.9** Output is 4500 W (5 kVA at pf 0.9). Core loss 90 W, full-load copper loss 110 W. Find full-load efficiency. `[B]`
- **P8.10** Primary has 1000 turns at 2300 V. Secondary has 100 turns. Find secondary voltage (ideal). `[B]`
- **P8.11** Two 230 V secondary transformers, `%Z = 5%`, are paralleled with a 0.5% voltage-ratio mismatch. Estimate the circulating current as a percentage of rated. `[B]`
- **P8.12** Open-circuit test: 230 V applied to LV, no-load current 1 A at 0.2 pf. Find Rc and Xm. `[B]`
- **P8.13** Short-circuit test: rated 5 A needs only 20 V applied (400 V rated); input 80 W. Find Zeq, Req, Xeq and %Z. `[B]`

**Section C — extension.**
- **P8.14** For P8.9 losses, find load fraction for maximum efficiency. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P8.15** For P8.9 at pf 0.9, find maximum efficiency. `[C]`
- **P8.16** A transformer has `R% = 2.40%` and `X% = 4.3863%`. Find the approximate full-load voltage regulation at 0.8 lagging and at 0.8 leading power factor. `[C]`
- **P8.17** Find autotransformer winding VA for a 5000 VA, 230/200 V unit. `[C]`
- **P8.18** Derive that regulation is maximum (largest voltage drop) when `tanφ = X%/R%` (lagging pf), and explain why a low-`R%` transformer shows maximum voltage drop at lagging pf but negative regulation (voltage rise) at leading pf. `[C]`
- **P8.19** Design: choose primary turns for a 2300/230 V, 50 Hz transformer with Φmax = 0.004 Wb. `[C]`

- **P8.20** Transformer `R% = 4`, `X% = 11` at pf 0.8. Compute regulation lagging and leading by the linear formula and exactly by phasors; state which pf exposes the approximation. `[C]`
- **P8.21** All-day duty: core 100 W, full-load copper 300 W, full-load output 8000 W at pf 0.8. Schedule: 6 h at x = 1.0, 10 h at x = 0.5, 8 h at x = 0.1. Compute all-day efficiency by energy integration, and the naive `⟨x⟩^2` copper error. `[C]`
Answers to all problems are in Appendix C.

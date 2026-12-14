# Chapter 7 — Magnetic Circuits and Coupled Inductance

Mmf, reluctance, leakage/fringing, core losses, series magnetic circuits. — B-H curve, air-gap dominance, inductance from geometry. `[Advanced Extension]` — coupled coils, coefficient of coupling, dot convention.

### Why This Matters

Maxwell's equations inside a transformer core are three-dimensional and nonlinear, yet engineers design machines every day with a one-dimensional cartoon: flux follows magnetomotive force through reluctances, exactly like current through resistances. The cartoon works because high-permeability laminated steel confines flux to predictable paths, until an air gap, which dominates the MMF however small, or the knee of the B-H curve, where permeability collapses and inductance stops being a constant. This chapter builds the reluctance model, then marks its breaking points precisely: gaps, saturation, and hysteresis loss.

## 7.0 The magnetic circuit analogy

Electric circuits push charge through resistance. Magnetic circuits are the networks of electromagnetism, built on the prerequisite Kirchhoff laws of the opening chapters.
Magnetic circuits push flux through reluctance.
Coils supply magnetomotive force (mmf) `F = Ni`.
Cores give flux an easy path.
Air gaps give flux a hard path.
The analogy is powerful and limited.
Flux does not "flow" and get consumed like current.
Energy storage and saturation have no simple resistive twin.
Use the analogy for steady flux division.
Leave it behind for saturation and dynamics.

## 7.1 Flux, flux density and field intensity

Four quantities describe every magnetic problem.

| Quantity | Symbol | Unit | Meaning |
|---|---|---|---|
| flux | Φ | weber (Wb) | total field lines |
| flux density | B = Φ/A | tesla (T) | flux per unit area |
| mmf | F = Ni | ampere-turns (A-t) | driving effort |
| field intensity | H = F/l | A/m | mmf per unit length |

Material law links `B` and `H`:

```
B = μ H        μ = μ0 μr        μ0 = 4π × 10^-7 H/m
```

`μr` is relative permeability.
Iron alloys reach `μr` of thousands when unsaturated.
Air has `μr = 1` always.
That contrast explains gap dominance in Section 7.3.

## 7.2 Reluctance and magnetic Ohm's law

For a uniform path of length `l` and area `A`:

```
R_m = l/(μ A)        F = Φ R_m        permeance P_m = 1/R_m
```

Series paths add reluctances.
Parallel paths add permeances.
Exactly like resistances and conductances.
Leakage flux takes unintended parallel paths.
Fringing spreads flux at gaps and enlarges effective area.
Both effects are corrections, estimated after the ideal calculation.
Chapter 8 transformers minimise leakage by coupling windings on one core.

**Worked Example 7.1 — reluctance first steps.**

**Problem:** Core: `l = 0.4 m`, `μr = 1000`, `A = 1.0×10^-3 m²`, `N = 200`, `i = 2 A`. Find the reluctance, the mmf, H and B.

**Solution:**

1. `F = 400 A-t`.

2. `R_m = 0.4/(4π×10^-7 × 1000 × 10^-3) = 318309.8862 A-t/Wb`.

3. `Without a gap, Φ = 400/318309.8862 = 1.2566×10^-3 Wb`.

**Engineering check:** `B = 1.2566 T`, as found in Chapter 1. ✓

### 7.2.1 Reluctance grounded in field laws

Ampere's law `∮H·dl = Ni` (total enclosed current) applied around a closed core path of mean length `l` gives `H·l = Ni`, so `H = Ni/l`. Flux linkage stays in closed loops because Gauss's law for magnetism `∮B·dA = 0` forbids magnetic charge: flux leaving one face of a volume enters another, which is why a core guides flux around a closed path like a current in a wire loop. With `B = μH` uniform over cross-section `A`, total flux `Φ = B·A = μ·A·Ni/l`, and reluctance `ℛ = Ni/Φ = l/(μA)` is Ampere's law rearranged — an exact consequence for the uniform-path idealisation, not an analogy borrowed from Ohm's law. The analogy `F = Φℛ` ↔ `V = IR` then holds structurally, with leakage and fringing as the corrections (Section 7.7 deep dives).

## 7.3 The air-gap lesson

Cut a 1 mm gap into the Worked Example 7.1 core. Flux must cross air.
Gap reluctance: `R_gap = 0.001/(4π×10^-7 × 10^-3) = 795774.7155 A-t/Wb`.
Total reluctance: `318309.8862 + 795774.7155 = 1114084.6016 A-t/Wb`.
New flux: `Φ = 400/1114084.6016 = 3.5908×10^-4 Wb`.
New density: `B = 0.3590 T`.
Gap share of reluctance: `795774.7155/1114084.6016 = 71.4286%`.
One millimetre of air outweighs 400 mm of iron.
Field intensity in the gap: `B/μ0 = 285714.2857 A/m`.
In the iron: `B/(μ0 μr) = 285.7143 A/m`.
Same `B`, thousandfold different `H`.
Design moral: whoever controls the gap controls the flux.

**Worked Example 7.2 — gap mmf share.**

**Problem:** Core carries `B = 0.359 T` with iron path 0.4 m at `μr = 1000` and a 1 mm air gap. Find the mmf share of the gap and of the iron.

**Solution:**

1. Gap mmf: `B × l_gap/μ0 = 0.359 × 0.001/(4π×10^-7) = 285.7143 A-t`.

2. Iron mmf: `0.359 × 0.4/(4π×10^-7 × 1000) = 114.2857 A-t`.

3. Sum: `400 A-t`, the applied mmf.

**Engineering check:** Gap takes 71 percent with 0.25 percent of the path length. ✓
## 7.4 The B-H curve and saturation

`B` rises steeply with `H` at first.
Then domains align and incremental permeability collapses.
The curve bends into a knee, then flattens.
Beyond about 1.5 to 2 T in lamination steel, extra mmf buys almost no flux.
That flattening is saturation.
Transformers overfluxed into saturation draw huge magnetising current.
Chapter 8 quantifies the consequence.
Hysteresis is the lag of `B` behind `H` around a cycle.
Its loop area is energy lost per cycle per unit volume.
Eddy currents add conduction loss in the core body.
Laminating the core into insulated sheets thins eddy paths.
Both loss mechanisms return in transformer efficiency.

**Worked Example 7.18 — B-H load-line operating point.**

**Problem:** Core: mean iron path `le = 0.4 m`, air gap `lg = 0.5 mm`, cross-section `A = 4×10⁻⁴ m²`, coil `N = 200` carrying `i = 5 A`. The B-H curve is bilinear: relative permeability 1000 up to B = 1.0 T, then incremental μr = 50 beyond the knee. Find the operating flux density and flux.

**Solution:**

1. Applied mmf: `F = N·i = 200 × 5 = 1000 A-t`. Load line: `F = H_iron·le + H_gap·lg` with `H_gap = B/μ0`.

2. At the knee (B = 1.0 T): iron `H = 1.0/(μ0×1000) = 795.77 A/m`, mmf share `795.77 × 0.4 = 318.31 A-t`; gap `H = 1.0/μ0 = 795774.7 A/m`, share `795774.7 × 0.0005 = 397.89 A-t`. Knee mmf total: `716.20 A-t < 1000` — operating point is past the knee (saturated segment).

3. Above the knee each extra tesla costs `(le/(μ0·50) + lg/μ0) = (6366.20 + 397.89) = 6764.09 A-t/T`. Excess mmf: `1000 − 716.20 = 283.80 A-t`, so `ΔB = 283.80/6764.09 = 0.04196 T`.

4. Operating point: `B = 1.0420 T`; flux `Φ = B·A = 1.0420 × 4×10⁻⁴ = 4.168×10⁻⁴ Wb (0.4168 mWb)`.

**Engineering check:** Linear extrapolation would have predicted B = 1.396 T; saturation absorbs the excess mmf at 13× the incremental cost, leaving B just past the knee. ✓

## 7.5 Inductance from geometry

Flux linkage of an `N`-turn coil is `λ = NΦ`.
Inductance is linkage per ampere: `L = λ/i = N²/R_m`.
Substituting reluctance gives the design formula:

```
L = N² μ A / l
```

**Worked Example 7.3 — solenoid inductance and stored energy.**

**Problem:** Coil: `N = 500`, `l = 0.25 m`, `A = 2.0×10^-3 m²`, `μr = 800`. Find the inductance of the coil.

**Solution:**

1. `L = 500² × (4π×10^-7 × 800) × (2.0×10^-3) / 0.25 = 2.0106 H`.

2. At `i = 1.5 A`, stored energy is `(1/2) L i² = 2.2619 J`.

3. At `i = 2 A` stored energy is `4.0212 J`.

4. Energy scales with current squared.

5. Double current, quadruple energy.

**Engineering check:** Saturation breaks the formula first: `μr` falls as `B` climbs. ✓

## 7.6 Coupled coils `[Advanced Extension]`

Two coils on one core share flux.
Current in coil 1 induces voltage in coil 2.
Mutual inductance `M` measures the coupling:

```
M = k √(L1 L2)        0 ≤ k ≤ 1
```

`k` is the coefficient of coupling.
`k = 1` means perfect coupling (ideal transformer, Chapter 8).
`k = 0` means no shared flux.
Dots mark terminals where voltages rise together.
Currents both entering dotted terminals aid flux.
One entering, one leaving: fluxes oppose.
Series-aiding inductance: `L1 + L2 + 2M`.
Series-opposing inductance: `L1 + L2 - 2M`.

**Worked Example 7.4 — aiding and opposing.**

**Problem:** `L1 = 0.1 H`, `L2 = 0.4 H`, `k = 0.8`. Find the mutual inductance and the aiding and opposing totals.

**Solution:**

1. `M = 0.8 × √(0.1 × 0.4) = 0.8 × 0.2 = 0.16 H`.

2. Aiding total: `0.1 + 0.4 + 2(0.16) = 0.82 H`.

3. Opposing total: `0.1 + 0.4 - 2(0.16) = 0.18 H`.

4. Dot errors flip the sign of `2M`.

5. That flip is the most common coupled-coil mistake.

**Engineering check:** Always state dot reference before writing equations. ✓

### 7.6.1 Coupled-inductor terminal equations

For two coils sharing flux, terminal voltages carry self and mutual terms (dots mark terminals where currents enter producing aiding flux):

`v1 = L1·di1/dt ± M·di2/dt`,   `v2 = ±M·di1/dt + L2·di2/dt`

plus signs when both currents enter dotted terminals (aiding), minus when one enters undotted. In sinusoidal steady state `d/dt → jω`, giving the mesh-ready impedance form used by every transformer model in Chapter 8.

**Worked Example 7.19 — two-mesh AC coupled coils.**

**Problem:** Source 100∠0° V drives primary coil (R1 = 5 Ω series, L1 = 0.1 H); secondary coil L2 = 0.05 H feeds a 10 Ω load; mutual inductance M = 0.02 H with dots aligned (aiding). At 50 Hz, with mesh currents i1 (primary, clockwise) and i2 (secondary, counterclockwise as drawn in the mesh equations), find both mesh currents and the load voltage magnitude.

**Solution:**

1. Reactances at 50 Hz: `jωL1 = j31.4159 Ω`, `jωM = j6.2832 Ω`, `jωL2 = j15.7079 Ω`.

2. Mesh equations (self + mutual terms, dots aiding): `(5 + j31.4159)·i1 + j6.2832·i2 = 100`; `j6.2832·i1 + (10 + j15.7079)·i2 = 0`.

3. Solving the pair: `i1 = 0.6705 − j3.2363 = 3.3051∠−78.2900° A`; `i2 = −0.7773 + j0.7997 = 1.1152∠134.1907° A` (secondary mesh direction; delivered load current magnitude 1.1152 A).

4. Load voltage magnitude: `|Vout| = 1.1152 × 10 = 11.1521 V`. Primary current lags the supply by 78.29° — most of the 3.3051 A is magnetising current through L1, not load current.

**Engineering check:** Secondary KVL audit: `j6.2832×i1 + (10 + j15.7079)×i2 = (20.336 + j4.213) + (−20.335 − j4.211) ≈ 0`. ✓

### 7.6.2 Magnetic co-energy, force and torque

Chapter 3 priced stored magnetic energy as `(1/2)Li²` for a linear inductor. The generalisation that powers every rotating machine in Chapters 9 to 11 is co-energy: `W'm(i, θ) = ∫λ di` at fixed rotor position θ, the area under the flux-linkage curve. For a linear inductor the integral evaluates to the familiar `(1/2)Li²` — but the value of the definition is its derivative. Electromechanical torque is `T = ∂W'm/∂θ` at constant current.

If inductance varies with rotor position, `W'm = (1/2)L(θ)i²` gives `T = (1/2)i²·dL/dθ`: torque appears wherever saliency makes inductance position-dependent, pulling the rotor toward minimum reluctance (maximum inductance at fixed current). Switched reluctance machines are this equation with segmented excitation; synchronous reluctance operation is the same derivative in sinusoidal dress. Even the classical machines sit inside the formula: with excitation holding flux linkage instead of current, the companion energy `W = ∫i dλ` differentiates to the same torque with the roles exchanged — DC and synchronous torque from moving conductors one way, reluctance torque from moving iron the other. One derivative rule, three machine families: that unification is why analytical-extension syllabi teach co-energy early.

**Worked Example 7.20 — solenoid pull force from co-energy.**

**Problem:** A plunger solenoid has position-dependent inductance `L(x) = 0.05 + 2x H` (x in metres, 0 ≤ x ≤ 0.05). The coil current is held at 3 A. Find the pull force and the co-energy stored at x = 20 mm.

**Solution:**

1. Co-energy at fixed current: `W'm = (1/2)·L(x)·i²`.

2. Force: `F = ∂W'm/∂x|i = (1/2)·i²·dL/dx = 0.5 × 9 × 2 = 9.0 N`, independent of x in this linear model — the pull is set by current and inductance gradient, not by remaining travel.

3. At x = 0.02 m: `W'm = 0.5 × (0.05 + 0.04) × 9 = 0.405 J`.

**Engineering check:** Force scales with `i²`: doubling current to 6 A quadruples pull to 36 N — the same square law as the moving-iron instrument (Chapter 12). ✓

## 7.7 Deep dives

### 7.7.1 Parallel magnetic paths worked

**Worked Example 7.5 — flux division.**

**Problem:** mmf 200 A-t drives two parallel core paths: `R1 = 100000`, `R2 = 300000 A-t/Wb`. Find the flux in each parallel path.

**Solution:**

1. Common mmf (parallel permeances): total permeance `1/R1 + 1/R2`.

2. Fluxes: `Φ1 = 200/100000 = 0.002 Wb` (2 mWb).

3. `Φ2 = 200/300000 = 0.0006667 Wb` (0.6667 mWb).

4. Lower reluctance takes triple flux.

**Engineering check:** Magnetic circuit laws mirror electric parallels exactly, with flux for current. ✓

### 7.7.2 Loss scaling rules

Eddy-current loss scales as `f² B_m² t²/ρ`, where `t` is lamination thickness.
Doubling frequency quadruples eddy loss at fixed flux density.
Halving lamination thickness quarters it.
That is why cores are laminated and why 400 Hz aircraft transformers are delicate.
Hysteresis loss scales roughly with frequency and `B_m^1.6` (Steinmetz form).
Both losses heat cores even at no load. Chapter 8 OC tests measure their sum.

### 7.7.3 Force between conductors (preview) `[Advanced Extension]`

Parallel conductors attract or repel by `F/L = μ0 I1 I2/(2πd)` per unit length.
Busbars during short circuits experience enormous forces.
Support insulators and bracing are sized for that transient.
Chapter 9 torque is the same physics wrapped around a shaft.

### 7.7.4 Pioneer spotlight: Faraday

Michael Faraday (1791–1867) found electromagnetic induction in 1831.
Moving a magnet through a coil produced fleeting current.
He quantified direction (Lenz formalised the sign) and built the first generators.
Every transformer, alternator and induction motor in this book is his experiment industrialised.
His field concept replaced action-at-a-distance wires with space-filling fields.

### 7.7.5 Common errors clinic

- **Using `μr` in saturation.** Permeability collapses past the knee.
- **Forgetting the gap.** 71 percent lesson, Section 7.3.
- **Dot errors in coupled coils.** Sign of `2M` flips. State dots first.
- **Confusing `B` and `H` units.** Tesla vs A/m. Check dimensions (Chapter 0).
- **Leakage ignored in transformers.** Real coupling `k<1` always.

### 7.7.6 Concept check

**Q1.** Gap reluctance formula? *Answer:* `l_gap/(μ0 A)`.
**Q2.** Inductance proportional to N how? *Answer:* `N²`.
**Q3.** Eddy loss frequency scaling? *Answer:* `f²`.
**Q4.** Perfect coupling means `k` equals? *Answer:* 1.

### Extended study: gapped-core inductance worked

**Worked Example 7.6 — air gap dominates.**

**Problem:** Coil `N = 200` turns on a core of area 5 cm² (5×10⁻⁴ m²) with a 1 mm air gap. Estimate inductance and flux density at 1 A (iron path neglected, μr huge).

**Solution:**

1. Gap reluctance:

```
ℛ_gap = g/(μ0A) = 10⁻³/(4π×10⁻⁷ × 5×10⁻⁴) = 1.5915×10⁶ A-t/Wb
```

2. Inductance: `L = N²/ℛ = 40000/1.5915×10⁶ = 0.0251 H` (25.1327 mH after rounding care).

3. Direct: `L = N²μ0A/g = 0.0251 H` (0.0251327 H).

```
At 1 A: flux Φ = LI/N = 0.0251327/200 = 1.2566×10⁻⁴ Wb
```

4. Flux density: `B = Φ/A = 0.2513 T`.

5. That B sits below saturation (≈1.5 T), so the linear estimate holds.

6. Gaps linearise cores, store energy in the gap, and tolerate DC bias.

**Engineering check:** Flyback converters park their energy exactly there. ✓
### Extended study: coupled coils in series `[Advanced Extension]`

**Worked Example 7.7 — aiding and opposing.**

**Problem:** Coils `L1 = 0.1 H`, `L2 = 0.4 H`, mutual `M = 0.15 H`. Find the coupling coefficient k.

**Solution:**

1. Coupling coefficient: `k = M/√(L1L2) = 0.15/√0.04 = 0.15/0.2 = 0.75`.

2. Series aiding (fluxes add): `L = L1 + L2 + 2M = 0.1 + 0.4 + 0.3 = 0.80 H`.

3. Series opposing (fluxes subtract): `L = L1 + L2 − 2M = 0.20 H`.

4. The `2M` term flips sign with dot orientation.

5. State dots on the diagram before writing any equation.

6. Perfect coupling (k = 1) gives `L_aiding = (√L1 + √L2)²`.

7. Real air/laminated cores run k between 0.5 and 0.99 depending on geometry.

**Engineering check:** Transformers (Chapter 8) push k toward 0.98+ by lamination and winding placement. ✓

### Extended study: energy in coupled coils `[Advanced Extension]`

Stored energy: `W = ½L1i1² + ½L2i2² ± Mi1i2`.
Sign follows flux aiding or opposing.
At k = 1 all flux links both coils; no leakage energy exists separately.
With k < 1, leakage flux stores energy uncoupled from the other coil.
Leakage behaves as series inductance in transformer equivalent circuits.
Short-circuit tests (Chapter 8) measure leakage directly.
Open-circuit tests measure magnetising (coupled) behaviour.
Two bench tests thus separate what one equation mixes. Elegant.

### Extended study: B-H loop quantities

Loop area (B vs H axes) equals hysteresis energy loss per cycle per unit volume.
Steep initial slope means high permeability: easy magnetisation.
Remanence `Br` is flux left at H = 0. Coercivity `Hc` is reverse field to demagnetise.
Soft magnets (transformers, motors): high μ, low Hc, narrow loops.
Permanent magnets occupy the opposite corner: high Br and Hc, square loops.
Ferrites trade saturation flux for high-frequency low loss.
Material choice is loop-shape choice.
Chapter 8 core-loss separation (hysteresis vs eddy) reads directly off such loops.

### Extended study: magnetic shielding and cores

High-μ enclosures shunt stray flux around sensitive circuits.
Shielding effectiveness improves with permeability and thickness.
Saturated shields fail silently: flux spills once μ collapses.
Mu-metal shields (μr ≈ 10⁵) protect magnetometers and audio stages.
Laminated cores interrupt eddy paths (Section 7.7.2 scaling).
Powder cores distribute microscopic gaps: stable inductance, soft saturation.
Each core technology answers a different line of the loss table.
Examinations ask: why laminated, why gapped, why ferrite at RF?
Answers: eddy suppression, linearity, frequency range — respectively.

### Extended study: force and torque preview with numbers `[Advanced Extension]`

Two parallel conductors 0.1 m apart carrying 100 A each attract with:
`F/L = μ0·I1·I2/(2πd) = (4π×10⁻⁷ × 10⁴)/(2π × 0.1) = 0.0200 N/m`.
At short-circuit currents of 10 kA the same spacing feels 200 N/m.
Busbar bracing is sized for that transient, not steady load.
Motor torque is conductor force integrated around the rotor.
Chapter 9 converts it into `T = Φ·Ia` proportionality.
Same physics, three costumes: busbar force, relay attraction, shaft torque.
Recognising the family resemblance accelerates every machines chapter.

### Extended study: saturation check worked

**Worked Example 7.8 — believing B-H, not wishes.**

**Problem:** Coil drives `NI = 400 A-t` around a core path of length `l = 0.4 m`. Find H and B, and state whether the core saturates.

**Solution:**

1. Field intensity: `H = NI/l = 400/0.4 = 1000 A/m`.

2. Assume (temporarily) `μr = 1000`. Then `B = μ0·μr·H = 4π×10⁻⁷ × 1000 × 1000 = 1.2566 T`.

3. That value sits near the knee for typical electrical steel. Now double the drive to 800 A-t. Linear theory predicts B = 2.5133 T, beyond saturation flux (≈1.8–2.0 T for silicon steel). Reality: B barely rises; permeability collapses; reluctance surges; inductance falls.

4. Any calculation landing above the material knee is therefore suspect and must be redone iteratively against the B-H curve. Gapped cores (Section 7.6 extended study) linearise this behaviour by letting the gap reluctance dominate, at the price of lower inductance per turn.

5. Transformers exploit the knee inversely: normal operation sits just below it for maximum flux per core kilogram, accepting magnetising-current harmonics as the cost.

6. Inductors for power electronics stay well below the knee for predictable energy storage.

**Engineering check:** The saturation check — compute B, compare with the material limit — belongs in every magnetic design, without exception. ✓

### Extended study: three-limb and five-limb cores

Three-phase transformer flux paths close through the limbs and yokes. In a three-limb core, zero-sequence fluxes have no iron return and must cross air and tank steel, heating extraneous parts. Five-limb cores add outer return limbs so every flux finds iron.
Shell-form and core-form constructions differ in how windings embrace iron. Core-form: windings around limbs, tank-friendly. Shell-form: iron around windings, mechanically rugged, harder to cool.
Toroidal cores offer low leakage and quiet operation at small-medium ratings, with winding cost as the penalty.
Each construction trades leakage, loss, cost and manufacturability differently.
BEE scope: name the families, state the zero-sequence path issue in one sentence.
Chapter 8 three-phase groups presumes this hardware sits behind the nameplate symbols.

### Extended study: inductance measurement methods

AC bridge methods measure L and its series resistance at a stated frequency. LCR meters excite the component at instrument-chosen levels; saturation state differs from power-level operation, so values transfer cautiously.
Voltmeter-ammeter method (source, series resistor, meter pair) measures |Z| and power, separating R from X via trigonometry.
Resonance method (Chapter 5) measures L precisely from a known capacitor and the resonant frequency: sensitivity follows Q.
DC incremental inductance (slope of flux-linkage curve) governs transient behaviour in saturating iron. Small-signal inductance near an operating point can differ wildly from large-signal averages.
Always state test frequency, voltage and bias with any quoted inductance.
Appendix B component-testing stations (L15) rehearse meter-based characterisation.

### Extended study: reluctance network drill

**Worked Example 7.9 — series drops share the mmf.**

**Problem:** Two core sections in series on one flux path: `ℛ1 = 200000`, `ℛ2 = 300000 A-t/Wb`. Total mmf 500 A-t. Find the total reluctance, the flux and the mmf drop across each section.

**Solution:**

1. Total reluctance: `500000 A-t/Wb`. Flux: `Φ = 500/500000 = 0.001 Wb` (1 mWb).

2. The larger reluctance consumes the larger drop at common flux — the exact dual of series resistors sharing voltage at common current.

3. Parallel sections (Section 7.7.1) share mmf and divide flux, dual to parallel resistors.

4. Leaky paths break the clean analogy: flux that jumps through air evades the intended route, modelled as a third parallel reluctance.

5. Fringing at gaps enlarges effective gap area slightly, lowering gap reluctance below the flush formula — a second-order correction BEE work notes but rarely computes.

6. Verify magnetic solutions by returning mmf drops to the source total, exactly as KVL audits electric circuits.

**Engineering check:** mmf drops: section 1 takes `Φ·ℛ1 = 200 A-t`, section 2 takes 300 A-t; sum is 500. ✓

### Extended study: permanent-magnet circuits

Magnet MMF source behaviour differs: operating point slides along the demagnetisation curve determined by permeance coefficient (load line slope set by external circuit reluctance).
Maximum energy product `(BH)max` grades magnet materials on datasheets. Ferrite, NdFeB and SmCo families trade strength, temperature range and cost.
Motors with surface magnets (Chapter 11 PMSM) live on this load line: air gap reluctance (Section 7.6) sets the working point.
Magnet temperature coefficients demand thermal checks; NdFeB weakens irreversibly beyond grade limits.
Keeping magnets away from demagnetising ampere-turns is a design rule across machines chapters.
BEE scope: load-line picture and (BH)max vocabulary.

### Extended study: energy stored in the air gap `[Advanced Extension]`

**Worked Example 7.10 — gap energy two ways.**

**Problem:** Gapped core of Example 7.6 (`B = 0.2513 T`, gap volume `A·g`). Find the gap stored energy two ways.

**Solution:**

1. Gapped core of Example 7.6: `B = 0.2513 T` in a gap of volume `A·g = 5×10⁻⁴ × 10⁻³ = 5×10⁻⁷ m³`.

2. Energy density in the gap field: `B²/(2μ0) = 0.06316/(2.5133×10⁻⁶) = 25132 J/m³` (25.132 kJ/m³ before volume multiplication).

3. Gap energy: `25132 × 5×10⁻⁷ = 0.0126 J`.

4. Almost all stored energy parks in the tiny gap volume because its reluctance dominates; iron stores comparatively little per unit reluctance share.

5. Flyback and energy-storage inductors are therefore gap-volume designs. Doubling gap length at fixed B doubles stored energy and halves inductance.

6. Saturation and gap fringing refine the estimate in practice.

**Engineering check:** Circuit route: `½LI² = 0.5 × 0.0251327 × 1² = 0.0126 J`. ✓ Agreement confirms the (gap-dominated) model. ✓

### Extended study: mmf to make one tesla in a gap

**Worked Example 7.11 — gap mmf price.**

**Problem:** Target gap flux density B = 1 T across a 1 mm air gap (iron drop neglected). Find the gap field intensity and the mmf the gap demands.

**Solution:**

1. Gap field intensity: `Hgap = B/μ0 = 1/(4π×10⁻⁷) = 795774.7155 A/m`.

```
MMF across the gap: NI = Hgap × g = 795774.7155 × 0.001 = 795.7747 A-t
```

2. That is the magnetising price of one tesla in one millimetre of air — air is magnetically expensive.

3. Iron at μr = 1000 would price the same B over a 0.4 m path at `NI = (B/(μ0μr)) × 0.4 = 318.3099 A-t` for comparison (`1/(4π×10⁻⁷×1000) = 795.7747 A/m`, times 0.4 m).

4. Real cores split the bill by reluctance shares (Example 7.9).

**Engineering check:** Gap-dominated design buys linearity (Section 7.8 extended study saturation) with ampere-turns. Flyback magnetics pay this price deliberately every cycle. ✓

### Extended study: leakage flux management

Leakage flux links only its own winding, behaving as series inductance in transformer models (Chapter 8 short-circuit tests measure it).
Interleaving primary and secondary windings slices leakage paths thin, raising coupling k toward unity.
E-core geometry, bobbin dimensions and winding placement are leakage engineering.
Signal transformers want tight coupling; ballasts and neon supplies exploit deliberate leakage as current limiting.
Welding transformers design leakage as the drooping characteristic itself (Section 9.6 extended study companion idea).
Every coupled-coil application chooses k on purpose. The coefficient stops being a measured nuisance and becomes a design variable.

### Extended study: half-tesla gap pricing

**Worked Example 7.12 — linear mmf scaling in the gap.**

**Problem:** Gap of Example 7.11 (1 mm air) at `B = 0.5 T`. Find the required ampere-turns.

**Solution:**

1. Gap ampere-turns: `NI = 0.5 × 10⁻³/(4π×10⁻⁷) = 397.8874 A-t`.

2. Halving B halves gap mmf exactly — air refuses saturation, so its reluctance is perfectly linear.

3. Iron sections, by contrast, may saturate and claim a growing mmf share as B rises (Example 7.8).

4. Design rule: put unavoidable linearity requirements in the gap; put flux economy in the iron.

**Engineering check:** Energy check: gap energy density at 0.5 T is one quarter of the 1 T density (B² law, Example 7.10 scaled). ✓
### Extended study: core form factors

EI laminations stamp into interleaved stacks for small transformers and chokes. Toroids wind strip cores for low leakage. Cut C-cores assemble around wound coils for power units.
Each form factor trades winding access, leakage, acoustic noise and tooling cost.
BEE scope: recognise photographs and name the construction families in Section 7.8 extended study.
Form factor also decides where gaps can be ground or shimmed — the Section 7.6 inductance lever.

### Extended study: doubling the gap

**Worked Example 7.13 — two millimetres of air.**

**Problem:** Gap widened to `g = 2 mm` on the Example 7.6 core (`A = 5×10⁻⁴ m²`). Find the new gap reluctance and the new inductance.

**Solution:**

1. Gap reluctance: `ℛgap = g/(μ0A) = 0.002/(4π×10⁻⁷ × 5×10⁻⁴) = 3183098.8618 A-t/Wb` (3.1831×10⁶). Exactly double the 1 mm value (1.5915×10⁶).

2. Inductance with N = 200: `L = N²/ℛ = 40000/3183098.8618 = 0.0126 H` (0.0125664 H) — exactly half the 1 mm inductance (0.0251327 H).

3. Energy at fixed current halves; energy at fixed flux density (B fixed by core) doubles with gap volume (Example 7.10 density law).

4. Flyback designers widen gaps to store more energy per cycle at the same peak B, accepting lower L and higher ripple current.

5. Saturation current rises in proportion: the gap buys headroom in amperes as well as joules.

**Engineering check:** Shimming a gap in the laboratory (Appendix B) demonstrates the inverse-square turns law collapsing under reluctance addition — measure L at two gap settings and verify the ratio. ✓

### Extended study: fringing and effective area `[Advanced Extension]`

Flux bulges outward at gap edges (fringing), so effective gap area exceeds pole area by a perimeter-dependent allowance.
Reluctance falls slightly below the flush formula (Section 7.9 extended study note). For small gaps relative to pole dimensions the correction is a few percent.
Wide-gap, narrow-pole geometries fringe heavily and model poorly with simple formulas — finite-element analysis territory.
BEE scope: name fringing as the correction direction (lower reluctance, higher L than flush estimate).
Measurement beats modelling at wide gaps. The laboratory gap experiment exists for this reason.

### Extended study: turns scaling on the gapped core

**Worked Example 7.14 — three hundred turns.**

**Problem:** Core of Examples 7.6/7.13: `A = 5×10⁻⁴ m²`, gap 1 mm (ℛgap = 1.5915×10⁶ A-t/Wb). Rewind with `N = 300` turns. Find the inductance with N = 300 turns.

**Solution:**

1. Inductance: `L = N²/ℛ = 90000/1591549.431 = 0.0565 H` (0.056549 H).

2. Energy at I = 2 A: `E = ½LI² = 0.5 × 0.056549 × 4 = 0.1131 J`.

3. Flux at 2 A: `Φ = LI/N = 0.056549 × 2/300 = 3.7699×10⁻⁴ Wb`; `B = Φ/A = 0.754 T` — still below saturation knee, linear model valid.

4. MMF check: `NI = 600 A-t`; gap share at B = 0.754 T: `Hgap × g = (0.754/μ0) × 0.001 = 600 A-t` (iron share neglected in this gap-dominated estimate). ✓

5. Turns buy inductance quadratically but mmf linearly: saturation current falls as 1/N. Designers trade turns against wire gauge and window area.

**Engineering check:** Against N = 200 (0.0251327 H): ratio `(300/200)² = 2.25`; check `0.0251327 × 2.25 = 0.0565486 H`. ✓ The N² law (Section 7.2) survives the gap because reluctance is gap-fixed. ✓

### Extended study: window and copper filling

Core windows (the empty spaces coils occupy) limit total copper by fill factor: practical windings fill 30–50 percent of window area with conductor.
Thicker wire needs more turns-space; many turns need finer wire. Resistance per inductance is window-fixed physics: `L/R` products follow geometry more than material choice in gap-dominated designs.
Skin and proximity effects at frequency shrink effective conductor area (Section 10.8 extended study skin-effect family), forcing foil or litz constructions at RF.
BEE scope: name fill factor and the L/R geometry constraint in one sentence each.

### Extended study: parallel reluctance equivalent

**Worked Example 7.15 — two paths in parallel.**

**Problem:** Reluctances `ℛ1 = 200000` and `ℛ2 = 300000 A-t/Wb` in parallel (Example 7.9 sections regrouped). Find the equivalent reluctance and the flux in each path.

**Solution:**

1. `Equivalent: ℛeq = 1/(1/ℛ1 + 1/ℛ2) = 1/(5×10⁻⁶ + 3.3333×10⁻⁶) = 120000 A-t/Wb`.

2. At common mmf 240 A-t: total flux `Φ = 240/120000 = 0.002 Wb`.

3. This is Section 7.7.1 (200 A-t drive) scaled — same permeance addition, new drive level.

4. Magnetic-circuit examinations set series and parallel forms in one question. Write the dual electric analogue beside each step to catch numerator errors.

**Engineering check:** Division: `Φ1 = 240/200000 = 0.0012 Wb`; `Φ2 = 240/300000 = 0.0008 Wb`. Sum 0.002 ✓. Ratio 3:2 inverse to reluctances. ✓

### Extended study: leakage paths as parallel reluctances

Unintended air paths between core limbs add parallel reluctances stealing flux from working sections (Section 7.9 extended study leakage management).
Interleaving windings and tight joints raise working-path permeance share.
Measured inductance below prediction usually indicts leakage or gap miscounts before material data.

### Extended study: inductance from series reluctance

**Worked Example 7.16 — two sections, one coil.**

**Problem:** Series path of Example 7.9: `ℛ1 = 200000`, `ℛ2 = 300000 A-t/Wb`; total `ℛ = 500000 A-t/Wb`. Find the inductance and the stored energy at 2 A.

**Solution:**

1. Coil `N = 250` turns on this path: `L = N²/ℛ = 62500/500000 = 0.125 H`.

2. Flux check at NI = 500 A-t (Example 7.9 drive): `Φ = 500/500000 = 0.001 Wb`; current `I = 500/250 = 2 A`.

3. Series reluctances add before entering the N² law — order of operations examiners probe.

4. Gap-dominated variant (Example 7.13) is the same computation with one dominant term.

**Engineering check:** Energy two ways: `½LI² = 0.5 × 0.125 × 4 = 0.25 J`; mmf-flux product half: `½·(NI)·Φ = 0.5 × 500 × 0.001 = 0.25 J`. ✓

### Extended study: permeance viewpoint `[Advanced Extension]`

Permeance `℘ = 1/ℛ` parallels-add like conductance. Example 7.15 parallel pair: permeances `5.0000 µH`-class units (1/200000 = 5.0000×10⁻⁶ Wb/A-t) sum to `8.3333×10⁻⁶`, inverting to the 120000 equivalent.
Picking whichever representation (ℛ for series, permeance for parallel) minimises algebra parallels Chapter 4 impedance/admittance discipline exactly.

### Extended study: saturation ceiling check

**Worked Example 7.17 — when linear L lies.**

**Problem:** Series path of Examples 7.9/7.16 carries Φ = 0.001 Wb. Suppose pole area `A = 5×10⁻⁴ m²` (Example 7.6 core). Find the flux density B and judge saturation against the knee.

**Solution:**

1. `Flux density: B = Φ/A = 0.001/0.0005 = 2 T`.

2. Electrical steel saturates near 1.8–2.0 T: this operating point sits at the knee. The linear inductance `L = 0.125 H` of Example 7.16 overstates incremental inductance here.

3. Remedies: enlarge core area, widen gap share (reluctance repartition), or reduce NI. Each moves B or the operating reluctance per Section 7.8 extended study saturation discipline.

**Engineering check:** Always close magnetic designs with the B-versus-knee comparison. Inductance formulas without it are unfinished. ✓

## 7.8 Chapter summary

- `F = Ni`, `Φ = F/R_m`, `R_m = l/(μA)`, `B = Φ/A`, `H = Ni/l`, `B = μH`.
- A small air gap dominates reluctance: gap share exceeded 71 percent in Example 7.2.
- `L = N²μA/l`. Stored energy `(1/2)Li²`.
- `M = k√(L1L2)`. Aiding `L1+L2+2M`; opposing `L1+L2-2M`.
- Saturation flattens the B-H curve near 1.5-2 T. Hysteresis and eddy currents are core losses.

## 7.9 Problems

**Section A — conceptual.**
- **P7.1** A coil has `N = 300`, `i = 2 A`, mean length 0.3 m, `μr = 1200`. Find `H` and linear-model `B`. Why would a real core differ? `[A]`
- **P7.2** Find reluctance for `l = 0.5 m`, `μr = 500`, `A = 4×10^-3 m²`. `[A]`
- **P7.7** Find stored energy in `L = 0.1 H` carrying 3 A. `[A]`

**Section B — standard.**
- **P7.3** Apply 600 A-t to the core of P7.2. Find flux and flux density. `[B]`
- **P7.4** Find inductance for `N = 400`, `μr = 600`, `A = 10^-3 m²`, `l = 0.2 m`. `[B]`
- **P7.5** Coils have `L1 = 0.2 H`, `L2 = 0.45 H`, `k = 0.9`. Find mutual inductance. `[B]`
- **P7.8** Flux is 2 mWb through 2×10^-3 m². Find flux density. `[B]`
- **P7.10** A coil has `N = 100`, `i = 1 A`, `l = 0.3 m`, `μr = 800`, `A = 2×10^-3 m²`. Find flux. `[B]`

**Section C — extension.**
- **P7.6** For P7.5 coils in series opposition, find total inductance. `[C]`
- **P7.9** An air gap carries `B = 1 T`. Find `H` in the gap and explain the design consequence. `[C]`
- **P7.11** `M = 0.12 H`, `L1 = 0.09 H`, `L2 = 0.25 H`. Find `k`. `[C]`
- **P7.12** The solenoid of Worked Example 7.3 carries 2 A. Find stored energy. `[C]`

Answers to all problems are in Appendix C.

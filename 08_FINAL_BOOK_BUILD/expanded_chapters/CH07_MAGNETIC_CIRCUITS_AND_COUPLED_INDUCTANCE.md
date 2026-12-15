# Chapter 7 — Magnetic Circuits and Coupled Inductance

Mmf, reluctance, leakage/fringing, core losses, series magnetic circuits. — B-H curve, air-gap dominance, inductance from geometry. `[Advanced Extension]` — coupled coils, coefficient of coupling, dot convention.

### Why This Matters

Maxwell's equations inside a transformer core are three-dimensional and nonlinear, yet engineers design machines every day with a one-dimensional cartoon: flux follows magnetomotive force through reluctances, exactly like current through resistances.

The cartoon works because high-permeability laminated steel confines flux to predictable paths, until an air gap, which takes over most of the MMF once its length passes roughly `le/μr` (and is nearly negligible below that), or the knee of the B-H curve, where permeability collapses and inductance stops being a constant. This chapter builds the reluctance model, then marks its breaking points precisely: gaps, saturation, and hysteresis loss.

## 7.0 The magnetic circuit analogy

Electric circuits push charge through resistance. Magnetic circuits are the networks of electromagnetism, built on the prerequisite Kirchhoff laws of the opening chapters. Magnetic circuits push flux through reluctance. Coils supply magnetomotive force (mmf) `F = Ni`. Cores give flux an easy path. Air gaps give flux a hard path. The analogy is powerful and limited. Flux does not "flow" and get consumed like current. Energy storage and saturation have no simple resistive twin. Use the analogy for steady flux division. Leave it behind for saturation and dynamics.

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
B = μ H
μ = μ0 μr
μ0 = 4π × 10^-7 H/m
```

`μr` is relative permeability. Iron alloys reach `μr` of thousands when unsaturated. Air has `μr = 1` always. That contrast explains gap dominance in Section 7.3.

## 7.2 Reluctance and magnetic Ohm's law

For a uniform path of length `l` and area `A`:

```
ℛ = l/(μ A)
F = Φ ℛ
permeance ℘ = 1/ℛ
```

Series paths add reluctances. Parallel paths add permeances. Exactly like resistances and conductances. Leakage flux takes unintended parallel paths. Fringing spreads flux at gaps and enlarges effective area. Both effects are corrections, estimated after the ideal calculation. Chapter 8 transformers minimise leakage by coupling windings on one core.

**Worked Example 7.1 — reluctance first steps.**

**Problem:** Core: `l = 0.4 m`, `μr = 1000`, `A = 1.0×10^-3 m^2`, `N = 200`, `i = 2 A`. Find the reluctance, the mmf, H and B.

```
toroid core loop: N=200 turns, i=2A -> mmf Ni around iron path l=0.4m
flux Φ = Ni/ℛ circulates in core (A = 10⁻³ m², μr = 1000)
```

Plan: magnetic Ohm's law Φ = Ni/ℛ, then B = Φ/A, H = Ni/l.


**Solution:**

1. `F = 400 A-t`.

2. `ℛ = 0.4/(4π×10^-7 × 1000 × 10^-3) ≈ 3.18×10^5 A-t/Wb`.

3. `Without a gap, Φ = 400/(3.18×10^5) ≈ 1.26×10^-3 Wb`.

4. Field intensity: `H = Ni/l = 400/0.4 = 1000 A/m`.

**Engineering check:** `B = μH ≈ 1.26 T` (also `Φ/A`). ✓

![Figure 7.1: B-H curve and air gap](../../06_BOOK_ASSETS/figures/fig10_bh_curve_and_gap.png)


### 7.2.1 Reluctance grounded in field laws

Ampere's law `∮H·dl = Ni` (total enclosed current) applied around a closed core path of mean length `l` gives `H·l = Ni`, so `H = Ni/l`. Flux linkage stays in closed loops because Gauss's law for magnetism `∮B·dA = 0` forbids magnetic charge: flux leaving one face of a volume enters another, which is why a core guides flux around a closed path like a current in a wire loop.

With `B = μH` uniform over cross-section `A`, total flux `Φ = B·A = μ·A·Ni/l`, and reluctance `ℛ = Ni/Φ = l/(μA)` is Ampere's law rearranged — an exact consequence for the uniform-path idealisation, not an analogy borrowed from Ohm's law. The analogy `F = Φℛ` ↔ `V = IR` then holds structurally, with leakage and fringing as the corrections (Section 7.7 deep dives).

**Common trap:** linear-model B = 3.02 T exceeds saturation — the model, not the arithmetic, is wrong. (See also the Common Errors Clinic, Section 7.7.)

## 7.3 The air-gap lesson

Cut a 1 mm gap into the Worked Example 7.1 core. Flux must cross air. Gap reluctance: `ℛ_gap = 0.001/(4π×10^-7 × 10^-3) ≈ 7.96×10^5 A-t/Wb`. Total reluctance: `3.18×10^5 + 7.96×10^5 ≈ 1.11×10^6 A-t/Wb`. New flux: `Φ = 400/(1.11×10^6) ≈ 3.59×10^-4 Wb`. New density: `B = 0.3590 T`. Gap share of reluctance: `7.96×10^5/1.11×10^6 ≈ 71.4%`. One millimetre of air outweighs 400 mm of iron. Field intensity in the gap: `B/μ0 ≈ 2.86×10^5 A/m`. In the iron: `B/(μ0 μr) ≈ 286 A/m`. Same `B`, thousandfold different `H`.

**Why `B` is continuous but `H` jumps (Maxwell boundary conditions).** Shrink a pillbox (`∮B·dA = 0`, no magnetic charge) flat onto the iron–air interface: the side-wall area vanishes, leaving `B_n,iron = B_n,air` — the normal flux density is continuous, always. Shrink an Amperian loop (`∮H·dl =` enclosed current, zero for a loop hugging the interface) the same way and the tangential `H` is continuous only without surface current — but the *magnitudes* here differ wildly because the same `B` needs `H = B/(μ0·μr)` in iron and `H = B/μ0` in air: `H_gap = μr·H_iron`. That factor of ~1000 is the whole air-gap lesson in one line: the gap does not steal flux, it steals *mmf* — 71% of it above — because crossing air at the same `B` costs a thousand times the field intensity.
Design moral: whoever controls the gap controls the flux.

**Worked Example 7.2 — gap mmf share.**

**Problem:** Core carries `B = 0.359 T` with iron path 0.4 m at `μr = 1000` and a 1 mm air gap. Find the mmf share of the gap and of the iron.

```
iron path 0.4 m (μr=1000) in series with 1 mm air gap
same Φ, same B; mmf splits by reluctance share (71% in gap)
```

Plan: mmf share = reluctance share at common flux.


**Solution:**

1. Gap mmf: `B × l_gap/μ0 = 0.359 × 0.001/(4π×10^-7) = 286 A-t`.

2. Iron mmf: `0.359 × 0.4/(4π×10^-7 × 1000) = 114 A-t`.

3. Sum: `400 A-t`, the applied mmf.

**Engineering check:** Gap takes 71 percent with 0.25 percent of the path length. ✓

**Common trap:** mmf share equals reluctance share only at common flux (series path). (See also the Common Errors Clinic, Section 7.7.)

## 7.4 The B-H curve and saturation

`B` rises steeply with `H` at first. Then domains align and incremental permeability collapses. The curve bends into a knee, then flattens. Beyond about 1.5 to 2 T in lamination steel, extra mmf buys almost no flux. That flattening is saturation. Transformers overfluxed into saturation draw huge magnetising current.

Chapter 8 quantifies the consequence. Hysteresis is the lag of `B` behind `H` around a cycle. Its loop area is energy lost per cycle per unit volume. Eddy currents add conduction loss in the core body. Laminating the core into insulated sheets thins eddy paths. Both loss mechanisms return in transformer efficiency.

**Worked Example 7.3 — B-H load-line operating point.**

**Problem:** Core: mean iron path `le = 0.4 m`, air gap `lg = 0.5 mm`, cross-section `A = 4×10^-4 m^2`, coil `N = 200` carrying `i = 5 A`. The B-H curve is bilinear: relative permeability 1000 up to B = 1.0 T, then incremental μr = 50 beyond the knee. Find the operating flux density and flux.

```
gapped core: iron (bilinear B-H, μr=1000 to 1.0T) + 0.5mm gap in series
load line from Ampère: Ni = H(B)·le + B·lg/μ0 meets the B-H knee
```

Plan: intersect circuit mmf line with material B-H curve.


**Solution:**

1. Applied mmf: `F = N·i = 200 × 5 = 1000 A-t`. Load line: `F = H_iron·le + H_gap·lg` with `H_gap = B/μ0`.

2. At the knee (B = 1.0 T): iron `H = 1.0/(μ0×1000) = 795.77 A/m`, mmf share `795.77 × 0.4 = 318.31 A-t`; gap `H = 1.0/μ0 ≈ 7.96×10^5 A/m`, share `7.96×10^5 × 0.0005 ≈ 398 A-t`. Knee mmf total: `≈716 A-t < 1000` — operating point is past the knee (saturated segment).

3. Above the knee each extra tesla costs `(le/(μ0·50) + lg/μ0) = (6370 + 397.89) = 6760 A-t/T`. Excess mmf: `1000 − 716.20 = 283.80 A-t`, so `ΔB = 283.80/6760 = 0.04196 T`.

4. Operating point: `B = 1.042 T`; flux `Φ = B·A = 1.042 × 4×10^-4 = 4.168×10^-4 Wb (0.4168 mWb)`.

**Engineering check:** Linear extrapolation would have predicted B = 1.396 T; saturation absorbs the excess mmf at about 9.4× the incremental cost, leaving B just past the knee. ✓

## 7.5 Inductance from geometry

Flux linkage of an `N`-turn coil is `λ = NΦ`. Inductance is linkage per ampere: `L = λ/i = N^2/ℛ`. Substituting reluctance gives the design formula:

```
L = N² μ A / l
```

**Worked Example 7.4 — solenoid inductance and stored energy.**

**Problem:** Coil: `N = 500`, `l = 0.25 m`, `A = 2.0×10^-3 m^2`, `μr = 800`. Find the inductance of the coil and the stored energy at `i = 1.5 A` and `i = 2 A`.

```
solenoid: N=500 turns wound on core l=0.25m, A=2×10⁻³m², μr=800
L = N²/ℛ from flux linkage λ = NΦ at current i
```

Plan: reluctance first, then L = N<sup>2</sup>/ℛ and w = ½Li<sup>2</sup>.


**Solution:**

1. `L = 500^2 × (4π×10^-7 × 800) × (2.0×10^-3) / 0.25 = 2.0106 H`.

2. At `i = 1.5 A`, stored energy is `(1/2) L i^2 = 2.2619 J`.

3. At `i = 2 A` stored energy is `4.0212 J`.

4. Energy scales with current squared.

5. Double current, quadruple energy.

6. Linear-model values: at 1.5 A, `B = μ0μrNi/l = 3.02 T` — past the Section 7.4 knee (1.5–2 T), so a real core saturates and stores less; the numbers above hold for the stated linear `μr = 800` model only.

**Engineering check:** Saturation breaks the formula first: `μr` falls as `B` climbs. ✓

**Common trap:** L from N<sup>2</sup>/ℛ needs ℛ at the operating permeability (linear here). (See also the Common Errors Clinic, Section 7.7.)

## 7.6 Coupled coils `[Advanced Extension]`

Two coils on one core share flux. Current in coil 1 induces voltage in coil 2. Mutual inductance `M` measures the coupling:

```
M = k √(L1 L2)        0 ≤ k ≤ 1
```

`k` is the coefficient of coupling. `k = 1` means perfect coupling (ideal transformer, Chapter 8). `k = 0` means no shared flux. Dots mark terminals where voltages rise together. Currents both entering dotted terminals aid flux. One entering, one leaving: fluxes oppose. Series-aiding inductance: `L1 + L2 + 2M`. Series-opposing inductance: `L1 + L2 - 2M`.

**Worked Example 7.5 — aiding and opposing.**

**Problem:** `L1 = 0.1 H`, `L2 = 0.4 H`, `k = 0.8`. Find the mutual inductance and the aiding and opposing totals.

```
two coils L1=0.1H, L2=0.4H, k=0.8: dots marked
M = k√(L1L2); series aiding L = L1+L2+2M, opposing L = L1+L2−2M
```

Plan: flux aiding adds mutual term, opposing subtracts it.


**Solution:**

1. `M = 0.8 × √(0.1 × 0.4) = 0.8 × 0.2 = 0.16 H`.

2. Aiding total: `0.1 + 0.4 + 2(0.16) = 0.82 H`.

3. Opposing total: `0.1 + 0.4 - 2(0.16) = 0.18 H`.

4. Dot errors flip the sign of `2M`.

5. That flip is the most common coupled-coil mistake.

**Engineering check:** Always state dot reference before writing equations. ✓

### 7.6.1 Coupled-inductor terminal equations

For two coils sharing flux, state the references first: each `vi` is positive at the dotted terminal of coil i. With both currents entering dotted terminals (aiding), the terminal voltages are

`v1 = L1·di1/dt + M·di2/dt`,   `v2 = M·di1/dt + L2·di2/dt`

Reversing one current reference (voltage reference unchanged) flips the mutual term in the other coil's equation and the self term in its own: with `i2` entering the undotted terminal, `v1 = L1·di1/dt − M·di2/dt` and `v2 = M·di1/dt − L2·di2/dt`. In sinusoidal steady state `d/dt → jω`, giving the mesh-ready impedance form used by every transformer model in Chapter 8.

**Common trap:** aiding vs opposing sign of 2M — dotted terminals in series aiding add. (See also the Common Errors Clinic, Section 7.7.)

**Worked Example 7.6 — two-mesh AC coupled coils.**

**Problem:** Source 100∠0° V drives primary coil (R1 = 5 Ω series, L1 = 0.1 H); secondary coil L2 = 0.05 H feeds a 10 Ω load; mutual inductance M = 0.02 H with dots aligned (aiding). At 50 Hz, with `i1` entering the dot of L1 and `i2` defined entering the dot of L2 (down through the load), find both mesh currents and the load voltage magnitude.

**Plan:** Both currents enter dotted terminals, so both mutual terms are `+jωM`; write the two mesh equations and solve the 2×2.

Schematic (reference directions drawn once, used everywhere below). Both dots sit at the *top* terminals. `i1` enters the dot of L1. `i2` is defined *entering the dot of L2*, flowing down from the dotted terminal through the 10 Ω load to the bottom rail — note this is the passive direction for the load, so load voltage `Vout` is `+` at the top of the load resistor.

Coils are galvanically separate; only mutual flux `M` links the loops. Because both currents enter dotted terminals, the mutual term is `+jωM` in *both* mesh equations (Section 7.6.1 rule):

```
  (+)                              (+)
   |  dot                          |  dot
   +--[5 ohm]--L1--+               +--L2--+
   |               |   <--- M ---> |      |
  [100V src]       |               |   [10 ohm load]
   |               |               |      |  Vout + at top
   +---------------+               +------+--+
   (-)                              (-)  i2 enters dot-L2 (top), exits
   at bottom rail
  i1: source -> 5 ohm -> INTO dot-L1 (top) -> down through L1 -> back to
  source (-)
```

**Solution:**

1. Reactances at 50 Hz: `jωL1 = j31.4159 Ω`, `jωM = j6.2832 Ω`, `jωL2 = j15.7 Ω`.

2. Mesh equations (self + mutual terms, dots aiding): `(5 + j31.4159)·i1 + j6.2832·i2 = 100`; `j6.2832·i1 + (10 + j15.7)·i2 = 0`.

3. Solving the pair: `i1 = 0.6705 − j3.2363 = 3.3051∠−78.29° A`; `i2 = −0.7773 + j0.7997 = 1.1152∠134° A` (secondary mesh direction; delivered load current magnitude 1.1152 A).

4. Load voltage magnitude: `|Vout| = 1.1152 × 10 = 11.2 V`. Primary current lags the supply by 78.29° — most of the 3.3051 A is magnetising current through L1, not load current.

**Engineering check:** Secondary KVL audit: `j6.2832×i1 + (10 + j15.7)×i2 = (20.3 + j4.2131) + (−20.3 − j4.2131) = 0`. ✓

### 7.6.2 Magnetic co-energy, force and torque

Chapter 3 priced stored magnetic energy as `(1/2)Li^2` for a linear inductor. The generalisation that powers every rotating machine in Chapters 9 to 11 is co-energy: `W'm(i, θ) = ∫λ di` at fixed rotor position θ, the area under the flux-linkage curve. For a linear inductor the integral evaluates to the familiar `(1/2)Li^2` — but the value of the definition is its derivative. Electromechanical torque is `T = ∂W'm/∂θ` at constant current.

If inductance varies with rotor position, `W'm = (1/2)L(θ)i^2` gives `T = (1/2)i^2·dL/dθ`: torque appears wherever saliency makes inductance position-dependent, pulling the rotor toward minimum reluctance (maximum inductance at fixed current). Switched reluctance machines are this equation with segmented excitation; synchronous reluctance operation is the same derivative in sinusoidal dress. Energy and co-energy are Legendre duals: `W(λ, θ) + W'm(i, θ) = Σλk·ik` over the coils. Both functions give the same total torque, but the held-constant variable flips the sign. The energy balance makes the sign inevitable: electrical input in a displacement `dθ` is `i·dλ`, stored-field change is `dW_fld`, and mechanical output is `T·dθ`, with `i·dλ = dW_fld + T·dθ`. At constant current the source supplies both the field increase and the mechanical work, so `T = +∂W'm/∂θ|i`. At constant flux linkage the induced emf is `e = dλ/dt = 0`, so the source exchanges zero energy (`e·i = 0`): the mechanical work comes solely from draining the field, `T·dθ = −dW_fld`, giving `T = −∂W/∂θ|λ`. The source absorbs nothing at fixed `λ`; the field pays. Neither function owns a machine family — the bookkeeper simply picks whichever variable the circuit actually holds.

For two coils the co-energy generalises to `W'm(i1, i2, θ) = (1/2)L1(θ)i1^2 + (1/2)L2(θ)i2^2 + M(θ)i1i2`, giving `T = (1/2)i1^2·dL1/dθ + (1/2)i2^2·dL2/dθ + i1i2·dM/dθ`. The cross term `i1i2·dM/dθ` is the working torque of every doubly-excited machine: in a DC machine torque from the mutual term is `T = i1·i2·(dM/dθ)`, so for the torque to stay unidirectional the commutator must reverse `i2` exactly when **`dM/dθ` changes sign** — at the **extrema (peaks and troughs) of `M(θ)`** (maximum flux linkage, coil in the magnetic neutral zone, induced emf `e = i1·ω·dM/dθ = 0`), **not** where `M(θ) = 0`, where `|dM/dθ|` is *maximum*. Reversing `i2` at `M(θ) = 0` instead would make `i2·(dM/dθ)` average to zero — no net torque at all. With reversal at the extrema, `i2·(dM/dθ)` keeps one sign and averages to `T = kΦ·Ia` (Chapter 9, Section 9.1, where the full `M(θ)` waveform diagram is drawn) — conductor force and co-energy are the same torque read at two levels. The self terms are the alignment (reluctance) torque of Chapter 11's salient machines. Dots in coupled-coil diagrams (Section 7.6.1) mark terminals whose voltages rise together for increasing flux; every sign on `M` above follows that marking, never memory.


**Energy vs co-energy on the `λ-i` curve (linear vs saturating).** For a coil at fixed position, `λ(i)` rises through the origin; saturating iron bends it over. Two areas share the rectangle `λ·i`:

```
 λ ^
   |        /‾‾‾‾  <- saturation knee
   |       / |
   |      /  | W'm = ∫λ di  (area UNDER curve, co-energy)
   |     /   |
   |    /    | λ·i
   |   / . . | . . . <- operating point (λ,i)
   |  / W    |         W = ∫i dλ (area LEFT of curve, stored energy)
   | /       |         W + W'm = λ·i  (the rectangle splits exactly)
   +---------•---------> i
   0         i
```

For a *linear* inductor the curve is a straight line and both triangles equal `(1/2)Li^2` — which is why Chapters 1–6 never had to distinguish them. For saturating iron they differ, and the held-constant variable decides which derivative gives force: `F = ∂W'm/∂x|i` (current held) or `F = −∂W/∂x|λ` (flux linkage held) — identical results, opposite bookkeeping signs (the balance `i·dλ = dW + F·dx` of the paragraph above).

**Air-gap pull force from co-energy (Maxwell stress).** Electromagnet: `N` turns, pole area `A`, gap `g`, iron reluctance neglected. `L(g) = N^2μ0A/g`, so at fixed current `W'm = ½·L·i^2 = ½·i^2N^2μ0A/g` and

```
F = ∂W'm/∂g |_i  (toward larger L, closing gap)
  →  |F| = ½·i²N²μ0A/g² = B²A/(2μ0),  B = μ0·N·i/g
```

**Lifting-magnet check:** `N = 200`, `A = 10 cm^2 = 10^-3 m^2`, `g = 2 mm`, `i = 2 A`: `B = μ0·200·2/0.002 = 0.251 T ≈ 0.25 T`; pull `F = B^2A/(2μ0) = 25.1 N` (≈ weight of 2.56 kg). Halving the gap at fixed current quadruples the pull (`F ∝ 1/g^2`) — until iron saturation caps `B` near 2 T. **Common trap:** `F = B^2A/(2μ0)` uses gap `B` in tesla and `A` in m<sup>2</sup>; mixing mm<sup>2</sup> inflates the answer by 10<sup>6</sup>.

**Coupling bound `k ≤ 1` (promoted from the stored-energy argument).** Stored energy `W = ½L1i1^2 + ½L2i2^2 ± Mi1i2` must be non-negative for *every* current pair (a passive field stores no negative energy). Minimising over `i2` at fixed `i1` gives `W_min = ½L1i1^2(1 − M^2/(L1L2)) ≥ 0`, hence `M^2 ≤ L1L2`, i.e. `k = M/√(L1L2) ≤ 1`, with equality only for perfect flux linkage. No passive coupled pair can beat this bound — it is energy positivity, not a design rule.

**Worked Example 7.7 — solenoid pull force from co-energy.**

**Problem:** A plunger solenoid has position-dependent inductance `L(x) = 0.05 + 2x H` (x in metres, 0 ≤ x ≤ 0.05). The coil current is held at 3 A. Find the pull force and the co-energy stored at x = 20 mm.

```
plunger -> coil L(x) = 0.05 + 2x H, current held i = 3 A
F = ∂W'm/∂x|i = ½·i²·dL/dx (constant in this linear-gradient model)
```


**Solution:**

1. Co-energy at fixed current: `W'm = (1/2)·L(x)·i^2`.

2. Force: `F = ∂W'm/∂x|i = (1/2)·i^2·dL/dx = 0.5 × 9 × 2 = 9.0 N`, independent of x in this linear model — the pull is set by current and inductance gradient, not by remaining travel.

3. At x = 0.02 m: `W'm = 0.5 × (0.05 + 0.04) × 9 = 0.405 J`.

**Engineering check:** Force scales with `i^2`: doubling current to 6 A quadruples pull to 36 N — the same square law as the moving-iron instrument (Chapter 12). ✓



### 7.6.3 Parallel magnetic paths worked

**Common trap:** F = ½i<sup>2</sup>dL/dx at held current — sign toward increasing L (closing). (See also the Common Errors Clinic, Section 7.7.)

**Worked Example 7.8 — flux division.**

**Problem:** mmf 200 A-t drives two parallel core paths: `ℛ1 = 100000`, `ℛ2 = 300000 A-t/Wb`. Find the flux in each parallel path.

```
mmf source 200 A-t across two parallel reluctance paths ℛ1 ∥ ℛ2
flux divides inversely with reluctance (current divider dual)
```

Plan: conductance division — Φ1 takes the larger share.


**Solution:**

1. Common mmf (parallel permeances): total permeance `1/ℛ1 + 1/ℛ2`.

2. Fluxes: `Φ1 = 200/100000 = 0.002 Wb` (2 mWb).

3. `Φ2 = 200/300000 = 0.0006667 Wb` (0.6667 mWb).

4. Lower reluctance takes triple flux.

**Engineering check:** Magnetic circuit laws mirror electric parallels exactly, with flux for current. ✓


### 7.6.4 Eddy and hysteresis loss scaling

Eddy-current loss scales as `f^2 B_m^2 t^2/ρ`, where `t` is lamination thickness. Doubling frequency quadruples eddy loss at fixed flux density. Halving lamination thickness quarters it. That is why cores are laminated and why 400 Hz aircraft transformers are delicate. Hysteresis loss scales roughly with frequency and `B_m^1.6` (Steinmetz form). Both losses heat cores even at no load. Chapter 8 OC tests measure their sum.

### 7.6.5 Pioneer spotlight: Faraday

Michael Faraday (1791–1867) found electromagnetic induction in 1831. Moving a magnet through a coil produced fleeting current. He quantified direction (Lenz formalised the sign) and built the first generators. Every transformer, alternator and induction motor in this book is his experiment industrialised. His field concept replaced action-at-a-distance wires with space-filling fields.

### 7.6.6 Permeance viewpoint `[Advanced Extension]`

Permeance `℘ = 1/ℛ` parallels-add like conductance. The P7.3 parallel pair (`ℛ1 = 200000`, `ℛ2 = 300000 A-t/Wb`): permeances `5.0000 µWb/A-t` (1/200000 = 5.0000×10<sup>-6</sup> Wb/A-t) and `3.3333×10^-6 Wb/A-t` (1/300000) sum to `8.3333×10^-6 Wb/A-t`, inverting to the 120000 A-t/Wb equivalent. Picking whichever representation (ℛ for series, permeance for parallel) minimises algebra parallels Chapter 4 impedance/admittance discipline exactly.






### 7.6.7 Leakage paths as parallel reluctances

Unintended air paths between core limbs add parallel reluctances stealing flux from working sections (Section 7.2; see Section 7.6.10 on leakage inductance). Interleaving windings and tight joints raise working-path permeance share. Measured inductance below prediction usually indicts leakage or gap miscounts before material data.

Leakage flux links only its own winding, behaving as series inductance in transformer models (Chapter 8 short-circuit tests measure it). Interleaving primary and secondary windings slices leakage paths thin, raising coupling k toward unity. E-core geometry, bobbin dimensions and winding placement are leakage engineering. Signal transformers want tight coupling; ballasts and neon supplies exploit deliberate leakage as current limiting. Welding transformers design leakage as the drooping characteristic itself. Every coupled-coil application chooses k on purpose. The coefficient stops being a measured nuisance and becomes a design variable.



### 7.6.8 Concept check

**Q1.** Gap reluctance formula? **Answer:** `l_gap/(μ0 A)`.
**Q2.** Inductance proportional to N how? **Answer:** `N^2`.
**Q3.** Eddy loss frequency scaling? **Answer:** `f^2`.
**Q4.** Perfect coupling means `k` equals? **Answer:** 1.

### 7.6.9 Gapped-core inductance worked

**Common trap:** parallel reluctances: equivalent is the parallel formula on ℛ (conductances add). (See also the Common Errors Clinic, Section 7.7.)

**Worked Example 7.9 — air gap dominates (compact drill).**

**Problem:** `N = 200`, core area `5×10^-4 m^2`, 1 mm gap. Estimate L and B at 1 A (iron neglected).

```
gapped core, iron neglected: ℛ ≈ lg/(μ0A) dominates
L = N²/ℛ_gap; B = μ0·N·i/lg at 1 A
```

Plan: gap-only reluctance estimate (lower bound on ℛ, upper on L).


**Answer:** `ℛgap = 1.5915×10^6 A-t/Wb`; `L = N^2/ℛ = 0.0251 H`; `Φ = 1.2566×10^-4 Wb`; `B = 0.2513 T` (below saturation — linear estimate holds).

**Engineering check:** Gaps linearise cores and park the stored energy (flyback).
### 7.6.10 Stored energy in coupled coils

Stored energy: `W = ½L1i1^2 + ½L2i2^2 ± Mi1i2`. Sign follows flux aiding or opposing. `W` must be non-negative for every current pair (a passive field cannot store negative energy). With the opposing sign, minimising over `i2` at fixed `i1` gives `i2 = ∓M·i1/L2` and a minimum `Wmin = ½L1i1^2(1 − M^2/(L1L2))`. Non-negativity (`Wmin ≥ 0`) forces `M^2 ≤ L1L2`, i.e. `k = M/√(L1L2) ≤ 1`.

Equality (`k = 1`) is perfect coupling with zero leakage energy; every real core sits below it. At k = 1 all flux links both coils; no leakage energy exists separately. With k < 1, leakage flux stores energy uncoupled from the other coil. Leakage behaves as series inductance in transformer equivalent circuits. Short-circuit tests (Chapter 8) measure leakage directly. Open-circuit tests measure magnetising (coupled) behaviour. Two bench tests thus separate what one equation mixes. Elegant.


### 7.6.11 Hysteresis loop reading

Loop area (B vs H axes) equals hysteresis energy loss per cycle per unit volume. Steep initial slope means high permeability: easy magnetisation. Remanence `Br` is flux left at H = 0. Coercivity `Hc` is reverse field to demagnetise. Soft magnets (transformers, motors): high μ, low Hc, narrow loops.

Permanent magnets occupy the opposite corner: high Br and Hc, square loops. Ferrites trade saturation flux for high-frequency low loss. Material choice is loop-shape choice. Chapter 8 measures only the sum `Pc` (hysteresis plus eddy) from the open-circuit test; separating the two mechanisms needs tests at varying frequency and flux, beyond a single loop reading.


### 7.6.12 Magnetic shielding and core technologies

High-μ enclosures shunt stray flux around sensitive circuits. Shielding effectiveness improves with permeability and thickness. Saturated shields fail silently: flux spills once μ collapses. Mu-metal shields (μr ≈ 10<sup>5</sup>) protect magnetometers and audio stages. Laminated cores interrupt eddy paths (Section 7.6.4 scaling). Powder cores distribute microscopic gaps: stable inductance, soft saturation. Each core technology answers a different line of the loss table. The design questions are why laminated, why gapped, why ferrite at RF. Answers: eddy suppression, linearity, frequency range — respectively.


### 7.6.13 Force between conductors

Two parallel conductors 0.1 m apart carrying 100 A each in the same direction attract with: `F/L = μ0·I1·I2/(2πd) = (4π×10^-7 × 10^4)/(2π × 0.1) = 0.0200 N/m`. At short-circuit currents of 10 kA the same spacing feels 200 N/m. Busbar bracing is sized for that transient, not steady load. Motor torque is conductor force integrated around the rotor. Chapter 9 converts it into `T = kΦ·Ia` proportionality. Same physics, three costumes: busbar force, relay attraction, shaft torque. Recognising the family resemblance accelerates every machines chapter.

### 7.6.14 Inductance measurement methods

AC bridge methods measure L and its series resistance at a stated frequency. LCR meters excite the component at instrument-chosen levels; saturation state differs from power-level operation, so values transfer cautiously. Voltmeter-ammeter method (source, series resistor, meter pair) measures |Z| and power, separating R from X via trigonometry.

Resonance method (Chapter 5) measures L precisely from a known capacitor and the resonant frequency: sensitivity follows Q. DC incremental inductance (slope of flux-linkage curve) governs transient behaviour in saturating iron. Small-signal inductance near an operating point can differ wildly from large-signal averages. Always state test frequency, voltage and bias with any quoted inductance. Appendix B component-testing stations (L15) rehearse meter-based characterisation.


### 7.6.15 Permanent magnet load lines

Magnet MMF source behaviour differs: operating point slides along the demagnetisation curve determined by permeance coefficient (load line slope set by external circuit reluctance). Maximum energy product `(BH)max` grades magnet materials on datasheets. Ferrite, NdFeB and SmCo families trade strength, temperature range and cost.

Motors with surface magnets (Chapter 11 PMSM) live on this load line: air gap reluctance (Section 7.3) sets the working point. Magnet temperature coefficients demand thermal checks; NdFeB weakens irreversibly beyond grade limits. Keeping magnets away from demagnetising ampere-turns is a design rule across machines chapters. BEE scope: load-line picture and (BH)max vocabulary.

### 7.6.16 Energy stored in the air gap `[Advanced Extension]`

**Common trap:** neglecting iron reluctance overestimates L — state it as a bound. (See also the Common Errors Clinic, Section 7.7.)

**Worked Example 7.10 — gap energy two ways (compact drill).**

**Problem:** Gapped core of Example 7.6 (`B = 0.2513 T`, gap volume `5×10^-7 m^3`). Gap stored energy two ways.

```
gap volume A·lg = 5×10⁻⁷ m³ at B = 0.2513 T (Ex 7.9 core)
energy two ways: B²/(2μ0)·volume and ½·Φ·mmf_gap
```

Plan: energy density × volume must equal ½Φ·F<sub>gap</sub>.


**Answer:** `B^2/(2μ0) = 25132 J/m^3` → `0.0126 J`; circuit route `½LI^2 = 0.0126 J` ✓.

**Engineering check:** Energy-storage inductors are gap-volume designs.
### 7.6.17 Gap fringing

Flux bulges outward at gap edges (fringing), so effective gap area exceeds pole area by a perimeter-dependent allowance. Reluctance falls slightly below the flush formula (Section 7.2). For small gaps relative to pole dimensions the correction is a few percent. Wide-gap, narrow-pole geometries fringe heavily and model poorly with simple formulas — finite-element analysis territory.

BEE scope: name fringing as the correction direction (lower reluctance, higher L than flush estimate). Measurement beats modelling at wide gaps — which is why gap dominance is confirmed against measured magnetising current (Chapter 8 open-circuit test) rather than trusted from geometry alone.



### 7.6.18 Saturation ceiling check

**Common trap:** energy in gap volume uses B<sup>2</sup>/(2μ0) — not ½Φ·mmf<sub>total</sub> (iron share excluded). (See also the Common Errors Clinic, Section 7.7.)

**Worked Example 7.11 — when linear L lies (compact drill).**

**Problem:** Series path `Φ = 0.001 Wb`, `A = 5×10^-4 m^2`, `N = 200`, 1 mm gap. Find B and judge saturation.

```
series iron+gap path at Φ = 1 mWb: B = Φ/A
judge against knee (~1.2–1.5 T): linear μr or saturated?
```

Plan: compute B first; saturation verdict decides which μr story applies.


**Answer:** `B = 2 T` — at the electrical-steel knee (1.8–2.0 T); linear `L = 0.0251 H` overstates incremental inductance. Remedies: larger area, wider gap share, less NI.

**Engineering check:** Always close magnetic designs with the B-versus-knee comparison.

**Common trap:** linear μr verdict must be checked against B, not assumed from μr alone. (See also the Common Errors Clinic, Section 7.7.)

## 7.7 Common errors clinic

- **Using `μr` in saturation.** Permeability collapses past the knee.
- **Forgetting the gap.** 71 percent lesson, Section 7.3.
- **Dot errors in coupled coils.** Sign of `2M` flips. State dots first.
- **Confusing `B` and `H` units.** Tesla vs A/m. Check dimensions (Chapter 0).
- **Leakage ignored in transformers.** Real coupling `k<1` always.


## 7.8 Chapter summary

- `F = Ni`, `Φ = F/ℛ`, `ℛ = l/(μA)`, `B = Φ/A`, `H = Ni/l`, `B = μH`.
- A small air gap dominates reluctance: gap share exceeded 71 percent in Example 7.2.
- `L = N^2μA/l`. Stored energy `(1/2)Li^2`.
- `M = k√(L1L2)`. Aiding `L1+L2+2M`; opposing `L1+L2-2M`.
- Saturation flattens the B-H curve near 1.5-2 T. Hysteresis and eddy currents are core losses.

## 7.9 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P7.1** A coil has `N = 300`, `i = 2 A`, mean length 0.3 m, `μr = 1200`. Find `H` and linear-model `B`. Why would a real core differ? `[A]`
- **P7.2** Find reluctance for `l = 0.5 m`, `μr = 500`, `A = 4×10^-3 m^2`. `[A]`
- **P7.3** Parallel magnetic paths: reluctances `ℛ1 = 200000` and `ℛ2 = 300000 A-t/Wb` in parallel across an mmf of 600 A-t. Find the equivalent reluctance and total flux. `[A]`
- **P7.4** Coupled coils `L1 = 0.1 H`, `L2 = 0.05 H`, `M = 0.02 H` in series. Find the equivalent inductance for aiding and for opposing connection. `[A]`
- **P7.5** Find the mmf dropped across a 1 mm air gap at flux density 0.8 T. `[A]`

**Section B — standard.**
- **P7.6** Apply 600 A-t to the core of P7.2. Find flux and flux density. `[B]`
### Tier B — Standard university mastery `[B]`

- **P7.7** Find inductance for `N = 400`, `μr = 600`, `A = 10^-3 m^2`, `l = 0.2 m`. `[B]`
- **P7.8** Coils have `L1 = 0.2 H`, `L2 = 0.45 H`, `k = 0.9`. Find mutual inductance. `[B]`
- **P7.9** Flux is 2 mWb through 2×10<sup>-3</sup> m<sup>2</sup>. Find flux density. `[B]`
- **P7.10** A coil has `N = 100`, `i = 1 A`, `l = 0.3 m`, `μr = 800`, `A = 2×10^-3 m^2`. Find flux. `[B]`
- **P7.11** Iron path: `l = 0.3 m`, `μr = 800`, `A = 3×10^-4 m^2`. Find the path reluctance. `[B]`
- **P7.12** Permeances `℘1 = 1/100000` and `℘2 = 1/250000 Wb/A-t` in parallel. Find the equivalent reluctance. `[B]`
- **P7.13** Gapped core: iron `le = 0.4 m`, `μr = 1000`; gap `lg = 0.5 mm`; `A = 4×10^-4 m^2`; `N = 250`. Find L. `[B]`

**Section C — extension.**
- **P7.14** For P7.8 coils in series opposition, find total inductance. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P7.15** An air gap carries `B = 1 T`. Find `H` in the gap and explain the design consequence. `[C]`
- **P7.16** `M = 0.12 H`, `L1 = 0.09 H`, `L2 = 0.25 H`. Find `k`. `[C]`
- **P7.17** A 500-turn coil on a core of reluctance 200000 A-t/Wb carries 1.5 A. Find the flux, the inductance, and the stored energy. `[C]`
- **P7.18** Derive the series-aiding equivalent inductance `Leq = L1 + L2 + 2M` from the coupled terminal equations. `[C]`
- **P7.19** Design: on the gapped core of the inductance problem (`ℛi + ℛg = 1790000 A-t/Wb`), choose N for L = 10 mH. `[C]`

- **P7.20** Coils `L1 = 0.1 H`, `L2 = 0.4 H`. A measurement claims `M = 0.25 H`. Prove it impossible by evaluating stored energy at the minimising current pair. `[C]`
- **P7.21** Repeat the two-mesh coupled-coil example of Section 7.6.1 with the secondary coil reversed (dots opposing), same mesh references. Find mesh currents and load voltage, and comment on magnitude versus the aiding case. `[C]`
Answers to all problems are in Appendix C.

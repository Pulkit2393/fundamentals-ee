# Appendix C — Formula Handbook and Solved Answer Key

Handbook half; problem answers are original and were computed with Python (sympy/cmath) before writing.

## C.0 How to use this appendix

Part 1 collects every formula in the book, chapter by chapter. Part 2 keys every end-of-chapter problem. Work problems from the chapter statements first. Use this appendix to check method and units, not to replace attempts.

## C.1 Formula handbook by chapter

### Chapter 0 — Toolkit
- Complex: `M=√(a^2+b^2)`, `a=M cos θ`, `b=M sin θ`, `M∠θ = M(cos θ + j sin θ)`.
- Cramer (2x2): `D=a1 b2-a2 b1`, `x=(c1 b2-c2 b1)/D`, `y=(a1 c2-a2 c1)/D`.
- First order: `x(t)=x_final+(x0-x_final) e^(-t/T)`. Charge `q=∫ i dt`; energy `w=∫ p dt`.
- Second order: `α` vs `ω0`; `ωd=√(ω0^2-α^2)` when underdamped.

### Chapter 1 — DC laws
- `v=iR`, `G=1/R`, `R=ρl/A`, `R2=R1[1+α(T2-T1)]`.
- Series `R_eq=ΣR`. Parallel `G_eq=ΣG`, two-branch `R1 R2/(R1+R2)`.
- Voltage division `V2=V R2/(R1+R2)`. Current division `I1=I R2/(R1+R2)`.
- Power forms `P=VI=I^2 R=V^2/R`. Energy `w=Pt` (steady DC).

### Chapter 2 — Theorems
- Superposition: independent sources one at a time; powers never superpose.
- Thevenin: `Vth` (open circuit) series `Rth`. Norton: `IN=Vth/Rth` parallel `RN=Rth`.
- Max power: `RL=Rth`, `P_max=Vth^2/(4 Rth)`.
- Source transform: `V` series `R` equals `V/R` parallel `R`.
- Delta to star divide by 3 (balanced). Star to delta multiply by 3.
- Unbalanced Δ→Y: `ZA = ZAB·ZCA/(ZAB+ZBC+ZCA)`, `ZB = ZBC·ZAB/(sum)`, `ZC = ZCA·ZBC/(sum)` — corner products over the perimeter sum (Chapter 2, Worked Example 2.10).

### Chapter 3 — Transients
- Continuity: `v_C` and `i_L` cannot jump.
- RC: `T=RC`. RL: `T=L/R` (R = Thevenin resistance at the element).
- Series RLC: `α=R/(2L)`, `ω0=1/√(LC)`. Parallel RLC: `α=1/(2RC)`.
- Critical series `R=2 √(L/C)`; parallel `R=(1/2) √(L/C)`.

### Chapter 4 — Sinusoidal steady state
- Sine values: `Vrms=Vm/√(2)`, `Vavg=2Vm/π`, form factor 1.1107, peak factor 1.4142.
- `Z_R=R`, `Z_L=j ω L`, `Z_C=-j/(ω C)`, `X_L=2 π f L`, `X_C=1/(2 π f C)`.
- Series `Z=R+j(X_L-X_C)`. Parallel: add admittances `Y=1/Z`.
- `pf=cos(φ)`, lagging inductive, leading capacitive.

### Chapter 5 — Power and resonance
- `P=Vrms Irms cos(φ)`, `Q=Vrms Irms sin(φ)`, `S=Vrms Irms`.
- Complex power `S=V I* = P+jQ`.
- Correction: `Q_C=P(tan(φ1)-tan(φ2))`, `C=Q_C/(ω V^2)`.
- Resonance `f0=1/(2 π √(LC))`. Series `Q=(1/R) √(L/C)`, `BW=f0/Q`.
- Parallel `Q_p=R_p/√(L/C)`.

### Chapter 6 — Three phase
- Star: `V_L=√(3) V_ph`, `I_L=I_ph`. Delta: `V_L=V_ph`, `I_L=√(3) I_ph`.
- Balanced `P=√(3) V_L I_L cos(φ)=3 V_ph I_ph cos(φ)`.
- Two wattmeters: `W1+W2=P`, `tan(φ)=√(3)(W2-W1)/(W1+W2)`.

### Chapter 7 — Magnetics
- `B=μ H`, `μ=μ0μr`, `μ0=4π×10^-7`.
- `L=N^2 μ A/l`. Stored energy `(1/2) L i^2`.
- Coupling `M=k √(L1 L2)`. Aiding `L1+L2+2M`; opposing `L1+L2-2M`.

### Chapter 8 — Transformers
- EMF `E=4.44 f Φ_m N`. Ratio `E1/E2=N1/N2=a`.
- OC test: `R_c=V^2/Pc`. SC test: `R_eq=Psc/Isc^2`, `Zeq=Vsc/Isc`.
- Regulation approx `R% cos(φ) ± X% sin(φ)`.
- Efficiency `η=Pout/(Pout+Pcore+x^2 Pcu_FL)`. Max at `x^2 Pcu_FL=Pcore`.

### Chapter 9 — DC machines
- Force `F=Bil`. Motional emf `e=Blv`. Identity `Fv=ei`.
- Generator `Eg=(P/A) Φ Z N/60`.
- Motor `V=Eb+Ia Ra`, `Pm=Eb Ia=T ω`.

### Chapter 10 — Induction motors
- `ns=120f/P`, `s=(ns-nr)/ns`, rotor freq `s f`.
- `Pcu_r=s Pg`, `Pm=(1-s) Pg`, `T=Pg/ω_s`.
- Star start: line current and torque each 1/3 of DOL values.

### Chapter 11 — Synchronous and special
- `f=PN/120`, `N=120f/P`.
- Stepper step angle: VR `360/(m Nr)`; hybrid (unipolar or bipolar) `360/(2 m Nr)`.
- Synchronous phasor: `Ef = V + j Ia Xs` (generator convention).
- Power-angle: `P3ph = (3 Vph Ef/Xs) sin δ`; stiffness `dP/dδ = Pmax cos δ`.

### Chapter 12 — Measurements and safety
- Shunt `Rsh=Im Rm/(I-Im)`. Multiplier `Rmult=V/Im-Rm`.
- Wattmeter `P=VI cos(φ)`. Energy `kWh=rev/K`.
- Protection rating: above load current, below conductor damage current.

- Wheatstone bridge: balance `R1/R2 = R3/Rx`, so `Rx = R2·R3/R1`.
- Touch voltage (body in parallel with earth): `Vtouch = Ifault × (RE ∥ Rbody)`, `Ibody = Vtouch/Rbody`.

### Appendix A — Bridge constants
- Diode Si drop approx 0.7 V; LED approx 2 V.
- Rectifier averages: half-wave `Vm/π`, full-wave `2Vm/π`.
- BJT `IC=βIB`; CE gain approx `-gm RC`, `gm=IC/VT`, `VT approx 25 mV`.
- Op-amp inverting gain `-Rf/Rin`.

### Quick-check worked examples (formula handbook companions)

Each mini-example recomputes a handbook formula with fresh numbers, so the tables can never be misapplied silently. Compute along; the answer should match before you read the final line.

**QC1 — resistance and temperature (Chapter 1).**
Copper, 10 Ω at 20°C, α = 0.00393/°C, at 75°C: `R = 10[1 + 0.00393(55)] = 12.1615 Ω`.

**QC2 — maximum power (Chapter 2).**
`Vth = 20 V`, `Rth = 8 Ω`: `Pmax = Vth^2/4Rth = 400/32 = 12.5000 W` at `RL = 8 Ω`.

**QC3 — RL time constant (Chapter 3).**
`L = 0.5 H`, `R = 10 Ω`: `τ = L/R = 0.0500 s`. Current reaches 63.21 percent of final value in one τ.

**QC4 — series RL power (Chapter 4).**
`R = 30 Ω`, `XL = 40 Ω`, 230 V: `Z = 50 Ω`, `I = 4.6000 A`, `P = I^2R = 634.8000 W`, pf = 0.6000 lagging.

**QC5 — resonance (Chapter 5).**
`L = 0.1 H`, `C = 25.3303 µF`: `f0 = 1/(2π√(LC)) = 100.0000 Hz`; with `R = 10 Ω`, `Q = 6.2832`, bandwidth `15.9155 Hz`.

**QC6 — balanced star power (Chapter 6).**
400 V line, `Zph = 16 + j12 Ω`: `Iph = 11.5470 A`, `P = 3·Iph^2·16 = 6.4000 kW`.

**QC7 — gap inductance (Chapter 7).**
`N = 200`, `A = 5×10^-4 m^2`, `g = 1 mm`: `L = N^2μ0A/g = 0.0251 H` (0.0251327 H unrounded).

**QC8 — transformer regulation (Chapter 8).**
R% = 5.0000, X% = 8.6603, pf 0.8 lagging: `regulation ≈ 5(0.8) + 8.6603(0.6) = 9.1962%`.

**QC9 — DC machine torque (Chapter 9).**
`Eb = 220 V`, `Ia = 50 A`, 1500 rpm: `Pm = 11000 W`, `T = 11000/157.0796 = 70.0282 N·m`.

**QC10 — slip split (Chapter 10).**
`Pg = 10 kW`, `s = 0.04`: rotor copper `400.0000 W`; mechanical `9600.0000 W`.

**QC11 — alternator speed (Chapter 11).**
8 poles, 50 Hz: `N = 120×50/8 = 750.0000 rpm`.

**QC12 — illuminance (Chapter 12).**
400 cd at 4 m: `E = 400/16 = 25.0000 lux`; at 8 m, `6.2500 lux`.

### Unit conversions worth memorising

- 1 HP (imperial) = 746 W. 1 kWh = 3.6 MJ.
- 1 mile = 1.609 km; 1 inch = 25.4 mm; 1 foot = 0.3048 m.
- Angular speed: rpm × 2π/60 = rad/s. 1500 rpm = 157.0796 rad/s.
- Frequency: ω = 2πf. 50 Hz ↔ 314.1593 rad/s.
- Temperature: °C to K adds 273.15. Resistance temperature law uses differences, so °C intervals equal kelvin intervals.
- φ angles: cos φ = P/S; sin φ = Q/S; tan φ = Q/P. Keep the power triangle beside every calculation.

### Formula selection heuristics

- "Maximum power to load" → Thevenin match (Chapter 2).
- "Initial current/voltage after switching" → continuity rules (Chapter 3).
- "Average power under sinusoid" → ½VmIm·cos(angle between them) or Vrms·Irms·cos (Chapter 4).
- "Sharply tuned / selective" → resonance Q and bandwidth (Chapter 5).
- "Balanced three-phase" → per-phase reduction, ×3 (Chapter 6).
- "Iron saturates / gap added" → reluctance with B-H check (Chapter 7).
- "Peak efficiency load" → losses equal condition (Chapter 8).
- "Torque at speed" → developed power divided by ω (Chapters 9-10).
- "Exact speed regardless of load" → synchronous relations (Chapter 11).
- "Meter range extension" → shunt/multiplier factors (Chapter 12).
Heuristic first, formula second, substitution third. That order prevents most avoidable errors.

### Quick-check conversions (second set)

**QC13 — horsepower to watts.** 5 HP motor input class: `5 × 746 = 3730.0000 W`.
### Revision workflow

1. Read the chapter summary box aloud. Mark any line you cannot explain.
2. Re-derive that line from the handbook formula (Appendix C.1).
3. Solve one quick-check (QC) with the book closed.
4. Attempt the chapter problems; check against the answer key (C.2).
5. For numerical chapters, verify power balance or its analogue before moving on.
This loop converts reading time into assessment readiness efficiently. Formula memorisation without the QC drill decays within days; drilled routes persist.

### Independent cross-check habit

Every QC value above was computed twice by independent routes inside its chapter (density vs circuit energy, Vth vs short-circuit current, two torque divisions). Adopt the habit: any answer computed by a second route in the margin is nearly error-proof. Time spent checking one line beats re-deriving five.

### Error-pattern index

- Line/phase confusion → Chapter 6 clinic (Section 6.7.4).
- Continuity violations at t = 0+ → Chapter 3 clinic (Section 3.6.5).
- VA for W substitution → Chapters 4–5, 8 clinic.
- OC/SC test swap → Chapter 8 clinic (Section 8.8.3).
- Slip language on synchronous machines → Chapter 11 clinic (Section 11.4.3).
- CT secondary open-circuit → Chapter 12 clinic (Section 12.7.3).
Review the matching clinic before re-attempting failed problems. Clinics exist because errors repeat predictably.

### Pre-assessment checklist

- Can I state every symbol with units before computing? (Chapter 0)
- Did I choose series (impedance) or parallel (admittance) language deliberately? (Chapter 4)
- Does generated power equal absorbed power in my solution? (Chapter 2)
- Did I check saturation, stability margin, or thermal limit where relevant? (Chapters 7–10)
- Are answers in watts, vars and VA kept distinct? (Chapters 5, 8)
Tick each line against the matching chapter clinic. Prepared candidates rehearse the checklist, not just the formulae.

### Final revision circuit

1. Recompute QC1–QC13 closed-book; mark misses.
2. Re-read only the clinics matching each miss (error-pattern index).
3. Re-attempt the corresponding chapter problems (answer key C.2).
4. Verify one power balance and one energy audit by hand.
Answered drills persist; merely read ones decay. The circuit takes under an hour per chapter and compounds across the book.

### Cross-chapter constants worth keeping

- √2 = 1.4142 (rms conversions, √3 partner values)
- √3 = 1.7321 (three-phase geometry)
- ln2 = 0.6931 (half-lives: t½ = 0.6931τ)
- e<sup>-1</sup> = 0.3679 (one-time-constant landmarks)
- π = 3.1416 (ω = 2πf; 50 Hz → 314.1593 rad/s)
- 2π/60 = 0.1047 (rpm → rad/s: 1500 rpm = 157.0796 rad/s)
Constants carried to four decimals cost nothing and prevent rounding cascades in chained machine calculations.

### Completion checklist for the book

- Chapter 0 toolkit before Chapter 1 (no assumed prerequisites).
- Every chapter problems attempted against the C.2 answer key before reading solutions logic.
- Clinics reviewed after each problem set (error-pattern index).
- Appendix B experiments predicted before wiring (Appendix B bench-predictions and report-prediction-columns extended studies).
- Portal sims and quizzes used per chapter QR panels.
The book is engineered so that this checklist, followed honestly, substitutes for external coaching material.

### Index of worked examples by chapter

CH00: Worked Examples 0.1–0.18 (18). CH01: Worked Examples 1.1–1.9, 1.11, 1.12, 1.14, 1.16, 1.18, 1.20, 1.21 (16). CH02: Worked Examples 2.1–2.14, 2.12, 2.17–2.20 (15). CH03: Worked Examples 3.1–3.12, 3.11, 3.12, 3.14, 3.17–3.19, 3.21 (16). CH04: Worked Examples 4.1–4.15, 4.17–4.23 (16). CH05: Worked Examples 5.1–5.15 (15). CH06: Worked Examples 6.1–6.10, 6.13, 6.15–6.18 (14). CH07: Worked Examples 7.1–7.11, 7.10, 7.17–7.20 (13). CH08: Worked Examples 8.1–8.13, 8.15, 8.18, 8.20–8.22 (16).

CH09: Worked Examples 9.1–9.10, 9.11, 9.14, 9.15, 9.17 (13). CH10: Worked Examples 10.1–10.8, 10.11–10.15 (12). CH11: Worked Examples 11.1–11.14 (14). CH12: Worked Examples 12.1–12.7, 12.10–12.15, 12.21, 12.22, 12.24, 12.26–12.28 (18). Appendix A: Worked Examples A.1–A.11, A.10, A.12, A.13, A.15–A.19, A.21–A.24 (20). Appendix B: Worked Examples B.1–B.9 (9). Appendix C: QC1–QC13 (13). Labels are stable within each file; numbers retired with cut duplicate drills are simply absent. Use find-on-page in the PDF for any value.


## C.2 Answer key (all values computed in Python before writing)

Authorship note: every problem statement in Chapters 0-12 and Appendix A is newly written for this book. Only standard problem archetypes (textbook-style quantities) are shared with the wider literature. Values below come from the chapter calculation scripts (sympy/cmath verified).

### Chapter 0 problems

- **P0.1**: 13.6808 - j37.5877
- **P0.2**: 1 + j0
- **P0.3**: 60 degrees
- **P0.4**: (a) 35.36 V rms (b) 325.3 V peak
- **P0.5**: XL → ∞, XC → 0; series RC tends to pure R
- **P0.6**: undefined (0∠θ is the zero phasor at every θ)
- **P0.7**: 7.3324 + j3.6608 = 8.1955 angle 26.5313 deg
1. Formula: Add rectangular components, then convert: magnitude and angle from the sums.
2. Substitution: `6∠-40° = 4.60 - j3.86`; `8∠70° = 2.74 + j7.52`; sum `7.3324 + j3.6608 = 8.1955∠26.5313°`
- **P0.8**: j5.0 = 5.0 angle 90.0 deg
1. Formula: Divide magnitudes, subtract angles: `10∠60° / 2∠-30°`.
2. Substitution: `= 5∠90° = j5.0`
- **P0.9**: x = 3.6000, y = 2.6000
1. Formula: Cramer's rule: determinant `D = 3×4 − 2×1 = 10`; replace columns in turn.
2. Substitution: `x = (16×4 − 2×14)/10 = 3.6`; `y = (3×14 − 1×16)/10 = 2.6`
- **P0.10**: x = 2, y = 3
1. Formula: Determinant `D = 2×3 − 1×1 = 5`.
2. Substitution: `x = (7×3 − 11×1)/5 = 2`, `y = (2×11 − 1×7)/5 = 3`
- **P0.11**: resistance, Ω (ohm) — instance: 3 V / 2 A = 1.5000 Ω
1. Formula: Dimensional identification: V/A = ohm, [M L<sup>2</sup> T<sup>-3</sup> I<sup>-2</sup>] is resistance.
2. Substitution: instance: `3 V / 2 A = 1.5000 Ω`
- **P0.12**: 0.2867 Ω
1. Formula: `R = ρL/A` for a uniform conductor.
2. Substitution: `R = 1.72×10^-8×25/1.5×10^-6 = 0.2867 Ω`
- **P0.13**: 4.3333∠27.3801°
1. Formula: Polar division: magnitudes divide, angles subtract: `13∠67.3801° / 3∠40°`.
2. Substitution: `13/3 = 4.3333`; angle `67.3801 − 40 = 27.3801°`
- **P0.14**: -80.0000 V
1. Formula: `vL = L·di/dt` at `t = 0`: `di/dt(0) = −8×50 = −400 A/s`.
2. Substitution: `vL(0) = 0.2 × (−400) = −80.0 V`
- **P0.15**: x = 3.5714, y = 2.1429
1. Formula: Determinant `D = 2×3 − (−1)×1 = 7`; Cramer numerators `Dx = 5×3 − (−1)×10 = 25`, `Dy = 2×10 − 5×1 = 15`.
2. Substitution: `x = 25/7 = 3.5714`, `y = 15/7 = 2.1429`
- **P0.16**: tau = 0.02 s; fraction = 0.6321 (63.21%)
1. Formula: Time constant `τ = R·C`; fraction charged in one τ is `1 − e^-1`.
2. Substitution: `τ = 10000 × 2×10^-6 = 0.02 s`; fraction `1 − e^-1 = 0.6321` (63.21%)
- **P0.17**: α = 250.0 /s, ω₀ = 316.2278 rad/s, ω<sub>d</sub> = 193.6492 rad/s; underdamped
1. Formula: Series RLC: `α = R/(2L)`, `ω0 = 1/√(LC)`, `ωd = √(ω0^2 − α^2)`.
2. Substitution: `α = 100/(2×0.2) = 250 /s`; `ω0 = 1/√(0.2×50×10^-6) = 316.2278 rad/s`; `ωd = 193.649 rad/s` (underdamped)

- **P0.18**: |Z| = √(R<sup>2</sup> + (ωL)<sup>2</sup>), θ = tan<sup>-1</sup>(ωL/R) (e.g. R = 3 Ω, ωL = 4 Ω: |Z| = 5.0000 Ω)
1. Formula: Polar conversion of `R + jωL`: magnitude is the root-sum-square, angle its arctangent.
2. Substitution: `|Z| = √(9 + 16) = 5.0000 Ω` for the instance; `θ = tan^-1(ωL/R)`
- **P0.19**: R = 2 kΩ, C = 1 µF (τ = 2×10<sup>3</sup> × 1×10<sup>-6</sup> = 2 ms)
1. Formula: `τ = R·C` with R in ohms and C in farads.
2. Substitution: `2000 × 1×10^-6 = 0.002 s = 2 ms`
### Chapter 1 problems

- **P1.1**: I = 4.0 A, P = 192.0 W
- **P1.2**: 1.72 ohm
- **P1.3**: 6.2 ohm
- **P1.4**: supply current → 12.0000 A; load voltage → 0
- **P1.5**: positive (absorbed): p = +VI by the passive convention
- **P1.6**: 3.5714 V
1. Formula: Loaded divider: the lower arm is the track section in parallel with the load.
2. Substitution: `Rlow = 2000∥10000 = 1666.6700 Ω`; `V = 10×1666.6700/(3000 + 1666.6700) = 3.5714 V`
- **P1.7**: 6.0000 A (4 Ω), 4.0000 A (6 Ω), 2.0000 A (12 Ω)
1. Formula: Parallel branches share one voltage; conductances add: `V = Itotal/Gtotal`.
2. Substitution: `G = 0.25 + 0.1667 + 0.0833 = 0.5000 S`; `V = 24.0000 V`; branches `6.0000`, `4.0000`, `2.0000 A`
- **P1.8**: 5.0 kWh
1. Formula: Energy: `E = P·t` with t in hours for kWh.
2. Substitution: `E = 1 kW × 5 h = 5.0 kWh`
- **P1.9**: 12.0 V
1. Formula: KVL around the loop: rises equal drops, `18 = 6 + V_rem`.
2. Substitution: `V_rem = 18 − 6 = 12.0 V`
- **P1.10**: 16.0000 V
1. Formula: Voltage divider over the 6 Ω piece: `24 × 6/(3 + 6)`.
2. Substitution: `24 × 6/9 = 16.0 V`
- **P1.11**: I = 0.8000 A; V6 = 4.8000 V
1. Formula: Net emf around the loop: `12 − 4 = 8 V`; current `I = emf/Rtotal`.
2. Substitution: `I = 8/10 = 0.8000 A`; `V6 = 0.8000×6 = 4.8000 V`
- **P1.12**: VA = 15.4545 V; VB = 6.3636 V
1. Formula: Nodal equations at A and B (two unknowns, no supernode needed).
2. Substitution: `3VA − VB = 40` and `−VA + 4VB = 10` give `VA = 170/11 = 15.4545 V`, `VB = 6.3636 V`
- **P1.13**: I = 2.3077 A, VL = 46.1538 V, Pcable = 4.2604 W
1. Formula: Series loop `I = V/(RL + Rcable)`; `VL = I·RL`; `Pcable = I^2·Rcable`.
2. Substitution: `I = 48/20.8 = 2.3077 A`; `VL = 2.3077×20 = 46.1538 V`; `Pcable = 2.3077^2×0.8 = 4.2604 W`
- **P1.14**: i1 = 2.2727 A, i2 = 0.4545 A
1. Formula: Mesh equations (both clockwise, shared 3 Ω): `5i1 − 3i2 = 10` and `−3i1 + 4i2 = −5` (mesh-2 source opposes clockwise travel — a drop).
2. Substitution: from mesh 2, `i1 = (4i2 + 5)/3`; in mesh 1: `5(4i2+5)/3 − 3i2 = 10` gives `11i2 = 5`, `i2 = 0.4545 A`, `i1 = 2.2727 A`
- **P1.15**: VL = 11.3684 V; IL = 1.8947 A; PL = 21.5402 W; η = 20.3008%
1. Formula: Ladder reduction from the load end: `Rdown = 2 + 6 = 8 Ω`; parallel `8∥6 = 3.4286 Ω`; source current `Itot = 24/(2 + 3.4286)`.
2. Substitution: `Itot = 24/5.4286 = 4.4211 A`; shunt voltage `24 − 2×4.4211 = 15.1579 V`; `IL = 15.1579/8 = 1.8947 A`; `VL = 11.3684 V`; `PL = VL·IL = 21.5402 W`; `η = 21.5402/(24 × 4.4211) = 20.3008%` (the 6 Ω shunt and both 2 Ω arms take the rest).
- **P1.16**: I1 = Is·R2/(R1 + R2) (e.g. Is = 5 A, R1 = 6 Ω, R2 = 4 Ω: I1 = 2.0000 A)
1. Formula: Parallel branches share voltage `V`: `I1 = V/R1`, `I2 = V/R2`, `Is = I1 + I2`; eliminate V.
2. Substitution: `V = Is·(R1R2/(R1+R2))`; `I1 = V/R1 = Is·R2/(R1+R2) = 5×4/10 = 2 A`
- **P1.17**: R = 52.9000 Ω; P = 756.1437 W (constant-R assumption)
1. Formula: `R = V^2/P` at rating; then `P = V^2/R` at 200 V.
2. Substitution: `R = 230^2/1000 = 52.9 Ω`; `P = 200^2/52.9 = 756.1437 W`

- **P1.18**: d = 0.5917 mm
1. Formula: `R = ρL/A` gives `A = ρL/R`; diameter from `A = πd^2/4`.
2. Substitution: `A = 1.1×10^-6×2/8 = 2.75×10^-7 m^2`; `d = √(4A/π) = 0.5917 mm`
- **P1.19**: load +45.0000 W absorbed, source −45.0000 W absorbed; sum 0
1. Formula: Loop current `I = 15/5 = 3 A`; load absorbs `I^2R`; source absorbs `−15I` (delivering).
2. Substitution: `P_load = 9×5 = 45 W`; `P_source(absorbed) = −15×3 = −45 W`; sum `0`
### Chapter 2 problems

- **P2.1**: I = 1.3333 A, V<sub>load</sub> = 13.3333 V
- **P2.2**: 1.0 A
- **P2.3**: I<sub>N</sub> = 6.0 A in parallel with 3 ohm
- **P2.4**: ideal voltage source Vth; Isc = Vth/Rth → ∞ (bounded only by real source resistance)
- **P2.5**: dependent sources are part of the network (linearity is preserved only with them present in each sub-problem)
- **P2.6**: Vth = 24.0 V, Rth = 6.0 Ω
1. Formula: Open-circuit (removable 3 Ω load removed): `Vth = 24 V` (no current in the 6 Ω feed, so no drop); `Rth = 6 Ω` (source shorted, load removed).
2. Substitution: `Vth = 24.0 V`, `Rth = 6.0 Ω` (check: load current `24/(6+3) = 2.6667 A`)
- **P2.7**: Vth = 4.5000 V, Rth = 1.5000 Ω
1. Formula: Open circuit KCL at A gives Vth; test-source conductance sum gives Rth (source shorted).
2. Substitution: `VA(1/6 + 1/4 + 0.25) = 18/6 = 3` gives `VA = 4.5 V`; `Rth = 1/(0.6667) = 1.5 Ω`
- **P2.8**: 20.0 V
1. Formula: Divider: `V = 30 × 6/(3+6)`.
2. Substitution: `V = 20.0 V`
- **P2.9**: 6.0 V
1. Formula: Single-source divider: `V = 9 × 4/(2+4)`.
2. Substitution: `V = 6.0 V`
- **P2.10**: 30 ohm per arm
1. Formula: Balanced star→delta: each delta branch is three times a star arm.
2. Substitution: `3 × 10 = 30 Ω` per arm
- **P2.11**: 8.5714 V
1. Formula: Nodal: `(VA − 12)/2 + (VA − 6)/1 + VA/4 − 3 = 0`.
2. Substitution: `VA(0.5 + 1 + 0.25) = 6 + 6 + 3 = 15`; `VA = 15/1.75 = 8.5714 V`
- **P2.12**: VA = 10.5263 V
1. Formula: Superposition — each source alone with the other shorted; `VA = VA1 + VA2`.
2. Substitution: `VA1 = 20×(5∥2)/(4+5∥2) = 5.2632 V`; `VA2 = 10×(5∥4)/(2+5∥4) = 5.2632 V`; `VA = 10.5263 V`
- **P2.13**: forward V2 = 6.4000 V; reverse V1 = 2.4615 V; Zt = 4.0000 Ω both ways
1. Formula: Forward: input `8/(1+4) = 1.6 A`, output `1.6×4 = 6.4 V`. Reverse: input `8/(9+4)` A, output `8×4/13 = 2.4615 V`. Transfer impedance (shared arm) is 4 Ω both ways.
2. Substitution: forward `Zt = 6.4/1.6 = 4 Ω`; reverse `Vout = 8×4/13 = 2.4615 V`, `Zt = 2.4615/(8/13) = 4 Ω`
Note: voltage gains differ (0.8000 forward, 0.3077 reverse); reciprocity equates transfer impedances, not voltage gains.
- **P2.14**: P<sub>max</sub> = 4.5 W at R<sub>L</sub> = 8 ohm
1. Formula: Maximum power transfer: `RL = Rth`; `Pmax = Vth^2/(4·Rth)`.
2. Substitution: `Pmax = 144/32 = 4.5 W` at `RL = 8 Ω`
- **P2.15**: V<sub>A</sub> = 7.0588 V
1. Formula: KCL at A: `(VA−15)/5 + VA/10 + VA/8 = 0`, so `VA·(1/5+1/10+1/8) = 15/5`.
2. Substitution: `VA = 3/0.425 = 7.0588 V`
- **P2.16**: VA = 8.1818 V, VB = -1.8182 V
1. Formula: Supernode: `VA − VB = 10` and combined KCL `(VA − 12)/3 + VA/5 + VB/5 = 0`.
2. Substitution: `VA(1/3 + 2/5) = 12/3 + 10/5 = 6`; `VA = 8.1818 V`, `VB = −1.8182 V`
- **P2.17**: Rth = -10.0000 Ω (Voc = Isc = 0; ratio 0/0 undefined)
1. Formula: Test source: `itest = vtest/10 − 0.2·vtest`; `Rth = vtest/itest`.
2. Substitution: `itest = −0.1·vtest`; `Rth = −10 Ω` (negative resistance: the dependent source delivers power)

- **P2.18**: RL = Rth (derivative zero at RL = Rth; e.g. Vth 20 V, Rth 2 Ω: PL,max = 50.0000 W)
1. Formula: `dPL/dRL = 0` on `Vth^2·RL/(Rth+RL)^2` gives `(Rth+RL)^2 − 2RL(Rth+RL) = 0`, i.e. `RL = Rth`.
2. Substitution: `PL,max = Vth^2/(4Rth) = 400/8 = 50.0 W` at `RL = Rth`
- **P2.19**: RL = 18.0000 Ω; P = 18.0000 W
1. Formula: Efficiency `η = RL/(RL + Rth) ≥ 0.9` gives `RL ≥ 9·Rth = 18 Ω`; power `PL = Vth^2RL/(Rth+RL)^2`.
2. Substitution: `PL = 400×18/20^2 = 18.0 W`
- **P2.20**: i1 = 2.3529 A, i2 = 0.5882 A
1. Formula: Mesh equations: `5i1 − 3i2 = 10` and `−3i1 + 4i2 + 2i1 = 0` (dependent source opposes clockwise mesh-2 travel — a drop).
2. Substitution: `−i1 + 4i2 = 0` gives `i1 = 4i2`; `20i2 − 3i2 = 10` gives `i2 = 0.5882 A`, `i1 = 2.3529 A`
### Chapter 3 problems

- **P3.1**: 0.5413 A
- **P3.2**: 7.5854 V
- **P3.3**: 0.8647 (86.47%)
- **P3.4**: vC(0+) = vC(0-); vC(∞) = 0 (source-free discharge)
- **P3.5**: 9.0000 J (all dissipated in R)
- **P3.6**: 4.3233 V
1. Formula: Charging from zero: `vC(t) = Vs(1 − e^(−t/RC))`, `τ = RC`.
2. Substitution: `τ = 1000 × 10^-5 = 10 ms`; `vC(20 ms) = 5(1 − e^-2) = 4.3233 V`
- **P3.7**: 0.4852 A
1. Formula: Source-free decay: `i(t) = I0·e^(−t/τ)`, `τ = L/R`.
2. Substitution: `τ = 0.1/10 = 10 ms`; `i(5 ms) = 0.8·e^-0.5 = 0.4852 A`
- **P3.8**: 9.057 V
1. Formula: Step response between limits: `vC = V∞ + (vC0 − V∞)e^(−t/τ)`.
2. Substitution: `τ = 2000 × 50×10^-6 = 0.1 s`; `vC(τ) = 12 − 8e^-1 = 9.057 V`
- **P3.9**: 2.5285 A
1. Formula: Current rises to `V/R`: `i(t) = (V/R)(1 − e^(−t/τ))`, `τ = L/R`.
2. Substitution: `τ = 0.3/6 = 0.05 s`; `i(τ) = 4(1 − e^-1) = 2.5285 A`
- **P3.10**: s1 = -20.0806 /s, s2 = -4979.9194 /s
1. Formula: `s^2 + 2αs + ω0^2 = 0` with `α = R/2L = 2500`, `ω0^2 = 100000`.
2. Substitution: `s = −2500 ± √(2500^2 − 100000) = −2500 ± 2479.9194` giving `−20.0806` and `−4979.9194 /s`
- **P3.11**: 3.1606 V
1. Formula: `τ = RC = 0.01 s`; `vC = 5(1 − e^(−t/τ))` at `t = τ`.
2. Substitution: `5(1 − e^(−1)) = 3.1606 V`
- **P3.12**: s<sup>2</sup> + 200s + 100000 = 0; roots -100 ± j300 /s (underdamped)
1. Formula: `det(sI − A) = s^2 + (R/L)s + 1/(LC)` with `A = [[0, 1/C],[−1/L, −R/L]]`.
2. Substitution: `s^2 + 200s + 100000 = 0`; `s = −100 ± √(10000 − 100000) = −100 ± j300`
- **P3.13**: α = 200.0, ω₀ = 316.2278 rad/s, ω<sub>d</sub> = 244.949 rad/s; underdamped
1. Formula: Series RLC: `α = R/(2L)`, `ω0 = 1/√(LC)`, `ωd = √(ω0^2−α^2)` (α < ω0: underdamped).
2. Substitution: `α = 40/0.2 = 200 /s`; `ω0 = 316.2278 rad/s`; `ωd = 244.949 rad/s`
- **P3.14**: α = 200.0, ω₀ = 1000.0 rad/s, ω<sub>d</sub> = 979.7959 rad/s; underdamped
1. Formula: Parallel RLC: `α = 1/(2RC)`, `ω0 = 1/√(LC)`, `ωd = √(ω0^2−α^2)` (underdamped).
2. Substitution: `α = 1/(2×250×10^-5) = 200 /s`; `ω0 = 1000 rad/s`; `ωd = 979.7959 rad/s`
- **P3.15**: τ = 0.4700 s, i0 = 2.4000 mA, vC(0.5) = 8.2832 V
1. Formula: `τ = RC`; `i0 = V0/R`; `vC(t) = V0·e^(−t/τ)`.
2. Substitution: `τ = 10000×47×10^-6 = 0.4700 s`; `i0 = 24/10000 = 2.4000 mA`; `vC(0.5) = 24e^(−0.5/0.47) = 8.2832 V`
- **P3.16**: A = -0.5 A
1. Formula: Underdamped current `i(t) = e^(−αt)(C1·cos ωdt + A·sin ωdt)`. With `i(0) = 0` the cosine coefficient vanishes (`C1 = 0`); `A = −0.5 A` is the sine coefficient, fixed by the slope condition `di/dt(0+) = −vC(0)/L = −150 A/s` divided by `ωd = 300 rad/s`.
2. Substitution: With vC0 = 15 V in the Example 3.6 circuit, `A = -0.5 A`
- **P3.17**: i(t) = 3.0000 - 2.0000e<sup>-20t</sup> A; tau = 0.0500 s, Iss = 3.0000 A
1. Formula: Complete response `i = Iss + (i0 − Iss)e^(−t/τ)`, `τ = L/R`.
2. Substitution: `Iss = 24/8 = 3 A`; `τ = 0.4/8 = 0.05 s`; `i = 3 − 2e^(−20t) A`

- **P3.18**: i(t) = i(0)e<sup>−t/τ</sup>, τ = L/R (e.g. L = 0.1 H, R = 10 Ω: τ = 0.0100 s)
1. Formula: Separate variables: `di/i = −(R/L)dt`; integrate with `i(0+) = i(0−)`.
2. Substitution: `ln i = −(R/L)t + const`; `τ = 0.1/10 = 0.0100 s` is the 63.2% decay time
- **P3.19**: R = 178.8854 Ω
1. Formula: Critical: `α = ω0`, i.e. `R = 2√(L/C)`.
2. Substitution: `R = 2√(0.2/25×10^-6) = 2√8000 = 178.8854 Ω`
### Chapter 4 problems

- **P4.1**: 120.2082 V
- **P4.2**: 15.708 ohm
- **P4.3**: 159.1549 ohm
- **P4.4**: I = 6.0 A, in phase (0 deg)
- **P4.5**: series RL → R (pure resistance); series RC → ∞ (capacitor opens)
- **P4.6**: leads by 90°; Q absorbed is negative (delivers vars)
- **P4.7**: |Z| = 40.0 ohm, I = 2.5 A, pf = 0.6 lagging
1. Formula: `Z = R + jXL`; `|Z| = √(R^2+XL^2)`; `I = V/|Z|`; `pf = R/|Z|` (lagging).
2. Substitution: `|Z| = √(24^2+32^2) = 40.0 Ω`; `I = 2.5 A`; `pf = 0.6 lagging`
- **P4.8**: Z = 11.3137 angle -45.0 deg, I = 4.4194 angle 45.0 deg
1. Formula: `Z = 8 + j(6−14) = 8 − j8`; `I = 50∠0°/Z`.
2. Substitution: `Z = 11.3137∠-45° Ω`; `I = 4.4194∠45° A`
- **P4.9**: 3.6606 A
1. Formula: Pure inductor: `XL = 2πfL`; `I = V/XL`.
2. Substitution: `XL = 2π×50×0.2 = 62.83 Ω`; `I = 230/62.83 = 3.6606 A`
- **P4.10**: 3.6128 A
1. Formula: Pure capacitor: `I = V·ωC`.
2. Substitution: `I = 230 × 2π×50 × 50×10^-6 = 3.6128 A`
- **P4.11**: Vrms = 141.4214 V, Vavg = 127.324 V
1. Formula: Sine averages: `Vrms = Vm/√2`; half-cycle average `= 2Vm/π`.
2. Substitution: `Vrms = 200/√2 = 141.4214 V`; `Vavg = 127.324 V`
- **P4.12**: I = 4.0 angle -53.1301 deg A
1. Formula: `I = V/Z` with `Z = 15 + j20 = 25∠53.1301° Ω`.
2. Substitution: `I = 100∠0°/25∠53.1301° = 4.0∠-53.1301° A`
- **P4.13**: I = 2.3254∠72.3432° A
1. Formula: `Z = 30 + j(31.4159 − 125.6637) = 30 − j94.2478 Ω`, `|Z| = 98.9072 Ω`.
2. Substitution: `I = 230/98.9072 = 2.3254 A` leading (capacitive) by `72.3432°`
- **P4.14**: I = 19.6977∠-23.9625° A
1. Formula: Admittances add: `Y = 1/(3 + j4) + 1/(6 − j8) = 0.18 − j0.08 S`.
2. Substitution: `I = 100×Y`: magnitude `100×0.1970 = 19.6977 A` at `−23.9625°`
- **P4.15**: Vth = 60.9208∠29.1676° V, Zth = 2.6598 + j1.4845 Ω, I = 8.9195∠41.9872° A
1. Formula: Divider: `Vth = 120(3 + j4)/(9 + j4)`; `Zth = 6∥(3 + j4)`; then `I = Vth/(Zth + ZL)`.
2. Substitution: `Vth = 53.1959 + j29.6907 V`; `I = 6.6298 + j5.9669 A` (8.9195∠41.9872°)
- **P4.16**: 159.1549 Hz
1. Formula: Resonance: `f0 = 1/(2π√(LC))`.
2. Substitution: `f0 = 1/(2π√(0.1×10^-5)) = 159.1549 Hz`
- **P4.17**: VA = 50.0000∠0° V
1. Formula: Nodal at A: `(VA − 100)/(10 + j10) + VA/20 + VA/(j20) = 0`; total admittance `0.1 − j0.1 S`.
2. Substitution: `VA = [100/(10 + j10)]/(0.1 − j0.1) = 50.0000∠0° V`

- **P4.18**: θ = tan<sup>-1</sup>[(ωL − 1/(ωC))/R]; at resonance θ = 0° (instance R = 30, ωL − 1/(ωC) = 40: θ = 53.1301°)
1. Formula: `Z = R + j(ωL − 1/(ωC))`; angle from rectangular components; resonance zeroes the bracket.
2. Substitution: `tan^-1(40/30) = 53.1301°` for the instance; resonance bracket `= 0`
- **P4.19**: C = 67.5475 µF
1. Formula: Unity pf needs `ωL = 1/(ωC)`: `C = 1/(ω^2L)` at ω = 314.1593 rad/s.
2. Substitution: `C = 1/((314.1593)^2×0.15) = 67.5475 µF`
### Chapter 5 problems

- **P5.1**: 977.5 W
- **P5.2**: 36.8699 degrees
- **P5.3**: 159.1549 Hz
- **P5.4**: 0 W for both (reactive only)
- **P5.5**: energy oscillates between L and C; the source supplies only the loss component through Rd
- **P5.6**: S = 5000.0 VA, pf = 0.6 lagging
1. Formula: `S = √(P^2+Q^2)`; `pf = P/S`, lagging for inductive Q.
2. Substitution: `S = √(3000^2+4000^2) = 5000 VA`; `pf = 0.6 lagging`
- **P5.7**: Q<sub>C</sub> = 3000 var, C = 180.516 uF
1. Formula: Correction vars `QC = P·(tanφ1 − tanφ2)` with tanφ2 = 0 at unity; then `C = QC/(ω·V^2)`.
2. Substitution: `QC = 4000 × 0.75 = 3000 var`; `C = 180.516 µF`
- **P5.8**: Q = 5.0
1. Formula: At resonance `Q = ω0·L/R` with `ω0 = 1/√(LC)`.
2. Substitution: `ω0 = 1000 rad/s`; `Q = 1000 × 0.05/10 = 5.0`
- **P5.9**: 86.6025 W
1. Formula: `P = V·I·cosφ`.
2. Substitution: `P = 50 × 2 × cos30° = 86.6025 W`
- **P5.10**: X<sub>C</sub> = 67.7255 ohm, I = 3.3961 A
1. Formula: `XC = 1/(ωC)`; `I = V/XC`.
2. Substitution: `XC = 1/(2π×50×47×10^-6) = 67.7255 Ω`; `I = 3.3961 A`
- **P5.11**: f0 = 159.1549 Hz, Rd = 500.0000 Ω, Qp = 10.0000
1. Formula: `f0 = 1/(2π√(LC))`; `Rd = L/(RC)`; `Qp = Rd/√(L/C)`.
2. Substitution: `f0 = 159.1549 Hz`; `Rd = 0.05/(5×20×10^-6) = 500 Ω`; `Qp = 500/50 = 10`
- **P5.12**: Qc = 3457.5998 var; C = 208.0507 µF
1. Formula: `Qc = P(tanφ1 − tanφ2)`; `C = Qc/(ωV^2)`.
2. Substitution: `tanφ1 = 1.0202`, `tanφ2 = 0.3287`; `Qc = 5000×0.6915 = 3457.5998 var`; `C = 208.0507 µF`
- **P5.13**: Q = 8.0000
1. Formula: `Q = f0/BW`.
2. Substitution: `Q = 200/25 = 8.0`
- **P5.14**: 31.831 Hz
1. Formula: Bandwidth `Δf = f0/Q` using the P5.8 resonant frequency and quality factor.
2. Substitution: `Δf = 159.1549/5 = 31.831 Hz`
- **P5.15**: 100.0 V
1. Formula: At resonance the inductor voltage magnifies: `VL = Q·V`.
2. Substitution: `VL = 5 × 20 = 100.0 V`
- **P5.16**: 159.1549 Hz (same LC product 1.0e-6 as P5.3)
1. Formula: `f0 = 1/(2π√(LC))`; compare the LC product with P5.3.
2. Substitution: `f0 = 1/(2π√(0.2×5×10^-6)) = 159.1549 Hz` (same LC product 10<sup>-6</sup> as P5.3)
- **P5.17**: I<sub>before</sub> = 61.4881 A, Q<sub>C</sub> = 10000.0 var
1. Formula: Before: `I = P/(V·pf)`. Correction vars to unity: `QC = P·tanφ` with `tanφ = 1` at pf 0.7071.
2. Substitution: `I = 10000/(230 × 0.7071) = 61.4881 A`; `QC = 10000 var`

- **P5.18**: pmax = P + |S|, pmin = P − |S| (instance P = 120, Q = 160: 320.0000 W / −80.0000 W)
1. Formula: Regroup sinusoidal terms: oscillation amplitude `√(P^2 + Q^2) = |S|` about mean P.
2. Substitution: `120 ± 200` gives `320.0 W` and `−80.0 W` for the instance
- **P5.19**: C = 2533.0296 pF
1. Formula: `C = 1/((2πf0)^2·L)`.
2. Substitution: `C = 1/((2π×10^6)^2×10×10^-6) = 2533.0296 pF`
### Chapter 6 problems

- **P6.1**: 415.6922 V
- **P6.2**: I<sub>ph</sub> = 10.0 A
- **P6.3**: 3983.7169 W
- **P6.4**: 53.1301 degrees
- **P6.5**: W1 (R-line): cos(30° + 60°) = cos90° = 0
- **P6.6**: 0 A (three equal phasors 120° apart sum to zero)
- **P6.7**: 18.3294 kW
1. Formula: Balanced three-phase power: `P = √3·VL·IL·cosφ`.
2. Substitution: `P = √3 × 415 × 30 × 0.85 = 18.3294 kW`
- **P6.8**: P = 4800.0000 W, φ = 40.8934°, pf = 0.7559 lagging
1. Formula: Sum `W1 + W2 = P`; `tanφ = √3(W2 − W1)/(W1 + W2)` (W2 is the larger, B-line meter).
2. Substitution: `tanφ = √3×2400/4800 = 0.8660`; `φ = 40.8934°`; `pf = cosφ = 0.7559`
- **P6.9**: 13.8564 A
1. Formula: Delta branch current `Iph = VL/R`; line current `IL = √3·Iph`.
2. Substitution: `IL = √3 × 400/50 = 13.8564 A`
- **P6.10**: 718.8011 V
1. Formula: Star: `VL = √3·Vph`.
2. Substitution: `VL = √3 × 415 = 718.8011 V`
- **P6.11**: 17.3205 kVA
1. Formula: Apparent power `S = √3·VL·IL`.
2. Substitution: `S = √3 × 400 × 25 = 17.3205 kVA`

- **P6.12**: 17.3205 kVA
1. Formula: Open-delta capacity is `√3` times one unit rating (0.5774 = 1/√3 of the 30 kVA closed bank, or 0.866 of the two surviving units' 20 kVA total).
2. Substitution: `√3 × 10 = 17.3205 kVA`
- **P6.13**: IN = 5.0000 A
1. Formula: Neutral current is the phasor sum `IA + IB + IC` (with sign by the chosen reference direction).
2. Substitution: `(10 − 5 − j8.6603) + (−2.5 + j4.3301) = 2.5 − j4.3301`; magnitude `5.0000 A`
- **P6.14**: VNn = 46.0000∠-60° V
1. Formula: `VNn = (VA/ZA + VB/ZB + VC/ZC)/(1/ZA + 1/ZB + 1/ZC)` with VA = 230∠0° etc.
2. Substitution: numerator `23 + 23∠−120° + 11.5∠120° = 5.75 − j9.9593`; divided by `0.25 S` gives `23.0000 − j39.8372 V = 46.0000∠−60°`
- **P6.15**: 27.1739 A in that phase conductor
1. Formula: Single-phase load on one phase: `I = P/(Vph·cosφ)` in that conductor.
2. Substitution: `I = 5000/(230 × 0.8) = 27.1739 A`
- **P6.16**: W1 = 956.9219 W, W2 = 7356.9219 W, sum = 8313.8439 W
1. Formula: Two-wattmeter readings (Section 6.4 convention, W1 on the R line): `W1 = VL·IL·cos(30°+φ)`, `W2 = VL·IL·cos(30°−φ)` with `cosφ = 0.6`.
2. Substitution: `φ = 53.1301°`; `W1 = 8000·cos(83.1301°) = 956.9219 W`; `W2 = 8000·cos(-23.1301°) = 7356.9219 W`; sum `8313.8439 W`
- **P6.17**: I<sub>ph</sub> = 36.2319 A
1. Formula: Total power `P = 3·Vph·Iph·cosφ` (star), so `Iph = P/(3·Vph·cosφ)`.
2. Substitution: `Iph = 20000/(3 × 230 × 0.8) = 36.2319 A`
- **P6.18**: VL = 398.3717 V
1. Formula: `VRY = VR − VY = Vph(1.5 + j0.866) = √3·Vph∠30°`.
2. Substitution: `√3 × 230 = 398.3717 V`
- **P6.19**: IL = 180.4220 A
1. Formula: `P = √3·VL·IL·cosφ` solved for IL.
2. Substitution: `IL = 100000/(√3×400×0.8) = 180.4220 A`
### Chapter 7 problems

- **P7.1**: H = 2000 A/m, B = 3.0159 T (linear model; real core saturates well below this)
- **P7.2**: 198943.6789 A-t/Wb
- **P7.3**: Req = 120000.0000 A-t/Wb; φ = 5.0000 mWb
- **P7.4**: aiding 0.1900 H; opposing 0.1100 H
- **P7.5**: 636.6198 A-t
- **P7.6**: φ = 3.0159 × 10<sup>-3</sup> Wb (3.0159 mWb), B = 0.7540 T
1. Formula: Reluctance of P7.2 core `ℛ = l/(μ0·μr·A)`; flux `Φ = F/ℛ`; `B = Φ/A`.
2. Substitution: `ℛ` from P7.2; `Φ = 600/ℛ = 3.0159×10^-3 Wb (3.0159 mWb)`; `B = 0.7540 T`
- **P7.7**: 0.6032 H
1. Formula: Inductance `L = N^2/ℛ` with `ℛ = l/(μ0·μr·A)`.
2. Substitution: `L = 400^2 × 4π×10^-7 × 600 × 10^-3/0.2 = 0.6032 H`
- **P7.8**: M = 0.27 H
1. Formula: Mutual inductance `M = k·√(L1·L2)`.
2. Substitution: `M = 0.9 × √(0.2 × 0.45) = 0.27 H`
- **P7.9**: 1.0 T
1. Formula: Flux density `B = Φ/A`.
2. Substitution: `B = 2×10^-3/(2×10^-3) = 1.0 T`
- **P7.10**: φ = 0.0006702 Wb
1. Formula: Flux `Φ = N·I/ℛ` with `ℛ = l/(μ0·μr·A)`.
2. Substitution: `Φ = 100 × 4π×10^-7 × 800 × 2×10^-3/0.3 = 0.0006702 Wb`
- **P7.11**: 994718.3943 A-t/Wb
1. Formula: `ℛ = l/(μ0·μr·A)`.
2. Substitution: `0.3/(μ0×800×3×10^-4) = 994718.3943 A-t/Wb`
- **P7.12**: 71428.5714 A-t/Wb
1. Formula: `℘eq = ℘1 + ℘2`; `ℛeq = 1/℘eq`.
2. Substitution: `Req = 1/(1/100000 + 1/250000) = 71428.5714 A-t/Wb`
- **P7.13**: L = 0.0349 H (34.9066 mH)
1. Formula: `L = N^2/(ℛi + ℛg)` with series reluctances.
2. Substitution: `ℛi = 795774.7155`, `ℛg = 994718.3943`; `L = 62500/1790493.1098 = 0.0349066 H`
- **P7.14**: 0.11 H
1. Formula: Series opposition: `L = L1 + L2 − 2M` with L1, L2, M from P7.8.
2. Substitution: `L = 0.2 + 0.45 − 2 × 0.27 = 0.11 H`
- **P7.15**: H<sub>gap</sub> = 795774.7155 A/m (gap dominates mmf)
1. Formula: In air `B = μ0·H`, so `H = B/μ0` — the gap takes almost all the mmf.
2. Substitution: `H = 1/(4π×10^-7) = 795774.7155 A/m`
- **P7.16**: k = 0.8
1. Formula: Coupling coefficient `k = M/√(L1·L2)`.
2. Substitution: `k = 0.12/√(0.09 × 0.25) = 0.8`
- **P7.17**: Φ = 3.7500 mWb, L = 1.2500 H, W = 1.4063 J
1. Formula: `Φ = N·I/ℛ`; `L = N^2/ℛ`; `W = ½·L·I^2`.
2. Substitution: `Φ = 500×1.5/200000 = 3.7500 mWb`; `L = 500^2/200000 = 1.2500 H`; `W = 0.5×1.25×1.5^2 = 1.4063 J`

- **P7.18**: Leq = L1 + L2 + 2M (instance L1 = 0.1, L2 = 0.05, M = 0.02: 0.1900 H)
1. Formula: Series current i in both; total voltage `v = v1 + v2 = (L1 + M)i' + (M + L2)i'` by dots-aiding signs.
2. Substitution: `Leq = 0.1 + 0.05 + 2×0.02 = 0.1900 H` for the instance
- **P7.19**: N = 134 turns (133.8093 ideal)
1. Formula: `L = N^2/ℛtotal` gives `N = √(L·ℛtotal)`; round up to whole turns.
2. Substitution: `N = √(0.01×1790493.1098) = 133.8093` → `134 turns`
### Chapter 8 problems

- **P8.1**: 639.36 V
- **P8.2**: 100.0 (100:1)
- **P8.3**: 30.0 W
- **P8.4**: on OC the applied voltage is rated, so core loss and magnetising current are at full-load values; on SC the voltage is tiny and under-represents the core
- **P8.5**: x* = 0.5000; etamax = 93.9849%
- **P8.6**: 200.0 A
1. Formula: Ideal transformer current ratio inverse to voltage ratio: `I2 = I1·(V1/V2)`, ratio 100 meaning 11000 V → 110 V.
2. Substitution: `I2 = 2 × 100 = 200.0 A`
- **P8.7**: 460.0 ohm
1. Formula: No-load (core-loss) resistance `Rc = V^2/Pc`.
2. Substitution: `Rc = 230^2/115 = 460.0 Ω`
- **P8.8**: 31.74 ohm (HV)
1. Formula: SC test: `Req = Psc/Irated^2` with `Irated = 5000/2300 A`.
2. Substitution: `Req = 150/(5000/2300)^2 = 31.74 Ω` (HV)
- **P8.9**: 95.7447%
1. Formula: Efficiency `η = Pout/(Pout + Pc + Pcu)`.
2. Substitution: `η = 4500/(4500 + 90 + 110) = 95.7447%`
- **P8.10**: 230.0 V
1. Formula: Ideal ratio: `V2 = V1·N2/N1`.
2. Substitution: `V2 = 2300 × 100/1000 = 230.0 V`
- **P8.11**: Icirc = 5.0000% of rated (5.0000 A on a 100 A rating)
1. Formula: Mismatch EMF `0.5% × 230 = 1.15 V` drives current through two `%Z` impedances in series.
2. Substitution: `Icirc/Irated = 0.005/(2×0.05) = 5.00%`
- **P8.12**: Rc = 1150.0000 Ω; Xm = 234.7428 Ω
1. Formula: Core-loss component `Iw = I0·cosφ`; magnetising `Im = I0·sinφ`; `Rc = V/Iw`, `Xm = V/Im`.
2. Substitution: `Iw = 0.2 A`, `Rc = 230/0.2 = 1150 Ω`; `Im = 0.9798 A`, `Xm = 230/0.9798 = 234.7428 Ω`
- **P8.13**: Zeq = 4.0000 Ω, Req = 3.2000 Ω, Xeq = 2.4000 Ω; %Z = 5.0000%
1. Formula: `Zeq = Vsc/Isc`; `Req = Psc/Isc^2`; `Xeq = √(Zeq^2 − Req^2)`; `%Z = Vsc/Vrated × 100`.
2. Substitution: `Zeq = 20/5 = 4 Ω`; `Req = 80/25 = 3.2 Ω`; `Xeq = √(16 − 10.24) = 2.4 Ω`; `%Z = 5.00%`
- **P8.14**: x = 0.9045
1. Formula: Maximum efficiency when copper loss equals core loss: `x^2·Pcu,fl = Pc`, so `x = √(Pc/Pcu,fl)`.
2. Substitution: `x = √(90/110) = 0.9045`
- **P8.15**: 95.7651%
1. Formula: At the optimum x from P8.14, output `= x·4500 W`; losses `= 90 + x^2·110 = 180 W` (equal at the optimum).
2. Substitution: `ηmax = 4070.36/(4070.36 + 180) = 95.7651%`
- **P8.16**: lagging 4.5518%; leading -0.7118%
1. Formula: `reg ≈ R%·cosφ + X%·sinφ` (lagging, +) / `R%·cosφ − X%·sinφ` (leading)`.
2. Substitution: lagging `2.40×0.8 + 4.3863×0.6 = 4.5518%`; leading `1.92 − 2.6318 = −0.7118%`
- **P8.17**: 652.1739 VA winding
1. Formula: Autotransformer winding handles the fraction `(V1−V2)/V1` of throughput VA.
2. Substitution: `5000 × 30/230 = 652.1739 VA` winding

- **P8.18**: maximum regulation (largest drop) at lagging pf with `tanφ = X%/R% = 1.8276` (R% = 2.40, X% = 4.3863, φ = 61.3144°). At leading pf the `X%·sinφ` term subtracts instead of adding, so a low-R% unit rises in voltage (negative regulation) on leading loads.
1. Formula: Differentiate `R%·cosφ + X%·sinφ` with respect to φ: derivative zero at `tanφ = X%/R%`.
2. Substitution: `tanφ* = 4.3863/2.40 = 1.8276`; `φ* = 61.3144°`
- **P8.19**: N1 = 2590.0900 turns (use 2590); N2 = 259.0090 turns (use 259)
1. Formula: `E = 4.44·f·Φm·N` per winding at rated rms voltage.
2. Substitution: `N1 = 2300/(4.44×50×0.004) = 2590.09`; `N2 = 259.01`
### Chapter 9 problems

- **P9.1**: 9.0 N
- **P9.2**: 3.375 V
- **P9.3**: 300.0 W
- **P9.4**: 1400.0000 rpm
- **P9.5**: factor 1.2500 (ω = Eb/(kΦ) with Φ × 0.8)
- **P9.6**: 150.0 V
1. Formula: Generator EMF: `Eg = (Φ·Z·N/60)·(P/A)`.
2. Substitution: `Eg = (0.015 × 600 × 1000/60) × 1 = 150.0 V`
- **P9.7**: 17.1887 N·m
1. Formula: Developed power `Pm = Eb·Ia`; torque `T = Pm/ω` with `ω = 2πN/60`.
2. Substitution: `T = 180 × 12/(1200 × 2π/60) = 17.1887 N·m`
- **P9.8**: 90.0%
1. Formula: Efficiency `η = Pout/(Pout + Ploss1 + Ploss2)`.
2. Substitution: `η = 3600/(3600 + 250 + 150) = 90.0%`
- **P9.9**: Eb = 222.0000 V, kΦ = 1.7666, T = 35.3326 N·m
1. Formula: `Eb = V − Ia·Ra`; `kΦ = Eb/ω`; `T = kΦ·Ia`.
2. Substitution: `Eb = 230 − 20×0.4 = 222.0000 V`; `ω = 125.6637 rad/s`; `kΦ = 222/125.6637 = 1.7666`; `T = 1.7666×20 = 35.3326 N·m`
- **P9.10**: 4440.0000 W
1. Formula: Electromechanical power `Pm = Eb·Ia` for the motor of P9.9.
2. Substitution: `Pm = 222 × 20 = 4440.0000 W`
- **P9.11**: 18.0 N
1. Formula: Lorentz force `F = B·i·l`.
2. Substitution: `F = 0.6 × 40 × 0.75 = 18.0 N`

- **P9.12**: extra rheostat = 460.0000 Ω (total field resistance 920.0000 Ω)
1. Formula: Halving If at fixed V needs double total resistance: `Rtotal = V/(If/2)`.
2. Substitution: `If = 230/460 = 0.5 A`; halved to `0.25 A` needs total `230/0.25 = 920 Ω`, i.e. `460 Ω` extra
- **P9.13**: Eb = 210.0000 V; kPhi = 1.3369 V·s/rad
1. Formula: `Eb = V − Ia·Ra`; `kΦ = Eb/ω` with ω = 1500×2π/60.
2. Substitution: `Eb = 230 − 20 = 210 V`; `kΦ = 210/157.0796 = 1.3369`
- **P9.14**: Eb = 206.0000 V
1. Formula: `Eb = V − Ia(Ra + Rse)`.
2. Substitution: `Eb = 230 − 30×0.8 = 206.0 V`
- **P9.15**: factor 1.3333
1. Formula: At fixed terminal voltage Eb ≈ V is constant and `Eb ∝ Φ·n`, so speed scales as `1/Φ`.
2. Substitution: Flux ×0.75 `→` speed factor `1/0.75 = 1.3333`
- **P9.16**: 9.0718 N·m at 1000 rpm; 10.0798 N·m at 900 rpm
1. Formula: `T = P/ω` with `ω = 2πN/60`; at constant power torque trades inversely with speed.
2. Substitution: `T = 950/(1000 × 2π/60) = 9.0718 N·m`; at 900 rpm `ω = 94.2478 rad/s`, `T = 950/94.2478 = 10.0798 N·m` (same power, slower shaft, proportionally larger torque — the control implication).
- **P9.17**: 1111.1111 rpm
1. Formula: `n ∝ 1/Φ` at fixed voltage (resistance drop neglected).
2. Substitution: `n2 = 1000/0.9 = 1111.1111 rpm`
- **P9.18**: T = 53.4760 N·m for the instance
1. Formula: Doubly-excited co-energy `W'm = (1/2)L1If^2 + (1/2)L2Ia^2 + M(θ)If·Ia` (Section 7.6.2); the cross term differentiates to `If·Ia·dM/dθ`, and the commutator reverses `Ia` in step with the sign of `M(θ)` each pole pitch, so the pitch average is `T = kΦ·Ia` with `kΦ = If·⟨dM/dθ⟩` (Section 9.1).
2. Substitution: `T = 1.3369 × 40 = 53.4760 N·m`
- **P9.19**: Rf2 = 253.0000 Ω (23.0000 Ω rheostat added)
1. Formula: Below saturation `Φ ∝ If` and speed `∝ 1/Φ`, hence speed `∝ 1/If` (the unsaturated approximation the stem states); 1.10× speed needs `If2 = If1/1.10`, `Rf2 = V/If2`.
2. Substitution: `If1 = 1.0 A`; `If2 = 0.9091 A`; `Rf2 = 230/0.9091 = 253.0 Ω`
### Chapter 10 problems

- **P10.1**: 3000 rpm
- **P10.2**: 4.0%
- **P10.3**: 750 rpm
- **P10.4**: s = 0.0333; f2 = 1.6667 Hz
- **P10.5**: P = 6.0000 poles
- **P10.6**: 2.5 Hz
1. Formula: Rotor (slip) frequency `fr = s·f`.
2. Substitution: `fr = 0.05 × 50 = 2.5 Hz`
- **P10.7**: 143.2394 N·m
1. Formula: Torque from air-gap power: `T = Pg/ωs`, `ωs = 2π·ns/60`.
2. Substitution: `T = 15000/(1000 × 2π/60) = 143.2394 N·m`
- **P10.8**: 14400.0 W
1. Formula: Mechanical developed power `Pm = (1−s)·Pg`.
2. Substitution: `Pm = 0.96 × 15000 = 14400 W`
- **P10.9**: 600.0 W
1. Formula: Rotor copper loss `Pcu,r = s·Pg`.
2. Substitution: `Pcu,r = 0.04 × 15000 = 600 W`
- **P10.10**: 1455.0 rpm
1. Formula: Rotor speed `nr = (1−s)·ns`.
2. Substitution: `nr = 0.97 × 1500 = 1455 rpm`
- **P10.11**: s = 0.03 (3%)
1. Formula: Slip `s = (ns − nr)/ns`.
2. Substitution: `s = (1500 − 1455)/1500 = 0.03` (3%)
- **P10.12**: sm = 0.2216
1. Formula: `sm = R2'/√(Rth^2 + (Xth + X2')^2)`.
2. Substitution: `sm = 0.5/√(0.09 + 4.9997) = 0.5/2.2561 = 0.2216`
- **P10.13**: T = 51.9157 N·m
1. Formula: `T = 3·I2'^2(R2'/s)/ωs` with `I2' = Vth/|Zth + Z2'/s|`.
2. Substitution: `I2' = 200/√((0.5 + 13.3333)^2 + 2.2^2) = 14.2778 A`; `T = 51.9157 N·m`
- **P10.14**: Zbr = 2.5000∠+32.0000° Ω (Req = 2.1201 Ω, Xeq = 1.3248 Ω)
1. Formula: `Zbr = V/I` magnitude and angle; components from cos/sin of 32°.
2. Substitution: `|Zbr| = 100/40 = 2.5 Ω` at `+32°` (inductive: current lags voltage); `Req = 2.5cos32° = 2.1201 Ω`, `Xeq = 2.5sin32° = 1.3248 Ω`
- **P10.15**: 30.0 A; 10.3923 kVA full-load; 20.7846 kVA star-start
1. Formula: Star connection puts `V/√3` on each winding: line current `Istar = IDOL/3`; input `S = √3·VL·I`; starting torque `∝ Vphase^2` falls to `(1/√3)^2 = 1/3` of DOL torque — torque and line current both scale by exactly one-third (Chapter 10, Section 10.5).
2. Substitution: `IDOL = 6 × 15 = 90 A`; `Istar = 90/3 = 30.0 A`; `SFL = √3 × 400 × 15 = 10392.3 VA`; `Sstar = √3 × 400 × 30 = 20784.6 VA`.
- **P10.16**: 31.831 N·m
1. Formula: `T = Pg/ωs` at `ns = 1500 rpm`.
2. Substitution: `T = 5000/(1500 × 2π/60) = 31.831 N·m`
- **P10.17**: shaft 9200 W, eta = 83.6364%
1. Formula: Developed power `Pm = (1−s)·Pg`; shaft power subtracts friction/mechanical loss: `Pshaft = Pm − Pfric`; overall `η = Pshaft/(Pg + stator loss)`.
2. Substitution: `Pm = 0.96 × 10000 = 9600 W`; `Pshaft = 9600 − 400 = 9200 W`; `η = 9200/11000 = 83.6364%`

- **P10.18**: sm = R2'/√(Rth<sup>2</sup> + (Xth + X2')<sup>2</sup>) (instance R2' = 0.4, Rth = 0.5, Xtot = 2.2: sm = 0.1773)
1. Formula: Torque `∝ (R2'/s)/[(Rth + R2'/s)^2 + (Xth + X2')^2]`; set derivative to zero and solve for s.
2. Substitution: instance: `0.4/√(0.25 + 4.84) = 0.1773`
- **P10.19**: R2' = 2.2561 Ω
1. Formula: Maximum torque at `s = 1` needs `R2' = √(Rth^2 + (Xth + X2')^2)`.
2. Substitution: `R2' = √(0.25 + 4.84) = 2.2561 Ω`
### Chapter 11 problems

- **P11.1**: 50.0 Hz
- **P11.2**: dP/ddelta = 31176.9145 W/rad at delta = 30°
- **P11.3**: 10.0000° per step; 36.0000 steps/rev
- **P11.4**: dP/dδ → 0 (Pmax·cos90° = 0): no restoring torque; the machine pulls out of synchronism beyond δ = 90°
- **P11.5**: absorbs reactive (lagging) vars: Ef < the over-excited value makes Q negative at fixed V
- **P11.6**: 28.6479 N·m
1. Formula: `T = P/ω` with `ω = 2πN/60`.
2. Substitution: `T = 3000/(1000 × 2π/60) = 28.6479 N·m`
- **P11.7**: Ef = 266.1836∠9.4008° V per phase
1. Formula: `I = P/(3·V·pf)` at angle −36.8699°; `Ef = V + j·Ia·Xs`.
2. Substitution: `I = 15000/(3×230×0.8) = 27.1739 A`; `Ef = 230 + j2×27.1739∠−36.8699° = 262.6087 + j43.4783 V`
- **P11.8**: 50.0 Hz
1. Formula: Frequency `f = P·N/120`.
2. Substitution: `f = 10 × 600/120 = 50.0 Hz`
- **P11.9**: 444.0 V
1. Formula: EMF equation per phase: `E = 4.44·f·Φm·N`.
2. Substitution: `E = 4.44 × 50 × 0.01 × 200 = 444.0 V`
- **P11.10**: 314.1593 rad/s
1. Formula: Synchronous angular speed `ωs = 2πf`.
2. Substitution: `ωs = 2π × 50 = 314.1593 rad/s`

- **P11.11**: 1.8000° per step
1. Formula: Bipolar hybrid: `θs = 360°/(2·m·Nr)`.
2. Substitution: `θs = 360/(2×2×50) = 1.8°`
- **P11.12**: Q = 10283.6000 var (delivered, lagging load side)
1. Formula: `Q = (3V/Xs)(Ef·cosδ − V)` with δ = 30°.
2. Substitution: `Q = 345 × (259.8076 − 230) = 10283.6 var`
- **P11.13**: P = 33039.1000 W (approx; exact 3·230·280/2·sin20°)
1. Formula: `P3φ = (3·V·Ef/Xs)·sinδ`.
2. Substitution: `P = 96600 × 0.34202 = 33039.1 W`
- **P11.14**: 1200.0 rpm; 125.6637 rad/s; 1.8750°
1. Formula: `ns = 120·f/P`; `ωm = 2π·ns/60`; bipolar hybrid step angle `β = 360°/(2·m·Nr)`.
2. Substitution: `ns = 120 × 60/6 = 1200.0 rpm`; `ωm = 2π × 1200/60 = 125.6637 rad/s`; `β = 360/(2 × 4 × 24) = 1.8750°`.
- **P11.15**: 2.0944 kW
1. Formula: Mechanical power `P = T·ω` with `ω = 2πN/60`.
2. Substitution: `P = 20 × 1000 × 2π/60 = 2.0944 kW`
- **P11.16**: 0.72 degrees
1. Formula: Step angle (bipolar hybrid) `= 360/(2 × rotor teeth × phases)`.
2. Substitution: `360/(2 × 50 × 5) = 0.72°`
- **P11.17**: 200.0 steps/rev
1. Formula: Steps per revolution `= 360/step angle` from P11.11.
2. Substitution: `360/1.8 = 200.0 steps/rev`
- **P11.18**: dP/dδ = Pmax·cosδ = 90774.3072 W/rad at δ = 20°
1. Formula: Real part of `3·V·[(Ef∠δ − V)/(jXs)]*` simplifies to `(3VEf/Xs)sinδ`.
2. Substitution: `dP/dδ = 96600 × cos20° = 90774.3072 W/rad`
- **P11.19**: Xs ≤ 1.2880 Ω per phase
1. Formula: `Pmax = 3VEf/Xs ≥ 150000` solved for Xs.
2. Substitution: `Xs ≤ 3×230×280/150000 = 1.2880 Ω`
### Chapter 12 problems

- **P12.1**: 1000.0000 Ω/V
- **P12.2**: 0.0100 Ω (0.010002 Ω exact)
- **P12.3**: 4.6875 A
- **P12.4**: MI torque ∝ I<sup>2</sup> (always deflecting the same way, responds to RMS); PMMC torque ∝ I (reverses with current, reads average)
- **P12.5**: PMMC: Td ∝ I and restoring torque ∝ θ, so θ ∝ I (uniform). MI: Td ∝ I<sup>2</sup>, so θ ∝ I<sup>2</sup> (cramped low end)
- **P12.6**: 1991.8 W
1. Formula: Wattmeter reads average power `P = V·I·cosφ`.
2. Substitution: `P = 230 × 10 × 0.866 = 1991.8 W`
- **P12.7**: RE ≤ 0.5000 Ω
1. Formula: `RE ≤ Vt,max/If`.
2. Substitution: `RE ≤ 25/50 = 0.5 Ω`
- **P12.8**: I = 6.5217 A; choose next standard fuse above load (10 A class), below conductor rating
1. Formula: Load current `I = P/V`; fuse rating chosen above load current (standard 10 A).
2. Substitution: `I = 1500/230 = 6.5217 A`; choose next standard fuse above load (10 A)
- **P12.9**: 3105.0 W
1. Formula: Balanced three-phase: `P = 3·Vph·Iph·cosφ`.
2. Substitution: `P = 3 × 230 × 5 × 0.9 = 3105 W`
- **P12.10**: 3000 revolutions
1. Formula: Revolutions `= K × P × t` with energy in kWh.
2. Substitution: `rev = 1000 × 2 × 1.5 = 3000 revolutions`
- **P12.11**: Rx = 468.1275 Ω
1. Formula: `Rx = P·S/R` at balance (ratio arms).
2. Substitution: `Rx = 100×470/100.4 = 468.1275 Ω`
- **P12.12**: Rmult(10 V) = 9950 Ω, Rmult(50 V) = 49950 Ω, sensitivity = 1000 Ω/V
1. Formula: Total resistance `Rtot = Vrange/Ig`; multiplier `Rmult = Rtot − Rm`; sensitivity `S = 1/Ig` Ω/V.
2. Substitution: `Rtot(10 V) = 10/0.001 = 10000 Ω`, `Rmult = 10000 − 50 = 9950 Ω`; `Rtot(50 V) = 50/0.001 = 50000 Ω`, `Rmult = 49950 Ω`; `S = 1/0.001 = 1000 Ω/V`
- **P12.13**: 0.3000 kWh
1. Formula: `Energy = P × t`.
2. Substitution: `1 kW × 0.3 h = 0.3 kWh`
- **P12.14**: If = 10.6443 A; Vtouch = 208.7114 V; Ibody = 208.7114 mA. The 10.64 A fault will not trip a 16 A/32 A MCB; a 30 mA RCD is required to clear the fault in milliseconds.
1. Formula: Parallel pair `RE ∥ Rbody`; `Ifault = V/(Rloop + RE ∥ Rbody)`; `Vtouch = Ifault × (RE ∥ Rbody)`; `Ibody = Vtouch/Rbody`.
2. Substitution: `RE ∥ Rbody = 20×1000/1020 = 19.6078 Ω`; `Ifault = 230/(2.0 + 19.6078) = 10.6443 A`; `Vtouch = 10.6443 × 19.6078 = 208.7114 V`. 10.64 A < 16 A, so no MCB trip; RCD required.
- **P12.15**: E = 39.7887 lux
1. Formula: `E = Φ/(4πd^2)` for isotropic emission.
2. Substitution: `E = 2000/(4π×2^2) = 39.7887 lux`
- **P12.16**: Ifault = 19.4850 A; Vtouch = 191.0299 V; Ibody = 382.0598 mA
1. Formula: Wet-skin parallel model: `Rpar = RE∥Rbody`; `Ifault = V/(2.0 + Rpar)`; `Vtouch = Ifault·Rpar`; `Ibody = Vtouch/Rbody`.
2. Substitution: `Rpar = 9.8039 Ω`; `Ifault = 19.4850 A`; `Vtouch = 191.0299 V`; `Ibody = 382.06 mA`
- **P12.17**: 2771.3 W
1. Formula: Balanced total power `P = √3·VL·IL·cosφ`.
2. Substitution: `P = √3 × 400 × 5 × 0.8 = 2771.2813 W`

- **P12.18**: Td = 4.0000 µN·m (4×10<sup>-6</sup> N·m) for the instance
1. Formula: Each side conductor carries `F = BIl`; two sides at radius w/2 give torque `2·F·(w/2)·N`.
2. Substitution: `Td = 100×0.2×2×10^-4×0.001 = 4×10^-6 N·m`
- **P12.19**: Rsh = 0.0025 Ω (0.002500 Ω)
1. Formula: `Rsh = Rm/(m − 1)`, `m = 20/0.001 = 20000`.
2. Substitution: `Rsh = 50/19999 = 0.0025001 Ω`
### Appendix A problems

- **PA.1**: 159.1549 Hz
- **PA.2**: silicon ≈ 0.6–0.7 V; ideal = 0 V with zero resistance above the knee
- **PA.3**: gain → 0 like 1/f; op-amp gain-bandwidth and slew limits dominate in practice
- **PA.4**: 330 ohm
1. Formula: Series resistor from KVL: `R = (Vs − Vf)/If`.
2. Substitution: `R = (9 − 2)/0.0212121 = 330.0 Ω`
- **PA.5**: 108.2254 V
1. Formula: Full-wave average: `Vdc = 2Vm/π` (ideal diodes).
2. Substitution: `Vdc = 2×170/π = 108.2254 V`
- **PA.6**: 2.0 mA
1. Formula: BJT current gain: `IC = β·IB`.
2. Substitution: `IC = 50 × 40 µA = 2.0 mA`
- **PA.7**: -12.0 V
1. Formula: Inverting amplifier: `Vo = −(Rf/Rin)·Vin`.
2. Substitution: `Vo = −(47/4.7)×1.2 = −12.0 V`
- **PA.8**: gain -15.0
1. Formula: Inverting gain: `Av = −Rf/Rin`.
2. Substitution: `Av = −33/2.2 = −15.0`
- **PA.9**: Av = -188.0000
1. Formula: `gm = Ic/VT` with `VT = 25 mV`; bypassed emitter `Av = −gm·RC`.
2. Substitution: `gm = 0.001/0.025 = 40.0000 mS`; `Av = −0.040×4700 = -188.0000`
- **PA.10**: 19.0986 V
1. Formula: Half-wave average: `Vdc = Vm/π` (ideal diode).
2. Substitution: `Vdc = 60/π = 19.0986 V`
- **PA.11**: -1.5000 V
1. Formula: Summing amplifier `vo = −(RF/R1)V1 − (RF/R2)V2` (virtual earth).
2. Substitution: `vo = −(10/10)(1) − (10/10)(0.5) = −1.5000 V`
- **PA.12**: RL,min = 79.6875 Ω
1. Formula: Series current `Is = (Vs − Vz)/Rs`; the zener keeps at least `Iz,min`, so `IL,max = Is − Iz,min` and `RL,min = Vz/IL,max`.
2. Substitution: `Is = (12 − 5.1)/100 = 0.069 A`; `IL,max = 0.069 − 0.005 = 0.064 A`; `RL,min = 5.1/0.064 = 79.6875 Ω`
- **PA.13**: -2.0000 V
1. Formula: Differentiator `vo = −RC·dvin/dt` (constant input slope).
2. Substitution: slope `2 V/ms = 2000 V/s`; `vo = −(10000 × 0.1×10^-6) × 2000 = −2.0000 V`
- **PA.14**: 103.1864 V
1. Formula: Half-wave average with diode drop `Vdc ≈ Vm/π − VD/2`.
2. Substitution: `Vm = 325.2691 V` (230√2 peak); `Vdc ≈ 325.2691/π − 0.7/2 = 103.5364 − 0.35 = 103.1864 V`
- **PA.15**: 7068.2060 Ω (approx 7.0682 kΩ)
1. Formula: `Rin(base) = β(re + RE)` with `re = VT/IE = 25 Ω`; stage total `Rin(base) ∥ R1 ∥ R2`.
2. Substitution: `Rin(base) = 100×(25 + 470) = 49500 Ω`; `49500 ∥ 8245.6140 Ω = 7068.2060 Ω`
- **PA.16**: follows within -5.0000 V to +5.0000 V; clipped outside
1. Formula: Ideal biased clipper passes the input between its reference rails and clamps at the rails outside them.
2. Substitution: rails at `+5 V` and `−5 V`: `−5 V ≤ vo ≤ +5 V` passes unchanged; beyond ±5 V the output is clipped at the rail
- **PA.17**: Av = −gm·RC (instance gm = 40.0000 mS, RC = 4.7 kΩ: −188.0000)
1. Formula: Bypassed emitter sits at AC ground; `vce = −gm·vbe·RC`, so `Av = vce/vbe = −gm·RC` with `gm = Ic/VT`, `VT = 25 mV`.
2. Substitution: `gm = 0.001/0.025 = 40.0000 mS`; `Av = −0.040×4700 = -188.0000`
- **PA.18**: RC = 5000.0000 Ω
1. Formula: `Av = −gm·RC` solved for `RC = |Av|/gm` with `gm = Ic/VT`, `VT = 25 mV`.
2. Substitution: `gm = 0.001/0.025 = 40.0000 mS`; `RC = 200/0.040 = 5000.0000 Ω`

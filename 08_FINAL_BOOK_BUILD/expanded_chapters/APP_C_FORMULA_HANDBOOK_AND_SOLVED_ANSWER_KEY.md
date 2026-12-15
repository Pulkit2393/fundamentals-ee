# Appendix C — Formula Handbook and Solved Answer Key

Handbook half; problem answers are original and were computed with Python (sympy/cmath) before writing.

## C.0 How to use this appendix

Part 1 collects every formula in the book, chapter by chapter. Part 2 keys every end-of-chapter problem. Work problems from the chapter statements first. Use this appendix to check method and units, not to replace attempts.

## C.1 Formula handbook by chapter

### Chapter 0 — Toolkit
- Complex: `M=√(a^2+b^2)`, `a=M cos θ`, `b=M sin θ`, `M∠θ = M(cos θ + j sin θ)`. (angle by the four-quadrant rule when `a<0`)
- Cramer (2x2): `D=a1 b2-a2 b1`, `x=(c1 b2-c2 b1)/D`, `y=(a1 c2-a2 c1)/D`. (two unknowns only, `D≠0`; Gaussian elimination beyond 2×2)
- First order: `x(t)=x_final+(x0-x_final) e^(-t/τ)`. Charge `q=∫ i dt`; energy `w=∫ p dt`. (linear constant-coefficient; τ derived in Ch.3, shape only here)
- Second order: `α` vs `ω0`; `ωd=√(ω0^2-α^2)` when underdamped (`α<ω0`).

### Chapter 1 — DC laws
- `v=iR`, `G=1/R`, `R=ρl/A`, `R2=R1[1+α(T2-T1)]`. (linear resistor, fixed temperature for `v=iR` and `G=1/R`; `α` form valid near the reference temperature)
- Series `R_eq=ΣR`. Parallel `G_eq=ΣG`, two-branch `R1 R2/(R1+R2)`. (linear resistors, DC or resistive AC magnitudes)
- Voltage division `V2=V R2/(R1+R2)`. Current division `I1=I R2/(R1+R2)`. (unloaded divider — no load current drawn from the tap; two linear branches)
- Power forms `P=VI=I^2 R=V^2/R`. Energy `w=Pt` (steady DC, or cycle-averaged AC with rms values).

### Chapter 2 — Theorems
- Superposition: independent sources one at a time; powers never superpose. (linear networks only; dependent sources stay in every sub-circuit)
- Thevenin: `Vth` (open circuit) series `Rth`. Norton: `IN=Vth/Rth` parallel `RN=Rth`. (linear one-port; `Rth` by test source when dependent sources make `Voc/Isc` indeterminate)
- Max power: `RL=Rth`, `P_max=Vth^2/(4 Rth)`. (resistive DC Thevenin source; conjugate match `ZL=Zth*` for AC)
- Source transform: `V` series `R` equals `V/R` parallel `R`. (terminal equivalence only — internal power and efficiency change)
- Delta to star divide by 3 (balanced). Star to delta multiply by 3. (balanced groups only; unbalanced uses the corner-product form)
- Unbalanced Δ→Y: `ZA = ZAB·ZCA/(ZAB+ZBC+ZCA)`, `ZB = ZBC·ZAB/(sum)`, `ZC = ZCA·ZBC/(sum)` — corner products over the perimeter sum (Chapter 2, Worked Example 2.11).

### Chapter 3 — Transients
- Continuity: `v_C` and `i_L` cannot jump. (non-degenerate circuits with finite power; degenerate capacitor/inductor loops obey `q`/`λ` conservation instead)
- RC: `τ=RC`. RL: `τ=L/R` (R = Thevenin resistance at the element, independent sources killed, dependent sources alive).
- Series RLC: `α=R/(2L)`, `ω0=1/√(LC)`. Parallel RLC: `α=1/(2RC)`, `ω0=1/√(LC)`. (source-free natural response)
- Critical series `R=2 √(L/C)`; parallel `R=(1/2) √(L/C)`. (boundary `α=ω0` between ringing and creeping)

### Chapter 4 — Sinusoidal steady state
- Sine values: `Vrms=Vm/√(2)`, `Vavg=2Vm/π`, form factor 1.1107, peak factor 1.4142.
- `Z_R=R`, `Z_L=j ω L`, `Z_C=-j/(ω C)`, `X_L=2 π f L`, `X_C=1/(2 π f C)`. (single-frequency sinusoidal steady state, cosine-reference RMS phasors)
- Series `Z=R+j(X_L-X_C)`. Parallel: add admittances `Y=1/Z` with signed susceptance `Y=G+jB`, `B_C=+ωC`, `B_L=−1/(ωL)`. (one frequency at a time; never mix phasors across frequencies)
- `pf=cos(φ)`, lagging inductive, leading capacitive. (sinusoidal single-frequency; `φ` = voltage angle minus current angle)

### Chapter 5 — Power and resonance
- `P=Vrms Irms cos(φ)`, `Q=Vrms Irms sin(φ)`, `S=Vrms Irms`. (sinusoidal steady state, passive sign convention; `Q` positive inductive)
- Complex power `S=V I* = P+jQ`. (RMS phasors, passive sign convention)
- Correction: `Q_C=P(tan(φ1)-tan(φ2))`, `C=Q_C/(ω V^2)`. (parallel capacitor at fixed load voltage and frequency; linear load)
- Resonance `f0=1/(2 π √(LC))`. Series `Q0=(1/R) √(L/C)`, `BW=f0/Q0`. (series RLC; practical parallel tank anti-resonates exactly at `fp` with `Z=L/(RC)`)
- Parallel `Q_p=R_p/√(L/C)`. (`R_p` = equivalent parallel loss resistance across the tank)

### Chapter 6 — Three phase
- Star: `V_L=√(3) V_ph`, `I_L=I_ph`. Delta: `V_L=V_ph`, `I_L=√(3) I_ph`. (balanced sinusoidal three-phase only)
- Balanced `P=√(3) V_L I_L cos(φ)=3 V_ph I_ph cos(φ)`. (balanced sinusoidal load; instantaneous total power is constant)
- Two wattmeters: `W1+W2=P` (any 3-wire load, Blondel); `tan(φ)=√(3)(W2-W1)/(W1+W2)` (balanced sinusoidal only).

### Chapter 7 — Magnetics
- `B=μ H`, `μ=μ0μr`, `μ0=4π×10^-7`. (linear unsaturated material; `μr` constant)
- `L=N^2 μ A/l`. Stored energy `(1/2) L i^2`. (closed uniform core, linear, no gap/fringing)
- Coupling `M=k √(L1 L2)`, `k≤1`. Aiding `L1+L2+2M`; opposing `L1+L2−2M`. (linear; signs by dot convention)

### Chapter 8 — Transformers
- EMF `E=4.44 f Φ_m N`. Ratio `E1/E2=N1/N2=a`. (sinusoidal flux, same Φ in both windings)
- OC test: `R_c=V^2/Pc`. SC test: `R_eq=Psc/Isc^2`, `Zeq=Vsc/Isc`. (OC at rated V/f; SC at rated current)
- Regulation approx `R% cos(φ) ± X% sin(φ)`. (linearised; exact phasor check at high %Z)
- Efficiency `η=Pout/(Pout+Pcore+x^2 Pcu_FL)`. Max at `x^2 Pcu_FL=Pcore`. (`x` = load fraction; core loss constant at rated V)

### Chapter 9 — DC machines
- Force `F=Bil`. Motional emf `e=Blv`. Identity `Fv=ei`. (mutually perpendicular `B`, `i`, `v`)
- Generator `Eg=(P/A) Φ Z N/60`. (`Φ` per pole; `A` parallel paths as wound)
- Motor `V=Eb+Ia Ra`, `Pm=Eb Ia=T ω`. (`Eb=kΦω` at constant flux)

### Chapter 10 — Induction motors
- `ns=120f/P`, `s=(ns-nr)/ns`, rotor freq `s f`. (running slip definition)
- `Pcu_r=s Pg`, `Pm=(1-s) Pg`, `T=Pg/ω_s`. (exact split; torque divides by synchronous speed)
- Star start: line current and torque each 1/3 of DOL values. (delta-run motor)

### Chapter 11 — Synchronous and special
- `f=PN/120`, `N=120f/P`. (locked synchronous speed)
- Stepper: `θs = 360°/(N_states × Nr)` full-step. (count excitation states: VR `N_states=m`; hybrid bipolar/unipolar `N_states=2m` as named — datasheets vary)
- Synchronous phasor: `Ef = V + j Ia Xs` (generator convention; round rotor, saturated `Xs` at the operating point, `Ra` neglected)
- Power-angle: `P3ph = (3 Vph Ef/Xs) sin δ`; stiffness `dP/dδ = Pmax cos δ`. (round rotor; salient adds `(3V^2/2)(1/Xq−1/Xd)sin2δ`)

### Chapter 12 — Measurements and safety
- Shunt `Rsh=Im Rm/(I-Im)`. Multiplier `Rmult=V/Im-Rm`. (movement FSD current/voltage as rated)
- Wattmeter `P=VI cos(φ)`. Energy `kWh=rev/K`. (sinusoidal; `K` in rev/kWh)
- Protection rating: above load current, below conductor damage current. (coordination inequality)

- Wheatstone bridge: balance `R1/R2 = R3/Rx`, so `Rx = R2·R3/R1`. (null balance, linear ratio arms)
- Touch voltage (body in parallel with earth): `Vtouch = Ifault × (RE ∥ Rbody)`, `Ibody = Vtouch/Rbody`. (TT-style parallel pair as drawn; TN-S metallic loop differs)

### Appendix A — Bridge constants
- Diode Si drop approx 0.7 V; LED approx 2 V. (mA bias region; colour-dependent for LED)
- Rectifier averages: half-wave `Vm/π`, full-wave `2Vm/π`. (ideal diodes, resistive load, no filter capacitor)
- BJT `IC=βIB`; CE gain approx `-gm RC`, `gm=IC/VT`, `VT approx 25 mV`. (forward active, emitter bypassed, `ro` neglected)
- Op-amp inverting gain `-Rf/Rin`. (negative feedback; output within rails minus headroom)

### Quick-check worked examples (formula handbook companions)

Each mini-example recomputes a handbook formula with fresh numbers, so the tables can never be misapplied silently. Compute along; the answer should match before you read the final line.

**QC1 — resistance and temperature (Chapter 1).**
Copper, 10 Ω at 20°C, α = 0.00393/°C, at 75°C: `R = 10[1 + 0.00393(55)] = 12.2 Ω`.

**QC2 — maximum power (Chapter 2).**
`Vth = 20 V`, `Rth = 8 Ω`: `Pmax = Vth^2/4Rth = 400/32 = 12.5 W` at `RL = 8 Ω`.

**QC3 — RL time constant (Chapter 3).**
`L = 0.5 H`, `R = 10 Ω`: `τ = L/R = 0.0500 s`. Current reaches 63.21 percent of final value in one τ.

**QC4 — series RL power (Chapter 4).**
`R = 30 Ω`, `XL = 40 Ω`, 230 V: `Z = 50 Ω`, `I = 4.6000 A`, `P = I^2R = 635 W`, pf = 0.6000 lagging.

**QC5 — resonance (Chapter 5).**
`L = 0.1 H`, `C = 25.3 µF`: `f0 = 1/(2π√(LC)) = 100 Hz`; with `R = 10 Ω`, `Q0 = 6.2832`, bandwidth `15.9155 Hz`.

**QC6 — balanced star power (Chapter 6).**
400 V line, `Zph = 16 + j12 Ω`: `Iph = 11.5 A`, `P = 3·Iph^2·16 = 6.4000 kW`.

**QC7 — gap inductance (Chapter 7).**
`N = 200`, `A = 5×10^-4 m^2`, `g = 1 mm`: `L = N^2μ0A/g = 0.0251 H` (0.0251 H unrounded).

**QC8 — transformer regulation (Chapter 8).**
R% = 5, X% = 8.6603, pf 0.8 lagging: `regulation ≈ 5(0.8) + 8.6603(0.6) = 9.1962%`.

**QC9 — DC machine torque (Chapter 9).**
`Eb = 220 V`, `Ia = 50 A`, 1500 rpm: `Pm = 11000 W`, `T = 11000/157.0796 = 70.0282 N·m`.

**QC10 — slip split (Chapter 10).**
`Pg = 10 kW`, `s = 0.04`: rotor copper `400 W`; mechanical `9600 W`.

**QC11 — alternator speed (Chapter 11).**
8 poles, 50 Hz: `N = 120×50/8 = 750 rpm`.

**QC12 — illuminance (Chapter 12).**
400 cd at 4 m: `E = 400/16 = 25 lux`; at 8 m, `6.2500 lux`.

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

**QC13 — horsepower to watts.** 5 HP motor input class: `5 × 746 = 3730 W`.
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

- Line/phase confusion → Chapter 6 clinic (Section 6.9).
- Continuity violations at t = 0+ → Chapter 3 clinic (Section 3.6).
- VA for W substitution → Chapters 4–5, 8 clinic.
- OC/SC test swap → Chapter 8 clinic (Section 8.8).
- Slip language on synchronous machines → Chapter 11 clinic (Section 11.4).
- CT secondary open-circuit → Chapter 12 clinic (Section 12.5.1).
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

CH00: Worked Examples 0.1–0.14 (14). CH01: Worked Examples 1.1–1.15 (15). CH02: Worked Examples 2.1–2.13 (13). CH03: Worked Examples 3.1–3.15 (15). CH04: Worked Examples 4.1–4.15 (15). CH05: Worked Examples 5.1–5.13 (13). CH06: Worked Examples 6.1–6.11 (11). CH07: Worked Examples 7.1–7.11 (11). CH08: Worked Examples 8.1–8.12 (12). CH09: Worked Examples 9.1–9.12 (12). CH10: Worked Examples 10.1–10.9 (9). CH11: Worked Examples 11.1–11.10 (10). CH12: Worked Examples 12.1–12.13 (13). Appendix A: Worked Examples A.1–A.17 (17). Appendix B: Worked Examples B.1–B.9 (9). Appendix C: QC1–QC13 (13).

CH11: Worked Examples CH11.1–CH11.10 (10). CH12: Worked Examples CH12.1–CH12.13 (13). A: Worked Examples A.1–A.17 (17). B: Worked Examples B.1–B.9 (9). Appendix C: QC1–QC13 (13). Chapters 1–6 are numbered strictly sequentially in this edition; later chapters keep stable draft labels with gaps where drills were cut. Use find-on-page in the PDF for any value.


## C.2 Answer key (all values computed in Python before writing)

Authorship note: every problem statement in Chapters 0-12 and Appendix A is newly written for this book. Only standard problem archetypes (textbook-style quantities) are shared with the wider literature. Values below come from the chapter calculation scripts (sympy/cmath verified). Rounding policy: mathematically exact integers (pole counts, turns, steps, teeth) are printed as integers — quoting an exact integer as a decimal (e.g., `6.0000 poles`) is an error, full stop

### Chapter 0 problems
- **P0.1**: 13.7 - j37.6
- **P0.2**: 1 + j0
- **P0.3**: 60 degrees
- **P0.4**: (a) 35.36 V rms (b) 325.3 V peak
- **P0.5**: XL → ∞, XC → 0; series RC tends to pure R
- **P0.6**: undefined (0∠θ is the zero phasor at every θ)
- **P0.7**: 7.33 + j3.66 = 8.2 angle 26.5 deg
1. Formula: Add rectangular components, then convert: magnitude and angle from the sums.
2. Substitution: `6∠-40° = 4.60 - j3.86`; `8∠70° = 2.74 + j7.52`; sum `7.3324 + j3.6608 = 8.1955∠26.5°`
- **P0.8**: j5.0 = 5.0 angle 90.0 deg
1. Formula: Divide magnitudes, subtract angles: `10∠60° / 2∠-30°`.
2. Substitution: `= 5∠90° = j5.0`
- **P0.9**: x = 3.6, y = 2.6
1. Formula: Cramer's rule: determinant `D = 3×4 − 2×1 = 10`; replace columns in turn.
2. Substitution: `x = (16×4 − 2×14)/10 = 3.6`; `y = (3×14 − 1×16)/10 = 2.6`
- **P0.10**: x = 2, y = 3
1. Formula: Determinant `D = 2×3 − 1×1 = 5`.
2. Substitution: `x = (7×3 − 11×1)/5 = 2`, `y = (2×11 − 1×7)/5 = 3`
- **P0.11**: resistance, Ω (ohm) — instance: 3 V / 2 A = 1.5 Ω
1. Formula: Dimensional identification: V/A = ohm, [M L<sup>2</sup> T<sup>-3</sup> I<sup>-2</sup>] is resistance.
2. Substitution: instance: `3 V / 2 A = 1.5000 Ω`
- **P0.12**: 0.2867 Ω
1. Formula: `R = ρL/A` for a uniform conductor.
2. Substitution: `R = 1.72×10^-8×25/1.5×10^-6 = 0.2867 Ω`
- **P0.13**: 4.33∠27.3801°
1. Formula: Polar division: magnitudes divide, angles subtract: `13∠67.4° / 3∠40°`.
2. Substitution: `13/3 = 4.3333`; angle `67.4 − 40 = 27.3801°`
- **P0.14**: -80 V
1. Formula: `vL = L·di/dt` at `t = 0`: `di/dt(0) = −8×50 = −400 A/s`.
2. Substitution: `vL(0) = 0.2 × (−400) = −80.0 V`
- **P0.15**: x = 3.57, y = 2.14
1. Formula: Determinant `D = 2×3 − (−1)×1 = 7`; Cramer numerators `Dx = 5×3 − (−1)×10 = 25`, `Dy = 2×10 − 5×1 = 15`.
2. Substitution: `x = 25/7 = 3.5714`, `y = 15/7 = 2.1429`
- **P0.16**: 36.79% remains after one τ; 4.98% remains after 60 ms (3τ)
1. Formula: Remaining fraction after time `t` is `e^(−t/τ)`.
2. Substitution: `t = τ`: `e^-1 = 0.3679`; `t = 3τ`: `e^-3 = 0.0498`
- **P0.17**: α = 250.0 /s, ω₀ = 316 rad/s, ω<sub>d</sub> = 194 rad/s; underdamped
1. Formula: Damped frequency `ωd = √(ω0^2 − α^2)`; underdamped when `α < ω0`.
2. Substitution: `ωd = √(316^2 − 250^2) = 193.65 rad/s < ω0` (underdamped)
- **P0.18**: |Z| = √(R<sup>2</sup> + (ωL)<sup>2</sup>), θ = tan<sup>-1</sup>(ωL/R) (e.g. R = 3 Ω, ωL = 4 Ω: |Z| = 5 Ω)
1. Formula: Polar conversion of `R + jωL`: magnitude is the root-sum-square, angle its arctangent.
2. Substitution: `|Z| = √(9 + 16) = 5 Ω` for the instance; `θ = tan^-1(ωL/R)`
- **P0.19**: s = −100 (double root); critically damped
1. Formula: Roots of `s^2 + 2αs + ω0^2 = 0` are `s = −α ± √(α^2 − ω0^2)`; here `α = 100`, `ω0 = 100`.
2. Substitution: `s = −100 ± 0 = −100` (repeated root); `α = ω0` is the critical-damping boundary
- **P0.20**: transpose [[0, −2], [1, −3]]; det = 2; eigenvalues −1, −2
1. Formula: `det(sI − A) = s^2 − (trace A)s + det A`.
2. Substitution: trace `= −3`, det `= 0×(−3) − 1×(−2) = 2`; `s^2 + 3s + 2 = 0` gives `s = −1, −2`
- **P0.21**: ⟨x⟩ = 0.50, ⟨x⟩<sup>2</sup> = 0.25, ⟨x<sup>2</sup>⟩ = 0.34 (36% above ⟨x⟩<sup>2</sup>); ⟨x<sup>2</sup>⟩ enters I<sup>2</sup>R loss
1. Formula: `⟨x^2⟩ = (x1^2 + x2^2)/2` for equal halves; Jensen: `⟨x^2⟩ ≥ ⟨x⟩^2`.
2. Substitution: `⟨x⟩ = 0.5`; `⟨x^2⟩ = (0.04 + 0.64)/2 = 0.34`; loss uses `⟨x^2⟩` (Chapter 8)

### Chapter 1 problems

- **P1.1**: I = 4.0 A, P = 192.0 W
- **P1.2**: 1.72 ohm
- **P1.3**: 6.2 ohm
- **P1.4**: supply current → 12 A; load voltage → 0
- **P1.5**: positive (absorbed): p = +VI by the passive convention
- **P1.6**: 3.57 V
1. Formula: Loaded divider: the lower arm is the track section in parallel with the load.
2. Substitution: `Rlow = 2000∥10000 = 1670 Ω`; `V = 10×1670/(3000 + 1670) = 3.5714 V`
- **P1.7**: 6 A (4 Ω), 4 A (6 Ω), 2 A (12 Ω) (exact for the round-number network)
1. Formula: Parallel branches share one voltage; conductances add: `V = Itotal/Gtotal`.
2. Substitution: `G = 0.25 + 0.1667 + 0.0833 = 0.5000 S`; `V = 24 V`; branches `6.0000`, `4.0000`, `2.0000 A`
- **P1.8**: 16 V
1. Formula: Voltage divider over the 6 Ω piece: `24 × 6/(3 + 6)`.
2. Substitution: `24 × 6/9 = 16.0 V`
- **P1.9**: I = 0.8000 A; V6 = 4.8 V
1. Formula: Net emf around the loop: `12 − 4 = 8 V`; current `I = emf/Rtotal`.
2. Substitution: `I = 8/10 = 0.8000 A`; `V6 = 0.8000×6 = 4.8000 V`
- **P1.10**: VA = 15.5 V; VB = 6.36 V
1. Formula: Nodal equations at A and B (two unknowns, no supernode needed).
2. Substitution: `3VA − VB = 40` and `−VA + 4VB = 10` give `VA = 170/11 = 15.5 V`, `VB = 6.3636 V`
- **P1.11**: I = 2.31 A, VL = 46.2 V, Pcable = 4.26 W
1. Formula: Series loop `I = V/(RL + Rcable)`; `VL = I·RL`; `Pcable = I^2·Rcable`.
2. Substitution: `I = 48/20.8 = 2.3077 A`; `VL = 2.3077×20 = 46.1538 V`; `Pcable = 2.3077^2×0.8 = 4.2604 W`
- **P1.12**: i1 = 2.27 A, i2 = 0.4545 A
1. Formula: Mesh equations (both clockwise, shared 3 Ω): `5i1 − 3i2 = 10` and `−3i1 + 4i2 = −5` (mesh-2 source opposes clockwise travel — a drop).
2. Substitution: from mesh 2, `i1 = (4i2 + 5)/3`; in mesh 1: `5(4i2+5)/3 − 3i2 = 10` gives `11i2 = 5`, `i2 = 0.4545 A`, `i1 = 2.2727 A`
- **P1.13**: VL = 11.4 V; IL = 1.89 A; PL = 21.5 W; η = 20.3%
1. Formula: Ladder reduction from the load end: `Rdown = 2 + 6 = 8 Ω`; parallel `8∥6 = 3.4286 Ω`; source current `Itot = 24/(2 + 3.4286)`.
2. Substitution: `Itot = 24/5.4286 = 4.4211 A`; shunt voltage `24 − 2×4.4211 = 15.2 V`; `IL = 15.2/8 = 1.8947 A`; `VL = 11.4 V`; `PL = VL·IL = 21.5 W`; `η = 21.5/(24 × 4.4211) = 20.3%` (the 6 Ω shunt and both 2 Ω arms take the rest).
- **P1.14**: I1 = Is·R2/(R1 + R2) (e.g. Is = 5 A, R1 = 6 Ω, R2 = 4 Ω: I1 = 2 A)
1. Formula: Parallel branches share voltage `V`: `I1 = V/R1`, `I2 = V/R2`, `Is = I1 + I2`; eliminate V.
2. Substitution: `V = Is·(R1R2/(R1+R2))`; `I1 = V/R1 = Is·R2/(R1+R2) = 5×4/10 = 2 A`
- **P1.15**: R = 52.9 Ω; P = 756 W (constant-R assumption)
1. Formula: `R = V^2/P` at rating; then `P = V^2/R` at 200 V.
2. Substitution: `R = 230^2/1000 = 52.9 Ω`; `P = 200^2/52.9 = 756 W`
- **P1.16**: d = 0.5917 mm
1. Formula: `R = ρL/A` gives `A = ρL/R`; diameter from `A = πd^2/4`.
2. Substitution: `A = 1.1×10^-6×2/8 = 2.75×10^-7 m^2`; `d = √(4A/π) = 0.5917 mm`
- **P1.17**: load +45 W absorbed, source −45 W absorbed; sum 0
1. Formula: Loop current `I = 15/5 = 3 A`; load absorbs `I^2R`; source absorbs `−15I` (delivering).
2. Substitution: `P_load = 9×5 = 45 W`; `P_source(absorbed) = −15×3 = −45 W`; sum `0`
- **P1.18**: i = 96 mA, v<sub>load</sub> = 7.49 V
- **P1.19**: 2.5 mm<sup>2</sup>: R<sub>loop</sub> = 0.206 Ω, drop 0.72%, heating 13.2 W (1.5 mm<sup>2</sup> fails drop at 1.20%)
### Chapter 2 problems

- **P2.1**: I = 1.33 A, V<sub>load</sub> = 13.3 V
- **P2.2**: 1.0 A
- **P2.3**: I<sub>N</sub> = 6.0 A in parallel with 3 ohm
- **P2.4**: ideal voltage source Vth; Isc = Vth/Rth → ∞ (bounded only by real source resistance)
- **P2.5**: dependent sources are part of the network (linearity is preserved only with them present in each sub-problem)
- **P2.6**: Vth = 24.0 V, Rth = 6.0 Ω
1. Formula: Open-circuit (removable 3 Ω load removed): `Vth = 24 V` (no current in the 6 Ω feed, so no drop); `Rth = 6 Ω` (source shorted, load removed).
2. Substitution: `Vth = 24.0 V`, `Rth = 6.0 Ω` (check: load current `24/(6+3) = 2.6667 A`)
- **P2.7**: Vth = 4.5 V, Rth = 1.5 Ω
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
- **P2.11**: 8.57 V
1. Formula: Nodal: `(VA − 12)/2 + (VA − 6)/1 + VA/4 − 3 = 0`.
2. Substitution: `VA(0.5 + 1 + 0.25) = 6 + 6 + 3 = 15`; `VA = 15/1.75 = 8.5714 V`
- **P2.12**: VA = 10.5 V
1. Formula: Superposition — each source alone with the other shorted; `VA = VA1 + VA2`.
2. Substitution: `VA1 = 20×(5∥2)/(4+5∥2) = 5.2632 V`; `VA2 = 10×(5∥4)/(2+5∥4) = 5.2632 V`; `VA = 10.5 V`
- **P2.13**: forward V2 = 6.4 V; reverse V1 = 2.46 V; Zt = 4 Ω both ways
1. Formula: Forward: input `8/(1+4) = 1.6 A`, output `1.6×4 = 6.4 V`. Reverse: input `8/(9+4)` A, output `8×4/13 = 2.4615 V`. Transfer impedance (shared arm) is 4 Ω both ways.
2. Substitution: forward `Zt = 6.4/1.6 = 4 Ω`; reverse `Vout = 8×4/13 = 2.4615 V`, `Zt = 2.4615/(8/13) = 4 Ω`
Note: voltage gains differ (0.8000 forward, 0.3077 reverse); reciprocity equates transfer impedances, not voltage gains.
- **P2.14**: P<sub>max</sub> = 4.5 W at R<sub>L</sub> = 8 ohm
1. Formula: Maximum power transfer: `RL = Rth`; `Pmax = Vth^2/(4·Rth)`.
2. Substitution: `Pmax = 144/32 = 4.5 W` at `RL = 8 Ω`
- **P2.15**: V<sub>A</sub> = 7.06 V
1. Formula: KCL at A: `(VA−15)/5 + VA/10 + VA/8 = 0`, so `VA·(1/5+1/10+1/8) = 15/5`.
2. Substitution: `VA = 3/0.425 = 7.0588 V`
- **P2.16**: VA = 8.18 V, VB = -1.82 V
1. Formula: Supernode: `VA − VB = 10` and combined KCL `(VA − 12)/3 + VA/5 + VB/5 = 0`.
2. Substitution: `VA(1/3 + 2/5) = 12/3 + 10/5 = 6`; `VA = 8.1818 V`, `VB = −1.8182 V`
- **P2.17**: Rth = -10 Ω (Voc = Isc = 0; ratio 0/0 undefined)
1. Formula: Test source: `itest = vtest/10 − 0.2·vtest`; `Rth = vtest/itest`.
2. Substitution: `itest = −0.1·vtest`; `Rth = −10 Ω` (negative resistance: the dependent source delivers power)
- **P2.18**: RL = Rth (derivative zero at RL = Rth; e.g. Vth 20 V, Rth 2 Ω: PL,max = 50 W)
1. Formula: `dPL/dRL = 0` on `Vth^2·RL/(Rth+RL)^2` gives `(Rth+RL)^2 − 2RL(Rth+RL) = 0`, i.e. `RL = Rth`.
2. Substitution: `PL,max = Vth^2/(4Rth) = 400/8 = 50.0 W` at `RL = Rth`
- **P2.19**: RL = 18 Ω; P = 18 W
1. Formula: Efficiency `η = RL/(RL + Rth) ≥ 0.9` gives `RL ≥ 9·Rth = 18 Ω`; power `PL = Vth^2RL/(Rth+RL)^2`.
2. Substitution: `PL = 400×18/20^2 = 18.0 W`
- **P2.20**: i1 = 2.35 A, i2 = 0.5882 A
1. Formula: Mesh equations: `5i1 − 3i2 = 10` and `−3i1 + 4i2 + 2i1 = 0` (dependent source opposes clockwise mesh-2 travel — a drop).
2. Substitution: `−i1 + 4i2 = 0` gives `i1 = 4i2`; `20i2 − 3i2 = 10` gives `i2 = 0.5882 A`, `i1 = 2.3529 A`
- **P2.21**: Vth = 5.56 V, Rth = 2.22 Ω, I<sub>load</sub> = 0.769 A
- **P2.22**: Zin = 2.50 Ω, gain = 0.400, V2 = 4.80 V, I1 = 4.80 A
### Chapter 3 problems

- **P3.1**: 0.5413 A
- **P3.2**: 7.59 V
- **P3.3**: 0.8647 (86.47%)
- **P3.4**: vC(0+) = vC(0-); vC(∞) = 0 (source-free discharge)
- **P3.5**: 9 J (all dissipated in R)
- **P3.6**: 4.32 V
1. Formula: Charging from zero: `vC(t) = Vs(1 − e^(−t/RC))`, `τ = RC`.
2. Substitution: `τ = 1000 × 10^-5 = 10 ms`; `vC(20 ms) = 5(1 − e^-2) = 4.3233 V`
- **P3.7**: 0.4852 A
1. Formula: Source-free decay: `i(t) = I0·e^(−t/τ)`, `τ = L/R`.
2. Substitution: `τ = 0.1/10 = 10 ms`; `i(5 ms) = 0.8·e^-0.5 = 0.4852 A`
- **P3.8**: 9.057 V
1. Formula: Step response between limits: `vC = V∞ + (vC0 − V∞)e^(−t/τ)`.
2. Substitution: `τ = 2000 × 50×10^-6 = 0.1 s`; `vC(τ) = 12 − 8e^-1 = 9.057 V`
- **P3.9**: 2.53 A
1. Formula: Current rises to `V/R`: `i(t) = (V/R)(1 − e^(−t/τ))`, `τ = L/R`.
2. Substitution: `τ = 0.3/6 = 0.05 s`; `i(τ) = 4(1 − e^-1) = 2.5285 A`
- **P3.10**: s1 = -20.1 /s, s2 = -4980 /s
1. Formula: `s^2 + 2αs + ω0^2 = 0` with `α = R/2L = 2500`, `ω0^2 = 100000`.
2. Substitution: `s = −2500 ± √(2500^2 − 100000) = −2500 ± 2480` giving `−20.1` and `−4980 /s`
- **P3.11**: 3.16 V
1. Formula: `τ = RC = 0.01 s`; `vC = 5(1 − e^(−t/τ))` at `t = τ`.
2. Substitution: `5(1 − e^(−1)) = 3.1606 V`
- **P3.12**: s<sup>2</sup> + 200s + 100000 = 0; roots -100 ± j300 /s (underdamped)
1. Formula: `det(sI − A) = s^2 + (R/L)s + 1/(LC)` with `A = [[0, 1/C],[−1/L, −R/L]]`.
2. Substitution: `s^2 + 200s + 100000 = 0`; `s = −100 ± √(10000 − 100000) = −100 ± j300`
- **P3.13**: α = 200.0, ω₀ = 316 rad/s, ω<sub>d</sub> = 245 rad/s; underdamped
1. Formula: Series RLC: `α = R/(2L)`, `ω0 = 1/√(LC)`, `ωd = √(ω0^2−α^2)` (α < ω0: underdamped).
2. Substitution: `α = 40/0.2 = 200 /s`; `ω0 = 316 rad/s`; `ωd = 245 rad/s`
- **P3.14**: α = 200.0, ω₀ = 1000 rad/s, ω<sub>d</sub> = 980 rad/s; underdamped
1. Formula: Parallel RLC: `α = 1/(2RC)`, `ω0 = 1/√(LC)`, `ωd = √(ω0^2−α^2)` (underdamped).
2. Substitution: `α = 1/(2×250×10^-5) = 200 /s`; `ω0 = 1000 rad/s`; `ωd = 980 rad/s`
- **P3.15**: τ = 0.4700 s, i0 = 2.4 mA, vC(0.5) = 8.28 V
1. Formula: `τ = RC`; `i0 = V0/R`; `vC(t) = V0·e^(−t/τ)`.
2. Substitution: `τ = 10000×47×10^-6 = 0.4700 s`; `i0 = 24/10000 = 2.4000 mA`; `vC(0.5) = 24e^(−0.5/0.47) = 8.2832 V`
- **P3.16**: A = -0.5 A
1. Formula: Underdamped current `i(t) = e^(−αt)(C1·cos ωdt + A·sin ωdt)`. With `i(0) = 0` the cosine coefficient vanishes (`C1 = 0`); `A = −0.5 A` is the sine coefficient, fixed by the slope condition `di/dt(0+) = −vC(0)/L = −150 A/s` divided by `ωd = 300 rad/s`.
2. Substitution: With vC0 = 15 V in the Example 3.7 circuit, `A = -0.5 A`
- **P3.17**: i(t) = 3 - 2e<sup>-20t</sup> A; tau = 0.0500 s, Iss = 3 A
1. Formula: Complete response `i = Iss + (i0 − Iss)e^(−t/τ)`, `τ = L/R`.
2. Substitution: `Iss = 24/8 = 3 A`; `τ = 0.4/8 = 0.05 s`; `i = 3 − 2e^(−20t) A`
- **P3.18**: i(t) = i(0)e<sup>−t/τ</sup>, τ = L/R (e.g. L = 0.1 H, R = 10 Ω: τ = 0.0100 s)
1. Formula: Separate variables: `di/i = −(R/L)dt`; integrate with `i(0+) = i(0−)`.
2. Substitution: `ln i = −(R/L)t + const`; `τ = 0.1/10 = 0.0100 s` is the 63.2% decay time
- **P3.19**: R = 179 Ω
1. Formula: Critical: `α = ω0`, i.e. `R = 2√(L/C)`.
2. Substitution: `R = 2√(0.2/25×10^-6) = 2√8000 = 178.8854 Ω`
- **P3.20**: Rseen = 2857 Ω, τ = 28.6 ms
- **P3.21**: i = 1.333 A each; lost 0.0667 J of 0.200 J
### Chapter 4 problems

- **P4.1**: 120.2082 V
- **P4.2**: 15.708 ohm
- **P4.3**: 159 ohm
- **P4.4**: I = 6.0 A, in phase (0 deg)
- **P4.5**: series RL → R (pure resistance); series RC → ∞ (capacitor opens)
- **P4.6**: leads by 90°; Q absorbed is negative (delivers vars)
- **P4.7**: |Z| = 40.0 ohm, I = 2.5 A, pf = 0.6 lagging
1. Formula: `Z = R + jXL`; `|Z| = √(R^2+XL^2)`; `I = V/|Z|`; `pf = R/|Z|` (lagging).
2. Substitution: `|Z| = √(24^2+32^2) = 40.0 Ω`; `I = 2.5 A`; `pf = 0.6 lagging`
- **P4.8**: Z = 11.3137 angle -45.0 deg, I = 4.42 angle 45.0 deg
1. Formula: `Z = 8 + j(6−14) = 8 − j8`; `I = 50∠0°/Z`.
2. Substitution: `Z = 11.3137∠-45° Ω`; `I = 4.4194∠45° A`
- **P4.9**: 3.66 A
1. Formula: Pure inductor: `XL = 2πfL`; `I = V/XL`.
2. Substitution: `XL = 2π×50×0.2 = 62.83 Ω`; `I = 230/62.83 = 3.6606 A`
- **P4.10**: 3.61 A
1. Formula: Pure capacitor: `I = V·ωC`.
2. Substitution: `I = 230 × 2π×50 × 50×10^-6 = 3.6128 A`
- **P4.11**: Vrms = 141.4214 V, Vavg = 127 V
1. Formula: Sine averages: `Vrms = Vm/√2`; half-cycle average `= 2Vm/π`.
2. Substitution: `Vrms = 200/√2 = 141.4214 V`; `Vavg = 127.324 V`
- **P4.12**: I = 4.0 angle -53.1 deg A
1. Formula: `I = V/Z` with `Z = 15 + j20 = 25∠53.1° Ω`.
2. Substitution: `I = 100∠0°/25∠53.1° = 4.0∠-53.1° A`
- **P4.13**: I = 2.33∠72.3° A
1. Formula: `Z = 30 + j(31.4159 − 125.6637) = 30 − j94.2478 Ω`, `|Z| = 98.9 Ω`.
2. Substitution: `I = 230/98.9 = 2.3254 A` leading (capacitive) by `72.3°`
- **P4.14**: I = 19.7∠-24° A
1. Formula: Admittances add: `Y = 1/(3 + j4) + 1/(6 − j8) = 0.18 − j0.08 S`.
2. Substitution: `I = 100×Y`: magnitude `100×0.1970 = 19.7 A` at `−24°`
- **P4.15**: Vth = 60.9∠29.2° V, Zth = 2.66 + j1.48 Ω, I = 8.92∠42° A
1. Formula: Divider: `Vth = 120(3 + j4)/(9 + j4)`; `Zth = 6∥(3 + j4)`; then `I = Vth/(Zth + ZL)`.
2. Substitution: `Vth = 53.2 + j29.7 V`; `I = 6.6298 + j5.9669 A` (8.9195∠42°)
- **P4.16**: 159 Hz
1. Formula: Resonance: `f0 = 1/(2π√(LC))`.
2. Substitution: `f0 = 1/(2π√(0.1×10^-5)) = 159.1549 Hz`
- **P4.17**: VA = 50∠0° V
1. Formula: Nodal at A: `(VA − 100)/(10 + j10) + VA/20 + VA/(j20) = 0`; total admittance `0.1 − j0.1 S`.
2. Substitution: `VA = [100/(10 + j10)]/(0.1 − j0.1) = 50∠0° V`
- **P4.18**: θ = tan<sup>-1</sup>[(ωL − 1/(ωC))/R]; at resonance θ = 0° (instance R = 30, ωL − 1/(ωC) = 40: θ = 53.1°)
1. Formula: `Z = R + j(ωL − 1/(ωC))`; angle from rectangular components; resonance zeroes the bracket.
2. Substitution: `tan^-1(40/30) = 53.1°` for the instance; resonance bracket `= 0`
- **P4.19**: C = 67.5 µF
1. Formula: Unity pf needs `ωL = 1/(ωC)`: `C = 1/(ω^2L)` at ω = 314.1593 rad/s.
2. Substitution: `C = 1/((314.1593)^2×0.15) = 67.5 µF`
- **P4.20**: P50 = 76.1 W, P100 = 3.19 W, total 79.3 W
- **P4.21**: peak asymmetric current 6.88 A at 8.61 ms (steady-state peak 4.93 A); source 230∠−90° V cosine-reference switched at voltage zero, τ = 10.0 ms
### Chapter 5 problems

- **P5.1**: 977.5 W
- **P5.2**: 159 Hz
- **P5.3**: 0 W for both (reactive only)
- **P5.4**: energy oscillates between L and C; the source supplies only the loss component through Rd
- **P5.5**: S = 5000 VA, pf = 0.6 lagging
1. Formula: `S = √(P^2+Q^2)`; `pf = P/S`, lagging for inductive Q.
2. Substitution: `S = √(3000^2+4000^2) = 5000 VA`; `pf = 0.6 lagging`
- **P5.6**: Q<sub>C</sub> = 3000 var, C = 181 uF
1. Formula: Correction vars `QC = P·(tanφ1 − tanφ2)` with tanφ2 = 0 at unity; then `C = QC/(ω·V^2)`.
2. Substitution: `QC = 4000 × 0.75 = 3000 var`; `C = 181 µF`
- **P5.7**: Q0 = 5 (exact)
1. Formula: At resonance `Q = ω0·L/R` with `ω0 = 1/√(LC)`.
2. Substitution: `ω0 = 1000 rad/s`; `Q = 1000 × 0.05/10 = 5.0`
- **P5.8**: X<sub>C</sub> = 67.7 ohm, I = 3.4 A
1. Formula: `XC = 1/(ωC)`; `I = V/XC`.
2. Substitution: `XC = 1/(2π×50×47×10^-6) = 67.7 Ω`; `I = 3.3961 A`
- **P5.9**: fp = 158 Hz, Rd = 500 Ω (exact at fp), Qp = 10
1. Formula: `f0 = 1/(2π√(LC))`; `Rd = L/(RC)`; `Qp = Rd/√(L/C)`.
2. Substitution: `f0 = 159.1549 Hz`; `Rd = 0.05/(5×20×10^-6) = 500 Ω`; `Qp = 500/50 = 10`
- **P5.10**: Qc = 3460 var; C = 208 µF
1. Formula: `Qc = P(tanφ1 − tanφ2)`; `C = Qc/(ωV^2)`.
2. Substitution: `tanφ1 = 1.0202`, `tanφ2 = 0.3287`; `Qc = 5000×0.6915 = 3460 var`; `C = 208 µF`
- **P5.11**: Q0 = 8 (exact)
1. Formula: `Q = f0/BW`.
2. Substitution: `Q = 200/25 = 8.0`
- **P5.12**: 31.8 Hz
1. Formula: Bandwidth `Δf = f0/Q` using the P5.8 resonant frequency and quality factor.
2. Substitution: `Δf = 159.1549/5 = 31.831 Hz`
- **P5.13**: 100.0 V
1. Formula: At resonance the inductor voltage magnifies: `VL = Q·V`.
2. Substitution: `VL = 5 × 20 = 100.0 V`
- **P5.14**: 159 Hz (same LC product 1.0e-6 as P5.2)
1. Formula: `f0 = 1/(2π√(LC))`; compare the LC product with P5.3.
2. Substitution: `f0 = 1/(2π√(0.2×5×10^-6)) = 159.1549 Hz` (same LC product 10<sup>-6</sup> as P5.3)
- **P5.15**: I<sub>before</sub> = 61.5 A, Q<sub>C</sub> = 10000 var
1. Formula: Before: `I = P/(V·pf)`. Correction vars to unity: `QC = P·tanφ` with `tanφ = 1` at pf 0.7071.
2. Substitution: `I = 10000/(230 × 0.7071) = 61.5 A`; `QC = 10000 var`
- **P5.16**: pmax = P + |S|, pmin = P − |S| (instance P = 120, Q = 160: 320 W / −80 W)
1. Formula: Regroup sinusoidal terms: oscillation amplitude `√(P^2 + Q^2) = |S|` about mean P.
2. Substitution: `120 ± 200` gives `320.0 W` and `−80.0 W` for the instance
- **P5.17**: C = 2530 pF
1. Formula: `C = 1/((2πf0)^2·L)`.
2. Substitution: `C = 1/((2π×10^6)^2×10×10^-6) = 2530 pF`
- **P5.18**: C = 0.539 µF, Rd = 43.6 kΩ
- **P5.19**: exact |H| = 0.0995 (−20.0 dB), phase −84.3°; asymptote −20 dB (one decade past fc)
- **P5.20**: ω0 = 3160 rad/s, ζ = 0.0999, Q0 = 5.00; peaks (ζ < 1/√2): ω_peak = 3130 rad/s, |H|max = 5.03 (+14.0 dB)
- **P5.21**: asymptotes meet at −18.06 dB; exact |H(f0/10)| = −37.98 dB (asymptote −38.06 dB)
### Chapter 6 problems

- **P6.1**: 416 V
- **P6.2**: I<sub>ph</sub> = 10.0 A
- **P6.3**: 3980 W
- **P6.4**: W1 (R-line): cos(30° + 60°) = cos90° = 0
- **P6.5**: 0 A (three equal phasors 120° apart sum to zero)
- **P6.6**: 18.3 kW
1. Formula: Balanced three-phase power: `P = √3·VL·IL·cosφ`.
2. Substitution: `P = √3 × 415 × 30 × 0.85 = 18.3 kW`
- **P6.7**: P = 4800 W, φ = 40.9°, pf = 0.7559 lagging
1. Formula: Sum `W1 + W2 = P`; `tanφ = √3(W2 − W1)/(W1 + W2)` (W2 is the larger, B-line meter).
2. Substitution: `tanφ = √3×2400/4800 = 0.8660`; `φ = 40.9°`; `pf = cosφ = 0.7559`
- **P6.8**: 13.9 A
1. Formula: Delta branch current `Iph = VL/R`; line current `IL = √3·Iph`.
2. Substitution: `IL = √3 × 400/50 = 13.9 A`
- **P6.9**: 17.3 kVA
1. Formula: Apparent power `S = √3·VL·IL`.
2. Substitution: `S = √3 × 400 × 25 = 17.3 kVA`
- **P6.10**: 17.3 kVA
1. Formula: Open-delta capacity is `√3` times one unit rating (0.5774 = 1/√3 of the 30 kVA closed bank, or 0.866 of the two surviving units' 20 kVA total).
2. Substitution: `√3 × 10 = 17.3 kVA`
- **P6.11**: IN = 5 A
1. Formula: Neutral current is the phasor sum `IA + IB + IC` (with sign by the chosen reference direction).
2. Substitution: `(10 − 5 − j8.6603) + (−2.5 + j4.3301) = 2.5 − j4.3301`; magnitude `5.0000 A`
- **P6.12**: VNn = 46∠−60° V
1. Formula: `VNn = (VA/ZA + VB/ZB + VC/ZC)/(1/ZA + 1/ZB + 1/ZC)` with VA = 230∠0° etc.
2. Substitution: numerator `23 + 23∠−120° + 11.5∠120° = 5.75 − j9.9593`; divided by `0.25 S` gives `23 − j39.8 V = 46∠−60°`
- **P6.13**: 27.2 A in that phase conductor
1. Formula: Single-phase load on one phase: `I = P/(Vph·cosφ)` in that conductor.
2. Substitution: `I = 5000/(230 × 0.8) = 27.2 A`
- **P6.14**: W1 = 957 W, W2 = 7360 W, sum = 8310 W
1. Formula: Two-wattmeter readings (Section 6.4 convention, W1 on the R line): `W1 = VL·IL·cos(30°+φ)`, `W2 = VL·IL·cos(30°−φ)` with `cosφ = 0.6`.
2. Substitution: `φ = 53.1°`; `W1 = 8000·cos(83.1°) = 957 W`; `W2 = 8000·cos(-23.1°) = 7360 W`; sum `8310 W`
- **P6.15**: I<sub>ph</sub> = 36.2 A
1. Formula: Total power `P = 3·Vph·Iph·cosφ` (star), so `Iph = P/(3·Vph·cosφ)`.
2. Substitution: `Iph = 20000/(3 × 230 × 0.8) = 36.2 A`
- **P6.16**: VL = 398 V
1. Formula: `VRY = VR − VY = Vph(1.5 + j0.866) = √3·Vph∠30°`.
2. Substitution: `√3 × 230 = 398 V`
- **P6.17**: IL = 180 A
1. Formula: `P = √3·VL·IL·cosφ` solved for IL.
2. Substitution: `IL = 100000/(√3×400×0.8) = 180 A`
- **P6.18**: 7.86 kW and 19.86 kW; total 27.71 kW; bank 34.64 kVA
- **P6.19**: Z = 2.00 pu on the 100 MVA base; fault level 50.0 MVA; I<sub>fault</sub> = 2.62 kA
- **P6.20**: V0 = 20∠−60° V, V1 = 210∠0° V, V2 = 20∠60° V; the earth-fault event is the zero-sequence (earth-return) component, with negative sequence braking induction rotors
- **P6.21**: VNn = 46∠−60° V; Ia = Ib = 8.43 A, Ic = 5.52 A; P = 4.06 kW
### Chapter 7 problems
- **P7.1**: H = 2000 A/m, B = 3.02 T (linear model; real core saturates well below this)
- **P7.2**: ℛ ≈ 2.0×10<sup>5</sup> A-t/Wb (data carry 1–3 s.f.; unrounded calculator value 198944)
- **P7.3**: Req = 120000 A-t/Wb; φ = 5 mWb (exact for the stated round numbers)
- **P7.4**: aiding 0.19 H; opposing 0.11 H
- **P7.5**: 637 A-t
- **P7.6**: φ = 3.02 × 10<sup>-3</sup> Wb (3.02 mWb), B = 0.7540 T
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
- **P7.11**: ℛ ≈ 9.9×10<sup>5</sup> A-t/Wb
1. Formula: `ℛ = l/(μ0·μr·A)`.
2. Substitution: `0.3/(μ0×800×3×10^-4) = 9.95×10^5 ≈ 9.9×10^5 A-t/Wb`
- **P7.12**: Req ≈ 7.14×10<sup>4</sup> A-t/Wb
1. Formula: `℘eq = ℘1 + ℘2`; `ℛeq = 1/℘eq`.
2. Substitution: `Req = 1/(1/100000 + 1/250000) = 71400 ≈ 7.14×10^4 A-t/Wb`
- **P7.13**: L = 0.0349 H (34.9 mH)
1. Formula: `L = N^2/(ℛi + ℛg)` with series reluctances.
2. Substitution: `ℛi = 7.96×10^5`, `ℛg = 9.95×10^5`; `L = 62500/1790493 ≈ 0.0349 H`
- **P7.14**: 0.11 H
1. Formula: Series opposition: `L = L1 + L2 − 2M` with L1, L2, M from P7.8.
2. Substitution: `L = 0.2 + 0.45 − 2 × 0.27 = 0.11 H`
- **P7.15**: H<sub>gap</sub> ≈ 7.96×10<sup>5</sup> A/m (gap dominates mmf)
1. Formula: In air `B = μ0·H`, so `H = B/μ0` — the gap takes almost all the mmf.
2. Substitution: `H = 1/(4π×10^-7) = 7.96×10^5 A/m`
- **P7.16**: k = 0.8
1. Formula: Coupling coefficient `k = M/√(L1·L2)`.
2. Substitution: `k = 0.12/√(0.09 × 0.25) = 0.8`
- **P7.17**: Φ = 3.75 mWb, L = 1.25 H, W = 1.41 J
1. Formula: `Φ = N·I/ℛ`; `L = N^2/ℛ`; `W = ½·L·I^2`.
2. Substitution: `Φ = 500×1.5/200000 = 3.7500 mWb`; `L = 500^2/200000 = 1.2500 H`; `W = 0.5×1.25×1.5^2 = 1.4063 J`
- **P7.18**: Leq = L1 + L2 + 2M (instance L1 = 0.1, L2 = 0.05, M = 0.02: 0.1900 H)
1. Formula: Series current i in both; total voltage `v = v1 + v2 = (L1 + M)i' + (M + L2)i'` by dots-aiding signs.
2. Substitution: `Leq = 0.1 + 0.05 + 2×0.02 = 0.1900 H` for the instance
- **P7.19**: N = 134 turns (134 ideal)
1. Formula: `L = N^2/ℛtotal` gives `N = √(L·ℛtotal)`; round up to whole turns.
2. Substitution: `N = √(0.01×1790000) = 134` → `134 turns`
- **P7.20**: Mmax = 0.200 H; M = 0.25 H gives Wmin = −0.1125 J < 0: impossible
1. Formula: `Wmin = ½L1i1^2(1 − M^2/(L1L2))` at `i2 = −M·i1/L2` (opposing).
2. Substitution: `M ≤ √(0.1×0.4) = 0.2 H`; `i1 = 2 A`, `i2 = −1.25 A`: `W = 0.2 + 0.3125 − 0.625 = −0.1125 J`
- **P7.21**: |Vout| = 11.15 V (unchanged magnitude, reversed polarity); i2 = 1.12∠−45.8° A
1. Formula: Mutual terms change sign: `−jωM` off-diagonals.
2. Substitution: `i1 = 3.3051∠−78.3° A` (unchanged); `i2 = 0.7773 − j0.7997 A` = −(aiding i2); `|Vout| = 11.15 V`, phase reversed 180°

### Chapter 8 problems
- **P8.1**: 639 V
- **P8.2**: 100.0 (100:1)
- **P8.3**: 30.0 W
- **P8.4**: on OC the applied voltage is rated, so core loss and magnetising current are at full-load values; on SC the voltage is tiny and under-represents the core
- **P8.5**: x* = 0.5000; etamax = 94%
- **P8.6**: 200.0 A
1. Formula: Ideal transformer current ratio inverse to voltage ratio: `I2 = I1·(V1/V2)`, ratio 100 meaning 11000 V → 110 V.
2. Substitution: `I2 = 2 × 100 = 200.0 A`
- **P8.7**: 460.0 ohm
1. Formula: No-load (core-loss) resistance `Rc = V^2/Pc`.
2. Substitution: `Rc = 230^2/115 = 460.0 Ω`
- **P8.8**: 31.74 ohm (HV)
1. Formula: SC test: `Req = Psc/Irated^2` with `Irated = 5000/2300 A`.
2. Substitution: `Req = 150/(5000/2300)^2 = 31.74 Ω` (HV)
- **P8.9**: 95.7%
1. Formula: Efficiency `η = Pout/(Pout + Pc + Pcu)`.
2. Substitution: `η = 4500/(4500 + 90 + 110) = 95.7%`
- **P8.10**: 230.0 V
1. Formula: Ideal ratio: `V2 = V1·N2/N1`.
2. Substitution: `V2 = 2300 × 100/1000 = 230.0 V`
- **P8.11**: Icirc = 5% of rated (5 A on a 100 A rating)
1. Formula: Mismatch EMF `0.5% × 230 = 1.15 V` drives current through two `%Z` impedances in series.
2. Substitution: `Icirc/Irated = 0.005/(2×0.05) = 5.00%`
- **P8.12**: Rc = 1150 Ω; Xm = 235 Ω
1. Formula: Core-loss component `Iw = I0·cosφ`; magnetising `Im = I0·sinφ`; `Rc = V/Iw`, `Xm = V/Im`.
2. Substitution: `Iw = 0.2 A`, `Rc = 230/0.2 = 1150 Ω`; `Im = 0.9798 A`, `Xm = 230/0.9798 = 235 Ω`
- **P8.13**: Zeq = 4 Ω, Req = 3.2 Ω, Xeq = 2.4 Ω; %Z = 5%
1. Formula: `Zeq = Vsc/Isc`; `Req = Psc/Isc^2`; `Xeq = √(Zeq^2 − Req^2)`; `%Z = Vsc/Vrated × 100`.
2. Substitution: `Zeq = 20/5 = 4 Ω`; `Req = 80/25 = 3.2 Ω`; `Xeq = √(16 − 10.24) = 2.4 Ω`; `%Z = 5.00%`
- **P8.14**: x = 0.9045
1. Formula: Maximum efficiency when copper loss equals core loss: `x^2·Pcu,fl = Pc`, so `x = √(Pc/Pcu,fl)`.
2. Substitution: `x = √(90/110) = 0.9045`
- **P8.15**: 95.8%
1. Formula: At the optimum x from P8.14, output `= x·4500 W`; losses `= 90 + x^2·110 = 180 W` (equal at the optimum).
2. Substitution: `ηmax = 4070/(4070 + 180) = 95.8%`
- **P8.16**: lagging 4.55%; leading -0.7118%
1. Formula: `reg ≈ R%·cosφ + X%·sinφ` (lagging, +) / `R%·cosφ − X%·sinφ` (leading)`.
2. Substitution: lagging `2.40×0.8 + 4.3863×0.6 = 4.5518%`; leading `1.92 − 2.6318 = −0.7118%`
- **P8.17**: 652 VA winding
1. Formula: Autotransformer winding handles the fraction `(V1−V2)/V1` of throughput VA.
2. Substitution: `5000 × 30/230 = 652 VA` winding
- **P8.18**: maximum regulation (largest drop) at lagging pf with `tanφ = X%/R% = 1.83` (R% = 2.40, X% = 4.39, φ = 61.3°). At leading pf the `X%·sinφ` term subtracts instead of adding, so a low-R% unit rises in voltage (negative regulation) on leading loads.
1. Formula: Differentiate `R%·cosφ + X%·sinφ` with respect to φ: derivative zero at `tanφ = X%/R%`.
2. Substitution: `tanφ* = 4.3863/2.40 = 1.8276`; `φ* = 61.3°`
- **P8.19**: N1 = 2590 turns (use 2590); N2 = 259 turns (use 259)
1. Formula: `E = 4.44·f·Φm·N` per winding at rated rms voltage.
2. Substitution: `N1 = 2300/(4.44×50×0.004) = 2590`; `N2 = 259.01`
- **P8.20**: lagging: approx 9.80%, exact 9.99%; leading: approx −3.40%, exact −2.75%
1. Formula: Exact `V20 = V2 + I2(R2 + jX2)`, `%Reg = (|V20|/|V2| − 1)×100`.
2. Substitution: lagging `Δ = 0.098 + j0.0392 pu` → `9.986%`; leading `Δ = −0.0034 + j0.0532 pu` → `−2.753%`
- **P8.21**: η_day = 95.0% (Eout 94.4, Ecore 2.40, ECu 2.574 kWh); naive copper 72.5 W vs true 107 W
1. Formula: Energies `∝ ⟨x⟩`, `⟨x^2⟩` over 24 h; `η = Eout/(Eout+Ecore+ECu)`.
2. Substitution: `⟨x⟩ = 0.4917`, `⟨x^2⟩ = 0.3575`; `ECu = 300×0.3575×24/1000 = 2.574 kWh`; `η = 94.4/99.37 = 95.0%`

### Chapter 9 problems
- **P9.1**: 9.0 N
- **P9.2**: 3.375 V
- **P9.3**: 300.0 W
- **P9.4**: 1400 rpm
- **P9.5**: factor 1.25 (ω = Eb/(kΦ) with Φ × 0.8)
- **P9.6**: 150.0 V
1. Formula: Generator EMF: `Eg = (Φ·Z·N/60)·(P/A)`.
2. Substitution: `Eg = (0.015 × 600 × 1000/60) × 1 = 150.0 V`
- **P9.7**: 17.1887 N·m
1. Formula: Developed power `Pm = Eb·Ia`; torque `T = Pm/ω` with `ω = 2πN/60`.
2. Substitution: `T = 180 × 12/(1200 × 2π/60) = 17.1887 N·m`
- **P9.8**: 90.0%
1. Formula: Efficiency `η = Pout/(Pout + Ploss1 + Ploss2)`.
2. Substitution: `η = 3600/(3600 + 250 + 150) = 90.0%`
- **P9.9**: Eb = 222 V, kΦ = 1.77, T = 35.3326 N·m
1. Formula: `Eb = V − Ia·Ra`; `kΦ = Eb/ω`; `T = kΦ·Ia`.
2. Substitution: `Eb = 230 − 20×0.4 = 222 V`; `ω = 125.6637 rad/s`; `kΦ = 222/125.6637 = 1.7666`; `T = 1.7666×20 = 35.3326 N·m`
- **P9.10**: 4440 W
1. Formula: Electromechanical power `Pm = Eb·Ia` for the motor of P9.9.
2. Substitution: `Pm = 222 × 20 = 4440 W`
- **P9.11**: 18.0 N
1. Formula: Lorentz force `F = B·i·l`.
2. Substitution: `F = 0.6 × 40 × 0.75 = 18.0 N`
- **P9.12**: extra rheostat = 460 Ω (total field resistance 920 Ω)
1. Formula: Halving If at fixed V needs double total resistance: `Rtotal = V/(If/2)`.
2. Substitution: `If = 230/460 = 0.5 A`; halved to `0.25 A` needs total `230/0.25 = 920 Ω`, i.e. `460 Ω` extra
- **P9.13**: Eb = 210 V; kPhi = 1.34 V·s/rad
1. Formula: `Eb = V − Ia·Ra`; `kΦ = Eb/ω` with ω = 1500×2π/60.
2. Substitution: `Eb = 230 − 20 = 210 V`; `kΦ = 210/157.0796 = 1.3369`
- **P9.14**: Eb = 206 V
1. Formula: `Eb = V − Ia(Ra + Rse)`.
2. Substitution: `Eb = 230 − 30×0.8 = 206.0 V`
- **P9.15**: factor 1.33
1. Formula: At fixed terminal voltage Eb ≈ V is constant and `Eb ∝ Φ·n`, so speed scales as `1/Φ`.
2. Substitution: Flux ×0.75 `→` speed factor `1/0.75 = 1.3333`
- **P9.16**: 9.07 N·m at 1000 rpm; 10.1 N·m at 900 rpm
1. Formula: `T = P/ω` with `ω = 2πN/60`; at constant power torque trades inversely with speed.
2. Substitution: `T = 950/(1000 × 2π/60) = 9.0718 N·m`; at 900 rpm `ω = 94.2478 rad/s`, `T = 950/94.2478 = 10.1 N·m` (same power, slower shaft, proportionally larger torque — the control implication).
- **P9.17**: 1110 rpm
1. Formula: `n ∝ 1/Φ` at fixed voltage (resistance drop neglected).
2. Substitution: `n2 = 1000/0.9 = 1110 rpm`
- **P9.18**: T = kΦ·Ia = 1.34 × 40 = 53.5 N·m (constant-sign average: commutator reverses ia at dM/dθ sign changes, θ = 0, π)
- **P9.19**: Rf2 = 253 Ω (23 Ω rheostat added)
1. Formula: Below saturation `Φ ∝ If` and speed `∝ 1/Φ`, hence speed `∝ 1/If` (the unsaturated approximation the stem states); 1.10× speed needs `If2 = If1/1.10`, `Rf2 = V/If2`.
2. Substitution: `If1 = 1.0 A`; `If2 = 0.9091 A`; `Rf2 = 230/0.9091 = 253.0 Ω`
- **P9.20**: ω = 225.6 rad/s, Ia = 39.1 A; eigenvalues −7.84, −42.4 /s
1. Formula: Steady pair from model; roots of `(La·s + Ra)(J·s + B) + kΦ^2 = 0`.
2. Substitution: `200 = 0.5Ia + 0.8ω`, `0.8Ia = 20 + 0.05ω` → `ω = 225.6`, `Ia = 39.1`; `0.002s^2 + 0.1005s + 0.665 = 0`
- **P9.21**: add 57.5 Ω (total 287.5 Ω); kΦ falls to 0.96; T at 30 A falls 36.0 → 28.8 N·m
1. Formula: Speed `∝ 1/If`; `T = kΦ·Ia`.
2. Substitution: `If = 1/1.25 = 0.8 A`; `Rtot = 230/0.8 = 287.5 Ω`; `kΦ = 1.2×0.8 = 0.96`

### Chapter 10 problems
- **P10.1**: 3000 rpm
- **P10.2**: 4.0%
- **P10.3**: 750 rpm
- **P10.4**: s = 0.0333; f2 = 1.67 Hz
- **P10.5**: P = 6 poles (exact integer)
- **P10.6**: 2.5 Hz
1. Formula: Rotor (slip) frequency `fr = s·f`.
2. Substitution: `fr = 0.05 × 50 = 2.5 Hz`
- **P10.7**: 143.2394 N·m
1. Formula: Torque from air-gap power: `T = Pg/ωs`, `ωs = 2π·ns/60`.
2. Substitution: `T = 15000/(1000 × 2π/60) = 143.2394 N·m`
- **P10.8**: 14400 W
1. Formula: Mechanical developed power `Pm = (1−s)·Pg`.
2. Substitution: `Pm = 0.96 × 15000 = 14400 W`
- **P10.9**: 600.0 W
1. Formula: Rotor copper loss `Pcu,r = s·Pg`.
2. Substitution: `Pcu,r = 0.04 × 15000 = 600 W`
- **P10.10**: 1460 rpm
1. Formula: Rotor speed `nr = (1−s)·ns`.
2. Substitution: `nr = 0.97 × 1500 = 1455 rpm`
- **P10.11**: s = 0.03 (3%)
1. Formula: Slip `s = (ns − nr)/ns`.
2. Substitution: `s = (1500 − 1455)/1500 = 0.03` (3%)
- **P10.12**: sm = 0.2216
1. Formula: `sm = R2'/√(Rth^2 + (Xth + X2')^2)`.
2. Substitution: `sm = 0.5/√(0.09 + 4.9997) = 0.5/2.2561 = 0.2216`
- **P10.13**: T = 51.9 N·m
1. Formula: `T = 3·I2'^2(R2'/s)/ωs` with `I2' = Vth/|Zth + Z2'/s|`.
2. Substitution: `I2' = 200/√((0.5 + 13.3)^2 + 2.2^2) = 14.3 A`; `T = 51.9 N·m`
- **P10.14**: Zbr = 2.50∠32° Ω per phase (Req = 2.12 Ω, Xeq = 1.32 Ω)
1. Formula: `Zbr = V/I` magnitude and angle; components from cos/sin of 32°.
2. Substitution: `|Zbr| = 100/40 = 2.5 Ω` at `+32°` (inductive: current lags voltage); `Req = 2.5cos32° = 2.12 Ω`, `Xeq = 2.5sin32° = 1.32 Ω`
- **P10.15**: 30.0 A; 10.4 kVA full-load; 20.8 kVA star-start
1. Formula: Star connection puts `V/√3` on each winding: line current `Istar = IDOL/3`; input `S = √3·VL·I`; starting torque `∝ Vphase^2` falls to `(1/√3)^2 = 1/3` of DOL torque — torque and line current both scale by exactly one-third (Chapter 10, Section 10.5).
2. Substitution: `IDOL = 6 × 15 = 90 A`; `Istar = 90/3 = 30.0 A`; `SFL = √3 × 400 × 15 = 10400 VA`; `Sstar = √3 × 400 × 30 = 20800 VA`.
- **P10.16**: 31.831 N·m
1. Formula: `T = Pg/ωs` at `ns = 1500 rpm`.
2. Substitution: `T = 5000/(1500 × 2π/60) = 31.831 N·m`
- **P10.17**: shaft 9200 W, eta = 83.6%
1. Formula: Developed power `Pm = (1−s)·Pg`; shaft power subtracts friction/mechanical loss: `Pshaft = Pm − Pfric`; overall `η = Pshaft/(Pg + stator loss)`.
2. Substitution: `Pm = 0.96 × 10000 = 9600 W`; `Pshaft = 9600 − 400 = 9200 W`; `η = 9200/11000 = 83.6%`
- **P10.18**: sm = R2'/√(Rth<sup>2</sup> + (Xth + X2')<sup>2</sup>) (instance R2' = 0.4, Rth = 0.5, Xtot = 2.2: sm = 0.1773)
1. Formula: Torque `∝ (R2'/s)/[(Rth + R2'/s)^2 + (Xth + X2')^2]`; set derivative to zero and solve for s.
2. Substitution: instance: `0.4/√(0.25 + 4.84) = 0.1773`
- **P10.19**: R2' = 2.26 Ω
1. Formula: Maximum torque at `s = 1` needs `R2' = √(Rth^2 + (Xth + X2')^2)`.
2. Substitution: `R2' = √(0.25 + 4.84) = 2.2561 Ω`
- **P10.20**: 131.5 V/phase (227.7 V line) at 25 Hz incl. boost; 75 Hz: flux 0.667 pu, breakdown ×0.444
1. Formula: `V/f` scaling plus `Vboost ≈ I·R1`; above base `Φ ∝ 1/f`.
2. Substitution: ideal `230.9/2 = 115.5 V`; boost `20×0.8 = 16 V` → `131.5 V/phase`; 75 Hz `Φ = 50/75 = 0.667 pu`, `Tbr ∝ Φ^2 = 0.444`
- **P10.21**: Req = 0.800 Ω, Xeq = 1.83 Ω; R2′ = 0.400 Ω, X1 = X2′ = 0.917 Ω; Vth = 224∠0.7° V, Rth = 0.377 Ω, Xth = 0.894 Ω; sm = 0.216, Tmax = 215 N·m

### Chapter 11 problems
- **P11.1**: 50.0 Hz
- **P11.2**: dP/ddelta = 31200 W/rad at delta = 30°
- **P11.3**: 10° per step; 36 steps/rev (exact integers)
- **P11.4**: dP/dδ → 0 (Pmax·cos90° = 0): no restoring torque; the machine pulls out of synchronism beyond δ = 90°
- **P11.5**: absorbs reactive (lagging) vars: Ef < the over-excited value makes Q negative at fixed V
- **P11.6**: 28.6479 N·m
1. Formula: `T = P/ω` with `ω = 2πN/60`.
2. Substitution: `T = 3000/(1000 × 2π/60) = 28.6479 N·m`
- **P11.7**: Ef = 266∠9.4° V per phase
1. Formula: `I = P/(3·V·pf)` at angle −36.9°; `Ef = V + j·Ia·Xs`.
2. Substitution: `I = 15000/(3×230×0.8) = 27.2 A`; `Ef = 230 + j2×27.2∠−36.9° = 262.6087 + j43.5 V`
- **P11.8**: 50.0 Hz
1. Formula: Frequency `f = P·N/120`.
2. Substitution: `f = 10 × 600/120 = 50.0 Hz`
- **P11.9**: 444.0 V
1. Formula: EMF equation per phase: `E = 4.44·f·Φm·N`.
2. Substitution: `E = 4.44 × 50 × 0.01 × 200 = 444.0 V`
- **P11.10**: 314.1593 rad/s
1. Formula: Synchronous angular speed `ωs = 2πf`.
2. Substitution: `ωs = 2π × 50 = 314.1593 rad/s`
- **P11.11**: 1.8° per step
1. Formula: Bipolar hybrid: `θs = 360°/(2·m·Nr)`.
2. Substitution: `θs = 360/(2×2×50) = 1.8°`
- **P11.12**: Q = 10300 var (delivered, lagging load side)
1. Formula: `Q = (3V/Xs)(Ef·cosδ − V)` with δ = 30°.
2. Substitution: `Q = 345 × (260 − 230) = 10300 var`
- **P11.13**: P = 33000 W (approx; exact 3·230·280/2·sin20°)
1. Formula: `P3φ = (3·V·Ef/Xs)·sinδ`.
2. Substitution: `P = 96600 × 0.34202 = 33000 W`
- **P11.14**: 1200 rpm; 125.6637 rad/s; 1.88°
1. Formula: `ns = 120·f/P`; `ωm = 2π·ns/60`; bipolar hybrid step angle `β = 360°/(2·m·Nr)`.
2. Substitution: `ns = 120 × 60/6 = 1200.0 rpm`; `ωm = 2π × 1200/60 = 125.6637 rad/s`; `β = 360/(2 × 4 × 24) = 1.8750°`.
- **P11.15**: 2.09 kW
1. Formula: Mechanical power `P = T·ω` with `ω = 2πN/60`.
2. Substitution: `P = 20 × 1000 × 2π/60 = 2.0944 kW`
- **P11.16**: 0.72 degrees
1. Formula: Step angle (bipolar hybrid) `= 360/(2 × rotor teeth × phases)`.
2. Substitution: `360/(2 × 50 × 5) = 0.72°`
- **P11.17**: 200 steps/rev (exact)
1. Formula: Steps per revolution `= 360/step angle` from P11.11.
2. Substitution: `360/1.8 = 200 steps/rev`
- **P11.18**: dP/dδ = Pmax·cosδ = 90774.3072 W/rad at δ = 20°
1. Formula: Real part of `3·V·[(Ef∠δ − V)/(jXs)]*` simplifies to `(3VEf/Xs)sinδ`.
2. Substitution: `dP/dδ = 96600 × cos20° = 90774.3072 W/rad`
- **P11.19**: Xs ≤ 1.29 Ω per phase
1. Formula: `Pmax = 3VEf/Xs ≥ 150000` solved for Xs.
2. Substitution: `Xs ≤ 3×230×280/150000 = 1.2880 Ω`
- **P11.20**: lagging |Ef| = 184.2 V; leading |Ef| = 325.4 V
1. Formula: `Ia = P/(V·pf)` lagging at -36.87 deg, leading at +36.87 deg; `Ef = V − jXs·Ia`.
2. Substitution: `|Ia| = 16.30 A`; lagging `Ef = 151.7 − j104.3 V` → `184.2 V`; leading `Ef = 308.3 − j104.3 V` → `325.4 V`
- **P11.21**: ω = 250 rad/s; E = 30 V, I = 5.0 A, P = 150 W
1. Formula: `I = T/kt`; `E = V − I·R`; `ω = E/ke`.
2. Substitution: `I = 0.6/0.12 = 5 A`; `E = 36 − 6 = 30 V`; `ω = 30/0.12 = 250 rad/s`; `P = E·I = 150 W`

### Chapter 12 problems
- **P12.1**: 1000 Ω/V
- **P12.2**: 0.0100 Ω (0.01 Ω exact)
- **P12.3**: 4.69 A
- **P12.4**: MI torque ∝ I<sup>2</sup> (always deflecting the same way, responds to RMS); PMMC torque ∝ I (reverses with current, reads average)
- **P12.5**: PMMC: Td ∝ I and restoring torque ∝ θ, so θ ∝ I (uniform). MI: Td ∝ I<sup>2</sup>, so θ ∝ I<sup>2</sup> (cramped low end)
- **P12.6**: 1990 W
1. Formula: Wattmeter reads average power `P = V·I·cosφ`.
2. Substitution: `P = 230 × 10 × 0.866 = 1991.8 W`
- **P12.7**: RE ≤ 0.5000 Ω
1. Formula: `RE ≤ Vt,max/If`.
2. Substitution: `RE ≤ 25/50 = 0.5 Ω`
- **P12.8**: I = 6.52 A; choose next standard fuse above load (10 A class), below conductor rating
1. Formula: Load current `I = P/V`; fuse rating chosen above load current (standard 10 A).
2. Substitution: `I = 1500/230 = 6.5217 A`; choose next standard fuse above load (10 A)
- **P12.9**: 3100 W
1. Formula: Balanced three-phase: `P = 3·Vph·Iph·cosφ`.
2. Substitution: `P = 3 × 230 × 5 × 0.9 = 3105 W`
- **P12.10**: 3000 revolutions
1. Formula: Revolutions `= K × P × t` with energy in kWh.
2. Substitution: `rev = 1000 × 2 × 1.5 = 3000 revolutions`
- **P12.11**: Rx = 940 Ω
1. Formula: `Rx = R2·R3/R1` at balance (Section 12.3.3).
2. Substitution: `Rx = 470×200/100 = 940 Ω`
- **P12.12**: Rmult(10 V) = 9950 Ω, Rmult(50 V) = 49950 Ω, sensitivity = 1000 Ω/V
1. Formula: Total resistance `Rtot = Vrange/Ig`; multiplier `Rmult = Rtot − Rm`; sensitivity `S = 1/Ig` Ω/V.
2. Substitution: `Rtot(10 V) = 10/0.001 = 10000 Ω`, `Rmult = 10000 − 50 = 9950 Ω`; `Rtot(50 V) = 50/0.001 = 50000 Ω`, `Rmult = 49950 Ω`; `S = 1/0.001 = 1000 Ω/V`
- **P12.13**: 0.3 kWh
1. Formula: `Energy = P × t`.
2. Substitution: `1 kW × 0.3 h = 0.3 kWh`
- **P12.14**: If = 10.6 A; Vtouch = 209 V; Ibody = 209 mA. The 10.64 A fault will not trip a 16 A/32 A MCB; a 30 mA RCD is required to clear the fault in milliseconds.
1. Formula: Parallel pair `RE ∥ Rbody`; `Ifault = V/(Rloop + RE ∥ Rbody)`; `Vtouch = Ifault × (RE ∥ Rbody)`; `Ibody = Vtouch/Rbody`.
2. Substitution: `RE ∥ Rbody = 20×1000/1020 = 19.6 Ω`; `Ifault = 230/(2.0 + 19.6) = 10.6 A`; `Vtouch = 10.6 × 19.6 = 209 V`. 10.64 A < 16 A, so no MCB trip; RCD required.
- **P12.15**: E = 39.7887 lux
1. Formula: `E = Φ/(4πd^2)` for isotropic emission.
2. Substitution: `E = 2000/(4π×2^2) = 39.7887 lux`
- **P12.16**: Ifault = 19.5 A; Vtouch = 191 V; Ibody = 382 mA
1. Formula: Wet-skin parallel model: `Rpar = RE∥Rbody`; `Ifault = V/(2.0 + Rpar)`; `Vtouch = Ifault·Rpar`; `Ibody = Vtouch/Rbody`.
2. Substitution: `Rpar = 9.8039 Ω`; `Ifault = 19.5 A`; `Vtouch = 191 V`; `Ibody = 382.06 mA`
- **P12.17**: 2770 W
1. Formula: Balanced total power `P = √3·VL·IL·cosφ`.
2. Substitution: `P = √3 × 400 × 5 × 0.8 = 2770 W`
- **P12.18**: Td = 4 µN·m (4×10<sup>-6</sup> N·m) for the instance
1. Formula: Each side conductor carries `F = BIl`; two sides at radius w/2 give torque `2·F·(w/2)·N`.
2. Substitution: `Td = 100×0.2×2×10^-4×0.001 = 4×10^-6 N·m`
- **P12.19**: Rsh = 0.0025 Ω (0.002500 Ω)
1. Formula: `Rsh = Rm/(m − 1)`, `m = 20/0.001 = 20000`.
2. Substitution: `Rsh = 50/19999 = 0.0025001 Ω`
- **P12.20**: RE=20: 10.17 A, 199 V, 199 mA; RE=5: 28.8 A, 143 V, 144 mA; neither trips 32 A — RCD required
1. Formula: `If = V/(Rext + RE∥Rbody)`; `Vt = If·(RE∥Rbody)`.
2. Substitution: RE=20: `par = 19.61 Ω`, `If = 10.17 A`, `Vt = 199.5 V`; RE=5: `28.84 A`, `143.5 V`
- **P12.21**: reads 9.52 V (−4.76%); corrected 10.00 V
1. Formula: Loaded lower arm `100k ∥ 1M`; correction `×(1 + Rs/Rv)`.
2. Substitution: `90.91 kΩ`; `Vmeas = 20×90.91/190.91 = 9.524 V`; `×(1 + 50/1000) = 10.00 V`

### Appendix A problems
- **PA.1**: 159.1549 Hz
- **PA.2**: silicon ≈ 0.6–0.7 V; ideal = 0 V with zero resistance above the knee
- **PA.3**: gain → 0 like 1/f; op-amp gain-bandwidth and slew limits dominate in practice
- **PA.4**: 350 ohm
1. Formula: Series resistor from KVL: `R = (Vs − Vf)/If`.
2. Substitution: `R = (9 − 2)/0.020 = 350 Ω`
- **PA.5**: 108.2254 V
1. Formula: Full-wave average: `Vdc = 2Vm/π` (ideal diodes).
2. Substitution: `Vdc = 2×170/π = 108.2254 V`
- **PA.6**: 2.0 mA
1. Formula: BJT current gain: `IC = β·IB`.
2. Substitution: `IC = 50 × 40 µA = 2.0 mA`
- **PA.7**: ideal −12.0 V; a non-rail-to-rail op-amp on ±12 V rails cannot deliver −12.0 V (needs 1–2 V headroom) — output saturates near −10.5 V
- **PA.8**: gain -15.0
1. Formula: Inverting gain: `Av = −Rf/Rin`.
2. Substitution: `Av = −33/2.2 = −15.0`
- **PA.9**: Av = -188
1. Formula: `gm = Ic/VT` with `VT = 25 mV`; bypassed emitter `Av = −gm·RC`.
2. Substitution: `gm = 0.001/0.025 = 40 mS`; `Av = −0.040×4700 = -188`
- **PA.10**: 19.0986 V
1. Formula: Half-wave average: `Vdc = Vm/π` (ideal diode).
2. Substitution: `Vdc = 60/π = 19.0986 V`
- **PA.11**: -1.5 V
1. Formula: Summing amplifier `vo = −(RF/R1)V1 − (RF/R2)V2` (virtual earth).
2. Substitution: `vo = −(10/10)(1) − (10/10)(0.5) = −1.5000 V`
- **PA.12**: RL,min = 79.6875 Ω
1. Formula: Series current `Is = (Vs − Vz)/Rs`; the zener keeps at least `Iz,min`, so `IL,max = Is − Iz,min` and `RL,min = Vz/IL,max`.
2. Substitution: `Is = (12 − 5.1)/100 = 0.069 A`; `IL,max = 0.069 − 0.005 = 0.064 A`; `RL,min = 5.1/0.064 = 79.6875 Ω`
- **PA.13**: -2 V
1. Formula: Differentiator `vo = −RC·dvin/dt` (constant input slope).
2. Substitution: slope `2 V/ms = 2000 V/s`; `vo = −(10000 × 0.1×10^-6) × 2000 = −2 V`
- **PA.14**: 103.1864 V
1. Formula: Half-wave average with diode drop `Vdc ≈ Vm/π − VD/2`.
2. Substitution: `Vm = 325.2691 V` (230√2 peak); `Vdc ≈ 325.2691/π − 0.7/2 = 104 − 0.35 = 103.1864 V`
- **PA.15**: 7078 Ω (7.08 kΩ)
1. Formula: `Rin(base) = (β+1)(re + RE)` with `re = VT/IE = 25 Ω`; stage total `Rin(base) ∥ R1 ∥ R2` (Example A.14).
2. Substitution: `Rin(base) = 101×(25 + 470) = 49995 Ω`; `49995 ∥ 8245.6 Ω = 7078 Ω`
- **PA.16**: follows within -5 V to +5 V; clipped outside
1. Formula: Ideal biased clipper passes the input between its reference rails and clamps at the rails outside them.
2. Substitution: rails at `+5 V` and `−5 V`: `−5 V ≤ vo ≤ +5 V` passes unchanged; beyond ±5 V the output is clipped at the rail
- **PA.17**: Av = −gm·RC (instance gm = 40 mS, RC = 4.7 kΩ: −188)
1. Formula: Bypassed emitter sits at AC ground; `vce = −gm·vbe·RC`, so `Av = vce/vbe = −gm·RC` with `gm = Ic/VT`, `VT = 25 mV`.
2. Substitution: `gm = 0.001/0.025 = 40 mS`; `Av = −0.040×4700 = -188`
- **PA.18**: RC = 5000 Ω
1. Formula: `Av = −gm·RC` solved for `RC = |Av|/gm` with `gm = Ic/VT`, `VT = 25 mV`.
2. Substitution: `gm = 0.001/0.025 = 40 mS`; `RC = 200/0.040 = 5000 Ω`
- **PA.19**: ID = 3.13 mA, VDS = 2.63 V ≥ VGS−Vth = 2.50 V (saturation, barely); gm = 2.50 mS, Av = −7.50
- **PA.20**: rd = VT/ID = 25 mV/2.00 mA = 12.5 Ω; vacross = 200 mV × 12.5/500 = 5.00 mV rms


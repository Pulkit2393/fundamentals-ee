# Appendix C — Formula Handbook and Solved Answer Key

Handbook half; problem answers are original and were computed with Python (sympy/cmath) before writing.

## C.0 How to use this appendix

Part 1 collects every formula in the book, chapter by chapter. Part 2 keys every end-of-chapter problem. Work problems from the chapter statements first. Use this appendix to check method and units, not to replace attempts.

## C.1 Formula handbook by chapter

### Chapter 0 — Toolkit
- Complex: `M=√(a<sup>2</sup>+b<sup>2</sup>)`, `a=M cos θ`, `b=M sin θ`, `M∠θ = M(cos θ + j sin θ)`.
- Cramer (2x2): `D=a1 b2-a2 b1`, `x=(c1 b2-c2 b1)/D`, `y=(a1 c2-a2 c1)/D`.
- First order: `x(t)=x<sub>final</sub>+(x0-x<sub>final</sub>) e<sup>-t/T</sup>`. Charge `q=∫ i dt`; energy `w=∫ p dt`.
- Second order: `α` vs `ω₀`; `ω<sub>d</sub>=√(ω₀<sup>2-</sup>α<sup>2</sup>)` when underdamped.

### Chapter 1 — DC laws
- `v=iR`, `G=1/R`, `R=rho l/A`, `R2=R1[1+α(T2-T1)]`.
- Series `R<sub>eq</sub>=sum R`. Parallel `G<sub>eq</sub>=sum G`, two-branch `R1 R2/(R1+R2)`.
- Voltage division `V2=V R2/(R1+R2)`. Current division `I1=I R2/(R1+R2)`.
- Power forms `P=VI=I<sup>2</sup> R=V<sup>2</sup>/R`. Energy `w=Pt` (steady DC).
- Magnetic bridge: `F=Ni`, `φ=F/R<sub>m</sub>`, `R<sub>m</sub>=l/(μ A)`, `B=φ/A`, `H=Ni/l`.

### Chapter 2 — Theorems
- Superposition: independent sources one at a time; powers never superpose.
- Thevenin: `Vth` (open circuit) series `Rth`. Norton: `IN=Vth/Rth` parallel `RN=Rth`.
- Max power: `RL=Rth`, `P<sub>max</sub>=Vth<sup>2</sup>/(4 Rth)`.
- Source transform: `V` series `R` equals `V/R` parallel `R`.
- Delta to star divide by 3 (balanced). Star to delta multiply by 3.

### Chapter 3 — Transients
- Continuity: `v<sub>C</sub>` and `i<sub>L</sub>` cannot jump.
- RC: `T=RC`. RL: `T=L/R` (R = Thevenin resistance at the element).
- Series RLC: `α=R/(2L)`, `ω₀=1/√(LC)`. Parallel RLC: `α=1/(2RC)`.
- Critical series `R=2 √(L/C)`; parallel `R=(1/2) √(L/C)`.

### Chapter 4 — Sinusoidal steady state
- Sine values: `Vrms=Vm/√(2)`, `Vavg=2Vm/pi`, form factor 1.1107, peak factor 1.4142.
- `Z<sub>R</sub>=R`, `Z<sub>L</sub>=j ω L`, `Z<sub>C</sub>=-j/(ω C)`, `X<sub>L</sub>=2 pi f L`, `X<sub>C</sub>=1/(2 pi f C)`.
- Series `Z=R+j(X<sub>L</sub>-X<sub>C</sub>)`. Parallel: add admittances `Y=1/Z`.
- `pf=cos(φ)`, lagging inductive, leading capacitive.

### Chapter 5 — Power and resonance
- `P=Vrms Irms cos(φ)`, `Q=Vrms Irms sin(φ)`, `S=Vrms Irms`.
- Complex power `S=V I* = P+jQ`.
- Correction: `Q<sub>C</sub>=P(tan(phi1)-tan(phi2))`, `C=Q<sub>C</sub>/(ω V<sup>2</sup>)`.
- Resonance `f0=1/(2 pi √(LC))`. Series `Q=(1/R) √(L/C)`, `BW=f0/Q`.
- Parallel `Q<sub>p</sub>=R<sub>p</sub>/√(L/C)`.

### Chapter 6 — Three phase
- Star: `V<sub>L</sub>=√(3) V<sub>ph</sub>`, `I<sub>L</sub>=I<sub>ph</sub>`. Delta: `V<sub>L</sub>=V<sub>ph</sub>`, `I<sub>L</sub>=√(3) I<sub>ph</sub>`.
- Balanced `P=√(3) V<sub>L</sub> I<sub>L</sub> cos(φ)=3 V<sub>ph</sub> I<sub>ph</sub> cos(φ)`.
- Two wattmeters: `W1+W2=P`, `tan(φ)=√(3)(W1-W2)/(W1+W2)`.

### Chapter 7 — Magnetics
- `B=μ H`, `μ=μ₀ μ<sub>r</sub>`, `μ₀=4 pi e-7`.
- `L=N<sup>2</sup> μ A/l`. Stored energy `(1/2) L i<sup>2</sup>`.
- Coupling `M=k √(L1 L2)`. Aiding `L1+L2+2M`; opposing `L1+L2-2M`.

### Chapter 8 — Transformers
- EMF `E=4.44 f φ<sub>m</sub> N`. Ratio `E1/E2=N1/N2=a`.
- OC test: `R<sub>c</sub>=V<sup>2</sup>/Pc`. SC test: `R<sub>eq</sub>=Psc/Isc<sup>2</sup>`, `Zeq=Vsc/Isc`.
- Regulation approx `R% cos(φ) +/- X% sin(φ)`.
- Efficiency `eta=Pout/(Pout+Pcore+x<sup>2</sup> Pcu<sub>FL</sub>)`. Max at `x<sup>2</sup> Pcu<sub>FL</sub>=Pcore`.

### Chapter 9 — DC machines
- Force `F=Bil`. Motional emf `e=Blv`. Identity `Fv=ei`.
- Generator `Eg=(P/A) φ Z N/60`.
- Motor `V=Eb+Ia Ra`, `Pm=Eb Ia=T ω`.

### Chapter 10 — Induction motors
- `ns=120f/P`, `s=(ns-nr)/ns`, rotor freq `s f`.
- `Pcu<sub>r</sub>=s Pg`, `Pm=(1-s) Pg`, `T=Pg/ω<sub>s</sub>`.
- Star start: line current and torque each 1/3 of DOL values.

### Chapter 11 — Synchronous and special
- `f=PN/120`, `N=120f/P`.
- Stepper step angle: VR/unipolar `360/(m Nr)`; bipolar hybrid `360/(2 m Nr)`.
- Synchronous phasor: `Eg = V + j Ia Xs` (generator convention).
- Power-angle: `P3ph = (3 Vph Eph/Xs) sin δ`; stiffness `dP/dδ = Pmax cos δ`.

### Chapter 12 — Measurements and safety
- Shunt `Rsh=Im Rm/(I-Im)`. Multiplier `Rmult=V/Im-Rm`.
- Wattmeter `P=VI cos(φ)`. Energy `kWh=rev/K`.
- Protection rating: above load current, below conductor damage current.

### Appendix A — Bridge constants
- Diode Si drop approx 0.7 V; LED approx 2 V.
- Rectifier averages: half-wave `Vm/pi`, full-wave `2Vm/pi`.
- BJT `IC=beta IB`; CE gain approx `-gm RC`, `gm=IC/VT`, `VT approx 25 mV`.
- Op-amp inverting gain `-Rf/Rin`.

### Quick-check worked examples (formula handbook companions)

Each mini-example recomputes a handbook formula with fresh numbers, so the tables can never be misapplied silently. Compute along; the answer should match before you read the final line.

**QC1 — resistance and temperature (Chapter 1).**
Copper, 10 Ω at 20°C, α = 0.00393/°C, at 75°C: `R = 10[1 + 0.00393(55)] = 12.1615 Ω`.

**QC2 — maximum power (Chapter 2).**
`Vth = 20 V`, `Rth = 8 Ω`: `Pmax = Vth<sup>2</sup>/4Rth = 400/32 = 12.5000 W` at `RL = 8 Ω`.

**QC3 — RL time constant (Chapter 3).**
`L = 0.5 H`, `R = 10 Ω`: `τ = L/R = 0.0500 s`. Current reaches 63.21 percent of final value in one τ.

**QC4 — series RL power (Chapter 4).**
`R = 30 Ω`, `XL = 40 Ω`, 230 V: `Z = 50 Ω`, `I = 4.6000 A`, `P = I<sup>2</sup>R = 634.8000 W`, pf = 0.6000 lagging.

**QC5 — resonance (Chapter 5).**
`L = 0.1 H`, `C = 25.3303 µF`: `f0 = 1/(2π√(LC)) = 100.0000 Hz`; with `R = 10 Ω`, `Q = 6.2832`, bandwidth `15.9155 Hz`.

**QC6 — balanced star power (Chapter 6).**
400 V line, `Zph = 16 + j12 Ω`: `Iph = 11.5470 A`, `P = 3·Iph<sup>2</sup>·16 = 6.4000 kW`.

**QC7 — gap inductance (Chapter 7).**
`N = 200`, `A = 5×10<sup>-4</sup> m<sup>2</sup>`, `g = 1 mm`: `L = N<sup>2</sup>μ0A/g = 0.0251 H` (0.0251327 H unrounded).

**QC8 — transformer regulation (Chapter 8).**
%R = 5.0000, %X = 8.6603, pf 0.8 lagging: `regulation ≈ 5(0.8) + 8.6603(0.6) = 9.1962%`.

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
Heuristic first, formula second, substitution third. That order prevents most examination losses.

### Quick-check conversions (second set)

**QC13 — horsepower to watts.** 5 HP motor input class: `5 × 746 = 3730.0000 W`.
**QC14 — energy units.** 2 kWh: `2 × 3.6 = 7.2000 MJ`.
**QC15 — angular speed.** 3000 rpm: `3000 × 2π/60 = 314.1593 rad/s`.
**QC16 — three-phase line current.** 100 kVA at 11 kV: `100000/(√3 × 11000) = 5.2486 A`.
**QC17 — CT ratio.** 1000/5 CT: ratio `200.0000`; primary 750 A reads secondary `750/200 = 3.7500 A`.
**QC18 — filter ripple.** 100 mA load, 470 µF, full-wave: `Vr(pp) = 2.1277 V` (Example A.12).

### Formula families index

- Circuits: Ohm, KCL/KVL, division, Thevenin/Norton, maximum power `Vth<sup>2</sup>/4Rth` (Chapters 1-2).
- Transients: `τL = L/R`, `τC = RC`, `ω0 = 1/√(LC)`, `α = R/2L` (Chapter 3).
- Sinusoids: `XL = ωL`, `XC = 1/ωC`, `P = Vrms·Irms·cosφ`, `S = P + jQ` (Chapter 4).
- Resonance: `f0 = 1/(2π√(LC))`, `Q = ω0L/R`, `Rd = L/(RC)`, correction `C = Qc/(ωV<sup>2</sup>)` (Chapter 5).
- Three-phase: `P = √3·VL·IL·cosφ`, star/delta relations, wattmeter difference (Chapter 6).
- Magnetics: `ℛ = l/(μA)`, `L = N<sup>2</sup>/ℛ`, `M ≤ √(L1L2)`, loss scalings (Chapter 7).
- Transformers: ratio a, OC/SC parameters, `%R/%X`, efficiency peak at equal losses (Chapter 8).
- DC machines: `Eb = kΦω`, `T = EbIa/ω`, droop and compounding (Chapter 9).
- Induction: `Ns = 120f/P`, `s = (Ns−Nr)/Ns`, `Pg` split by s (Chapter 10).
- Synchronous: `f = PN/120`, V-curves, load angle power (Chapter 11).
- Measurements/safety: shunt `Rs = Rm/(n−1)`, `E = I/d<sup>2</sup>`, error percentages (Chapter 12).
- Bridge: rectifier averages, `Av = −RF/Rin`, `re' = 25mV/IE` (Appendix A).
One line per family is the revision-card summary. The handbook sections above carry full statements.

### Quick-check drills (third set)

**QC19 — three-phase power.** `VL = 400 V`, `IL = 20 A`, pf 0.85: `P = √3 × 400 × 20 × 0.85 = 11777.9455 W`.
**QC20 — meter loading.** 100 kΩ divider midpoint on 10 V, 100 kΩ meter attached: reading `3.3333 V` (Example B.2). Method: parallel first, divide second.
**QC21 — integrator corner.** R = 10 kΩ, C = 0.1 µF: `fc = 159.1549 Hz` (Example A.11).
**QC22 — charge sharing.** Two 10 µF capacitors, one at 100 V: common voltage 50 V; half the energy dissipated (Example 3.15).
**QC23 — load-angle power.** `P = 12100.7094·sinδ W` for the Example 11.9 machine; at δ = 30°, `6050.3547 W`.
**QC24 — lighting count.** 300 lux over 30 m<sup>2</sup>, UF·MF = 0.4, 2000 lm lamps: `N = 11.2500` → 12 lamps (Example 12.18).
**QC25 — gap power split.** Pg = 20 kW at s = 0.05: rotor copper `1000.0000 W`, developed `19000.0000 W`, torque `127.3240 N·m` (Example 10.9).

### Revision workflow

1. Read the chapter summary box aloud. Mark any line you cannot explain.
2. Re-derive that line from the handbook formula (Appendix C.1).
3. Solve one quick-check (QC) with the book closed.
4. Attempt the chapter problems; check against the answer key (C.2).
5. For numerical chapters, verify power balance or its analogue before moving on.
This loop converts reading time into examination readiness efficiently. Formula memorisation without the QC drill decays within days; drilled routes persist.

### Quick-check drills (fourth set)

**QC26 — phasor addition.** `10∠30° + 5∠−60° = 11.1603 + j0.6699 = 11.1803∠3.4349°` (Example 4.10).
**QC27 — gap energy.** Example 7.12 core: `0.0126 J` by both density and `½LI<sup>2</sup>` routes.
**QC28 — OC test pf.** `cosφ0 = 120/(400 × 1.5) = 0.2000`; `Xm ≈ 272.1088 Ω` refined (Example 8.12).
**QC29 — field weakening.** Flux ×0.8 → speed `1500/0.8 = 1875.0000 rpm` (Example 9.12).
**QC30 — microsteps.** 200 full steps × 16 microsteps: `0.1125°` commanded per microstep (Example 11.10).
**QC31 — point illuminance.** 800 cd at 2 m normal: `200.0000 lux`; at 45°: `141.4200 lux` (Example 12.19).
**QC32 — repeat mean.** Five readings of Example B.3 average `4.7940 V`.

### Independent cross-check habit

Every QC value above was computed twice by independent routes inside its chapter (density vs circuit energy, Vth vs short-circuit current, two torque divisions). Adopt the habit: any examination answer computed by a second route in the margin is nearly error-proof. Time spent checking one line beats re-deriving five.

### Quick-check drills (fifth set)

**QC33 — discharge landmarks.** From 100 V: at 2τ, `13.5335 V`; bench τ = 0.4700 s gives half-life `0.3258 s`.
**QC34 — capacitor branch.** 10 µF across 230 V/50 Hz: `I = 0.7226 A` leading 90° (Example 4.15).
**QC35 — tank circulation.** Example 5.7 tank at 230 V: branch `3.6606 A`, line `0.5826 A` (Examples 5.8-5.12).
**QC36 — 415 V star.** Per-phase 16+j12 Ω: `Iph = 11.9800 A`, `P = 6889.0000 W` (Example 6.12).
**QC37 — gap mmf.** 1 T across 1 mm air: `NI = 795.7747 A-t` (Example 7.11).
**QC38 — unity-pf efficiency.** 4000 VA unit at pf 1.0 full load: `92.5926%` (Example 8.13).
**QC39 — diode PIV.** 230 V rms bridge: peak inverse `325.2691 V` per diode (Example A.14).
**QC40 — multiplier.** 100 Ω, 1 mA movement to 230 V: series `229900.0000 Ω`, sensitivity 1000 Ω/V (Example 12.14).

### Error-pattern index

- Line/phase confusion → Chapter 6 clinic (Section 6.7.5).
- Continuity violations at t = 0+ → Chapter 3 (Section 3.6).
- VA for W substitution → Chapters 4–5, 8 clinic.
- OC/SC test swap → Chapter 8 clinic (Section 8.8.5).
- Slip language on synchronous machines → Chapter 11 clinic (Section 11.4.5).
- CT secondary open-circuit → Chapter 12 clinic (Section 12.7.5).
Review the matching clinic before re-attempting failed problems. Clinics exist because errors repeat predictably.

### Quick-check drills (sixth set)

**QC41 — RL decay landmarks.** From 10 A: 1τ `3.6788 A`, 2τ `1.3534 A` (Example 3.16).
**QC42 — RC component voltages.** Example 4.6 branch: VR `68.9349 V`, VC `219.4265 V`, quadrature sum 230.0000 V (Example 4.10).
**QC43 — octave selectivity.** Example 5.5 branch at 2f0: X `94.2478 Ω`, I (10 V) `0.1055 A` (Example 5.9).
**QC44 — half-tesla gap.** 0.5000 T in 1 mm air: `397.8874 A-t` (Example 7.12).
**QC45 — no-load percentage.** Example 8.7 unit: I0 is `15.0000%` of rated 10 A (Example 8.14).
**QC46 — torque proportionality.** Shunt point 225 V × 25 A: `T = 35.8099 N·m`, kΦ `1.4324 N·m/A` (Example 9.12).
**QC47 — pull-out margin.** δ = 30° operating point: margin factor `2.0000` (Example 11.12).
**QC48 — degeneration gain.** RC 2.2 kΩ with 470 Ω unbypassed: `Av = −4.4444` (Example A.14).
**QC49 — semilog slope.** Bench τ = 0.4700 s: slope `−2.1277 s<sup>-1</sup>` (Example B.4).

### Pre-examination checklist

- Can I state every symbol with units before computing? (Chapter 0)
- Did I choose series (impedance) or parallel (admittance) language deliberately? (Chapter 4)
- Do generated equal absorbed power in my solution? (Chapter 2)
- Did I check saturation, stability margin, or thermal limit where relevant? (Chapters 7–10)
- Are answers in watts, vars and VA kept distinct? (Chapters 5, 8)
Tick each line against the matching chapter clinic. Prepared candidates rehearse the checklist, not just the formulae.

### Quick-check drills (seventh set)

**QC50 — parallel leading pf.** RL branch (30+j40) paralleled with XC = 40 Ω at 230 V: total `3.4500∠36.8699° A`, pf 0.8000 leading (Example 4.11).
**QC51 — skirt symmetry.** Example 5.5 branch at f0/2 and 2f0: |Z| `94.7768 Ω` both sides, currents `0.1055 A` at 10 V (Examples 5.9–5.12).
**QC52 — delta motor.** 415 V, IL = 28 A, pf 0.85: Iph `16.1658 A`, P `17107.4658 W` (Example 6.14).
**QC53 — doubled gap.** 2 mm gap: ℛ `3183098.8618 A-t/Wb`, L (N = 200) `0.0126 H` (Example 7.13).
**QC54 — mid-curve efficiency.** x = 0.60 on the Example 8.13 unit: `90.9091%` (Example 8.16).
**QC55 — torque saturation.** Flux pair (1.0000 → 1.6000) with current doubling: torque ratio `3.2000` (Example 9.13).
**QC56 — heavy slip.** Pg = 12 kW at s = 0.06: rotor copper `720.0000 W`, T `76.3944 N·m`, Nr `1410.0000 rpm` (Example 10.11).
**QC57 — larger Xs.** V = 230, I = 15 A pf 0.8, Xs = 8 Ω: Eg `316.8912∠17.6345° V` (Example 11.13).
**QC58 — energy cost.** 2 kW × 6 h at Rs. 7.50/kWh: `12.0000 kWh`, Rs. `90.0000` (Example 12.23).
**QC59 — rectified average.** Half-wave with 0.7 V drop: `103.3136 V` (Example A.15).
**QC60 — bench resonance.** L = 100 mH, C = 2.533 µF, R = 47 Ω: f0 `316.2296 Hz`, Q `4.2275` (Example B.5).

### Formula families index (second edition)

- Circuits: divider, Thevenin/Norton duals, two-port Z with reciprocity Z12 = Z21 (Chapter 2).
- Transients: landmarks at 1τ/2τ/3τ/5τ, half-life τ·ln2, charge-sharing energy audit (Chapter 3).
- Sinusoids: admittance for parallels, complex power S = V·I*, component-voltage quadrature audits (Chapter 4).
- Resonance: skirt symmetry at f0/2 and 2f0, magnification ratings, tank circulation (Chapter 5).
- Three-phase: sequence sets, open-delta 0.5774 factor, 415 V arithmetic (Chapter 6).
- Magnetics: gap mmf pricing `NI = Bg/μ0`, energy density B<sup>2</sup>/2μ0, saturation checks (Chapter 7).
- Transformers: %Z as regulation/fault divider, OC pf decomposition, all-day efficiency (Chapter 8).
- Machines: torque-constant identity, compounding choices, slip power split (Chapters 9–10).
- Synchronous: power-angle sine law, V-curves, pull-out margin (Chapter 11).
- Practice: burden budgets, multiplier/shunt duals, estimating format (Chapter 12).
One line per family remains the revision-card summary; the handbook body carries full statements.

### Quick-check drills (eighth set)

**QC61 — fractional bandwidth.** Example 5.5 branch: Δf/f0 `15.9155%`, equals 100/Q (Example 5.14).
**QC62 — tank circulation vars.** Example 5.12 tank at 230 V: `841.9380 var` circulating (Example 5.15).
**QC63 — wattmeter pair.** P = 17107.4658 W at pf 0.85: W1 `13854.8604 W`, W2 `3252.6054 W` (Example 6.12).
**QC64 — turns scaling.** N = 300 on 1 mm gap core: L `0.0565 H`, energy at 2 A `0.1131 J` (Example 7.14).
**QC65 — pf-1 part load.** x = 0.60 at unity pf: η `92.5926%` (Example 8.17).
**QC66 — torque audit.** Eb = 221 V, Ia = 45 A: T `63.3118 N·m` (Example 9.12).
**QC67 — 40 Hz point.** Ns `1200.0000 rpm`, Nr at s = 0.04 `1152.0000 rpm`, f2 `1.6000 Hz` (Example 10.12).
**QC68 — leading vars.** 9200 W at pf 0.9 leading, 400 V: I `14.7545 A`, Q `4455.7634 var` (Example 11.14).
**QC69 — shunt watts.** Example 12.9 shunt at full scale: `900.0000 W` illustrative (Example 12.17).
**QC70 — amplifier Rin.** β = 100 stage: bypassed `2.5000 kΩ`, unbypassed (470 Ω) `49.5000 kΩ` (Example A.17).
**QC71 — bench bandwidth.** L7 network: Δf `74.8030 Hz`, half-power `278.8281 Hz` / `353.6311 Hz` (Example B.6).

### Final revision circuit

1. Recompute QC50–QC71 closed-book; mark misses.
2. Re-read only the clinics matching each miss (error-pattern index, seventh set).
3. Re-attempt the corresponding chapter problems (answer key C.2).
4. Verify one power balance and one energy audit by hand.
Answered drills persist; merely read ones decay. The circuit takes under an hour per chapter and compounds across the book.

### Quick-check drills (ninth set)

**QC72 — half-power current.** Resonant peak 1.0000 A → band-edge current `0.7071 A`; tank line current at 100 V `0.2533 A` (Example 5.16).
**QC73 — V<sup>2</sup>R audit.** Example 6.12 load by per-phase V<sup>2</sup>R/|Z|<sup>2</sup>: total `6889.0022 W` (Example 6.13).
**QC74 — parallel reluctance.** 200000 ∥ 300000: `120000.0000 A-t/Wb` (Example 7.15).
**QC75 — undervoltage core loss.** Illustrative 70/50 split at 0.90 V: `99.6406 W` (Example 8.19).
**QC76 — generator droop.** Eg 250 V at 80 A (Ra 0.1 Ω, brush 2 V): terminal `240.0000 V`, droop `4.0000%` (Example 9.18).
**QC77 — slip relief.** Pg = 12 kW at s = 0.03: rotor copper `360.0000 W`, Nr `1455.0000 rpm` (Example 10.11).
**QC78 — load angle inversion.** P = 8000 W on Example 11.9 curve: δ `41.3852°`, margin `1.5126` (Example 11.15).
**QC79 — oblique lux.** 400 cd at 4 m, 45°: `17.6777 lux` (Example 12.19).
**QC80 — summer.** 1 V via 10 kΩ + 2 V via 20 kΩ, Rf = 10 kΩ: output `−2.0000 V` (Example A.19).
**QC81 — KCL residual.** 1.20 + 0.85 versus 2.04 A: residual `0.0100 A` = `0.4902%` (Example B.7).

### Cross-chapter constants worth keeping

- √2 = 1.4142 (rms conversions, √3 partner values)
- √3 = 1.7321 (three-phase geometry)
- ln2 = 0.6931 (half-lives: t½ = 0.6931τ)
- e<sup>-1</sup> = 0.3679 (one-time-constant landmarks)
- π = 3.1416 (ω = 2πf; 50 Hz → 314.1593 rad/s)
- 2π/60 = 0.1047 (rpm → rad/s: 1500 rpm = 157.0796 rad/s)
Constants carried to four decimals cost nothing and prevent rounding cascades in chained machine calculations.

### Quick-check drills (tenth set)

**QC82 — open-delta utilisation.** Survivors at `86.6026%` of own rating; bank at `0.5774` factor (Example 6.6).
**QC83 — series-reluctance L.** ℛ = 500000, N = 250: `L = 0.1250 H`, energy twin-route `0.2500 J` (Example 7.16).
**QC84 — crest efficiency.** xmax = 0.7746: ηmax `91.1723%` (Example 8.20).
**QC85 — torque ladder.** Ia = 30 A point: T `42.7809 N·m` (Example 9.12).
**QC86 — two-percent slip.** Pg = 12 kW at s = 0.02: rotor copper `240.0000 W`, Nr `1470.0000 rpm` (Example 10.11).
**QC87 — light-load angle.** P = 4000 W: δ `19.3027°`; stiffness at δ = 30° `10479.5217 W/rad` (Example 11.16).
**QC88 — rescaled inverter.** 2.2 kΩ/22 kΩ: gain `−10.0000`, Rin `2.2000 kΩ` (Example A.20).
**QC89 — divider error.** Predicted 4.0000 V, measured 3.9800 V: `−0.5000%` (Example B.8).

### Completion checklist for the book

- Chapter 0 toolkit before Chapter 1 (no assumed prerequisites).
- Every chapter problems attempted against the C.2 answer key before reading solutions logic.
- Clinics reviewed after each problem set (error-pattern index).
- Appendix B experiments predicted before wiring (B.1).
- Portal sims and quizzes used per chapter QR panels.
The book is engineered so that this checklist, followed honestly, substitutes for external coaching material.

### Quick-check drills (eleventh set)

**QC90 — neutral heating.** IN = 7.2111 A through 0.1000 Ω: `5.2000 W` (Example 6.18).
**QC91 — saturation ceiling.** Φ = 0.0010 Wb on 5×10<sup>-4</sup> m<sup>2</sup>: B = `2.0000 T`, knee warning (Example 7.13).
**QC92 — standing loss share.** 120 W on 4000 VA: `3.0000%`, 2.8800 kWh/day (Example 8.8).
**QC93 — ladder top.** Ia = 60 A shunt point: T `83.2699 N·m`, copper `720.0000 W` (Example 9.12).
**QC94 — slip ladder.** Pg = 12 kW at s = 0.05: rotor `600.0000 W`, Nr `1425.0000 rpm` (Example 10.11).
**QC95 — angle ladder.** P = 6000 W: δ `29.7251°` (Example 11.17).
**QC96 — follower.** Vin = 3.3000 V: Vout `3.3000 V`, gain `+1.0000` (Example A.4).
**QC97 — divider current.** 12 V on 9 kΩ: `1.3333 mA` (Example B.9).

### Index of worked examples by chapter

CH01: Examples 1.13-1.16 plus extended studies. CH02: Examples 2.5-2.15 plus two-port Example 2.15. CH03: Examples 3.11–3.15. CH04: Examples 4.4–4.11. CH05: Examples 5.5–5.16. CH06: Examples 6.7–6.18. CH07: Examples 7.8-7.13. CH08: Examples 8.7-8.8. CH09: Examples 9.9–9.20. CH10: Examples 10.6–10.17. CH11: Examples 11.4–11.17. CH12: Examples 12.8-12.19. Appendix A: Examples A.6-A.4. Appendix B: Examples B.1-B.9. Appendix C: QC1–QC97. Numbering is continuous within each file; use find-on-page in the PDF for any value.

## C.2 Answer key (all values computed in Python before writing)

Authorship note: every problem statement in Chapters 0-12 and Appendix A is newly written for this book. Only standard problem archetypes (textbook-style quantities) are shared with the wider literature. Values below come from the chapter calculation scripts (sympy/cmath verified).

### Chapter 0 problems

- **P0.1**: 86.60 + j50.00
- **P0.2**: 1 + j0
- **P0.3**: 60 degrees
- **P0.4**: (a) 35.36 V rms (b) 325.3 V peak
- **P0.5**: 7.3324 + j3.6608 = 8.1955 angle 26.5313 deg
1. Formula: Add rectangular components, then convert: magnitude and angle from the sums.
2. Substitution: `6∠-40° = 4.60 - j3.86`; `8∠70° = 2.74 + j7.52`; sum `7.3324 + j3.6608 = 8.1955∠26.5313°`
- **P0.6**: j5.0 = 5.0 angle 90.0 deg
1. Formula: Divide magnitudes, subtract angles: `10∠60° / 2∠-30°`.
2. Substitution: `= 5∠90° = j5.0`
- **P0.7**: x = 2.4, y = 2.4
1. Formula: Cramer's rule: determinant `D = 3×4 − 2×1 = 10`; replace columns in turn.
2. Substitution: `x = (12×4 − 12×2)/10 = 2.4`, `y = (3×12 − 1×12)/10 = 2.4`
- **P0.8**: x = 2, y = 3
1. Formula: Determinant `D = 2×3 − 1×1 = 5`.
2. Substitution: `x = (7×3 − 11×1)/5 = 2`, `y = (2×11 − 1×7)/5 = 3`
- **P0.9**: -41.6147 V/s
1. Formula: Differentiate: `dv/dt = 100·cos(20t)` V/s.
2. Substitution: At `t = 0.1`: `dv/dt = 100·cos(2) = -41.6147 V/s`
- **P0.10**: -0.3836
1. Formula: Integrate termwise: `∫4cos(10t)dt = 0.4·sin(10t)`, then substitute limits.
2. Substitution: `0.4·sin(5) − 0 = -0.3836`
- **P0.11**: tau = 0.02 s; fraction = 0.6321 (63.21%)
1. Formula: Time constant `τ = R·C`; fraction charged in one τ is `1 − e<sup>-1</sup>`.
2. Substitution: `τ = 10000 × 2×10<sup>-6</sup> = 0.02 s`; fraction `1 − e<sup>-1</sup> = 0.6321` (63.21%)
- **P0.12**: α = 250.0 /s, ω₀ = 316.2278 rad/s, ω<sub>d</sub> = 193.6492 rad/s; underdamped
1. Formula: Series RLC: `α = R/(2L)`, `ω0 = 1/√(LC)`, `ωd = √(ω0<sup>2</sup> − α<sup>2</sup>)`.
2. Substitution: `α = 100/(2×0.2) = 250 /s`; `ω0 = 1/√(0.2×50×10<sup>-6</sup>) = 316.2278 rad/s`; `ωd = 193.649 rad/s` (underdamped)

### Chapter 1 problems

- **P1.1**: I = 4.0 A, P = 192.0 W
- **P1.2**: 1.72 ohm
- **P1.3**: 6.2 ohm
- **P1.4**: 20.0 V
1. Formula: Voltage divider: `V2 = V·R2/(R1+R2)`.
2. Substitution: `V = 30 × 10000/15000 = 20.0 V`
- **P1.5**: 3.3333 A (through 4 ohm)
1. Formula: Current divider: `I1 = I·R2/(R1+R2)` (other arm in numerator).
2. Substitution: `I1 = 5 × 8/12 = 3.3333 A`
- **P1.6**: 5.0 kWh
1. Formula: Energy: `E = P·t` with t in hours for kWh.
2. Substitution: `E = 1 kW × 5 h = 5.0 kWh`
- **P1.7**: 12.0 V
1. Formula: KVL around the loop: rises equal drops, `18 = 6 + V<sub>rem</sub>`.
2. Substitution: `V<sub>rem</sub> = 18 − 6 = 12.0 V`
- **P1.8**: V = 10.9091 V, I(6 ohm) = 1.8182 A
1. Formula: KCL at the node: `(V−20)/4 + V/6 + (V−10)/2 = 0`.
2. Substitution: `(5 + 5)/(1/4 + 1/6 + 1/2) = 10.9091 V`; `I(6Ω) = 10.9091/6 = 1.8182 A`
- **P1.9**: 2400.0 J
1. Formula: Joule heating: `E = I<sup>2</sup>·R·t`.
2. Substitution: `E = 2<sup>2</sup> × 10 × 60 = 2400 J`
- **P1.10**: 600 C
1. Formula: Charge: `Q = I·t` with t in seconds.
2. Substitution: `Q = 5 × 120 = 600 C`
- **P1.11**: rho = 1.72e-8 ohm·m
1. Formula: Invert `R = ρl/A`: `ρ = R·A/l`.
2. Substitution: `ρ = 0.344 × 2.5×10<sup>-6</sup>/50 = 1.72×10<sup>-8</sup> Ω·m`
- **P1.12**: F = 400 A-t, φ = 1.2566e-3 Wb, B = 1.2566 T
1. Formula: MMF `F = N·I`; flux `Φ = F/ℛ`, `ℛ = l/(μ0·μr·A)`; then `B = Φ/A`.
2. Substitution: `F = 200 × 2 = 400 A-t`; `Φ = 1.2566×10<sup>-3</sup> Wb`; `B = 1.2566 T`

### Chapter 2 problems

- **P2.1**: I = 1.3333 A, V<sub>load</sub> = 13.3333 V
- **P2.2**: 1.0 A
- **P2.3**: I<sub>N</sub> = 6.0 A in parallel with 3 ohm
- **P2.4**: Vth = 8.0 V, Rth = 2.0 ohm
1. Formula: Open-circuit (load removed): `Vth = 24 × 3/(6+3)`; Rth = parallel: `6‖3`.
2. Substitution: `Vth = 8.0 V`, `Rth = 18/9 = 2.0 Ω`
- **P2.5**: 20.0 ohm per arm
1. Formula: Balanced delta→star: each star arm is one third of a delta branch.
2. Substitution: `60/3 = 20.0 Ω` per arm
- **P2.6**: 20.0 V
1. Formula: Divider: `V = 30 × 6/(3+6)`.
2. Substitution: `V = 20.0 V`
- **P2.7**: 6.0 V
1. Formula: Single-source divider: `V = 9 × 4/(2+4)`.
2. Substitution: `V = 6.0 V`
- **P2.8**: 30 ohm per arm
1. Formula: Balanced star→delta: each delta branch is three times a star arm.
2. Substitution: `3 × 10 = 30 Ω` per arm
- **P2.9**: P<sub>max</sub> = 4.5 W at R<sub>L</sub> = 8 ohm
1. Formula: Maximum power transfer: `RL = Rth`; `Pmax = Vth<sup>2</sup>/(4·Rth)`.
2. Substitution: `Pmax = 144/32 = 4.5 W` at `RL = 8 Ω`
- **P2.10**: V<sub>A</sub> = 7.0588 V
1. Formula: KCL at A: `(VA−15)/5 + VA/10 + VA/8 = 0`, so `VA·(1/5+1/10+1/8) = 15/5`.
2. Substitution: `VA = 3/0.425 = 7.0588 V`
- **P2.11**: R<sub>L</sub> = 8 ohm, P<sub>max</sub> = 12.5 W
1. Formula: `RL = Rth`; `Pmax = Vth<sup>2</sup>/(4·Rth)`.
2. Substitution: `RL = 8 Ω`; `Pmax = 400/32 = 12.5 W`
- **P2.12**: z21 = z12 = 3.0 ohm both directions
1. Formula: Two-port Z: with port 2 open, `z21 = V2/I1` is the shared arm of the T (3 Ω); reciprocity needs `z12 = z21`.
2. Substitution: Both drives give `3.0 Ω`: `z21 = z12 = 3.0 Ω`

### Chapter 3 problems

- **P3.1**: 0.1034 s
- **P3.2**: 0.02 s
- **P3.3**: 0.8647 (86.47%)
- **P3.4**: 4.3233 V
1. Formula: Charging from zero: `vC(t) = Vs(1 − e<sup>−t/RC</sup>)`, `τ = RC`.
2. Substitution: `τ = 1000 × 10<sup>-5</sup> = 10 ms`; `vC(20 ms) = 5(1 − e<sup>-2</sup>) = 4.3233 V`
- **P3.5**: 0.4852 A
1. Formula: Source-free decay: `i(t) = I0·e<sup>−t/τ</sup>`, `τ = L/R`.
2. Substitution: `τ = 0.1/10 = 10 ms`; `i(5 ms) = 0.8·e<sup>-0</sup>.5 = 0.4852 A`
- **P3.6**: 9.057 V
1. Formula: Step response between limits: `vC = V∞ + (vC0 − V∞)e<sup>−t/τ</sup>`.
2. Substitution: `τ = 2000 × 50×10<sup>-6</sup> = 0.1 s`; `vC(τ) = 12 − 8e<sup>-1</sup> = 9.057 V`
- **P3.7**: 2.5285 A
1. Formula: Current rises to `V/R`: `i(t) = (V/R)(1 − e<sup>−t/τ</sup>)`, `τ = L/R`.
2. Substitution: `τ = 0.3/6 = 0.05 s`; `i(τ) = 4(1 − e<sup>-1</sup>) = 2.5285 A`
- **P3.8**: α = 200.0, ω₀ = 316.2278 rad/s, ω<sub>d</sub> = 244.949 rad/s; underdamped
1. Formula: Series RLC: `α = R/(2L)`, `ω0 = 1/√(LC)`, `ωd = √(ω0<sup>2</sup>−α<sup>2</sup>)` (α < ω0: underdamped).
2. Substitution: `α = 40/0.2 = 200 /s`; `ω0 = 316.2278 rad/s`; `ωd = 244.949 rad/s`
- **P3.9**: α = 200.0, ω₀ = 1000.0 rad/s, ω<sub>d</sub> = 979.7959 rad/s; underdamped
1. Formula: Parallel RLC: `α = 1/(2RC)`, `ω0 = 1/√(LC)`, `ωd = √(ω0<sup>2</sup>−α<sup>2</sup>)` (underdamped).
2. Substitution: `α = 1/(2×250×10<sup>-5</sup>) = 200 /s`; `ω0 = 1000 rad/s`; `ωd = 979.7959 rad/s`
- **P3.10**: 63.2456 ohm
1. Formula: Critical series resistance: `Rcrit = 2√(L/C)`.
2. Substitution: `Rcrit = 2√(0.1/100×10<sup>-6</sup>) = 63.2456 Ω`
- **P3.11**: A = -0.5 A
1. Formula: Underdamped current `i = e<sup>−αt</sup>(A·cos ωdt + B·sin ωdt)`; the cosine coefficient A is the initial inductor current magnitude with sign from the passive convention.
2. Substitution: With vC0 = 15 V in the Example 3.7 circuit, `A = -0.5 A`
- **P3.12**: 12.0 ms
1. Formula: Seen from C with sources killed: `Req = 2kΩ‖3kΩ`; `τ = Req·C`.
2. Substitution: `Req = 1200 Ω`; `τ = 1200 × 10<sup>-5</sup> = 12.0 ms`

### Chapter 4 problems

- **P4.1**: 120.2082 V
- **P4.2**: 15.708 ohm
- **P4.3**: 159.1549 ohm
- **P4.4**: I = 6.0 A, in phase (0 deg)
- **P4.5**: |Z| = 40.0 ohm, I = 2.5 A, pf = 0.6 lagging
1. Formula: `Z = R + jXL`; `|Z| = √(R<sup>2</sup>+XL<sup>2</sup>)`; `I = V/|Z|`; `pf = R/|Z|` (lagging).
2. Substitution: `|Z| = √(24<sup>2</sup>+32<sup>2</sup>) = 40.0 Ω`; `I = 2.5 A`; `pf = 0.6 lagging`
- **P4.6**: Z = 11.3137 angle -45.0 deg, I = 4.4194 angle 45.0 deg
1. Formula: `Z = 8 + j(6−14) = 8 − j8`; `I = 50∠0°/Z`.
2. Substitution: `Z = 11.3137∠-45° Ω`; `I = 4.4194∠45° A`
- **P4.7**: 3.6606 A
1. Formula: Pure inductor: `XL = 2πfL`; `I = V/XL`.
2. Substitution: `XL = 2π×50×0.2 = 62.83 Ω`; `I = 230/62.83 = 3.6606 A`
- **P4.8**: 3.6128 A
1. Formula: Pure capacitor: `I = V·ωC`.
2. Substitution: `I = 230 × 2π×50 × 50×10<sup>-6</sup> = 3.6128 A`
- **P4.9**: Vrms = 141.4214 V, Vavg = 127.324 V
1. Formula: Sine averages: `Vrms = Vm/√2`; half-cycle average `= 2Vm/π`.
2. Substitution: `Vrms = 200/√2 = 141.4214 V`; `Vavg = 127.324 V`
- **P4.10**: I = 4.0 angle -53.1301 deg A
1. Formula: `I = V/Z` with `Z = 15 + j20 = 25∠53.1301° Ω`.
2. Substitution: `I = 100∠0°/25∠53.1301° = 4.0∠-53.1301° A`
- **P4.11**: 159.1549 Hz
1. Formula: Resonance: `f0 = 1/(2π√(LC))`.
2. Substitution: `f0 = 1/(2π√(0.1×10<sup>-5</sup>)) = 159.1549 Hz`
- **P4.12**: Q = 1683.8593 var, I = 7.3211 A
1. Formula: Reactive power `Q = V<sup>2</sup>/XL`; `I = V/XL` with `XL = 2πfL`.
2. Substitution: `XL = 31.4159 Ω`; `Q = 230<sup>2</sup>/31.4159 = 1683.8593 var`; `I = 7.3211 A`

### Chapter 5 problems

- **P5.1**: 977.5 W
- **P5.2**: 36.8699 degrees
- **P5.3**: S = 5000.0 VA, pf = 0.6 lagging
1. Formula: `S = √(P<sup>2</sup>+Q<sup>2</sup>)`; `pf = P/S`, lagging for inductive Q.
2. Substitution: `S = √(3000<sup>2</sup>+4000<sup>2</sup>) = 5000 VA`; `pf = 0.6 lagging`
- **P5.4**: Q<sub>C</sub> = 3000 var, C = 180.516 uF
1. Formula: Correction vars `QC = P·(tanφ1 − tanφ2)` with tanφ2 = 0 at unity; then `C = QC/(ω·V<sup>2</sup>)`.
2. Substitution: `QC = 4000 × 0.75 = 3000 var`; `C = 180.516 µF`
- **P5.5**: 159.1549 Hz
- **P5.6**: Q = 5.0
1. Formula: At resonance `Q = ω0·L/R` with `ω0 = 1/√(LC)`.
2. Substitution: `ω0 = 1000 rad/s`; `Q = 1000 × 0.05/10 = 5.0`
- **P5.7**: 31.831 Hz
1. Formula: Bandwidth `Δf = f0/Q` using P5.5 resonant frequency and P5.6 quality factor.
2. Substitution: `Δf = 159.1549/5 = 31.831 Hz`
- **P5.8**: 100.0 V
1. Formula: At resonance the inductor voltage magnifies: `VL = Q·V`.
2. Substitution: `VL = 5 × 20 = 100.0 V`
- **P5.9**: 86.6025 W
1. Formula: `P = V·I·cosφ`.
2. Substitution: `P = 50 × 2 × cos30° = 86.6025 W`
- **P5.10**: X<sub>C</sub> = 67.7255 ohm, I = 3.3961 A
1. Formula: `XC = 1/(ωC)`; `I = V/XC`.
2. Substitution: `XC = 1/(2π×50×47×10<sup>-6</sup>) = 67.7255 Ω`; `I = 3.3961 A`
- **P5.11**: 159.1549 Hz (same LC product 1.0e-6 as P5.5)
1. Formula: `f0 = 1/(2π√(LC))`; compare the LC product with P5.5.
2. Substitution: `f0 = 1/(2π√(0.2×5×10<sup>-6</sup>)) = 159.1549 Hz` (same LC product 10<sup>-6</sup> as P5.5)
- **P5.12**: I<sub>before</sub> = 61.4881 A, Q<sub>C</sub> = 10000.0 var
1. Formula: Before: `I = P/(V·pf)`. Correction vars to unity: `QC = P·tanφ` with `tanφ = 1` at pf 0.7071.
2. Substitution: `I = 10000/(230 × 0.7071) = 61.4881 A`; `QC = 10000 var`

### Chapter 6 problems

- **P6.1**: 415.6922 V
- **P6.2**: I<sub>ph</sub> = 10.0 A
- **P6.3**: 18.3294 kW
1. Formula: Balanced three-phase power: `P = √3·VL·IL·cosφ`.
2. Substitution: `P = 1.732 × 415 × 30 × 0.85 = 18.3294 kW`
- **P6.4**: 72.4638 A
1. Formula: Per-phase power `Pph = Vph·Iph·cosφ`, so `Iph = Pph/(Vph·cosφ)`.
2. Substitution: `Iph = 15000/(230 × 0.9) = 72.4638 A`
- **P6.5**: 13.8564 A
1. Formula: Delta branch current `Iph = VL/R`; line current `IL = √3·Iph`.
2. Substitution: `IL = √3 × 400/50 = 13.8564 A`
- **P6.6**: 3983.7169 W
- **P6.7**: 27.1739 A in that phase conductor
1. Formula: Single-phase load on one phase: `I = P/(Vph·cosφ)` in that conductor.
2. Substitution: `I = 5000/(230 × 0.8) = 27.1739 A`
- **P6.8**: 53.1301 degrees
- **P6.9**: W1 = 7356.9219 W, W2 = 956.9219 W, sum = 8313.8439 W
1. Formula: Two-wattmeter readings: `W1 = VL·IL·cos(30°−φ)`, `W2 = VL·IL·cos(30°+φ)` with `cosφ = 0.6`.
2. Substitution: `φ = 53.1301°`; `W1 = 8000·cos(-23.1301°) = 7356.9219 W`; `W2 = 956.9219 W`; sum `8313.8439 W`
- **P6.10**: 718.8011 V
1. Formula: Star: `VL = √3·Vph`.
2. Substitution: `VL = 1.732 × 415 = 718.8011 V`
- **P6.11**: I<sub>ph</sub> = 36.2319 A
1. Formula: Total power `P = 3·Vph·Iph·cosφ` (star), so `Iph = P/(3·Vph·cosφ)`.
2. Substitution: `Iph = 20000/(3 × 230 × 0.8) = 36.2319 A`
- **P6.12**: 17.3205 kVA
1. Formula: Apparent power `S = √3·VL·IL`.
2. Substitution: `S = 1.732 × 400 × 25 = 17.3205 kVA`

### Chapter 7 problems

- **P7.1**: H = 2000 A/m, B = 3.0159 T (linear model; real core saturates well below this)
- **P7.2**: 198943.6789 A-t/Wb
- **P7.3**: φ = 3.0159 × 10<sup>-3</sup> Wb (3.0159 mWb), B = 0.7540 T
1. Formula: Reluctance of P7.2 core `ℛ = l/(μ0·μr·A)`; flux `Φ = F/ℛ`; `B = Φ/A`.
2. Substitution: `ℛ` from P7.2; `Φ = 600/ℛ = 3.0159×10<sup>-3</sup> Wb`; `B = 0.754 T`
- **P7.4**: 0.6032 H
1. Formula: Inductance `L = N<sup>2</sup>/ℛ` with `ℛ = l/(μ0·μr·A)`.
2. Substitution: `L = 400<sup>2</sup> × 4π×10<sup>-7</sup> × 600 × 10<sup>-3</sup>/0.2 = 0.6032 H`
- **P7.5**: M = 0.27 H
1. Formula: Mutual inductance `M = k·√(L1·L2)`.
2. Substitution: `M = 0.9 × √(0.2 × 0.45) = 0.27 H`
- **P7.6**: 0.11 H
1. Formula: Series opposition: `L = L1 + L2 − 2M` with M from P7.5.
2. Substitution: `L = 0.2 + 0.45 − 2 × 0.27 = 0.11 H`
- **P7.7**: 0.45 J
- **P7.8**: 1.0 T
1. Formula: Flux density `B = Φ/A`.
2. Substitution: `B = 2×10<sup>-3</sup>/(2×10<sup>-3</sup>) = 1.0 T`
- **P7.9**: H<sub>gap</sub> = 795774.7155 A/m (gap dominates mmf)
1. Formula: In air `B = μ0·H`, so `H = B/μ0` — the gap takes almost all the mmf.
2. Substitution: `H = 1/(4π×10<sup>-7</sup>) = 795774.7155 A/m`
- **P7.10**: φ = 0.0006702 Wb
1. Formula: Flux `Φ = N·I/ℛ` with `ℛ = l/(μ0·μr·A)`.
2. Substitution: `Φ = 100 × 4π×10<sup>-7</sup> × 800 × 2×10<sup>-3</sup>/0.3 = 0.0006702 Wb`
- **P7.11**: k = 0.8
1. Formula: Coupling coefficient `k = M/√(L1·L2)`.
2. Substitution: `k = 0.12/√(0.09 × 0.25) = 0.8`
- **P7.12**: 4.0212 J
1. Formula: Stored energy `W = ½·L·i<sup>2</sup>` with L from Example 7.4 (2.0106 H).
2. Substitution: `W = 0.5 × 2.0106 × 2<sup>2</sup> = 4.0212 J`

### Chapter 8 problems

- **P8.1**: 639.36 V
- **P8.2**: 100.0 (100:1)
- **P8.3**: 200.0 A
1. Formula: Ideal transformer current ratio inverse to voltage ratio: `I2 = I1·(V1/V2)`, ratio 100 meaning 11000 V → 110 V.
2. Substitution: `I2 = 2 × 100 = 200.0 A`
- **P8.4**: 460.0 ohm
1. Formula: No-load (core-loss) resistance `Rc = V<sup>2</sup>/Pc`.
2. Substitution: `Rc = 230<sup>2</sup>/115 = 460.0 Ω`
- **P8.5**: 31.74 ohm (HV)
1. Formula: SC test: `Req = Psc/Irated<sup>2</sup>` with `Irated = 5000/2300 A`.
2. Substitution: `Req = 150/(5000/2300)<sup>2</sup> = 31.74 Ω` (HV)
- **P8.6**: 95.7447%
1. Formula: Efficiency `η = Pout/(Pout + Pc + Pcu)`.
2. Substitution: `η = 4500/(4500 + 90 + 110) = 95.7447%`
- **P8.7**: x = 0.9045
1. Formula: Maximum efficiency when copper loss equals core loss: `x<sup>2</sup>·Pcu,fl = Pc`, so `x = √(Pc/Pcu,fl)`.
2. Substitution: `x = √(90/110) = 0.9045`
- **P8.8**: 95.7651%
1. Formula: At x from P8.7, output `= x·4500 W`; losses `= 90 + x<sup>2</sup>·110 = 180 W` (equal at the optimum).
2. Substitution: `ηmax = 4070.36/(4070.36 + 180) = 95.7651%`
- **P8.9**: 2.0938% (fall, lagging)
1. Formula: Approximate regulation: `%R ≈ R%·cosφ + X%·sinφ` (lagging).
2. Substitution: `%R = 1.104 × 0.8 + 2.0177 × 0.6 = 2.0938%` (fall, lagging)
- **P8.10**: 30.0 W
- **P8.11**: 230.0 V
1. Formula: Ideal ratio: `V2 = V1·N2/N1`.
2. Substitution: `V2 = 2300 × 100/1000 = 230.0 V`
- **P8.12**: 652.1739 VA winding
1. Formula: Autotransformer winding handles the fraction `(V1−V2)/V1` of throughput VA.
2. Substitution: `5000 × 30/230 = 652.1739 VA` winding

### Chapter 9 problems

- **P9.1**: 9.0 N
- **P9.2**: 3.375 V
- **P9.3**: 150.0 V
1. Formula: Generator EMF: `Eg = (Φ·Z·N/60)·(P/A)`.
2. Substitution: `Eg = (0.015 × 600 × 1000/60) × 1 = 150.0 V`
- **P9.4**: 17.1887 N·m
1. Formula: Developed power `Pm = Eb·Ia`; torque `T = Pm/ω` with `ω = 2πN/60`.
2. Substitution: `T = 180 × 12/(1200 × 2π/60) = 17.1887 N·m`
- **P9.5**: 90.0%
1. Formula: Efficiency `η = Pout/(Pout + Ploss1 + Ploss2)`.
2. Substitution: `η = 3600/(3600 + 250 + 150) = 90.0%`
- **P9.6**: factor 1.3333
1. Formula: At fixed terminal voltage Eb ≈ V is constant and `Eb ∝ Φ·n`, so speed scales as `1/Φ`.
2. Substitution: Flux ×0.75 `→` speed factor `1/0.75 = 1.3333`
- **P9.7**: 5.0 A
1. Formula: Back-EMF equation: `Ia = (V − Eb)/Ra`.
2. Substitution: `Ia = (250 − 190)/12 = 5.0 A`
- **P9.8**: 950.0 W
1. Formula: Electromechanical power `Pm = Eb·Ia` at the P9.7 operating point.
2. Substitution: `Pm = 190 × 5 = 950.0 W`
- **P9.9**: 9.0718 N·m
1. Formula: `T = P/ω` with `ω = 2πN/60`.
2. Substitution: `T = 950/(1000 × 2π/60) = 9.0718 N·m`
- **P9.10**: 300.0 W
- **P9.11**: 1111.1111 rpm
1. Formula: `n ∝ 1/Φ` at fixed voltage (resistance drop neglected).
2. Substitution: `n2 = 1000/0.9 = 1111.1111 rpm`
- **P9.12**: 18.0 N
1. Formula: Lorentz force `F = B·i·l`.
2. Substitution: `F = 0.6 × 40 × 0.75 = 18.0 N`

### Chapter 10 problems

- **P10.1**: 3000 rpm
- **P10.2**: 4.0%
- **P10.3**: 2.5 Hz
1. Formula: Rotor (slip) frequency `fr = s·f`.
2. Substitution: `fr = 0.05 × 50 = 2.5 Hz`
- **P10.4**: 143.2394 N·m
1. Formula: Torque from air-gap power: `T = Pg/ωs`, `ωs = 2π·ns/60`.
2. Substitution: `T = 15000/(1000 × 2π/60) = 143.2394 N·m`
- **P10.5**: 14400.0 W
1. Formula: Mechanical developed power `Pm = (1−s)·Pg`.
2. Substitution: `Pm = 0.96 × 15000 = 14400 W`
- **P10.6**: 600.0 W
1. Formula: Rotor copper loss `Pcu,r = s·Pg`.
2. Substitution: `Pcu,r = 0.04 × 15000 = 600 W`
- **P10.7**: 30.0 A
1. Formula: Star starting cuts line current to one third of DOL: `Istar = IDOL/3`.
2. Substitution: `IDOL = 6 × 15 = 90 A`; `Istar = 90/3 = 30.0 A`
- **P10.8**: 750 rpm
- **P10.9**: 1455.0 rpm
1. Formula: Rotor speed `nr = (1−s)·ns`.
2. Substitution: `nr = 0.97 × 1500 = 1455 rpm`
- **P10.10**: 31.831 N·m
1. Formula: `T = Pg/ωs` at `ns = 1500 rpm`.
2. Substitution: `T = 5000/(1500 × 2π/60) = 31.831 N·m`
- **P10.11**: s = 0.03 (3%)
1. Formula: Slip `s = (ns − nr)/ns`.
2. Substitution: `s = (1500 − 1455)/1500 = 0.03` (3%)
- **P10.12**: shaft 9600 W, eta = 87.2727%
1. Formula: Shaft (developed) power `Pm = (1−s)·Pg`; overall `η = Pshaft/(Pg + stator loss)`.
2. Substitution: `Pm = 0.96 × 10000 = 9600 W`; `η = 9600/11000 = 87.2727%`

### Chapter 11 problems

- **P11.1**: 50.0 Hz
- **P11.2**: 750.0 rpm
- **P11.3**: 15.0 degrees
- **P11.4**: 28.6479 N·m
1. Formula: `T = P/ω` with `ω = 2πN/60`.
2. Substitution: `T = 3000/(1000 × 2π/60) = 28.6479 N·m`
- **P11.5**: 72.0 steps/rev
1. Formula: Steps per revolution `= 360/step angle`.
2. Substitution: `360/5 = 72.0 steps/rev`
- **P11.6**: 50.0 Hz
1. Formula: Frequency `f = P·N/120`.
2. Substitution: `f = 10 × 600/120 = 50.0 Hz`
- **P11.7**: 1200.0 rpm
1. Formula: `ns = 120·f/P`.
2. Substitution: `ns = 120 × 60/6 = 1200.0 rpm`
- **P11.8**: 2.0944 kW
1. Formula: Mechanical power `P = T·ω` with `ω = 2πN/60`.
2. Substitution: `P = 20 × 1000 × 2π/60 = 2.0944 kW`
- **P11.9**: 1.44 degrees
1. Formula: Step angle `= 360/(rotor teeth × phases)`.
2. Substitution: `360/(50 × 5) = 1.44°`
- **P11.10**: 250.0 steps/rev
1. Formula: Steps per revolution `= 360/step angle` from P11.9.
2. Substitution: `360/1.44 = 250.0 steps/rev`
- **P11.11**: 444.0 V
1. Formula: EMF equation per phase: `E = 4.44·f·Φm·N`.
2. Substitution: `E = 4.44 × 50 × 0.01 × 200 = 444.0 V`
- **P11.12**: 314.1593 rad/s
1. Formula: Synchronous angular speed `ωs = 2πf`.
2. Substitution: `ωs = 2π × 50 = 314.1593 rad/s`

### Chapter 12 problems

- **P12.1**: 0.010002 ohm
- **P12.2**: 99900.0 ohm
- **P12.3**: 1991.8 W
1. Formula: Wattmeter reads average power `P = V·I·cosφ`.
2. Substitution: `P = 230 × 10 × 0.866 = 1991.8 W`
- **P12.4**: 0.2 kWh
1. Formula: Energy `= revolutions / meter constant`.
2. Substitution: `E = 240/1200 = 0.2 kWh`
- **P12.5**: I = 6.521739 A; choose next standard fuse above load (10 A class), below conductor rating
1. Formula: Load current `I = P/V`; fuse rating chosen above load current (standard 10 A).
2. Substitution: `I = 1500/230 = 6.5217 A`; choose next standard fuse above load (10 A)
- **P12.6**: 4.509804 V
1. Formula: Touch voltage by divider: current through body+earth series path, `Vt = V·Rearth/(Rbody + Rearth)`.
2. Substitution: `Vt = 230 × 20/1020 = 4.5098 V`
- **P12.7**: I = 10 A; 16 A fuse (10 A would run at rating with no margin)
1. Formula: `I = P/V`; a fuse must exceed running current with margin — 10 A at exactly rating overheats, so 16 A chosen.
2. Substitution: `I = 2300/230 = 10 A`; 16 A fuse (10 A would run at rating with no margin)
- **P12.8**: 3105.0 W
1. Formula: Balanced three-phase: `P = 3·Vph·Iph·cosφ`.
2. Substitution: `P = 3 × 230 × 5 × 0.9 = 3105 W`
- **P12.9**: 3000 revolutions
1. Formula: Revolutions `= K × P × t` with energy in kWh.
2. Substitution: `rev = 1000 × 2 × 1.5 = 3000 revolutions`
- **P12.10**: I = 0.45098 A, V<sub>touch</sub> = 4.5098 V
1. Formula: Fault current `I = V/(Rbody + Rearth)`; touch voltage `= I·Rearth`.
2. Substitution: `I = 230/510 = 0.45098 A`; `Vtouch = 0.45098 × 10 = 4.5098 V`
- **P12.11**: 499.9 kohm total multiplier (499900 ohm)
- **P12.12**: 2771.281292 W
1. Formula: Balanced total power `P = √3·VL·IL·cosφ`.
2. Substitution: `P = 1.732 × 400 × 5 × 0.8 = 2771.2813 W`

### Appendix A problems

- **PA.1**: 20.1786 mA
- **PA.2**: 330 ohm
- **PA.3**: 108.2254 V
- **PA.4**: 2.0 mA
- **PA.5**: -12.0 V
- **PA.6**: gain -15.0
- **PA.7**: 11
- **PA.8**: 19.0986 V
- **PA.9**: 80.0 mS
- **PA.10**: gain -80.0

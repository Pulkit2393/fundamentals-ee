# Appendix B — Complete Laboratory Manual and Bench Procedures

DC laws, AC series circuits, transformer tests, three-phase power. — resonance, machines, energy metering. `[Combined BEEE Bridge]` — device labs.

### Why This Bridge Matters

Paper theory assumes ideal meters and perfect contacts; the bench never provides either. Instrument loading, lead resistance, burden, and range choice decide whether a reading describes the circuit or merely the instrument measuring it. Disciplined observation habits separate real hardware behaviour from artefact, and that evidence discipline is what carries laboratory results into industry practice.

## B.0 Bench safety (read before every experiment)

- Isolate the circuit before changing any connection.
- Earth all exposed metalwork. Check earth continuity first.
- Oscilloscope earth-ground clip: the DSO probe ground is bonded to mains earth. Clip it only to the circuit earth / 0 V rail — clipping it to a live node short-circuits the supply through the safety earth and risks shock.
- Meter leads: voltage leads across, current leads in series. Never reverse them.
- Keep one hand away from the live board while adjusting.
- Fuses and MCBs must match the experiment supply rating.
- Motors: secure couplings. Keep clothing and hair clear of rotating parts.
- Transformers under test: treat secondary as live whenever primary is energised.
- Discharge capacitors before touching the circuit.
- Report damage immediately. Do not bypass a tripped protection to continue.
- Electric-shock rescue: isolate the supply first. Never touch the casualty while contact remains. Call emergency help. Begin CPR only when safely isolated.

Each experiment below follows one template: Aim, Apparatus, Theory link, Procedure, Observations, Calculations, Precautions, Viva questions. Record raw readings first. Calculate afterwards. Never adjust a reading to fit theory. Report discipline: every observation table carries Predicted and Measured columns side by side with a % Error column, and the aim is stated in one sentence before wiring.

## B.1 Experiment L1 — Ohm's law and resistivity

**Aim.** Verify `V = IR` for a resistor and estimate wire resistivity.
**Apparatus.** DC supply, rheostat, resistor/unknown wire, voltmeter, ammeter (moving-coil).
**Theory link.** Chapter 1, Sections 1.2.1 to 1.2.2.
**Procedure.** Connect voltmeter across the resistor, ammeter in series.
Set five supply voltages with the rheostat. Record `V` and `I` each time. Plot `V` against `I`. Slope is resistance.
| S.No | V (V) | I (A) | R = V/I (ohm) |
|---|---|---|---|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
**Calculations.** Average `R`. For wire samples, `ρ = RA/l`.
**Precautions.** Keep currents below resistor rating. Allow cooling between readings.
**Viva.** Why is the graph straight? What bends it at high current? (Heating changes `R`.)

## B.2 Experiment L2 — KCL and KVL verification

**Aim.** Verify Kirchhoff's current and voltage laws on a two-mesh board.
**Apparatus.** Two DC supplies, resistors, two ammeters, one voltmeter.
**Theory link.** Chapter 1, Section 1.4; mesh method Section 1.5.
**Procedure.** Wire the board with marked nodes and loops.
Measure every branch current. Sum currents at each node. Walk each mesh with the voltmeter. Sum rises and drops.
**Observations.** Tables: node currents in/out; loop rises vs drops — Predicted, Measured, % Error columns for each quantity.
| S.No | Quantity | Predicted | Measured | % Error |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
**Calculations.** Residuals should be near zero (meter tolerance).
**Precautions.** Observe meter polarity. Note any reversed-current branch explicitly.
**Viva.** Which law follows from charge conservation? Which from energy?

## B.3 Experiment L3 — Voltage and current division

**Aim.** Verify voltage division in series and current division in parallel.
**Apparatus.** DC supply, resistor sets, voltmeter, ammeter.
**Theory link.** Chapter 1, Section 1.3.
**Procedure.** Series pair: measure total voltage and each resistor voltage.
Parallel pair: measure total current and each branch current.
**Observations.** Tables for both configurations — Predicted, Measured, % Error columns (loaded and unloaded divider).
| S.No | Quantity | Predicted | Measured | % Error |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
**Calculations.** Compare measured ratios with `R2/(R1+R2)` and inverse-current ratios.
**Precautions.** Use the same supply current for the parallel pair total.
**Viva.** Why does the smaller parallel resistor take more current?

## B.4 Experiment L4 — Thevenin and Norton equivalents

**Aim.** Determine `V_th`, `R_th` (and `I_N`) for a two-terminal network.
**Apparatus.** DC supplies, resistors, voltmeter, ammeter, variable decade load.
**Theory link.** Chapter 2, Sections 2.2 to 2.4.
**Procedure.** Remove the load. Measure open-circuit voltage (`V_th`).
Connect a variable load. Adjust it until terminal voltage falls to `V_th/2`: at that half-voltage point `R_th = R_L`. Record two further (V, I) load points and cross-check by slope, `R_th = −ΔV/ΔI`. Reconnect varied loads and compare currents with the equivalent prediction. Never dead-short a live network to measure a short-circuit current.
| load R | measured I | predicted I from equivalent |
|---|---|---|
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
**Calculations.** Percent error per load. Discuss source-resistance effects.
**Precautions.** Never short the terminals — fault currents damage supplies and meters. The half-voltage and slope methods need no short at all.
**Viva.** When does deactivation fail to give `R_th`? (Dependent sources present.)

## B.5 Experiment L5 — RC charging transient

**Aim.** Observe capacitor charging and estimate the time constant.
**Apparatus.** DC supply, switch, resistor, capacitor, DSO or data logger, stopwatch.
**Theory link.** Chapter 3, Section 3.1.
**Procedure.** Charge from zero. Record voltage at timed instants.
Plot `v_C` against `t`. Mark the 63.2 percent point.
| t (ms) | v_C (V) |
|---|---|
| 1 |  |
| 2 |  |
| 3 |  |
| 4 |  |
**Calculations.** Experimental `T` from the 63.2 percent crossing. Compare with `RC`.
**Precautions.** Discharge the capacitor before rewiring. DSO ground clip to the 0 V rail only (Section B.0 warning): the clip is mains-earthed.
**Viva.** Why does current start maximum? What limits charging speed?

## B.6 Experiment L6 — AC series circuit and power factor

**Aim.** Measure impedance and power factor of series RL and RC circuits.
**Apparatus.** AC supply (isolated, fused), resistor, coil/capacitor, voltmeters, ammeter, wattmeter.
**Theory link.** Chapter 4, Sections 4.4 to 4.5.
**Procedure.** Measure supply voltage, element voltages and current.
Compute `|Z|`, phase angle and pf (three-voltmeter check). Repeat with wattmeter direct power reading.
**Observations.** Tables: `V, V_R, V_X, I` and wattmeter reading — Predicted, Measured, % Error columns.
| S.No | Quantity | Predicted | Measured | % Error |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
**Calculations.** `pf = P/(VI)`. Compare with `R/|Z|`.
**Precautions.** Isolated supply only. Mind capacitor stored charge.
**Viva.** Why do element voltages sum vectorially, not arithmetically?

## B.7 Experiment L7 — Series resonance

**Aim.** Locate resonance by current maximum and find `Q` and bandwidth.
**Apparatus.** Variable-frequency AC source, R, L, C, ammeter, voltmeters.
**Theory link.** Chapter 5, Section 5.3.
**Procedure.** Sweep frequency in steps. Record current and coil/capacitor voltages.
Plot current against frequency. Read peak (`f0`) and the half-power points (`I = Ipeak/√2 = 0.7071·Ipeak`) on either side.
| f | I | V_L | V_C |
|---|---|---|---|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
**Calculations.** `Q = f0/BW`. Voltage magnification `V_L/V` at resonance.
**Precautions.** Limit resonant voltage rise. Watch component ratings.
**Viva.** Why can coil voltage exceed supply voltage safely here?

## B.8 Experiment L8 — Transformer open- and short-circuit tests

**Aim.** Determine equivalent-circuit parameters and efficiency estimate.
**Apparatus.** Single-phase transformer, variac, voltmeters, ammeters, wattmeters.
**Theory link.** Chapter 8, Sections 8.3 to 8.6.
**Procedure.** OC test at rated voltage on the LV side: record `V0, I0, P0`.
SC test: short LV, raise HV until rated current flows: record `V_sc, I_sc, P_sc`.
**Observations.** Test tables with instrument ranges noted — Predicted, Measured, % Error columns.
| S.No | Quantity | Predicted | Measured | % Error |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
**Calculations.** `R_c, X_m` from OC; `R_eq, X_eq` from SC; regulation and efficiency.
**Precautions.** SC voltage is small: keep hands clear, short link rated for full current.
**Viva.** Why test OC at rated voltage but SC at rated current?

## B.9 Experiment L9 — Three-phase power by two wattmeters

**Aim.** Measure balanced three-phase power and power factor.
**Apparatus.** Three-phase supply (isolated), balanced load, two wattmeters.
**Theory link.** Chapter 6, Section 6.4; Chapter 12, Section 12.3.
**Procedure.** Connect wattmeters in standard two-wattmeter arrangement.
Record `W1, W2` at several loads. Reverse one meter if it reads negative; subtract then.
| load | W1 | W2 | sum | pf from tan formula |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
**Calculations.** `P = W1 ± W2`; `tan φ = √3(W2-W1)/(W1+W2)`.
**Precautions.** Phase sequence matters for meter roles. Label lines R, Y, B.
**Viva.** When does one wattmeter read negative?

## B.10 Experiment L10 — DC shunt motor characteristics

**Aim.** Record speed and torque behaviour of a DC shunt motor.
**Apparatus.** DC motor coupled to prony-brake/generator load, supplies, tachometer, spring balance. Torque is measured, not inferred: brake torque `T = (W1 − W2)·r` with `W1, W2` the spring-balance readings at brake radius `r` (weigh both hangings with the brake unloaded and loaded).
**Theory link.** Chapter 9, Sections 9.3 to 9.5.
**Procedure.** Start through starter steps. Load in steps.
Record `V, I_a, N` at each load. Note field rheostat effect on speed.
| load torque | speed | armature current |
|---|---|---|
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
**Calculations.** Developed power `E_b I_a`; efficiency stages.
**Precautions.** Never open the field circuit while running (overspeed danger).
**Viva.** Why does shunt-motor speed fall slightly with load?

## B.11 Experiment L11 — Induction motor slip and starting

**Aim.** Measure slip under load and observe starting methods.
**Apparatus.** Cage induction motor, brake load, tachometer, ammeter, star-delta starter.
**Theory link.** Chapter 10, Sections 10.2 to 10.5.
**Procedure.** Run at no load and loaded steps. Record speed each time.
Compare DOL and star starting currents with a clamp meter in peak/inrush-hold mode — the DOL transient lasts only a few cycles, and a slow averaging clamp understates it badly.
| load | speed | slip | starting current (each method) |
|---|---|---|---|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
**Calculations.** Slip percent. Starting current ratio star/DOL (≈1/3).
**Precautions.** Secure coupling. Do not stall the motor for readings.
**Viva.** Why must rotor speed stay below synchronous speed under load?
**Variant (wound rotor).** With a slip-ring motor, add external rotor resistance in steps. Speed falls and starting torque rises at fixed load. Record speed against rotor resistance (the wound-rotor speed-control experiment).

## B.12 Experiment L12 — Energy-meter constant

**Aim.** Verify the meter constant and measure energy with a known load.
**Apparatus.** Induction energy meter, known resistive load, wattmeter, stopwatch.
**Theory link.** Chapter 12, Section 12.3.2.
**Procedure.** Run a measured wattage. Count disc revolutions in timed intervals.
| time | revolutions | wattmeter watts |
|---|---|---|
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
**Calculations.** `K = revolutions/kWh`. Compare with nameplate.
**Precautions.** Disc creep check: no load, voltage applied, disc must not rotate continuously.
**Viva.** Why does the disc stop when load is removed (braking magnet)?

## B.13 Experiment L13 — Bridge devices: rectifier, CE amplifier, op-amp `[Combined BEEE Bridge]`

**Aim.** Observe half/full-wave rectification, CE gain and inverting-amplifier gain.
**Apparatus.** Low-voltage AC source, diodes, resistors, BJT, op-amp, DSO, multimeter.
**Theory link.** Appendix A, Sections A.1 to A.3.
**Procedure.** (a) Rectifier with resistive load: record average output.
(b) CE stage: set bias, measure input/output sine amplitudes. (c) Inverting op-amp: vary `R_f`, record gain.
**Observations.** Waveform sketches/tables per sub-experiment — Predicted, Measured, % Error columns for each measured quantity.
| S.No | Quantity | Predicted | Measured | % Error |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
**Calculations.** Rectifier averages vs `V_m/π`, `2V_m/π`. Gains vs formulas.
**Precautions.** Observe diode polarity and op-amp supply rails. Limit input amplitude.
**Viva.** Why does measured CE gain fall below `-g_m R_C` at large signals? (Clipping/saturation.)

## B.14 Experiment L14 — Range extension and meter loading

**Aim.** Extend a movement's range and quantify loading error.
**Apparatus.** PMMC movement, shunt stock, multiplier resistors, supplies, reference meters.
**Theory link.** Chapter 12, Sections 12.1 to 12.2.
**Procedure.** Build shunt and multiplier ranges.
Measure a known current/voltage with and without the extended meter in circuit.
| true value | with-meter value | error percent |
|---|---|---|
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
**Calculations.** Shunt/multiplier design values vs used values. Loading discussion.
**Precautions.** Respect shunt current rating and multiplier voltage rating.
**Viva.** Why does a good voltmeter need high resistance?

## B.15 Experiment L15 — Instruments familiarisation and component testing

**Aim.** Identify and correctly use laboratory instruments; test R, L and C samples.
**Apparatus.** Digital multimeter, function generator, DSO, regulated DC supply, decade box samples.
**Theory link.** Chapter 12, Sections 12.1 to 12.2.
**Procedure.** (a) Multimeter: measure DC/AC volts, current, resistance; continuity and diode modes.
(b) Function generator: set frequency/amplitude; verify on DSO. (c) DSO: measure peak voltage, period, frequency (`f = 1/T`). (d) Test unknown R (colour/resistance mode), L (inductance mode), C (capacitance mode).
**Observations.** Tables per instrument with range and reading — Predicted, Measured, % Error columns where a reference value exists.
| S.No | Quantity | Predicted | Measured | % Error |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
**Calculations.** Percent deviation of measured R, L, C from marked values.
**Precautions.** Never connect ohmmeter to a live circuit. DSO earth lead to mains earth only with isolation understood.
**Viva.** Why must resistance be measured with power off? What does DSO time/division knob set?

## B.16 Experiment L16 — Domestic wiring, boards, switching and earthing

**Aim.** Wire a domestic lighting circuit safely on a training board.
**Apparatus.** Training board with service-main terminals (isolated supply), energy meter, distribution board with MCBs/fuse, lamps, two-way and three-way switches, earth electrode/pit model, earth tester.
**Theory link.** Chapter 12, Section 12.4.
**Procedure.** Identify service mains, meter board and distribution board connections.
Wire one-way switching. Rewire for two-way control of one lamp from two points. Extend to three-way (staircase) control. Fit fuse/MCB per circuit; verify ratings. Measure earth resistance of the electrode. Test RCCB (if fitted) with test button.
**Observations.** Wiring diagram, device ratings table, earth resistance reading.
| S.No | Quantity | Predicted | Measured | % Error |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
**Calculations.** Load current per circuit vs protective rating. Touch-voltage estimate from measured earth resistance (Chapter 12, Worked Example 12.7 method).
**Precautions.** Board supply isolated and fused. No live rewiring. Earth lead continuity checked before energising.
**Viva.** Where does the fuse belong: phase or neutral? Why? What does an RCCB compare?

## B.17 Experiment L17 — Transformer polarity and ratio tests

**Aim.** Determine polarity marks, turns ratio and voltage ratio of a single-phase transformer.
**Apparatus.** Single-phase transformer, variac (isolated), voltmeters, DC battery with centre-zero galvanometer or AC polarity kit.
**Theory link.** Chapter 8, Sections 8.1 to 8.2.
**Procedure.** Ratio: energise primary at reduced voltage; measure both voltages; `a = V1/V2`.
Polarity (AC method): join one primary terminal to one secondary terminal; apply small AC; compare voltage across the joined pair sum/difference to identify dotted terminals.
**Observations.** Tables: applied voltage, both winding voltages, joined-pair voltages.
| S.No | Quantity | Predicted | Measured | % Error |
|---|---|---|---|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
**Calculations.** `a` from voltages. Polarity conclusion with terminal sketch.
**Precautions.** Reduced voltage only. Treat both windings as live. Discharge after tests.
**Viva.** Why do parallel-operation transformers need known polarity? What does the dot mean?

### B.17.1 Writing the Laboratory Report

A report is assessed in fixed order: aim, apparatus, theory in two lines, circuit, procedure, observations table (raw readings, no erasures), calculations, graph, result, sources of error, precautions. Results must state numbers with units. "Thevenin voltage measured 4.79 V against 4.80 V predicted" is a result. "Experiment verified" is not.

Tabulate before calculating; calculate before graphing. Calibration records (meter class, range) belong in the apparatus list. Photograph bench wiring before energising; the photograph defends the procedure later. Sign-off viva questions sample any line of the report. Own every number. Appendix C answer keys provide the predicted values for bench comparison.

### B.17.2 Error Analysis at the Bench

**Worked Example B.1 — percentage error.**

**Problem:** True supply 5 V; bench meter reads 4.90 V. Find the signed percentage error of the reading.

**Solution:**

1. `Error: 4.90 − 5 = −0.10 V`.

2. `Percentage: −0.10/5 × 100 = −2%`.

3. Full-scale accuracy class dominates such discrepancies.

4. Zero error: subtract the zero reading from every observation.

5. Loading error: a 10 kΩ/V analog meter on a high-resistance node drags voltage down.

6. Reduce it with higher-resistance meters or buffer amplifiers.

7. Repeat readings scatter randomly; averaging suppresses random error only.

8. Systematic error (wrong range factor, probe attenuation ×10 forgotten) survives averaging.

9. Check probe switch positions before blaming physics. Everyone has.

**Engineering check:** Significant figures: report to the finest reliable digit, one guard digit beyond. ✓

### B.17.3 Graph Conventions

Label both axes with quantity and unit, every time. Choose scales starting at zero unless the range forbids it. Plot points as small circles; never hide raw points behind the fitted line. Straight-line fits pass by eye through the cloud centroid. Slope and intercept get physical units and meanings stated in text.

Resonance curves (L7) plot current against frequency, peak marked. Charge curves (L5) fit exponential shape; linearise via logarithms when required. Saturation curves (transformer magnetisation, L8) show the knee honestly; do not force straight lines. Graph title states experiment identity for filing. Poorly labelled graphs are the commonest report defect in laboratory work.

### B.17.4 Pre-Lab Preparation Checklist

1. Write the aim in one sentence.
2. Predict values with Appendix C before touching components.
3. List apparatus with ranges and ratings.
4. Sketch the circuit with component values pre-filled.
5. Note hazards specific to this experiment (rotating shaft, inductive kick, 230 V rails).
6. Prepare blank observation tables with units in headers.
Predictions turn bench surprises into learning instead of confusion. When measured and predicted disagree beyond error budget, stop and diagnose. Most bench faults are wiring faults. Trace continuity before substituting parts. Component failure is rarer than connection failure by an order of magnitude.

### B.17.5 Viva Strategy

Expect: principle in one line, formula meaning, why this instrument, what changes if a component changes, safety rule for this bench. Answer with a number whenever one exists. "The time constant doubles" beats "it changes". Connect each experiment backward: L4 uses Chapter 2; L7 uses Chapter 5; L11 uses Chapter 10.

Section B.18 rapid bank drills the recurring twenty questions. Admit uncertainty precisely ("unmeasured; would use...") rather than bluffing. Method narration — how you would measure an unknown quantity — is part of the report. Keep the report open; referencing your own table is professional, not weak.

### B.17.6 Bench Predictions for L5 and L6

L5 (RC transient) predicts τ before wiring: with the bench values `R = 10 kΩ`, `C = 47 µF`, `τ = 0.4700 s`. Students then verify the 63.2 percent crossing near 0.47 s and the 99.3 percent settling near 2.35 s. Prediction-then-measurement is the experiment; measurement alone is tourism. L6 (AC series power factor) predicts current from computed |Z| before energising. Lamp-wattmeter readings must separate active power from apparent power exactly as Chapter 4 drills.

Observation tables carry both predicted and measured columns. Discrepancy beyond the error budget (meter class, component tolerance — capacitors often ±20 percent) triggers a wiring audit, not data smoothing. Tolerance literacy: a 470 µF electrolytic may honestly measure 380–560 µF. Bench "errors" inside tolerance bands are component truths. Record ambient temperature for resistance experiments (Section 1.2.3 temperature law). Photograph settings; memory edits itself unkindly by viva time.

### B.17.7 Machine Experiments Care Points

L10's DC machine runs demand field-circuit continuity checks before armature energisation (shunt field failure → overspeed, Section 9.7.3). Rotation direction is verified with a bump start before coupling loads. Loading steps follow starter discipline: current bounded, brush condition observed. Induction experiments (L11) add sequence verification before first run (Section 6.7.11): reversed rotation on coupled pumps damages seals.

Transformer tests (L17) respect open-circuit test voltages: rated voltage on the test winding only, never improvised higher. Instrument transformers in use during machine labs obey the never-open CT rule (CT secondary-readings deep dive, Section 12.7). Every machine experiment ends with controlled shutdown: load off, field reset, supply isolated, shaft at rest confirmed.

### B.17.8 Meter Loading Demonstrated

**Worked Example B.2 — the voltmeter that lies.**

**Problem:** Divider: 10 V source, two 100 kΩ resistors; unloaded midpoint sits at exactly 5 V. Find the loaded midpoint voltage.

**Solution:**

1. Analog voltmeter rated 10 kΩ/V on its 10 V range presents 100 kΩ input resistance.

2. Connected across the lower 100 kΩ, the parallel combination becomes 50 kΩ.

3. Loaded midpoint: `10 × 50/(100 + 50) = 3.3333 V`.

4. The meter honestly reports the node it created. Error: −33.3 percent, from loading alone.

5. Digital meters present ≈10 MΩ; the same node reads `10 × 99.01/(100 + 99.01) ≈ 4.9751 V`, error under 0.5 percent.

6. Rule: meter resistance must exceed circuit resistance by two orders for 1 percent class work.

7. Appendix B L14 stages exactly this demonstration. Students who witness loading once never forget it.

**Engineering check:** Loading arithmetic is Chapter 2 division wearing a laboratory coat. ✓

### B.17.9 Uncertainty Statements

Report results as value ± uncertainty with the basis named: meter class, tolerance stack, repeat scatter. Example phrasing: "4.79 V ± 0.05 V (class-1 meter, 10 V range, full-scale basis)". Full-scale accuracy basis (Section 12.7.9 error language) converts class percent into absolute volts at the range in use, not at the reading.

Repeat readings scatter; their standard deviation estimates random uncertainty. Systematic terms dominate student benches usually. Significant figures follow from the uncertainty digit: round the value to match. Viva questions probe whether stated uncertainties are decorous or decorative. Honest uncertainty is a professional signature, not an admission of weakness.

### B.17.10 Repeat Readings and Mean

**Worked Example B.3 — five readings of one voltage.**

**Problem:** Bench readings: 4.78, 4.80, 4.79, 4.81, 4.79 V. Find the mean and standard deviation of the five readings.

**Solution:**

1. `Mean: (4.78 + 4.80 + 4.79 + 4.81 + 4.79)/5 = 23.97/5 = 4.794 V`.

2. Scatter (range) is 0.03 V; standard deviation ≈ 0.0114 V class.

3. Report: `4.794 V` with scatter noted, rounded to the uncertainty digit as `4.79 ± 0.02 V` style per Section B.17.2.

4. Averaging suppresses random scatter as `1/√N`; it does nothing for systematic class error (Worked Example B.1 percentage-error method; Section 12.7.9 error language).

5. Distinguish the two error families in every report's error section. State the distinction explicitly in every report.

**Engineering check:** Outliers beyond three scatter-widths invite remeasurement, not silent deletion. ✓

### B.17.11 L4 Predictions with Chapter 2 Numbers

L4 (Thevenin/Norton) bench networks mirror the Chapter 2 Norton worked example (Worked Example 2.13): predicted `Vth = 4.8000 V`, `Rth = 2.4000 Ω`, `IN = Vth/Rth = 2.0000 A` at the chosen component values, before wiring anything. Never measure `IN` with a dead short: use the L4 half-voltage method (a load equal to `Rth` pulls the terminal voltage to `Vth/2`) or the slope of the measured V–I bench line, whose intercept is `Vth` and whose slope magnitude is `Rth`.

Measured Vth within meter-class tolerance (Section 12.7.9 error language) validates both wiring and theory. Any direct current measurement still carries meter burden — loading literacy again (Example B.2) — which is why the half-voltage and slope methods above are preferred over a short-circuit reading. Deviation hunts follow the checklist in Section B.17.4 (pre-lab): continuity first, component second, theory last. Record source internal resistance where the bench supply contributes it; Thevenin equivalents nest.

### B.17.12 L5 Half-Life Reading

With bench `τ = 0.4700 s`, the discharge half-life is `0.3258 s` (half-life spacing method; semilog version in Worked Example B.4). Students mark successive halving points (100→50→25→12.5 percent of initial) on the trace; equal spacing confirms exponential purity. Unequal spacing exposes amplifier slew limits or probe loading before any theory is blamed. Semilog straightness (Section 3.6) is the report-grade version of the same check.

### B.17.13 Semilog Slope Reading

**Worked Example B.4 — slope gives tau.**

**Problem:** Discharge trace plotted as ln(v) versus t is straight with slope `−1/τ` (Section 3.6). Find τ from the semilog slope.

**Solution:**

1. Bench network τ = 0.47 s → slope `= −1/0.47 = −2.1277 s^-1`.

2. Students fit the straightedge, read Δ(ln v)/Δt from two distant points, invert for τ.

3. Endpoint-only readings (63.2 percent crossing) remain acceptable cross-checks.

4. Curvature in the semilog plot betrays non-exponential behaviour: amplifier saturation, probe loading, or a second time constant entering.

**Engineering check:** Report both extraction methods with their spread as uncertainty input. ✓

### B.17.14 Settling-Time Reporting

Quote settling as 5τ (99.33 percent) by default (Worked Example 3.14; Section 3.6.12). Precision contexts (12-bit settling) need ≈8τ; control-loop contexts quote 2 percent settling bands separately. State the percentage band with every settling claim. Bench stopwatch resolution limits early-τ reading; oscilloscope cursors extend it.

### B.17.15 L7 Resonance Bench Design

**Worked Example B.5 — predicting the bench peak.**

**Problem:** Series network for L7: `L = 100 mH`, `C = 2.533 µF`, `R = 47 Ω` (component values chosen for bench frequencies). Find the predicted resonant frequency f0.

**Solution:**

1. Resonant frequency: `f0 = 1/(2π√(LC)) = 316.2296 Hz`.

```
Quality factor: Q = ω0L/R = (2π × 316.2296 × 0.1)/47 = 4.2275
```

2. Bandwidth: `Δf = f0/Q = 74.80 Hz`.

3. Signal generator sweeps 100 Hz to 1 kHz; current peaks near 316 Hz at `V/R` (resistive).

4. Half-power points near 279 Hz and 354 Hz (74.8 Hz apart, centred log-symmetrically) confirm Q from the trace.

5. Component tolerance (±10 percent capacitors common) shifts f0 by ±5 percent — prediction bands, not points, are honest bench expectations.

**Engineering check:** Appendix C answer keys carry these predicted landmarks for the report's prediction column. ✓

### B.17.16 Report Prediction Columns

Every observation table in Appendix B carries predicted and measured columns side by side (Section B.0 report discipline). Discrepancy analysis names the dominant error family: loading (Example B.2), tolerance, class accuracy, or wiring. Rewiring between prediction and measurement invalidates the comparison; photograph final wiring (Section B.0 guidance) before energising. Viva defence rehearses from the two columns: theory predicted, bench confirmed within named uncertainty.

### B.17.17 L7 Half-Power Readings

**Worked Example B.6 — bandwidth from the trace.**

**Problem:** Bench network of Example B.5: f0 = 316.2296 Hz, Q = 4.2275. Find the bandwidth Δf from the trace data.

**Solution:**

1. `Bandwidth: Δf = f0/Q = 316.2296/4.2275 = 74.803 Hz`.

2. Half-power frequencies (exact roots, Chapter 5 Section 5.3.2 — geometric, not arithmetic, symmetry): `f1 = 281.0322 Hz`; `f2 = 355.8352 Hz` (product `= 316.2296^2` ✓; the arithmetic shortcut would misplace `f1` by 2.2 Hz at this Q).

3. Procedure: peak current first (resonance), then sweep to 0.7071×peak on each side.

4. Generator frequency resolution (±1 Hz class) contributes ±2 Hz bandwidth uncertainty — under 3 percent here.

5. Component tolerance shifts (Section B.17.6) move f1/f2 together; Q from measured Δf stays robust.

**Engineering check:** Report Q by both routes (f0/Δf and ω0L/R predicted) and reconcile within uncertainty. ✓

### B.17.18 L9 Wattmeter Prediction

Lamp loads at pf ≈ 1.0 split total power evenly between wattmeters (tanφ ≈ 0, Example 6.12 method). Adding an inductive load unbalances readings per the difference law. Prediction column: compute W1, W2 from measured total power and circuit pf before connecting meters. Reversed-lead events (negative reading) at pf below 0.5 are predicted phenomena, not wiring faults — record signed values with the reversal noted.

### B.17.19 KCL Residual Reporting

**Worked Example B.7 — residuals as evidence.**

**Problem:** L2 node currents measured: entering 1.20 A and 0.85 A; leaving 2.04 A. Find the KCL residual current at the node.

**Solution:**

1. KCL residual: `(1.20 + 0.85) − 2.04 = 0.01 A`.

2. Relative residual: `0.01/2.04 × 100 = 0.4902%`.

3. Report the residual with meter class context (Section 12.7.9 error language (full-scale accuracy)): a class-1 bench meter explains residuals of this size without invoking new physics.

4. Zeroing meters before the residual run removes offset contributions (Section B.17.2 zero error).

**Engineering check:** Residual trending across laboratories (same bench, same class) fingerprints instrument health. ✓

### B.17.20 L9 Prediction Table

Prediction columns per the report discipline of Section B.0: lamp-only (pf ≈ 1: equal wattmeters), lamp-plus-inductor (difference law, Chapter 6 two-wattmeter example scaled to bench), reversed-lead checks. Signed readings logged with connection notes preserve viva defensibility. Component tolerances (lamp resistance varies with temperature) widen prediction bands — stated in the report, not hidden.

### B.17.21 L3 Divider Verification

**Worked Example B.8 — predicted versus measured node.**

**Problem:** Divider: 12 V source, 6 kΩ over 3 kΩ (L3 family scaled from Chapter 2 patterns). Find the predicted lower-node voltage.

**Solution:**

1. Predicted lower-node voltage: `V2 = 12 × 3/(6 + 3) = 4 V`.

2. Bench reading: 3.98 V. Error: `(3.98 − 4)/4 × 100 = −0.50%`.

3. Contributors audited in order: resistor tolerance (±5 percent units explain this easily), meter class (Section 12.7.9 error language (full-scale basis)), loading (Example B.2 — digital meter influence negligible here at 10 MΩ).

4. Report format: predicted, measured, signed error, dominant contributor named. "Agrees with theory" without numbers earns nothing.

**Engineering check:** Repeat with 1 percent tolerance resistors next session: error must shrink toward meter-class floor. Prediction tables (Section B.17.16) carry both sessions. ✓

### B.17.22 Viva Opening Moves

Expect the first question on aim-in-one-sentence (Section B.0 report discipline). Rehearse it. Second: "what happens if R doubles?" — answer with the formula consequence, then the bench consequence. Third: safety rule specific to this bench (Section B.0). Rotating, high-voltage and inductive-kick benches each own one. Close every answer with a number or a stated uncertainty. Numbers end arguments; adjectives do not.

### B.17.23 Divider Current Audit

**Worked Example B.9 — standing current check.**

**Problem:** L3 divider of Example B.8: 12 V across `6 kΩ + 3 kΩ = 9000 Ω`. Find the standing divider current.

**Solution:**

1. Standing current: `I = 12/9000 = 0.0013 A` (1.3333 mA).

2. Measured node current balance (Example B.7 KCL method) must reproduce 1.3333 mA through both arms at balance of readings.

3. Meter insertion (ammeter burden resistance) perturbs the standing current measurably in milliampere circuits — loading literacy (Example B.2) quantified once more.

4. Report standing current beside node voltages; dividers are current circuits as much as voltage circuits.

**Engineering check:** Stiff-divider checks for transistor bias (Example A.16: divider 0.2105 mA versus base 0.0139 mA class) reuse this arithmetic verbatim. ✓

## B.18 Viva bank (rapid revision)

- State KCL and KVL in one sentence each.
- When is superposition invalid? (Nonlinear elements present.)
- Why is `R_th` by deactivation wrong with dependent sources?
- Give `f0` and `Q` formulas for series resonance.
- Star-delta starting: current ratio and torque ratio?
- OC test versus SC test: what does each measure?
- Energy meter constant units?
- What happens if field circuit of a running shunt motor opens?
- Why does a single-phase induction motor need a starting aid?
- Thermocouple or moving-iron: which reads AC directly and why?

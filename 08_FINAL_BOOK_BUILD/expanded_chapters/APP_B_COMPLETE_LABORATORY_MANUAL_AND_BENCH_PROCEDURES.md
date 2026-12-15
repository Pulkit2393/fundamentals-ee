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

Each experiment below follows one template: Aim, Apparatus, Theory link, Procedure, Observations, Calculations, Precautions, Viva questions. Record raw readings first. Calculate afterwards. Never adjust a reading to fit theory. Report discipline: observation tables carry Predicted and Measured columns side by side where predictions are made, with % Error added in Calculations; raw-reading tables (timed samples, sweep points) record measured values first. The aim is stated in one sentence before wiring.

## B.1 Experiment L1 — Ohm's law and resistivity

**Aim.** Verify `V = IR` for a resistor and estimate wire resistivity.
**Apparatus.** DC supply, rheostat, resistor/unknown wire, micrometer, voltmeter, ammeter (moving-coil).
**Circuit.** Supply → rheostat → ammeter → unknown resistor R → back to supply; voltmeter directly across R only (never across the rheostat).

![Figure B.1: L1 schematic: rheostat, ammeter and unknown R with voltmeter across R only](../../06_BOOK_ASSETS/figures/lab01_l1_ohms_law.png)

**Parts (bench values).** DC supply 0–12 V; rheostat 100 Ω/2 A; unknown wire sample on a 1 m rule, nominal ≈56 Ω (measure diameter d with the micrometer, `A = πd^2/4`, then compute ρ = RA/l); moving-coil meters 0–1 A / 0–5 V.
**Theory link.** Chapter 1, Sections 1.2.1 to 1.2.2.
**Procedure.** Connect voltmeter across the resistor, ammeter in series.
Set five supply voltages with the rheostat. Record `V` and `I` each time. Plot `V` against `I`. Slope is resistance.
**Observations.** Table: `V set (V) | I (A) | R = V/I (ohm)` (steps: 2, 4, 6, 8, 10).
**Calculations.** Average `R`. For wire samples, `ρ = RA/l`.
**Precautions.** Keep currents below resistor rating. Allow cooling between readings.
**Viva.** Why is the graph straight? What bends it at high current? (Heating changes `R`.)

## B.2 Experiment L2 — KCL and KVL verification

**Aim.** Verify Kirchhoff's current and voltage laws on a two-mesh passive board.
**Apparatus.** One DC supply, resistors, two ammeters, one voltmeter.
**Circuit.** Single 12 V supply feeds node A through 47 Ω. Node A to ground: 100 Ω. Node A to node B through 220 Ω; node B to ground: 470 Ω. All branches passive — the supply only ever sources current.

![Figure B.2: L2 schematic: KCL/KVL board node currents (89.3 mA in, 78.0 mA and 11.3 mA out)](../../06_BOOK_ASSETS/figures/lab02_l2_kcl_kvl.png)

**Parts (bench values).** Supply 12 V via 47 Ω series arm (fit 0.5 W; it dissipates 0.37 W); A–ground 100 Ω (fit 1 W; dissipates 0.61 W); A–B 220 Ω and B–ground 470 Ω, 0.25 W class; ammeters 0–200 mA; voltmeter 0–15 V. Predicted node-A voltage 7.80 V; branch currents: supply arm 89.3 mA in, 100 Ω arm 78.0 mA out, A–B arm 11.3 mA out (KCL at A: 89.3 = 78.0 + 11.3).
**Theory link.** Chapter 1, Section 1.4; mesh method Section 1.5.
**Procedure.** Wire the board with marked nodes and loops.
Measure every branch current. Sum currents at each node. Walk each mesh with the voltmeter. Sum rises and drops.
**Observations.** Tables: node currents in/out; loop rises vs drops — Predicted, Measured, % Error columns for each quantity.
**Calculations.** Residuals should be near zero (meter tolerance).
**Precautions.** One supply only: never back-feed a bench supply from a second stiff source — standard 1-quadrant (source-only) supplies cannot sink the reversed current and will trip or crowbar. If a reversed branch is genuinely wanted, use a battery (which accepts charge) or a verified 2-quadrant source. Observe meter polarity, and state every current's reference direction before summing.
**Viva.** Which law follows from charge conservation? Which from the conservative electric field round a lumped loop (`∮E·dl ≈ 0` with no external flux — Section 1.4.2)? Why is power balance a consequence of KCL and KVL together, not of KVL alone?


### Bench prediction — KCL residual reporting

**Worked Example B.1 — residuals as evidence.**

**Problem:** L2 node A currents measured (redesigned milliampere board): supply arm entering 89.1 mA; 100 Ω arm leaving 77.9 mA; A–B arm leaving 11.0 mA. Find the KCL residual current at node A.

**Solution:**

1. KCL residual: `89.1 − 77.9 − 11.0 = 0.2 mA`.

2. Relative residual: `0.2/89.1 × 100 = 0.22%`.

3. Report the residual with meter class context (Section 12.5.1 error language (full-scale accuracy)): a class-1 bench meter explains residuals of this size without invoking new physics.

4. Zeroing meters before the residual run removes offset contributions (Worked Example B.8 zero-error step).

**Engineering check:** Residual trending across laboratories (same bench, same class) fingerprints instrument health. ✓
## B.3 Experiment L3 — Voltage and current division

**Aim.** Verify voltage division in series and current division in parallel.
**Apparatus.** DC supply, resistor sets, voltmeter, ammeter.
**Circuit.** (a) Series chain R1+R2 across the supply, voltmeter across R1 alone, then across R2 alone. (b) Parallel pair R1∥R2 with ammeter in each branch.

![Figure B.3: L3 schematic: voltage division (a) and current division (b)](../../06_BOOK_ASSETS/figures/lab03_l3_division.png)

**Parts (bench values).** Supply 12 V; R1 = 47 Ω, R2 = 100 Ω (series run), same pair paralleled for the current-division run; meters 0–500 mA / 0–15 V.
**Theory link.** Chapter 1, Section 1.3.
**Procedure.** Series pair: measure total voltage and each resistor voltage.
Parallel pair: measure total current and each branch current.
**Observations.** Tables for both configurations — Predicted, Measured, % Error columns (loaded and unloaded divider).
**Calculations.** Compare measured ratios with `R2/(R1+R2)` and inverse-current ratios.
**Precautions.** Use the same supply current for the parallel pair total.
**Viva.** Why does the smaller parallel resistor take more current?


### Bench prediction — L3 divider verification

**Worked Example B.2 — predicted versus measured node.**

**Problem:** Divider: 12 V source, 6 kΩ over 3 kΩ (L3 family scaled from Chapter 2 patterns). Find the predicted lower-node voltage.

**Solution:**

1. Predicted lower-node voltage: `V2 = 12 × 3/(6 + 3) = 4 V`.

2. Bench reading: 3.98 V. Error: `(3.98 − 4)/4 × 100 = −0.50%`.

3. Contributors audited in order: resistor tolerance (±5 percent units explain this easily), meter class (Section 12.5.1 error language (full-scale basis)), loading (digital meter influence negligible here at 10 MΩ).

4. Report format: predicted, measured, signed error, dominant contributor named. "Agrees with theory" without numbers earns nothing.

**Engineering check:** Repeat with 1 percent tolerance resistors next session: error must shrink toward meter-class floor. Prediction tables (report prediction columns) carry both sessions. ✓

### Bench prediction — divider current audit

**Worked Example B.3 — standing current check.**

**Problem:** L3 divider of Example B.2: 12 V across `6 kΩ + 3 kΩ = 9000 Ω`. Find the standing divider current.

**Solution:**

1. Standing current: `I = 12/9000 = 1.33 mA`.

2. Measured node current balance (Example B.7 KCL method) must reproduce 1.33 mA through both arms at balance of readings.

3. Meter insertion (ammeter burden resistance) perturbs the standing current measurably in milliampere circuits — loading literacy (Example B.2) quantified once more.

4. Report standing current beside node voltages; dividers are current circuits as much as voltage circuits.

**Engineering check:** Stiff-divider checks for transistor bias (Example A.13: divider 0.2105 mA versus base 0.0129 mA class) reuse this arithmetic verbatim. ✓
## B.4 Experiment L4 — Thevenin and Norton equivalents

**Aim.** Determine `V_th`, `R_th` (and `I_N`) for a two-terminal network.
**Apparatus.** DC supplies, resistors, voltmeter, ammeter, variable decade load.
**Circuit.** Two-source network of Section 2.1.2 / Worked Example 2.5 form: 12 V source → 200 Ω → node A; 6 V source → 100 Ω → node A, with a 100 Ω bleeder resistor wired directly across the 6 V supply terminals (see Parts); load decade box node A → ground. Measure Vth (load removed) and determine Rth by the half-voltage load or V–I slope method (never dead-short the terminals).

![Figure B.4: L4 schematic: Thevenin/Norton network with 100 ohm bleeder across the 6 V supply](../../06_BOOK_ASSETS/figures/lab04_l4_thevenin.png)

**Parts (bench values).** 12 V and 6 V supplies; series arms 200 Ω and 100 Ω, 1 W class (worst dissipation at the half-voltage point: 0.32 W and 0.04 W); decade box covering 10 Ω–1 kΩ in 1 Ω steps, 0.5 W class — the half-voltage load is `RL = Rth = 66.7 Ω` dissipating only `Vth^2/(4Rth) = 64/266.7 = 0.24 W` (dial 67 Ω and trim to exactly `Vth/2 = 4.00 V` on the voltmeter); ammeter 0–200 mA (bench branch currents stay at or below the 120 mA Norton value); voltmeter 0–20 V; bleeder 100 Ω/1 W across the 6 V terminals (draws 60 mA at all times, so the 6 V supply stays net-sourcing: worst back-feed demand with load removed is (8−6)/100 = 20 mA into its arm, against 60 mA bleeder draw — a 1-quadrant supply is never asked to sink current).
**Theory link.** Chapter 2, Sections 2.2 to 2.4.
**Procedure.** Remove the load. Measure open-circuit voltage (`V_th`).
Connect a variable load. Trim it until terminal voltage falls to `V_th/2`: at that half-voltage point `R_th = R_L`. Record two further (V, I) load points and cross-check by slope, `R_th = −ΔV/ΔI`. Reconnect varied loads and compare currents with the equivalent prediction. Never dead-short a live network to measure a short-circuit current.
| load R (ohm) | measured I (A) | predicted I from equivalent (A) |
|---|---|---|
| 33 |  |  |
| 67 |  |  |
| 100 |  |  |
| 220 |  |  |
**Calculations.** Percent error per load. Discuss source-resistance effects.
**Precautions.** Never short the terminals — fault currents damage supplies and meters. The half-voltage and slope methods need no short at all. Verify the bleeder is wired before energising: without it, open-circuit measurement back-feeds about 20 mA into the 6 V supply (the L2 precaution).
**Viva.** When does deactivation fail to give `R_th`? (Dependent sources present.)


### Bench prediction — L4 predictions with Chapter 2 numbers

L4 (Thevenin/Norton) bench networks mirror the Chapter 2 Norton worked example (Worked Example 2.6): predicted `Vth = 8.00 V`, `Rth = 66.7 Ω`, `IN = Vth/Rth = 0.120 A` at the L4 bench values, before wiring anything. Never measure `IN` with a dead short: use the L4 half-voltage method (a load equal to `Rth` pulls the terminal voltage to `Vth/2`) or the slope of the measured V–I bench line, whose intercept is `Vth` and whose slope magnitude is `Rth`.

Measured Vth within meter-class tolerance (Section 12.5.1 error language) validates both wiring and theory. Any direct current measurement still carries meter burden — loading literacy again (Example B.2) — which is why the half-voltage and slope methods above are preferred over a short-circuit reading. Deviation hunts follow the pre-lab preparation checklist: continuity first, component second, theory last. Record source internal resistance where the bench supply contributes it; Thevenin equivalents nest.

**Simulation & verification cross-check (SPICE / Python).** Thevenin: build the L4 network in ngspice (`V1...`, resistors), `.op` for `Vth`, and a `0.5·Vth` load point for the half-voltage `Rth` check; or SymPy: solve node voltages symbolically and read `Vth = Voc`, `Rth = Vth/Isc`. Bench, sim and Ch.2 theory must agree to meter class.
## B.5 Experiment L5 — RC charging transient

**Aim.** Observe capacitor charging and estimate the time constant.
**Apparatus.** DC supply, changeover (SPDT) switch, resistor, capacitor, DSO or data logger, stopwatch.
**Circuit.** Supply → changeover (SPDT) switch pole → R → C → ground; DSO across C. Pole to supply charges C through R (record rise); pole thrown to ground discharges C through R (record fall) — R must bridge C in both positions.

![Figure B.5: L5 schematic: RC charging/discharging via SPDT switch, DSO across C](../../06_BOOK_ASSETS/figures/lab05_l5_rc_transient.png)

**Parts (bench values).** Supply 10 V DC; R = 10 kΩ; C = 47 µF electrolytic (τ = 0.47 s class — time with stopwatch as cross-check); DSO 1 MΩ input ≫ R.
**Theory link.** Chapter 3, Section 3.1.
**Procedure.** Charge from zero. Record voltage at timed instants.
Plot `v_C` against `t`. Mark the 63.2 percent point.
| t (ms) | v_C (V) |
|---|---|
| 1 |  |
| 2 |  |
| 3 |  |
| 4 |  |
**Calculations.** Experimental `τ` from the 63.2 percent crossing. Compare with `RC`.
**Precautions.** Discharge the capacitor before rewiring. DSO ground clip to the 0 V rail only (Section B.0 warning): the clip is mains-earthed.
**Viva.** Why does current start maximum? What limits charging speed?


### Bench prediction — bench predictions for L5 and L6

L5 (RC transient) predicts τ before wiring: with the bench values `R = 10 kΩ`, `C = 47 µF`, `τ = 0.4700 s`. Students then verify the 63.2 percent crossing near 0.47 s and the 99.3 percent settling near 2.35 s. Prediction-then-measurement is the experiment; measurement alone is tourism. L6 (AC series power factor) predicts current from computed |Z| before energising. Lamp-wattmeter readings must separate active power from apparent power exactly as Chapter 4 drills.

Observation tables carry both predicted and measured columns. Discrepancy beyond the error budget (meter class, component tolerance — capacitors often ±20 percent) triggers a wiring audit, not data smoothing. Tolerance literacy: a 470 µF electrolytic may honestly measure 380–560 µF. Bench "errors" inside tolerance bands are component truths. Record ambient temperature for resistance experiments (Section 1.2.3 temperature law). Photograph settings; memory edits itself unkindly by viva time.

### Bench prediction — L5 half-life reading

With bench `τ = 0.4700 s`, the discharge half-life is `0.3258 s` (half-life spacing method; semilog version in Worked Example B.4). Students mark successive halving points (100→50→25→12.5 percent of initial) on the trace; equal spacing confirms exponential purity. Unequal spacing exposes amplifier slew limits or probe loading before any theory is blamed. Semilog straightness (Worked Example B.4) is the report-grade version of the same check.

### Bench prediction — semilog slope reading

**Worked Example B.4 — slope gives tau.**

**Problem:** Discharge trace plotted as ln(v) versus t is straight with measured slope `−2.1277 s^-1` (bench network R = 10 kΩ, C = 47 µF). Find τ from the semilog slope.

**Solution:**

1. Bench network τ = 0.47 s → slope `= −1/0.47 = −2.1277 s^-1`.

2. Students fit the straightedge, read Δ(ln v)/Δt from two distant points, invert for τ.

3. Endpoint-only readings (63.2 percent crossing) remain acceptable cross-checks.

4. Curvature in the semilog plot betrays non-exponential behaviour: amplifier saturation, probe loading, or a second time constant entering.

**Engineering check:** Report both extraction methods with their spread as uncertainty input. ✓

### Bench prediction — settling-time reporting

Quote settling as 5τ (99.33 percent) by default (Worked Example 3.3; Section 3.5.8). Precision contexts (12-bit settling) need ≈8τ; control-loop contexts quote 2 percent settling bands separately. State the percentage band with every settling claim. Bench stopwatch resolution limits early-τ reading; oscilloscope cursors extend it.

**Simulation & verification cross-check (SPICE / Python).** RC transient: ngspice `.tran` with the L5 values, or Python overlay `vC = V(1 − e^(−t/τ))` on the DSO capture; semilog slope of `(V − vC)` must give `−1/τ`.
## B.6 Experiment L6 — AC series circuit and power factor

**Aim.** Measure impedance and power factor of series RL and RC circuits.
**Apparatus.** AC supply (isolated, fused), resistor, coil/capacitor, voltmeters, ammeter, wattmeter.
**Circuit.** Isolated AC source → ammeter → series R–L (power-factor run) or R–C; voltmeters across the series pair and across the reactive element; wattmeter across the whole pair.

![Figure B.6: L6 schematic: AC series circuit, voltmeters and wattmeter connections](../../06_BOOK_ASSETS/figures/lab06_l6_ac_series_pf.png)

**Parts (bench values).** Isolation transformer 230/110 V fused; R = 47 Ω/5 W; choke L ≈ 0.3 H (XL ≈ 94 Ω at 50 Hz) or C = 10 µF/450 V; variac 0–110 V on the secondary, run at ≤30 V (RL run: I = 0.2849 A, resistor dissipation 3.81 W; RC run: I = 0.0932 A, resistor dissipation 0.409 W); meters true-rms 0–1 A / 0–30 V.
**Theory link.** Chapter 4, Sections 4.4 to 4.5.
**Procedure.** Measure supply voltage, element voltages and current.
Compute `|Z|`, phase angle and pf (three-voltmeter check). Repeat with wattmeter direct power reading.
**Observations.** Tables: `V, V_R, V_X, I` and wattmeter reading — Predicted, Measured, % Error columns.
**Calculations.** `pf = P/(VI)`. Compare with `R/|Z|`.
**Precautions.** Isolated supply only. Mind capacitor stored charge.
**Viva.** Why do element voltages sum vectorially, not arithmetically?

## B.7 Experiment L7 — Series resonance

**Aim.** Locate resonance by current maximum and find `Q` and bandwidth.
**Apparatus.** Variable-frequency AC source, R, L, C, ammeter, voltmeters.
**Circuit.** Function generator → ammeter → series R-L-C loop; voltmeter across R (resonant voltage), across L alone for `V_L` and across C alone for `V_C` (magnification readings); sweep frequency through resonance.

![Figure B.7: L7 schematic: series RLC loop with VL magnification measurement](../../06_BOOK_ASSETS/figures/lab07_l7_series_resonance.png)

**Parts (bench values).** Generator 0.02–20 kHz sine (20 Hz–20 kHz); R = 10 Ω; L = 0.1 H; C = 25.33 µF film (f0 ≈ 100 Hz class, Q ≈ 6.3 — the Chapter 5 bench network; or the Worked Example B.5 bench set R = 47 Ω, L = 100 mH, C = 2.533 µF giving f0 = 316.2 Hz, Q = 4.23); ammeter 0–200 mA with drive limited to ≤2 V rms at resonance on the main set (`I = V/10 ≤ 0.2 A`; on the B.5 set `I = V/47`, so 0.2 A allows ≈9.4 V drive); for 10 V drive use a 0–1 A meter and expect ≈63 V across the coil on the main set (≈42 V on the B.5 set).
**Theory link.** Chapter 5, Section 5.3.
**Procedure.** Sweep frequency in steps. Record current and coil/capacitor voltages.
Plot current against frequency. Read peak (`f0`) and the half-power points (`I = Ipeak/√2 = 0.7071·Ipeak`) on either side.
**Observations.** Table: `f (Hz) | I (A) | V_L (V) | V_C (V)` (steps: 0.7f0, 0.85f0, 0.95f0, f0, 1.05f0, 1.15f0, 1.3f0).
**Calculations.** `Q0 = f0/BW`. Voltage magnification `V_L/V` at resonance.
**Precautions.** Limit resonant voltage rise. Watch component ratings.
**Viva.** Why can coil voltage exceed supply voltage safely here?


### Bench prediction — L7 resonance bench design

**Worked Example B.5 — predicting the bench peak.**

**Problem:** Series network for L7: `L = 100 mH`, `C = 2.533 µF`, `R = 47 Ω` (component values chosen for bench frequencies). Find the predicted resonant frequency f0.

**Solution:**

1. Resonant frequency: `f0 = 1/(2π√(LC)) = 316 Hz`.

```
Quality factor: Q0 = ω0L/R = (2π × 316 × 0.1)/47 = 4.2275
```

2. Bandwidth: `Δf = f0/Q = 74.80 Hz`.

3. Signal generator sweeps 100 Hz to 1 kHz; current peaks near 316 Hz at `V/R` (resistive).

4. Half-power points near 281.0 Hz and 355.8 Hz (74.8 Hz apart, geometrically centred: product `= f0^2`) confirm Q from the trace — the exact roots of Worked Example B.6, not the arithmetic-symmetric shortcut.

5. Component tolerance (±10 percent capacitors common) shifts f0 by ±5 percent — prediction bands, not points, are honest bench expectations.

**Engineering check:** Worked Examples B.5–B.6 carry these predicted landmarks for the report's prediction column. ✓

### Bench prediction — L7 half-power readings

**Worked Example B.6 — bandwidth from the trace.**

**Problem:** Bench network of Example B.5: f0 = 316 Hz, Q = 4.2275. Find the bandwidth Δf from the trace data.

**Solution:**

1. `Bandwidth: Δf = f0/Q = 316/4.2275 = 74.803 Hz`.

2. Half-power frequencies (exact roots, Chapter 5 Section 5.3.2 — geometric, not arithmetic, symmetry): `f1 = 281 Hz`; `f2 = 356 Hz` (product `= 316^2` ✓; the arithmetic shortcut would misplace `f1` by 2.2 Hz at this Q).

3. Procedure: peak current first (resonance), then sweep to 0.7071×peak on each side.

4. Generator frequency resolution (±1 Hz class) contributes ±2 Hz bandwidth uncertainty — under 3 percent here.

5. Component tolerance shifts (Worked Example B.5) move f1/f2 together; Q from measured Δf stays robust.

**Engineering check:** Report Q by both routes (f0/Δf and ω0L/R predicted) and reconcile within uncertainty. ✓

**Simulation & verification cross-check (SPICE / Python).** Resonance: `.ac` sweep 50–200 Hz on the L7 series loop; peak current and `f0 = 1/(2π√(LC))`, half-power points at `f0/Q0` spacing must match the bench sweep table.
## B.8 Experiment L8 — Transformer open- and short-circuit tests

**Aim.** Determine equivalent-circuit parameters and efficiency estimate.
**Apparatus.** Single-phase transformer, variac, voltmeters, ammeters, wattmeters.
**Circuit.** OC test: HV side open, variac raises LV to rated volts, wattmeter + ammeter + voltmeter on the energised (LV) side. SC test: LV shorted through ammeter, variac raised until rated current flows (start near 5% rated voltage).

![Figure B.8: L8 schematic: transformer open-circuit test (a) and short-circuit test (b)](../../06_BOOK_ASSETS/figures/lab08_l8_transformer_tests.png)

**Parts (bench values).** Transformer 1 kVA 230/110 V class; variac 0–260 V/5 A isolated; wattmeter 0–300 V/5 A; meters as listed. Warning: HV terminals barricaded during OC test.
**Theory link.** Chapter 8, Sections 8.3 to 8.6.
**Procedure.** OC test at rated voltage on the LV side: record `V0, I0, P0`.
SC test: short LV, raise HV until rated current flows: record `V_sc, I_sc, P_sc`.
**Observations.** Test tables with instrument ranges noted — Predicted, Measured, % Error columns.
**Calculations.** `R_c, X_m` from OC; `R_eq, X_eq` from SC; regulation and efficiency.
**Precautions.** SC voltage is small: keep hands clear, short link rated for full current.
**Viva.** Why test OC at rated voltage but SC at rated current?


**Simulation & verification cross-check (SPICE / Python).** Transformer OC/SC: ngspice coupled-inductor model (`K` coupling) or the Ch.8 T-equivalent in SymPy; `Rc`, `Xm` from OC and `Req`, `Xeq` from SC must reproduce both bench tests to a few percent.
## B.9 Experiment L9 — Three-phase power by two wattmeters

**Aim.** Measure balanced three-phase power and power factor.
**Apparatus.** Three-phase supply (isolated), balanced load, two wattmeters.
**Circuit.** Three-phase supply → two wattmeters (current coils in the R and B lines respectively, both pressure coils referenced to the common Y line) → balanced resistive/inductive load. Swap one pressure-coil connection to verify sign discipline.

![Figure B.9: L9 schematic: two-wattmeter connection on a three-phase load](../../06_BOOK_ASSETS/figures/lab09_l9_two_wattmeter.png)

**Parts (bench values).** Isolated 415 V three-phase via variac pair or transformer; lamp/resistive bank ≈1–3 kW per phase plus inductive ballast for pf ≈0.8 run; wattmeters 0–20 A/500 V.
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


### Bench prediction — L9 wattmeter prediction

Lamp loads at pf ≈ 1.0 split total power evenly between wattmeters (tanφ ≈ 0, Example 6.5 method). Adding an inductive load unbalances readings per the difference law. Prediction column: compute W1, W2 from measured total power and circuit pf before connecting meters. Reversed-lead events (negative reading) at pf below 0.5 are predicted phenomena, not wiring faults — record signed values with the reversal noted.

### Bench prediction — L9 prediction table

Prediction columns per the report discipline of Section B.0: lamp-only (pf ≈ 1: equal wattmeters), lamp-plus-inductor (difference law, Chapter 6 two-wattmeter example scaled to bench), reversed-lead checks. Signed readings logged with connection notes preserve viva defensibility. Component tolerances (lamp resistance varies with temperature) widen prediction bands — stated in the report, not hidden.
## B.10 Experiment L10 — DC shunt motor characteristics

**Aim.** Record speed and torque behaviour of a DC shunt motor.
**Apparatus.** DC motor coupled to prony-brake/generator load, supplies, tachometer, two spring balances (one per brake end).
**Circuit.** DC supply → starter rheostat → armature (field directly across supply for shunt connection); prony brake on shaft with spring balances read at each load step; record V, Ia, N and brake force.

![Figure B.10: L10 schematic: DC shunt motor with starter rheostat and prony brake](../../06_BOOK_ASSETS/figures/lab10_l10_dc_shunt_motor.png)

**Parts (bench values).** Shunt motor 220 V, ≈0.5–1 kW, 1500 rpm class, Ra ≈ 2 Ω; starter rheostat 100 Ω; prony brake drum radius 0.15 m with two spring balances 0–50 N, one per end; tachometer 0–3000 rpm. Torque is measured, not inferred: brake torque `T = (W1 − W2)·r` with `W1, W2` the spring-balance readings in newtons at brake radius `r` in metres (if the balance reads kilograms, `T = (m1 − m2)·g·r`). Weigh both hangings with the brake unloaded and loaded.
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


### Bench prediction — machine experiments care points

L10's DC machine runs demand field-circuit continuity checks before armature energisation (shunt field failure → overspeed, Section 9.7). Rotation direction is verified with a bump start before coupling loads. Loading steps follow starter discipline: current bounded, brush condition observed. Induction experiments (L11) add sequence verification before first run (Section 6.6.9): reversed rotation on coupled pumps damages seals.

Transformer tests (L8) respect open-circuit test voltages: rated voltage on the test winding only, never improvised higher. Instrument transformers in use during machine labs obey the never-open CT rule (Section 12.5.1 clinic). Every machine experiment ends with controlled shutdown: load off, field reset, supply isolated, shaft at rest confirmed.
## B.11 Experiment L11 — Induction motor slip and starting

**Aim.** Measure slip under load and observe starting methods.
**Apparatus.** Cage induction motor, brake load, tachometer, ammeter, star-delta starter.
**Circuit.** Supply → isolator → star-delta starter → motor stator; brake load on shaft; tachometer on shaft end; clamp meter (peak-hold/inrush mode) on one line for starting-current capture.

![Figure B.11: L11 schematic: induction motor supply chain with star-delta starter and clamp meter](../../06_BOOK_ASSETS/figures/lab11_l11_induction_motor.png)

**Parts (bench values).** Cage motor 1–3 kW, 400 V delta, 1440 rpm class; prony/generator brake; optical tachometer; true-rms clamp meter with inrush hold.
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


**Simulation & verification cross-check (SPICE / Python).** Slip: compute `s = (ns − nr)/ns` from the bench speeds and overlay `Pg` split `s: (1−s)` (Ch.10) on measured input power; torque `T = Pm/ωr` cross-checks the brake/torque reading if fitted.
## B.12 Experiment L12 — Energy-meter constant

**Aim.** Verify the meter constant and measure energy with a known load.
**Apparatus.** Induction energy meter, known resistive load, wattmeter, stopwatch.
**Circuit.** Supply → energy meter → calibrated resistive load (heaters); wattmeter in parallel at the load for independent power reading; disc revolutions counted over a timed window.

![Figure B.12: L12 schematic: energy meter and independent wattmeter on a resistive load](../../06_BOOK_ASSETS/figures/lab12_l12_energy_meter.png)

**Parts (bench values).** Single-phase induction meter, constant 1200 rev/kWh class (read nameplate); heater load 1–2 kW at 230 V; stopwatch ±0.1 s; wattmeter cross-check.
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
**Circuit.** Three bench sub-circuits on one board: (a) bridge rectifier 12 V AC → 1N4007 bridge → 220 Ω resistive load (470 µF reservoir switched out for the average run, reconnected afterwards); (b) CE stage 12 V divider-biased with bypassed emitter; (c) op-amp inverting stage ±12 V with RF/Rin = 10.

![Figure B.13: L13 schematic: bridge rectifier (a), CE amplifier (b), inverting op-amp (c)](../../06_BOOK_ASSETS/figures/lab13_l13_bridge_devices.png)

**Parts (bench values).** Transformer 230/12 V; bridge 1N4007 ×4, load 220 Ω + 470 µF reservoir (switched out for run (a)'s average reading); BC547-class BJT, divider 47 kΩ/10 kΩ, RE 1 kΩ, RC 2.2 kΩ; TL071-class op-amp (LM358 acceptable; 741 only if no alternative is stocked), Rin 10 kΩ, RF 100 kΩ.
**Theory link.** Appendix A, Sections A.1 to A.3.
**Procedure.** (a) Rectifier with resistive load only (capacitor disconnected): record average output. Then reconnect the capacitor and record the peak-held output.
(b) CE stage: set bias, measure input/output sine amplitudes. (c) Inverting op-amp: vary `R_f`, record gain.
**Observations.** Waveform sketches/tables per sub-experiment — Predicted, Measured, % Error columns for each measured quantity.
**Calculations.** Bridge (full-wave) resistive average vs `2V_m/π`; `V_m/π` is the half-wave figure, for comparison only. Gains vs formulas.
**Precautions.** Observe diode polarity and op-amp supply rails. Limit input amplitude.
**Viva.** Why does measured CE gain fall below `-g_m R_C` at large signals? (Clipping/saturation.)


**Simulation & verification cross-check (SPICE / Python).** Rectifier/CE/op-amp: ngspice `.tran` (rectifier + filter ripple), `.op` + `.tf` (CE gain), and ideal-op-amp algebra (gain `−Rf/Rin`) three-way agreement before trusting any one of them; note where the 747-class saturation/waveform clipping actually appears.
## B.14 Experiment L14 — Range extension and meter loading

**Aim.** Extend a movement's range and quantify loading error.
**Apparatus.** PMMC movement, shunt stock, multiplier resistors, supplies, reference meters.
**Circuit.** Movement (50 Ω, 1 mA class) with interchangeable parallel shunts for current ranges and series multipliers for voltage ranges; reference meter in series for calibration runs.

![Figure B.14: L14 schematic: ammeter shunt (a) and voltmeter multiplier (b)](../../06_BOOK_ASSETS/figures/lab14_l14_range_extension.png)

**Parts (bench values).** PMMC 1 mA/50 Ω (voltmeter sensitivity 1000 Ω/V); manganin shunts 0.005 Ω–5 Ω decade set; multiplier stock 1 kΩ–230 kΩ; reference DMM class 0.5.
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


### Bench prediction — meter loading demonstrated

**Worked Example B.7 — the voltmeter that lies.**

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
## B.15 Experiment L15 — Instruments familiarisation and component testing

**Aim.** Identify and correctly use laboratory instruments; test R, L and C samples.
**Apparatus.** Digital multimeter, function generator, DSO, regulated DC supply, decade box samples.
**Circuit.** DMM and DSO measure the same nodes in turn (loading comparison): decade-box resistor chain DC 0–10 V, then function-generator sine 1 kHz–1 MHz into decade loads.

![Figure B.15: L15 schematic: DMM/DSO loading comparison on decade chain and sine source](../../06_BOOK_ASSETS/figures/lab15_l15_familiarisation.png)

**Parts (bench values).** DMM (10 MΩ input class); DSO 1 MΩ∥15 pF, ×1 and ×10 probes; decade box 1 Ω–1 MΩ; generator 2 MHz class.
**Theory link.** Chapter 12, Sections 12.1 to 12.2.
**Procedure.** (a) Multimeter: measure DC/AC volts, current, resistance; continuity and diode modes.
(b) Function generator: set frequency/amplitude; verify on DSO. (c) DSO: measure peak voltage, period, frequency (`f = 1/T`). (d) Test unknown R (colour/resistance mode), L (inductance mode), C (capacitance mode).
**Observations.** Tables per instrument with range and reading — Predicted, Measured, % Error columns where a reference value exists.
**Calculations.** Percent deviation of measured R, L, C from marked values.
**Precautions.** Never connect ohmmeter to a live circuit. DSO earth lead to mains earth only with isolation understood.
**Viva.** Why must resistance be measured with power off? What does DSO time/division knob set?

## B.16 Experiment L16 — Domestic wiring, boards, switching and earthing

**Aim.** Wire a domestic lighting circuit safely on a training board.
**Apparatus.** Training board with service-main terminals (isolated supply), energy meter, distribution board with MCBs/fuse, lamps, two-way and three-way switches, earth electrode/pit model, earth tester.
**Circuit.** Isolated service-main → energy meter → distribution board (main switch, MCBs per circuit) → lighting circuits with two-way (staircase) and three-way switching; earth electrode model with tester leads to board earth bar. No live mains work — all switching observed dead or on the isolated training supply.

![Figure B.16: L16 schematic: dead domestic board with meter, main switch and MCB circuits](../../06_BOOK_ASSETS/figures/lab16_l16_domestic_wiring.png)

**Parts (bench values).** Training board with 230 V isolated incomer; MCBs 6 A/16 A Type B; earth pit model with adjustable electrode resistance 0.5–100 Ω; two-way switches ×2, intermediate (crossover) switch ×1 for the three-point staircase sub-circuit.
**Theory link.** Chapter 12, Section 12.4.
**Procedure.** Identify service mains, meter board and distribution board connections.
Wire one-way switching. Rewire for two-way control of one lamp from two points. Extend to three-way (staircase) control. Fit fuse/MCB per circuit; verify ratings. Measure earth resistance of the electrode. Test RCCB (if fitted) with test button.
**Observations.** Wiring diagram, device ratings table, earth resistance reading.
**Calculations.** Load current per circuit vs protective rating. Touch-voltage estimate from measured earth resistance (Chapter 12, Worked Example 12.7 method).
**Precautions.** Board supply isolated and fused. No live rewiring. Earth lead continuity checked before energising.
**Viva.** Where does the fuse belong: phase or neutral? Why? What does an RCCB compare?

## B.17 Experiment L17 — Transformer polarity and ratio tests

**Aim.** Determine polarity marks, turns ratio and voltage ratio of a single-phase transformer.
**Apparatus.** Single-phase transformer, variac (isolated), voltmeters, DC battery with centre-zero galvanometer or AC polarity kit.
**Circuit.** Ratio: variac raises primary to a measured voltage, secondary open-circuit volts recorded. Polarity: battery pulse (or AC kick) on primary, centre-zero galvanometer on secondary — kick direction gives dot correspondence.

![Figure B.17: L17 schematic: transformer ratio test (a) and polarity pulse test (b)](../../06_BOOK_ASSETS/figures/lab17_l17_polarity_ratio.png)

**Parts (bench values).** Transformer 1 kVA 230/110 V class; variac isolated; DC supply 6 V pulse with push-switch; centre-zero galvanometer 0–50 µA class or LED polarity kit.
**Theory link.** Chapter 8, Sections 8.1 to 8.2 and Section 8.7.4 (polarity marks).
**Procedure.** Ratio: energise primary at reduced voltage; measure both voltages; `a = V1/V2`.
Polarity (AC method): join one primary terminal to one secondary terminal; apply small AC; compare voltage across the unjoined pair sum/difference to identify dotted terminals.
**Observations.** Tables: applied voltage, both winding voltages, joined-pair voltages.
**Calculations.** `a` from voltages. Polarity conclusion with terminal sketch.
**Precautions.** Reduced voltage only. Treat both windings as live. Discharge after tests.
**Viva.** Why do parallel-operation transformers need known polarity? What does the dot mean?

## B.18 Error analysis, uncertainty propagation and graph discipline

### writing the laboratory report

A report is assessed in fixed order: aim, apparatus, theory in two lines, circuit, procedure, observations table (raw readings, no erasures), calculations, graph, result, sources of error, precautions. Results must state numbers with units. "Thevenin voltage measured 4.79 V against 4.80 V predicted" is a result. "Experiment verified" is not.

Tabulate before calculating; calculate before graphing. Calibration records (meter class, range) belong in the apparatus list. Photograph bench wiring before energising; the photograph defends the procedure later. Sign-off viva questions sample any line of the report. Own every number. Worked examples in this appendix provide the predicted values for bench comparison.

### error analysis at the bench

**Worked Example B.8 — percentage error.**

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

### graph conventions

Label both axes with quantity and unit, every time. Choose scales starting at zero unless the range forbids it. Plot points as small circles; never hide raw points behind the fitted line. Straight-line fits pass by eye through the cloud centroid. Slope and intercept get physical units and meanings stated in text.

Resonance curves (L7) plot current against frequency, peak marked. Charge curves (L5) fit exponential shape; linearise via logarithms when required. Saturation curves (transformer magnetisation, L8) show the knee honestly; do not force straight lines. Graph title states experiment identity for filing. Poorly labelled graphs are the commonest report defect in laboratory work.

### pre-lab preparation checklist

1. Write the aim in one sentence.
2. Predict values from the chapter theory and worked examples before touching components.
3. List apparatus with ranges and ratings.
4. Sketch the circuit with component values pre-filled.
5. Note hazards specific to this experiment (rotating shaft, inductive kick, 230 V rails).
6. Prepare blank observation tables with units in headers.
Predictions turn bench surprises into learning instead of confusion. When measured and predicted disagree beyond error budget, stop and diagnose. Most bench faults are wiring faults. Trace continuity before substituting parts. Component failure is rarer than connection failure by an order of magnitude.

### uncertainty statements

Report results as value ± uncertainty with the basis named: meter class, tolerance stack, repeat scatter. Example phrasing: "4.79 V ± 0.10 V (class-1 meter, 10 V range, full-scale basis)". Full-scale accuracy basis (Section 12.5.1 error language) converts class percent into absolute volts at the range in use, not at the reading.

Repeat readings scatter; their standard deviation estimates random uncertainty. Systematic terms dominate student benches usually. Significant figures follow from the uncertainty digit: round the value to match. Viva questions probe whether stated uncertainties are decorous or decorative. Honest uncertainty is a professional signature, not an admission of weakness.

### repeat readings and mean

**Worked Example B.9 — five readings of one voltage.**

**Problem:** Bench readings: 4.78, 4.80, 4.79, 4.81, 4.79 V. Find the mean and standard deviation of the five readings.

**Solution:**

1. `Mean: (4.78 + 4.80 + 4.79 + 4.81 + 4.79)/5 = 23.97/5 = 4.794 V`.

2. Scatter (range) is 0.03 V; standard deviation ≈ 0.0114 V class.

3. Report: `4.794 V` with scatter noted, rounded to the uncertainty digit as `4.79 ± 0.02 V` style (uncertainty statements).

4. Averaging suppresses random scatter as `1/√N`; it does nothing for systematic class error (Worked Example B.8 percentage-error method; Section 12.5.1 error language).

5. Distinguish the two error families in every report's error section. State the distinction explicitly in every report.

**Engineering check:** Outliers beyond three scatter-widths invite remeasurement, not silent deletion. ✓

### report prediction columns

Observation tables in Appendix B carry predicted and measured columns side by side wherever predictions are made (Section B.0 report discipline). Discrepancy analysis names the dominant error family: loading (Example B.2), tolerance, class accuracy, or wiring. Rewiring between prediction and measurement invalidates the comparison; photograph final wiring (Extended study: writing the laboratory report) before energising. Viva defence rehearses from the two columns: theory predicted, bench confirmed within named uncertainty.

### Uncertainty propagation (root-sum-square)

When a result combines measured quantities, uncertainties combine too. For `y = f(x1, x2,...)`, the standard (root-sum-square) propagation is

```
δy = √[ Σ (∂y/∂x_i · δx_i)² ]
```

Two fractional rules cover most bench formulae (independent errors):

- **Quotient/product** (`R = V/I`, `P = VI`): `(δy/y)^2 = (δx1/x1)^2 + (δx2/x2)^2` — relative uncertainties add in quadrature.
- **Power** (`P = I^2R`): the exponent multiplies the relative uncertainty: `δP/P = √[(2·δI/I)^2 + (δR/R)^2]`.

**Worked bench example.** `V = 5.00 ± 0.05 V` (1.00%), `I = 0.100 ± 0.002 A` (2.00%). `R = V/I = 50.0 Ω`; `δR/R = √(1.00^2 + 2.00^2)% = 2.24%`; `δR = 1.12 Ω`. Report `R = 50.0 ± 1.1 Ω` — and note the current meter, not the voltmeter, dominates the uncertainty budget. **Common trap:** adding uncertainties linearly (1% + 2% = 3%) overstates independent errors; and quoting `R = 50 Ω` from 3-figure meters invents precision the bench never had.


## B.19 Viva bank (rapid revision)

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

### Viva strategy — viva strategy

Expect: principle in one line, formula meaning, why this instrument, what changes if a component changes, safety rule for this bench. Answer with a number whenever one exists. "The time constant doubles" beats "it changes". Connect each experiment backward: L4 uses Chapter 2; L7 uses Chapter 5; L11 uses Chapter 10.

Section B.18 rapid bank drills the recurring ten questions. Admit uncertainty precisely ("unmeasured; would use...") rather than bluffing. Method narration — how you would measure an unknown quantity — is part of the report. Keep the report open; referencing your own table is professional, not weak.

### Viva strategy — viva opening moves

Expect the first question on aim-in-one-sentence (Section B.0 report discipline). Rehearse it. Second: "what happens if R doubles?" — answer with the formula consequence, then the bench consequence. Third: safety rule specific to this bench (Section B.0). Rotating, high-voltage and inductive-kick benches each own one. Close every answer with a number or a stated uncertainty. Numbers end arguments; adjectives do not.

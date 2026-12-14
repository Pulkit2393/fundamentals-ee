# Appendix A — Combined BEEE Bridge: Semiconductors, Analog and Digital Electronics

`[Combined BEEE Bridge]` — for combined Basic Electrical and Electronics syllabi (the electronics units of a combined BEEE syllabus). Standalone-BEE readers may skip this appendix without losing coherence.

### Why This Bridge Matters

Passive circuits and machines explain how power flows, but they cannot decide, amplify cleanly, or switch without heat and wear. Semiconductor switches and operational amplifiers supply exactly those missing functions: controlled gain, logic, and near-ideal interfaces between the power and signal worlds. Pairing the two halves turns textbook networks into working controllers, converters, and instruments, which is why combined BEEE syllabi teach them together.

## A.0 Why a bridge appendix

Combined BEEE courses teach three electrical units first, then diode and transistor units. State BEEE syllabi follow the same pattern. This appendix teaches the electronics half to the same self-contained standard. Physics first, equations second, one worked number per idea.

## A.1 Semiconductor diode `[Combined BEEE Bridge]`

### A.1.1 Junction physics in one paragraph

P-type material carries holes as majority carriers. N-type carries electrons. Joining them forms a depletion layer with a built-in barrier. Forward bias (P positive) narrows the barrier and current flows readily. Reverse bias widens the barrier and blocks current (leakage aside). Silicon forward drop at working currents is about 0.7 V. Quantitatively the junction obeys the Shockley equation `I = IS(e^(V/VT) − 1)`, with `IS` the saturation current and thermal voltage `VT = kT/q ≈ 25 mV` at room temperature (`25.85 mV` at 300 K exactly; this book uses 25 mV throughout).

Differentiating at the bias point gives the small-signal diode resistance `rd = VT/I`, and the transistor transconductance used everywhere below follows the same law: since `IC = IS·e^(VBE/VT)`, `gm = dIC/dVBE = IC/VT`, so `1/gm = VT/IC`; the emitter resistance used below is `re' = VT/IE = α/gm` with `α = IC/IE` — derived from the exponential, not quoted (`re' = 1/gm` only under `IC ≈ IE`).

**Worked Example A.1 — diode current.**

**Problem:** 12 V source, 560 Ω resistor, silicon diode in series. Find the diode current.

**Solution:**

1. `I = (12 - 0.7)/560 = 0.0201786 A = 20.1786 mA`.

2. Ideal-diode approximation (0 V drop) would give 21.4286 mA.

**Engineering check:** The 0.7 V correction matters at low voltages. ✓

![Figure A.1: Diode current-voltage characteristic](../../06_BOOK_ASSETS/figures/fig16_diode_iv.png)


### A.1.2 LED and seven-segment display

Light-emitting diodes emit when forward current recombines carriers. Red LEDs drop about 2 V. Series resistance sets current. Seven-segment displays arrange eight LEDs as digit segments. Common-cathode and common-anode pinouts differ. Current-limiting resistors are mandatory per segment group.

**Worked Example A.2 — LED resistor.**

**Problem:** 5 V supply, LED drop 2.0 V, target current 20 mA. Find the series resistor value and check its dissipation rating.

**Solution:**

1. `R = (5 - 2.0)/0.02 = 150 Ω`.

**Engineering check:** Resistor dissipation: `I^2R = 0.020^2 × 150 = 0.06 W`. A quarter-watt part is ample. ✓

### A.1.3 Rectifiers

Half-wave rectification keeps one polarity half-cycle. Average output over a cycle is `V_m/π`. Full-wave keeps both half-cycles. Average is `2V_m/π`.

**Worked Example A.3 — rectifier averages.**

**Problem:** Secondary peak 100 V. Find the half-wave and full-wave DC average voltages.

**Solution:**

1. Half-wave: `V_dc = 100/π = 31.831 V`.

2. Full-wave: `V_dc = 200/π = 63.662 V`.

**Engineering check:** Diode drops (2 × 0.7 V full-wave) reduce real values slightly. ✓

![Figure A.2: Bridge rectifier and full-wave output](../../06_BOOK_ASSETS/figures/fig27_bridge_rectifier.png)


**Worked Example A.4 — diode load line (graphical solution).**

**Problem:** A silicon diode in series with 1 kΩ across a 5 V source. Find the operating (Q) point graphically from the load line and the diode curve point VD = 0.70 V.

**Solution:**

1. KVL constraint (the load line): `VD + I·1000 = 5`, i.e. `I = (5 − VD)/1000`.

2. Load-line intercepts: `VD = 0` gives `I = 5 mA` (y-intercept); `I = 0` gives `VD = 5 V` (x-intercept). Every operating point must lie on this line.

3. Intersect with the diode characteristic at the silicon knee `VD = 0.70 V`: `I = (5 − 0.70)/1000 = 4.3 mA`. Q-point: `(0.70 V, 4.3 mA)`.

**Engineering check:** KVL audit: `0.70 + 4.3 mA × 1 kΩ = 0.70 + 4.30 = 5.00 V`. ✓

### A.1.4 Diode clipper and clamper awareness

A biased clipper passes the input unchanged while its diode is reverse-biased and clamps the output near the reference level once the diode conducts. With reference rails at `+5 V` and `−5 V` (two diodes, one per polarity), the output follows the input for `−5 V ≤ vin ≤ +5 V` and is clipped at the rails outside that interval (ideal-diode picture; real diodes soften each knee by one diode drop).

A clamper instead shifts the whole waveform so a peak aligns with a reference, adding a DC level rather than cutting peaks. Bench check: agree the transfer corners with the rails before blaming wiring.

### A.1.5 Zener shunt regulator

A zener diode in reverse breakdown holds its terminals near `Vz` while the series resistor drops the excess input voltage. The series current splits between the zener and the load: `Is = (Vs − Vz)/Rs`, `Iz = Is − IL`.

Regulation holds while `Iz ≥ Iz,min`; the heaviest permissible load is `RL,min = Vz/IL,max` with `IL,max = Is − Iz,min`. Design audits are the two power checks: `Rs` dissipates `(Vs − Vz)·Is` continuously, and the zener dissipates `Vz·Iz` worst-case at light load. Line regulation (output against `Vs`) is idealised by the breakdown plateau; load regulation is the `Iz` headroom above.
## A.2 Bipolar junction transistor `[Combined BEEE Bridge]`

### A.2.1 Structure and biasing

An NPN transistor stacks N-P-N regions. Emitter injects carriers. Base controls flow. Collector collects. Forward-active bias: emitter-base forward, collector-base reverse. Small base current `I_B` controls large collector current `I_C`. Current gain is `β = I_C/I_B` (typically 50 to 300). Total emitter current: `I_E = I_C + I_B`.

**Worked Example A.5 — current gain.**

**Problem:** `β = 100`, `I_B = 20 µA`. Find the collector current IC (and emitter current IE).

**Solution:**

1. `I_C = 100 × 20 µA = 2 mA`.

2. `I_E = 2.02 mA`.

**Engineering check:** Emitter current must exceed collector current by exactly the base current: 2.02 mA = 2 mA + 20 µA, and β = 100 is recovered as 2 mA/20 µA ✓.

### A.2.2 Transistor as amplifier and as switch

As amplifier (CE configuration), small base variations modulate collector current. Voltage gain is approximately `-g_m R_C` with `g_m = I_C/V_T`, `V_T ≈ 25 mV`. As switch, the transistor drives between cutoff (off) and saturation (on). That switching view is exactly how digital inputs are driven.

**Worked Example A.6 — CE voltage gain.**

**Problem:** Bias current `I_C = 1 mA`, collector resistor `R_C = 2200 Ω`, emitter fully bypassed. Find the transconductance gm and the voltage gain.

**Solution:**

1. `g_m = 0.001/0.025 = 0.04 S = 40 mS`.

2. Collector resistor `R_C = 2200 Ω`.

```
Gain: A_v = -40×10^-3 × 2200 = -88
```

3. Minus sign means output is inverted relative to input.

**Engineering check:** At `I_C = 2 mA`, `g_m` doubles to 80 mS and gain with 1 kΩ load becomes -80. ✓

![Figure A.4: BJT common-emitter circuit](../../06_BOOK_ASSETS/figures/fig17_bjt_ce_circuit.png)


## A.3 Operational amplifiers `[Combined BEEE Bridge]`

An op-amp is a high-gain differential amplifier block. With negative feedback, gain is set by external resistors. Inverting amplifier gain:

```
A_v = -R_f / R_in
```

Non-inverting gain is `1 + R_f/R_1`. Ideal rules: inputs draw no current; driven inputs hold equal voltage (virtual earth at inverting input).

**Worked Example A.7 — inverting gain.**

**Problem:** `R_f = 100 kΩ`, `R_in = 10 kΩ`. Find the voltage gain.

**Solution:**

1. Gain: `-100/10 = -10`.

2. Input 0.5 V gives output `-5 V`.

3. Saturation at supply rails limits real output.

**Engineering check:** Check supplies before trusting gain arithmetic. ✓

![Figure A.3: Op-amp inverting and non-inverting configurations](../../06_BOOK_ASSETS/figures/fig18_opamp_inverting.png)


### A.3.1 Integrator and differentiator

The ideal op-amp integrator (input resistor `R`, feedback capacitor `C`) has gain `−1/(jωRC)`: its magnitude rolls off at −20 dB/decade at every frequency, crossing unity gain at `fc = 1/(2πRC)`. The practical lossy integrator shunts `C` with a feedback resistor `Rf`, giving a finite low-frequency plateau gain `−Rf/R` below the pole `fp = 1/(2πRfC)`; it integrates only above `fp`, which is where drift and saturation are tamed.

The ideal differentiator swaps `R` and `C` (gain `−jωRC`, output `vo = −RC·dvin/dt`); a small series input resistor caps its high-frequency gain at `−Rf/Rin` in practice, because otherwise gain-bandwidth, noise gain and stray input capacitance dominate long before the ideal +20 dB/decade rise survives. As frequency grows without bound the ideal integrator gain tends to zero like `1/f`; real circuits stop falling when GBW and feedthrough take over.

## A.4 Digital electronics foundations `[Combined BEEE Bridge]`

### A.4.1 Binary numbers and codes

Digital signals take two values: 0 and 1. Binary weights are powers of two: 8, 4, 2, 1 for four bits. `1011_2 = 8 + 0 + 2 + 1 = 11_10`.

### A.4.2 Logic gates

AND outputs 1 only when all inputs are 1. OR outputs 1 when any input is 1. NOT inverts its input. NAND, NOR and XOR combine these primitives. Truth tables define each gate completely. CMOS gates draw near-zero static power. Logic families interface rules (voltages, fan-out) belong to electronics courses. BEE bridge scope stops at truth tables, number systems and gate identities.

### A.4.3 MOSFET switch and CMOS inverter `[Combined BEEE Bridge]`

The enhancement MOSFET is a voltage-controlled switch: gate insulated from the channel, so steady gate current is (ideally) zero and drain current is set by gate voltage above threshold. As a switch it drops millivolts when on and blocks the supply when off, dissipating appreciable power only during transitions. Pair a P-channel device (source to +VDD) with an N-channel device (source to ground), gates tied as one input, drains tied as output: the CMOS inverter. Input high turns the N-device on and the P-device off, pulling output low; input low reverses both.

Between transitions one device is always off, so static power is leakage-scale — the reason CMOS dominates digital integration. Truth table: Vin 0 → Vout 1; Vin 1 → Vout 0 (logic levels, not volts, in the digital abstraction). Quantitative device equations (the bridge's one MOSFET model): with `k = μCox(W/L)` and threshold `Vth`, triode: `ID = k[(VGS − Vth)VDS − VDS^2/2]` (`VDS < VGS − Vth`); saturation: `ID = (k/2)(VGS − Vth)^2(1 + λVDS)` (`VDS ≥ VGS − Vth`, `λ` the channel-length modulation). On-resistance in deep triode is `≈ 1/[k(VGS − Vth)]` — the "millivolts when on" of the switch picture, with its controlling variables named.

## A.5 Deep dives


### A.5.1 Divider bias worked

**Worked Example A.8 — divider bias point.**

**Problem:** 12 V supply. Divider: R1 = 47 kohm (to +12 V), R2 = 10 kohm (to ground). Emitter resistor RE = 1 kohm to ground, β = 100, VBE = 0.7 V. Find the loaded bias point VB, IB and IC.

**Solution:**

1. Unloaded divider (Thevenin source for the base loop): `VB,th = 12 × 10/57 = 2.1053 V` behind `Rth = 47∥10 = 8.2456 kΩ`.
2. Loaded base current (β stated): `IB = (VB,th − VBE)/(Rth + (β+1)·RE) = (2.1053 − 0.7)/(8245.6 + 101000) = 1.4053/109.246 kΩ = 12.8633 µA`.
3. Collector and emitter currents: `IC = β·IB = 1.2863 mA`; `IE = (β+1)·IB = 1.2992 mA`. Actual base voltage: `VB = VBE + IE·RE = 0.7 + 1.2992 = 1.9992 V` — a 5 percent droop from the unloaded 2.1053 V, quantified rather than assumed away.
4. Stiff-divider check: divider standing current `12/57000 = 210.5 µA` is about sixteen times `IB`, which is why the droop stays near 5 percent instead of collapsing the bias point.
**Engineering check:** That stiffness rule is the design lesson. ✓

### A.5.2 Common errors clinic

- **Op-amp open-loop thinking.** Negative feedback is the operating mode.
- **Logic level mixing.** TTL, CMOS and 5 V assumptions differ. Check datasheets.
- **BJT region confusion.** Saturation vs active regions flip gain assumptions.
- **Diode idealisation beyond scope.** 0.7 V is an approximation, not a law.

### A.5.3 Gain-bandwidth intuition

Op-amp gain-bandwidth product stays roughly constant for internally compensated amplifiers, but an inverting stage's bandwidth scales with its noise gain `1 + |Av|`, not with `|Av|` itself: gain −10 has noise gain 11 and gain −50 has noise gain 51, so the −10 stage carries `51/11 ≈ 4.64` times the bandwidth — close to five, and the difference is exactly why noise gain, not signal gain, is the design variable.

Emitter degeneration trades gain for the same conservation (Example A.17 arithmetic). Bridge scope: state the trade in one sentence. Device courses derive it from pole locations.












### A.5.4 Differential amplifier idea

Two-input differential stage outputs proportional to `V+ − V−` with common-mode rejection of shared interference. Instrumentation amplifiers chain three op-amps for high input impedance plus single-resistor gain setting. Sensor bridges (Section A.5.19 chains) terminate here: microvolt differentials become volt-level logic-ready signals. Common-mode rejection ratio (CMRR) grades interference immunity in decibels on datasheets. Bridge scope: configuration recognition and the subtraction formula.


### A.5.5 Rail headroom bookkeeping

Every op-amp example output must fit inside rails minus headroom (typically 1–2 V for non-rail-to-rail devices). Summer Example A.19: −2.0000 V output on ±12 V rails leaves 10 V headroom — comfortable. The PA.7 case demanding −12.0 V violates headroom on ±12 V rails. Rail-to-rail output stages shrink headroom to millivolts at doubled cost class. Datasheet literacy decides.


### A.5.6 Transistor ratings landscape

Collector stands off supply plus inductive kick transients; VCEO/VCE ratings in datasheets bound safe operation. Base-emitter junctions tolerate only volts; reverse protection diodes guard careless drive circuits. Thermal resistance (junction-to-case-to-ambient chain) converts dissipation into temperature rise exactly like Chapter 1 conduction arithmetic. Safe-operating-area curves bound simultaneous voltage-current excursions, especially in linear service. Bridge scope: vocabulary and the thermal-chain analogy.


### A.5.7 Comparator versus amplifier

Open-loop op-amp saturates rail-to-rail by input sign: a comparator, not an amplifier. Schmitt triggers add hysteresis so noise cannot chatter the output near threshold crossings. ADC inputs (digitisation beyond bridge scope) depend on such disciplined thresholds. Negative feedback (all Section A.3 configurations) is what converts the same silicon into linear service.


### A.5.8 Temperature sensitivity and diode drift

Diode and BJT voltages drift with temperature. Silicon pn forward voltage falls roughly 2 mV per °C rise. Leakage current doubles roughly every 10 °C. Compensation diodes and emitter degeneration fight that drift. Bridge scope flags the effect; device courses quantify it.

A 25°C rise shifts a silicon diode drop by roughly −50 mV. Bias networks with emitter degeneration absorb analogous BJT VBE drift by holding IE steadier than VBE. Diode-connected transistor temperature sensors exploit the drift law deliberately (PTAT cores in IC sensors). Bridge scope: sign, magnitude order, one compensation idea.



### A.5.9 How to use this appendix

Students from combined BEEE syllabi will recognise Sections A.2-A.4 immediately. Pure-BEE students should read for orientation only. Assessment scope still follows their own university tag. Nothing in this appendix replaces dedicated electronics courses.


### A.5.10 Concept check

**Q1.** Diode forward drop (Si)? **Answer:** About 0.7 V.
**Q2.** Ideal op-amp input current? **Answer:** Zero.
**Q3.** NOT gate output for input 1? **Answer:** 0.
**Q4.** Emitter resistor purpose? **Answer:** Bias stability (degeneration).

### A.5.11 Rectifier arithmetic `[Combined BEEE Bridge]`

**Worked Example A.9 — half-wave versus bridge.**

**Problem:** Supply 230 V rms. Find the peak voltage and the DC average for half-wave and bridge rectification.

**Solution:**

1. Peak: `Vm = 230√2 = 325.2691 V`.

2. Half-wave (one diode): average output `Vdc = Vm/π = 103.5364 V`.

3. RMS of half-wave output: `Vm/2 = 162.6346 V`.

4. Ripple factor: `√(162.6346^2 − 103.5364^2)/103.5364 = 1.2114` (121.14 percent).

5. Bridge full-wave: `Vdc = 2Vm/π = 207.0728 V`.

6. RMS output: `Vm/√2 = 230 V` (source RMS preserved, diode drops ignored).

7. Ripple factor falls to 0.4834.

8. Capacitor-input filters raise DC toward peak while narrowing conduction angle.

9. Diode peak inverse voltage: half-wave ≈ Vm; bridge ≈ Vm per diode pair path.

10. Transformer utilisation favours bridge for the same DC output.

11. Real builds subtract two diode drops (≈1.4 V) in bridge legs.

**Engineering check:** Appendix B L13 measures these waveforms on the bench. ✓

### A.5.12 CE amplifier gain worked `[Combined BEEE Bridge]`

**Worked Example A.10 — small-signal gain.**

**Problem:** Emitter current IE = 0.5 mA. Thermal voltage 25 mV, β = 120. Find re', the voltage gain with RC = 4.7 kΩ (emitter fully bypassed), and Rin(base).

**Solution:**

1. Emitter resistance: `re' = 25/IE = 25/0.5 = 50 Ω` (with IE in mA).

2. Collector resistor RC = 4.7 kΩ, emitter fully bypassed (RE<sub>ac</sub> = 0).

```
Voltage gain: Av = −RC/re' = −4700/50 = −94
```

3. Negative sign: collector swings opposite the base.

4. Input resistance at base (bypassed): `Rin(base) = β·re' = 120 × 50 = 6000 Ω` (6 kΩ).

5. Bias stability (Section A.5.1) guarantees IE stays near design despite β spread.

6. Emitter bypass capacitors remove RE from AC gain while keeping DC stability.

7. That split (DC bias vs AC gain paths) is the core design trick.

**Engineering check:** Saturation clipping caps undistorted swing at the quiescent point. ✓

### A.5.13 Op-amp worked gains `[Combined BEEE Bridge]`

**Worked Example A.11 — inverting configuration.**

**Problem:** Input resistor 4.7 kΩ, feedback resistor 47 kΩ. Find the voltage gain.

**Solution:**

1. `Gain: Av = −RF/Rin = −47000/4700 = −10`.

2. Input 0.2 V (peak) yields −2 V output (phase inverted).

3. Non-inverting gain would be `1 + RF/R1 = 11` (never below unity).

4. Buffer follower: RF = 0 gives gain +1 with high input impedance.

5. Summer, subtractor and integrator topologies reuse the same two resistors.

6. Saturation at supply rails (typically ±12 V or ±15 V) bounds linear range.

7. Slew rate limits large-signal high-frequency swing.

8. Bridge scope stops at gain arithmetic and configuration recognition.

**Engineering check:** Electronics courses derive frequency response and stability fully. ✓


### A.5.14 Logic families: CMOS and TTL

CMOS: complementary MOSFETs, near-zero static current, rail-to-rail swings. TTL legacy: bipolar loads with defined thresholds; largely historical now. LVCMOS and 1.8 V/3.3 V rails dominate embedded interfacing. Noise margins shrink as supplies fall. Input thresholds sit near half-supply (CMOS) with wide forbidden zones. Never tie inputs floating: leakage plus noise equals random states. Pull-ups/pull-downs define idle states deterministically. Level shifting connects unlike families safely. Microcontroller pins announce thresholds in datasheets; read them before wiring. Bridge scope: state conventions and safe practices; device courses quantify timing.


### A.5.15 LEDs, photodiodes and optoisolators

LED forward voltage depends on semiconductor bandgap (colour). Red ≈ 1.8 V, green ≈ 2.2 V, blue/white ≈ 3.2 V class. Series resistor sets current: `R = (Vsupply − Vf)/If`. Example: 9 V supply, red LED at 10 mA: `R = (9 − 1.8)/0.010 = 720 Ω`. Photodiodes reverse-operate as light-controlled current sources. Solar cells are photodiodes harvesting power (Section 12.6 survey). Optical isolators pair LED with photodiode for galvanic signal crossing. Indicator and sensing roles dominate bridge awareness. Brightness follows current, not voltage. Never drive LEDs from stiff voltage sources directly.


### A.5.16 Combinational logic essentials

Enumerate all input combinations row by row. AND: output 1 only when all inputs 1. OR: output 1 when any input 1. XOR: output 1 when inputs differ. NAND and NOR are universal: either alone builds all others. De Morgan: `NOT(A AND B) = (NOT A) OR (NOT B)`. Minimisation (Karnaugh maps) is beyond bridge scope but named for recognition. Combinational outputs depend only on present inputs; sequential circuits remember. Flip-flops (memory elements) belong to the sequential family. Bridge scope ends at confident truth-table reading.

### A.5.17 Capacitor-input filter ripple `[Combined BEEE Bridge]`

**Worked Example A.12 — ripple sizing.**

**Problem:** Full-wave rectifier feeding a load drawing 100 mA. Reservoir capacitor 470 µF. Ripple repeats at 100 Hz (twice mains). Find the peak-to-peak ripple voltage.

**Solution:**

1. `Peak-to-peak ripple: Vr(pp) = I/(2fC) = 0.10/(2 × 50 × 470×10^-6) = 2.1277 V`.

2. Average DC sits roughly peak minus half the ripple.

3. Halve the ripple by doubling capacitance (or halving load current). Capacitor size is therefore set by load current and allowable ripple, in that order.

4. Ripple current rating of the capacitor often binds before capacitance does, because narrow conduction pulses carry high RMS current.

5. Bridge scope: the sizing division and its two consequences.

**Engineering check:** Appendix B L13 bench supplies inherit this arithmetic at every bench. ✓


### A.5.18 Transistor as a switch

The same BJT serves two masters. As amplifier it idles mid-load-line for linear swing. As switch it slams between cutoff and saturation for minimal dissipation. Saturation voltage `VCE(sat)` near 0.2–0.3 V times collector current gives on-state loss. Storage time delays turn-off from saturation; Baker clamps and Schottky transistors shorten it.

Base drive `IB = IC/forced-beta` (10 in switching design) guarantees saturation across device spread. MOSFET switches displaced BJTs in most power roles for gate-drive simplicity. Bridge scope: state the two operating philosophies and the forced-beta rule. Relays, displays and motor interfaces all switch transistors this way daily.


### A.5.19 Sensor signal chains

Resistive sensor → divider (Section A.5.1 divider arithmetic) → buffer (gain +1 follower) → scaling amplifier (Example A.11 gains) → ADC or meter. Each stage's input impedance protects the previous stage's calibration. Loading errors (Appendix B on meter loading) apply identically. Offset errors accumulate: zero the chain with a known input before recording signals. Shielding and twisted pairs guard microvolt nodes against mains pickup. Bridge students will design these chains; pure-BEE students recognise the architecture in instruments (Chapter 12).

### A.5.20 Bridge output after diode drops `[Combined BEEE Bridge]`

**Worked Example A.13 — honest DC level.**

**Problem:** Bridge example above (half-wave versus bridge) on 230 V rms: ideal average `207.0728 V` (no-load, no filter). Find the loaded DC output level allowing for diode drops (silicon, 0.7 V each).

**Solution:**

1. Under load through two conducting diode drops (≈0.7 V each, silicon): average falls by ≈1.4 V to `205.6728 V`.

2. With capacitor-input filtering the DC coasts toward peak `325.2691 V` minus drops and ripple half-swing (Example A.12 ripple method).

3. Diode ratings must cover peak inverse voltage (≈peak for bridge legs) and surge currents into the reservoir capacitor at switch-on.

4. Fuse and inrush limiting protect transformer and diodes during capacitor charging transients.

5. Bridge scope: drop bookkeeping. Power-electronics courses refine with conduction-angle analysis.

**Engineering check:** Appendix B L13 observes the ripple waveform directly. ✓


**Worked Example A.14 — peak inverse voltage in the bridge example.**

**Problem:** Supply peak `Vm = 325.2691 V` (230 V rms). Find the peak inverse voltage rating needed per diode.

**Solution:**

1. Bridge rectifier: each diode blocks approximately Vm → PIV rating must exceed 325.2691 V with surge margin; a 400 V or 600 V device class is the customary selection.

2. Half-wave circuit: diode blocks full Vm on the negative half-cycle as well.

3. Average forward current ratings derate with heatsinking; capacitor-input filters (Example A.12) raise repetitive peak currents far above load average.

4. Snubbing and voltage margin discipline belong to power-electronics courses.

**Engineering check:** Bridge scope: PIV = Vm recognition plus margin habit. ✓

### A.5.21 Half-wave average with diode drop `[Combined BEEE Bridge]`

**Worked Example A.15 — honest rectified average.**

**Problem:** Supply peak `Vm = 325.2691 V` (230 V rms). Find the honest rectified average allowing for diode drops (silicon diode drop `VD = 0.7 V`).

**Solution:**

1. Ideal half-wave average: `Vm/π = 103.5364 V`.

2. Subtract the diode-drop contribution from the ideal average: a constant drop `VD` applied over the conducting half-cycle lowers the average by `VD/2`, so `Vdc ≈ Vm/π − VD/2 = 103.5364 − 0.35 = 103.1864 V` (VD = 0.70 V silicon).

3. Bridge full-wave counterpart: `(2Vm/π) − 1.4 = 207.0728 − 1.40 = 205.6728 V` (Example A.13 drops bookkeeping).

4. Drop corrections matter at low output voltages proportionally more: a 12 V rail loses over 10 percent to bridge drops.

5. Transformer secondaries for low-voltage supplies are specified with drop allowance built into turns choice.

**Engineering check:** Filter capacitor-input analogies (Example A.12) peak toward Vm minus drops. ✓


### A.5.22 Bias stiffness check

**Worked Example A.16 — bias stiffness check.**

**Problem:** Divider bias of Worked Example A.8 (`VB,th = 2.1053 V`, `Rth = 8.2456 kΩ`, `RE = 1 kΩ`, `VBE = 0.7 V`), but β varies device to device: β = 50, 100, 200. Find IB, IC and VB for each, and judge the stiffness.

**Solution:**

1. Loaded loop each time: `IB = (VB,th − VBE)/(Rth + (β+1)·RE) = 1.4053/(8.2456 + (β+1)) kΩ`.
2. β = 50: `IB = 23.7193 µA`, `IC = 1.186 mA`, `VB = 0.7 + 51×0.0237193 = 1.9097 V`. β = 100: `IB = 12.8633 µA`, `IC = 1.2863 mA`, `VB = 1.9992 V`. β = 200: `IB = 6.7159 µA`, `IC = 1.3432 mA`, `VB = 2.0499 V`.
3. Divider standing current is 210.5 µA throughout. IC moves only −7.8 percent to +4.4 percent across a 4:1 β spread while IB moves 3.5-fold — the stiff divider absorbs β variation into the base loop, which is exactly the design intent.

**Engineering check:** β spread (50–200) moves IB 3.5-fold but IC only −7.8 to +4.4 percent under stiff bias — that insensitivity is the design intent, now with numbers. ✓

### A.5.23 Amplifier input resistance `[Combined BEEE Bridge]`

**Worked Example A.17 — base input resistance, bypassed versus not.**

**Problem:** CE stage: β = 100, `re' = 25 Ω`, RC = 2.2 kΩ. Bias divider R1 = 47 kΩ, R2 = 10 kΩ; source resistance 10 kΩ. Find the input resistance at the base in both cases (emitter bypassed and unbypassed, RE = 470 Ω) and the gains.

**Solution:**

1. Emitter fully bypassed: input resistance at base `= β·re' = 100 × 25 = 2500 Ω` (2.50 kΩ).

2. Emitter unbypassed (RE = 470 Ω): `Rin(base) = β·(re' + RE) = 100 × 495 = 49500 Ω` (49.50 kΩ).

3. Unbypassed degeneration gain: `Av = −RC/(re' + RE) = −2200/(25 + 470) = −4.4444` — the same (re' + RE) = 495 Ω term that raised Rin(base) to 49500 Ω in step 2 collapses the fully bypassed gain (−RC/re' = −2200/25 = −88) twenty-fold.

4. Same degeneration resistor that collapsed gain twenty-fold (−88 → −4.4444, step 3) raises input resistance twenty-fold. Gain-bandwidth-stability trades are one resistor deep.

5. Stage input resistance puts the bias divider `R1 ∥ R2 = 47 kΩ ∥ 10 kΩ = 8.2456 kΩ` in parallel with `Rin(base)`: bypassed `Rin(stage) = 8.2456 ∥ 2.50 = 1.9184 kΩ`; unbypassed `Rin(stage) = 8.2456 ∥ 49.50 = 7.0682 kΩ`. With a 10 kΩ source the delivered fraction is `1.9184/(10 + 1.9184) = 16.10 percent` bypassed and `7.0682/(10 + 7.0682) = 41.41 percent` unbypassed — even the unbypassed stage loses most of the signal, and the bypassed stage loses five-sixths of it.

6. Design moral: bypass capacitors buy gain with input loading. Divider stiffness (Section A.5.22) faces the identical trade in bias networks.

**Engineering check:** Compute Rin(base) and Av together. Both formulas share the `(re' + RE)` term — spot it and the algebra halves. ✓

### A.5.24 Full-wave ripple factor `[Combined BEEE Bridge]`

**Worked Example A.18 — ripple quality numbers.**

**Problem:** Bridge output (no filter) on 110 V rms, two diode drops of 0.7 V each, ideal-diode RMS output 110 V. Find Vdc and the ripple factor.

**Solution:**

1. `Vdc = 2Vm/π − 1.4 = 2×155.5635/π − 1.4 = 97.6348 V`. Ripple factor (drop-corrected RMS `Vrms = 108.7412 V` for the clipped waveform): `√(Vrms^2 − Vdc^2)/Vdc = √(108.7412^2 − 97.6348^2)/97.6348 = 47.88/97.6348 = 0.4904`.

2. Half-wave counterpart: 1.2114. For ideal diodes the ripple factor is voltage-scale-free; the fixed 1.4 V of diode drops is what coarsens the ratio at the lower voltage here (0.4904 against 0.4867 at 230 V on the same drop-inclusive basis).

3. Capacitor filtering (Example A.12 ripple pp = 2.1277 V at 100 mA/470 µF) then divides ripple by orders of magnitude.

4. Regulator stages (Section A.1.5 zener family, IC regulators beyond bridge scope) polish the remainder.

**Engineering check:** Ripple factor definitions vary by author (rms ripple vs peak-to-peak); state the definition with every quoted figure. ✓


### A.5.25 Summer and buffer worked

**Worked Example A.19 — two inputs, one output.**

**Problem:** Summing amplifier: `RF = 10 kΩ`; input 1: `V1 = 1 V` via 10 kΩ; input 2: `V2 = 2 V` via 20 kΩ. Find the output voltage.

**Solution:**

1. `Output: Vout = −(RF/R1)·V1 − (RF/R2)·V2 = −(10/10)(1) − (10/20)(2) = −1 − 1 = −2 V`.

2. Each input contributes independently (virtual earth, Section A.3) — superposition (Chapter 2) in op-amp dress.

3. Scaling summers weight channels by resistor ratios; averaging amplifiers equalise them.

4. Saturation bounds the sum: rails at ±12 V class clip this example's headroom at six times current inputs.

**Engineering check:** Bridge scope: summing arithmetic plus clipping awareness. ✓


**Worked Example A.20 — buffer delivering load current.**

**Problem:** Follower of Section A.3 (`Vin = 3.30 V`) loaded with `RL = 1 kΩ` to ground. Find the load current and the op-amp output current.

**Solution:**

1. Load current drawn from op-amp output: `I = 3.30/1000 = 0.0033 A` (3.30 mA).

2. Sensor side still supplies only op-amp input leakage class currents — the buffer's purpose quantified.

3. Output-stage dissipation (linear service, ±12 V rails): `(12 − 3.3) × 0.0033 = 0.0287 W` class for the positive half; thermal arithmetic parallels Chapter 9 loss staging.

**Engineering check:** Short-circuit protection in real op-amps limits this current internally; bridge scope stops at Ohm-law load current. ✓

## A.6 Appendix summary

- Diode drop ≈0.7 V (Si), ≈2 V (LED). Rectifier averages: half-wave `V_m/π`, full-wave `2V_m/π`.
- BJT: `I_C = β I_B`. CE gain ≈ `-g_m R_C`.
- Op-amp inverting gain: `-R_f/R_in`.
- Binary weights 8-4-2-1. Gates: AND, OR, NOT and combinations.

## A.7 Problems

**Section A — conceptual.**

- **PA.1** Find the unity-gain (corner) frequency of an op-amp integrator with `R = 10 kΩ`, `C = 0.1 µF`. `[A]`
- **PA.2** State the cut-in (knee) voltage of a silicon diode and an ideal diode, and the approximate forward resistance above the knee. `[A]`
- **PA.3** Limiting case: as frequency → ∞, what does an ideal op-amp integrator gain tend to, and what practical effect then dominates real integrators? `[A]`
**Section B — standard.**

- **PA.4** Supply 9 V, LED drop 2 V. Find series resistance for 21.2121 mA LED current. `[B]`
- **PA.5** Full-wave rectifier, secondary peak 170 V. Find ideal DC average. `[B]`
- **PA.6** `β = 50`, `I_B = 40 µA`. Find `I_C`. `[B]`
- **PA.7** Inverting op-amp: `R_f = 47 kΩ`, `R_in = 4.7 kΩ`, input 1.2 V. Find output. `[B]`
- **PA.8** Inverting op-amp: `R_f = 33 kΩ`, `R_in = 2.2 kΩ`. Find gain. `[B]`
- **PA.9** Common-emitter stage: `β = 100`, `Ic = 1 mA`, `RC = 4.7 kΩ`, emitter fully bypassed. Find the midband voltage gain (VT = 25 mV). `[B]`
- **PA.10** Half-wave rectifier, peak 60 V. Find ideal DC average. `[B]`
- **PA.11** Summing amplifier: `Rf = 10 kΩ`, inputs 1 V and 0.5 V through 10 kΩ each. Find the output voltage. `[B]`
- **PA.12** Zener regulator: `Vs = 12 V`, series `R = 100 Ω`, `Vz = 5.1 V`, minimum zener current 5 mA. Find the minimum load resistance for regulation. `[B]`
- **PA.13** Differentiator: `R = 10 kΩ`, `C = 0.1 µF`, input ramp 2 V/ms (constant slope). Find the output voltage. `[B]`
- **PA.14** Half-wave rectifier: peak secondary 325.2691 V (230 V rms), silicon diode drop 0.7 V. Find approximate dc output voltage. `[B]`
- **PA.15** CE stage input resistance including bias divider: `R1 = 47 kΩ`, `R2 = 10 kΩ`, `β = 100`, `Ic = 1 mA`, `RE = 470 Ω` unbypassed (re = 25 Ω). Find Rin(stage). `[B]`
- **PA.16** Clipper levels: an ideal-diode clipper has +5 V and −5 V reference rails. Between which voltages does the output follow the input unchanged? `[B]`
**Section C — extension.**

- **PA.17** Derive the bypassed-emitter CE gain `Av = −gm·RC` from the small-signal model (state where RE goes when bypassed). `[C]`
- **PA.18** Design: choose RC for a bypassed-emitter gain of −200 with `Ic = 1 mA` (VT = 25 mV). `[C]`

Answers are in Appendix C.

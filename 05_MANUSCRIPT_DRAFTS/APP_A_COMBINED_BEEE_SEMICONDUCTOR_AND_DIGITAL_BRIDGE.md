# Appendix A — Combined BEEE Bridge: Semiconductors, Analog and Digital Electronics

`[Combined BEEE Bridge]` — for combined Basic Electrical and Electronics syllabi (the electronics units of a combined BEEE syllabus). Standalone-BEE readers may skip this appendix without losing coherence.

### Why This Bridge Matters

Passive circuits and machines explain how power flows, but they cannot decide, amplify cleanly, or switch without heat and wear. Semiconductor switches and operational amplifiers supply exactly those missing functions: controlled gain, logic, and near-ideal interfaces between the power and signal worlds. Pairing the two halves turns textbook networks into working controllers, converters, and instruments, which is why combined BEEE syllabi teach them together.

## A.0 Why a bridge appendix

Combined BEEE courses teach three electrical units first, then diode and transistor units.
AICTE pairs Basic Electrical Engineering with Basic Electronics companions.
State BEEE syllabi follow the same pattern.
This appendix teaches the electronics half to the same self-contained standard.
Physics first, equations second, one worked number per idea.

## A.1 Semiconductor diode `[Combined BEEE Bridge]`

### A.1.1 Junction physics in one paragraph

P-type material carries holes as majority carriers. N-type carries electrons.
Joining them forms a depletion layer with a built-in barrier.
Forward bias (P positive) narrows the barrier and current flows readily.
Reverse bias widens the barrier and blocks current (leakage aside).
Silicon forward drop at working currents is about 0.7 V.

**Worked Example A.1 — diode current.**

**Problem:** 12 V source, 560 Ω resistor, silicon diode in series. Find the diode current.

**Solution:**

1. `I = (12 - 0.7)/560 = 0.0201786 A = 20.1786 mA`.

2. Ideal-diode approximation (0 V drop) would give 21.4286 mA.

**Engineering check:** The 0.7 V correction matters at low voltages. ✓

### A.1.2 LED and seven-segment display

Light-emitting diodes emit when forward current recombines carriers.
Red LEDs drop about 2 V. Series resistance sets current.
Seven-segment displays arrange eight LEDs as digit segments.
Common-cathode and common-anode pinouts differ.
Current-limiting resistors are mandatory per segment group.

**Worked Example A.2 — LED resistor.**

**Problem:** 5 V supply, LED drop 2.0 V, target current 20 mA. Find the series resistor value and check its dissipation rating.

**Solution:**

1. `R = (5 - 2.0)/0.02 = 150 Ω`.

**Engineering check:** Resistor dissipation: `I²R = 0.020² × 150 = 0.06 W`. A quarter-watt part is ample. ✓

### A.1.3 Rectifiers

Half-wave rectification keeps one polarity half-cycle.
Average output over a cycle is `V_m/π`.
Full-wave keeps both half-cycles. Average is `2V_m/π`.

**Worked Example A.3 — rectifier averages.**

**Problem:** Secondary peak 100 V. Find the half-wave and full-wave DC average voltages.

**Solution:**

1. Half-wave: `V_dc = 100/π = 31.831 V`.

2. Full-wave: `V_dc = 200/π = 63.662 V`.

**Engineering check:** Diode drops (2 × 0.7 V full-wave) reduce real values slightly. ✓

**Worked Example A.21 — diode load line (graphical solution).**

**Problem:** A silicon diode in series with 1 kΩ across a 5 V source. Find the operating (Q) point graphically from the load line and the diode curve point VD = 0.70 V.

**Solution:**

1. KVL constraint (the load line): `VD + I·1000 = 5`, i.e. `I = (5 − VD)/1000`.

2. Load-line intercepts: `VD = 0` gives `I = 5 mA` (y-intercept); `I = 0` gives `VD = 5 V` (x-intercept). Every operating point must lie on this line.

3. Intersect with the diode characteristic at the silicon knee `VD = 0.70 V`: `I = (5 − 0.70)/1000 = 4.3 mA`. Q-point: `(0.70 V, 4.3 mA)`.

**Engineering check:** KVL audit: `0.70 + 4.3 mA × 1 kΩ = 0.70 + 4.30 = 5.00 V`. ✓

## A.2 Bipolar junction transistor `[Combined BEEE Bridge]`

### A.2.1 Structure and biasing

An NPN transistor stacks N-P-N regions.
Emitter injects carriers. Base controls flow. Collector collects.
Forward-active bias: emitter-base forward, collector-base reverse.
Small base current `I_B` controls large collector current `I_C`.
Current gain is `β = I_C/I_B` (typically 50 to 300).
Total emitter current: `I_E = I_C + I_B`.

**Worked Example A.4 — current gain.**

**Problem:** `β = 100`, `I_B = 20 µA`. Find the collector current IC (and emitter current IE).

**Solution:**

1. `I_C = 100 × 20 µA = 2 mA`.

2. `I_E = 2.02 mA`.

**Engineering check:** Emitter current must exceed collector current by exactly the base current: 2.02 mA = 2 mA + 20 µA, and β = 100 is recovered as 2 mA/20 µA ✓.

### A.2.2 Transistor as amplifier and as switch

As amplifier (CE configuration), small base variations modulate collector current.
Voltage gain is approximately `-g_m R_C` with `g_m = I_C/V_T`, `V_T ≈ 25 mV`.
As switch, the transistor drives between cutoff (off) and saturation (on).
That switching view is exactly how digital inputs are driven.

**Worked Example A.5 — CE voltage gain.**

**Problem:** Bias current `I_C = 1 mA`. Find the transconductance gm and the voltage gain.

**Solution:**

1. `g_m = 0.001/0.025 = 0.04 S = 40 mS`.

2. Collector resistor `R_C = 2200 Ω`.

```
Gain: A_v = -40×10^-3 × 2200 = -88
```

3. Minus sign means output is inverted relative to input.

**Engineering check:** At `I_C = 2 mA`, `g_m` doubles to 80 mS and gain with 1 kΩ load becomes -80. ✓

## A.3 Operational amplifiers `[Combined BEEE Bridge]`

An op-amp is a high-gain differential amplifier block.
With negative feedback, gain is set by external resistors.
Inverting amplifier gain:

```
A_v = -R_f / R_in
```

Non-inverting gain is `1 + R_f/R_1`.
Ideal rules: inputs draw no current; driven inputs hold equal voltage (virtual earth at inverting input).

**Worked Example A.6 — inverting gain.**

**Problem:** `R_f = 100 kΩ`, `R_in = 10 kΩ`. Find the voltage gain.

**Solution:**

1. Gain: `-100/10 = -10`.

2. Input 0.5 V gives output `-5 V`.

3. Saturation at supply rails limits real output.

**Engineering check:** Check supplies before trusting gain arithmetic. ✓

## A.4 Digital electronics foundations `[Combined BEEE Bridge]`

### A.4.1 Binary numbers and codes

Digital signals take two values: 0 and 1.
Binary weights are powers of two: 8, 4, 2, 1 for four bits.
`1011₂ = 8 + 0 + 2 + 1 = 11₁₀`.

### A.4.2 Logic gates

AND outputs 1 only when all inputs are 1.
OR outputs 1 when any input is 1.
NOT inverts its input.
NAND, NOR and XOR combine these primitives.
Truth tables define each gate completely.
CMOS gates draw near-zero static power.
Logic families interface rules (voltages, fan-out) belong to electronics courses.
BEE bridge scope stops at truth tables, number systems and gate identities.

### A.4.3 MOSFET switch and CMOS inverter `[Combined BEEE Bridge]`

The enhancement MOSFET is a voltage-controlled switch: gate insulated from the channel, so steady gate current is (ideally) zero and drain current is set by gate voltage above threshold. As a switch it drops millivolts when on and blocks the supply when off, dissipating appreciable power only during transitions. Pair a P-channel device (source to +VDD) with an N-channel device (source to ground), gates tied as one input, drains tied as output: the CMOS inverter. Input high turns the N-device on and the P-device off, pulling output low; input low reverses both. Between transitions one device is always off, so static power is leakage-scale — the reason CMOS dominates digital integration. Truth table: Vin 0 → Vout 1; Vin 1 → Vout 0 (logic levels, not volts, in the digital abstraction).

## A.5 Deep dives

### A.5.1 Voltage-divider bias worked `[Combined BEEE Bridge]`

**Worked Example A.5 — divider bias point.**

**Problem:** 12 V supply. Divider: R1 = 47 kohm (to +12 V), R2 = 10 kohm (to ground). Find the bias point VB, IB and IC.

**Solution:**

1. Base voltage: `VB = 12 × 10/(47+10) = 2.1053 V`.

2. Emitter resistor 1 kohm with `VBE = 0.7 V`: `VE = 1.4053 V`.

3. Emitter current: `IE = 1.4053 mA`.

4. Collector current approximately IE (alpha near 1).

5. Stiff divider (divider current ≫ base current) keeps bias stable.

**Engineering check:** That stiffness rule is the design lesson. ✓

### A.5.2 Temperature sensitivity awareness `[Combined BEEE Bridge]`

Diode and BJT voltages drift with temperature.
Silicon pn forward voltage falls roughly 2 mV per °C rise.
Leakage current doubles roughly every 10 °C.
Compensation diodes and emitter degeneration fight that drift.
Bridge scope flags the effect; device courses quantify it.

### A.5.3 Bridge usage guidance `[Combined BEEE Bridge]`

Students from combined BEEE syllabi will recognise Sections A.2-A.4 immediately.
Pure-BEE students should read for orientation only.
Exam scope still follows their own university tag.
Nothing in this appendix replaces dedicated electronics courses.

### A.5.4 Common errors clinic

- **Op-amp open-loop thinking.** Negative feedback is the operating mode.
- **Logic level mixing.** TTL, CMOS and 5 V assumptions differ. Check datasheets.
- **BJT region confusion.** Saturation vs active regions flip gain assumptions.
- **Diode idealisation beyond scope.** 0.7 V is an approximation, not a law.

### A.5.5 Concept check

**Q1.** Diode forward drop (Si)? *Answer:* About 0.7 V.
**Q2.** Ideal op-amp input current? *Answer:* Zero.
**Q3.** NOT gate output for input 1? *Answer:* 0.
**Q4.** Emitter resistor purpose? *Answer:* Bias stability (degeneration).

### Extended study: rectifier arithmetic `[Combined BEEE Bridge]`

**Worked Example A.6 — half-wave versus bridge.**

**Problem:** Supply 230 V rms. Find the peak voltage and the DC average for half-wave and bridge rectification.

**Solution:**

1. Peak: `Vm = 230√2 = 325.2691 V`.

2. Half-wave (one diode): average output `Vdc = Vm/π = 103.5364 V`.

3. RMS of half-wave output: `Vm/2 = 162.6346 V`.

4. Ripple factor: `√(162.6346² − 103.5364²)/103.5364 = 1.2114` (121.14 percent).

5. Bridge full-wave: `Vdc = 2Vm/π = 207.0728 V`.

6. RMS output: `Vm/√2 = 230 V` (source RMS preserved, diode drops ignored).

7. Ripple factor falls to 0.4834.

8. Capacitor-input filters raise DC toward peak while narrowing conduction angle.

9. Diode peak inverse voltage: half-wave ≈ Vm; bridge ≈ Vm per diode pair path.

10. Transformer utilisation favours bridge for the same DC output.

11. Real builds subtract two diode drops (≈1.4 V) in bridge legs.

**Engineering check:** Appendix B L13 measures these waveforms on the bench. ✓

### Extended study: CE amplifier gain worked `[Combined BEEE Bridge]`

**Worked Example A.7 — small-signal gain.**

**Problem:** Emitter current IE = 1 mA. Thermal voltage 25 mV. Find the emitter resistance re' and the voltage gain.

**Solution:**

1. Emitter resistance: `re' = 25/IE = 25 Ω` (with IE in mA).

2. Collector resistor RC = 2.2 kΩ, unbypassed emitter degeneration none.

```
Voltage gain: Av = −RC/re' = −2200/25 = −88
```

3. Negative sign: collector swings opposite the base.

4. Input resistance at base: `β·(re' + RE_ac)` — tens of kilohms typically.

5. Bias stability (Section A.5.1) guarantees IE stays near design despite β spread.

6. Emitter bypass capacitors remove RE from AC gain while keeping DC stability.

7. That split (DC bias vs AC gain paths) is the core design trick.

**Engineering check:** Saturation clipping caps undistorted swing at the quiescent point. ✓

### Extended study: op-amp worked gains `[Combined BEEE Bridge]`

**Worked Example A.8 — inverting configuration.**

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

### Extended study: logic families awareness `[Combined BEEE Bridge]`

CMOS: complementary MOSFETs, near-zero static current, rail-to-rail swings.
TTL legacy: bipolar loads with defined thresholds; largely historical now.
LVCMOS and 1.8 V/3.3 V rails dominate embedded interfacing.
Noise margins shrink as supplies fall.
Input thresholds sit near half-supply (CMOS) with wide forbidden zones.
Never tie inputs floating: leakage plus noise equals random states.
Pull-ups/pull-downs define idle states deterministically.
Level shifting connects unlike families safely.
Microcontroller pins announce thresholds in datasheets; read them before wiring.
Bridge scope: state conventions and safe practices; device courses quantify timing.

### Extended study: bridge-to-book connections `[Combined BEEE Bridge]`

Diode rectifiers feed the DC supplies machines chapters assume.
Transistors drive relays, instruments and motor-control interfaces.
Op-amps condition sensor signals for measurement chapter scenarios.
Digital logic sequences starters and protection interlocks.
The appendix is a parts catalogue for later chapters' peripheries.
Working engineers meet more electronics daily than rotating machines.
Familiarity, not mastery, is the bridge promise.
Pure-BEE examiners will not set appendix material unless their syllabus tags it.
Combined-course students carry both halves into second year.

### Extended study: zener regulation idea `[Combined BEEE Bridge]`

Zener diodes operate deliberately in reverse breakdown.
Breakdown voltage stays nearly constant across a current range.
Shunt regulator: series resistor drops excess; zener holds rail voltage.
**Worked Example A.9 (method).**

**Problem:** 12 V source, zener 5.1 V, load draws 20 mA. Find the series (dropper) resistor value.

**Solution:**

1. Series resistor must drop `12 − 5.1 = 6.9 V` at total current (load + zener minimum ≈ 5 mA): 25 mA.

2. `R = 6.9/0.025 = 276 Ω`. Power rating: `6.9 × 0.025 = 0.1725 W` → choose 0.5 W.

3. Line regulation, load regulation and ripple rejection follow from the divider formed.

4. Modern three-terminal regulators outperform discrete zeners but obey the same limits.

**Engineering check:** Bridge scope: purpose and resistor sizing logic. ✓

### Extended study: LED and photodiode behaviour `[Combined BEEE Bridge]`

LED forward voltage depends on semiconductor bandgap (colour).
Red ≈ 1.8 V, green ≈ 2.2 V, blue/white ≈ 3.2 V class.
Series resistor sets current: `R = (Vsupply − Vf)/If`.
Example: 9 V supply, red LED at 10 mA: `R = (9 − 1.8)/0.010 = 720 Ω`.
Photodiodes reverse-operate as light-controlled current sources.
Solar cells are photodiodes harvesting power (Section 12.6 survey).
Optical isolators pair LED with photodiode for galvanic signal crossing.
Indicator and sensing roles dominate bridge awareness.
Brightness follows current, not voltage. Never drive LEDs from stiff voltage sources directly.

### Extended study: number systems fluency `[Combined BEEE Bridge]`

Binary 1011 = decimal 11. Hexadecimal digit pairs encode bytes.
0x3F = 63 decimal. 0xFF = 255.
Two's complement: negative numbers invert bits and add one.
−3 in 8-bit two's complement: 11111101 (253 unsigned).
Addition overflows wrap modulo 256 in 8-bit arithmetic.
Signed overflow differs from unsigned wrap; flags exist for both.
Microcontrollers think in these representations natively.
Bridge drills: convert 45 decimal (101101), 0xA5 (10100101 = 165 decimal).
Speed here pays rent in every embedded-systems course later.

### Extended study: truth-table method `[Combined BEEE Bridge]`

Enumerate all input combinations row by row.
AND: output 1 only when all inputs 1.
OR: output 1 when any input 1.
XOR: output 1 when inputs differ.
NAND and NOR are universal: either alone builds all others.
De Morgan: `NOT(A AND B) = (NOT A) OR (NOT B)`.
Minimisation (Karnaugh maps) is beyond bridge scope but named for recognition.
Combinational outputs depend only on present inputs; sequential circuits remember.
Flip-flops (memory elements) belong to the sequential family.
Bridge scope ends at confident truth-table reading.

### Extended study: sensors bridge `[Combined BEEE Bridge]`

Thermistors, LDRs, strain gauges transduce physical quantities into resistance.
Divider circuits (Section A.5.1) convert resistance to voltage.
Op-amp buffers and amplifiers (Section A.3) scale those microvolts.
ADC sections (digital courses) quantise onward.
Temperature, light, force and level sensing share this chain.
Calibration (two-point minimum) turns chain output into physical units.
Chapter 12 instruments meet sensor physics at the bench.
Bridge students will quantify; pure-BEE students should recognise the architecture.

### Extended study: capacitor-input filter ripple `[Combined BEEE Bridge]`

**Worked Example A.10 — ripple sizing.**

**Problem:** Full-wave rectifier feeding a load drawing 100 mA. Reservoir capacitor 470 µF. Ripple repeats at 100 Hz (twice mains). Find the peak-to-peak ripple voltage.

**Solution:**

1. `Peak-to-peak ripple: Vr(pp) = I/(2fC) = 0.10/(2 × 50 × 470×10⁻⁶) = 2.1277 V`.

2. Average DC sits roughly peak minus half the ripple.

3. Halve the ripple by doubling capacitance (or halving load current). Capacitor size is therefore set by load current and allowable ripple, in that order.

4. Ripple current rating of the capacitor often binds before capacitance does, because narrow conduction pulses carry high RMS current.

5. Bridge scope: the sizing division and its two consequences.

**Engineering check:** Chapter 12 power supplies inherit this arithmetic at every bench. ✓

### Extended study: transistor switch versus amplifier `[Combined BEEE Bridge]`

The same BJT serves two masters. As amplifier it idles mid-load-line for linear swing. As switch it slams between cutoff and saturation for minimal dissipation.
Saturation voltage `VCE(sat)` near 0.2–0.3 V times collector current gives on-state loss.
Storage time delays turn-off from saturation; Baker clamps and Schottky transistors shorten it.
Base drive `IB = IC/forced-beta` (10 in switching design) guarantees saturation across device spread.
 MOSFET switches displaced BJTs in most power roles for gate-drive simplicity.
Bridge scope: state the two operating philosophies and the forced-beta rule.
Relays, displays and motor interfaces all switch transistors this way daily.

### Extended study: logic implementation glimpses `[Combined BEEE Bridge]`

NAND-only design builds any combinational function (universality, Section A.5.5 extended study). NOR-only matches it.
CMOS gates pair pull-up and pull-down networks mirroring dual logic functions.
Totem-pole outputs source and sink defined currents; shorting outputs destroys stages.
Tri-state buffers enable bus sharing under one-driver-at-a-time discipline.
Schmitt triggers add hysteresis thresholds immune to slow noisy edges.
Counters chain flip-flops into dividers and timers.
Bridge scope: vocabulary plus universality proof sketch by example (NOT from NAND: tie inputs; AND = NAND+NOT).

### Extended study: RC op-amp filters `[Combined BEEE Bridge]`

**Worked Example A.11 — integrator corner frequency.**

**Problem:** Integrator built from `R = 10 kΩ`, `C = 0.1 µF` around an op-amp (Appendix A topology). Find the integrator corner frequency.

**Solution:**

1. `Corner frequency: fc = 1/(2πRC) = 1/(2π × 10000 × 0.1×10⁻⁶) = 159.1549 Hz`.

2. The ideal integrator `H(jω) = −1/(jωRC)` integrates at every frequency: its magnitude falls at −20 dB/decade everywhere, crossing unity gain at fc. With a bleed resistor `Rf` across C (step 3) the practical circuit behaves oppositely at low frequency: below the pole `fp = 1/(2πRfC)` it is a flat inverting amplifier of gain `−Rf/R`, and it integrates only above fp.

3. Practical integrators add a bleed resistor across C to bound DC gain, preventing saturation from input offsets.

4. Differentiator mirrors it with R and C swapped; noise sensitivity limits its hobbyist reputation.

5. Active low-pass/high-pass filter design (Sallen–Key families) belongs to electronics courses.

6. Bridge scope: corner arithmetic plus the bleed-resistor awareness.

**Engineering check:** Chapter 5 passive resonance and this active corner are cousins: both are ω0 placements. ✓

### Extended study: sensor conditioning chain recap `[Combined BEEE Bridge]`

Resistive sensor → divider (Example A.5 arithmetic) → buffer (gain +1 follower) → scaling amplifier (Example A.8 gains) → ADC or meter.
Each stage's input impedance protects the previous stage's calibration. Loading errors (Appendix B extended study on meter loading) apply identically.
Offset errors accumulate: zero the chain with a known input before recording signals.
Shielding and twisted pairs guard microvolt nodes against mains pickup.
Bridge students will design these chains; pure-BEE students recognise the architecture in instruments (Chapter 12).

### Extended study: bridge output after diode drops `[Combined BEEE Bridge]`

**Worked Example A.12 — honest DC level.**

**Problem:** Bridge example above (half-wave versus bridge) on 230 V rms: ideal average `207.0728 V` (no-load, no filter). Find the loaded DC output level allowing for diode drops.

**Solution:**

1. Under load through two conducting diode drops (≈0.7 V each, silicon): average falls by ≈1.4 V to `205.6728 V`.

2. With capacitor-input filtering the DC coasts toward peak `325.2691 V` minus drops and ripple half-swing (Example A.10 ripple method).

3. Diode ratings must cover peak inverse voltage (≈peak for bridge legs) and surge currents into the reservoir capacitor at switch-on.

4. Fuse and inrush limiting protect transformer and diodes during capacitor charging transients.

5. Bridge scope: drop bookkeeping. Power-electronics courses refine with conduction-angle analysis.

**Engineering check:** Appendix B L13 observes the ripple waveform directly. ✓

### Extended study: diode reverse ratings `[Combined BEEE Bridge]`

**Worked Example A.13 — peak inverse voltage in the bridge example.**

**Problem:** Supply peak `Vm = 325.2691 V` (230 V rms). Find the peak inverse voltage rating needed per diode.

**Solution:**

1. Bridge rectifier: each diode blocks approximately Vm → PIV rating must exceed 325.2691 V with surge margin; a 400 V or 600 V device class is the customary selection.

2. Half-wave circuit: diode blocks full Vm on the negative half-cycle as well.

3. Average forward current ratings derate with heatsinking; capacitor-input filters (Example A.10) raise repetitive peak currents far above load average.

4. Snubbing and voltage margin discipline belong to power-electronics courses.

**Engineering check:** Bridge scope: PIV = Vm recognition plus margin habit. ✓

### Extended study: transistor ratings landscape `[Combined BEEE Bridge]`

Collector stands off supply plus inductive kick transients; VCEO/VCE rounding in datasheets bounds safe operation.
Base-emitter junctions tolerate only volts; reverse protection diodes guard careless drive circuits.
Thermal resistance (junction-to-case-to-ambient chain) converts dissipation into temperature rise exactly like Chapter 1 conduction arithmetic.
Safe-operating-area curves bound simultaneous voltage-current excursions, especially in linear service.
Bridge scope: vocabulary and the thermal-chain analogy.

### Extended study: unbypassed emitter gain `[Combined BEEE Bridge]`

**Worked Example A.14 — degeneration tames gain.**

**Problem:** CE stage of Example A.7: `RC = 2.2 kΩ`, `re' = 25 Ω`, gain −88 with emitter fully bypassed. Find the voltage gain with RE left unbypassed.

**Solution:**

1. Now leave `RE = 470 Ω` unbypassed in the AC path.

```
Gain becomes: Av = −RC/(re' + RE) = −2200/(25 + 470) = −2200/495 = −4.4444
```

2. Gain collapsed twenty-fold — predictably, and with far better stability against β and temperature spread.

3. Split-emitter design (part bypassed) trades between the two operating points deliberately.

4. Feedback viewpoint: emitter degeneration is local series feedback, the same philosophy as op-amp negative feedback (Section A.3).

**Engineering check:** Bridge scope: the two gain formulas and the stability trade sentence. ✓

### Extended study: diode temperature drift quantified `[Combined BEEE Bridge]`

Forward voltage falls about 2 mV/°C (Section A.5.2). A 25°C rise shifts a silicon diode drop by roughly −50 mV.
Bias networks with emitter degeneration absorb analogous BJT VBE drift by holding IE steadier than VBE.
Diode-connected transistor temperature sensors exploit the drift law deliberately (PTAT cores in IC sensors).
Bridge scope: sign, magnitude order, one compensation idea.

### Extended study: half-wave average with diode drop `[Combined BEEE Bridge]`

**Worked Example A.15 — honest rectified average.**

**Problem:** Supply peak `Vm = 325.2691 V` (230 V rms). Find the honest rectified average allowing for diode drops.

**Solution:**

1. Ideal half-wave average: `Vm/π = 103.5364 V`.

2. Subtract the diode-drop contribution from the ideal average: a constant drop `VD` applied over the conducting half-cycle lowers the average by `VD/2`, so `Vdc ≈ Vm/π − VD/2 = 103.5364 − 0.35 = 103.1864 V` (VD = 0.70 V silicon).

3. Bridge full-wave counterpart: `(2Vm/π) − 1.4 = 207.0728 − 1.40 = 205.6728 V` (Example A.12 drops bookkeeping).

4. Drop corrections matter at low output voltages proportionally more: a 12 V rail loses over 10 percent to bridge drops.

5. Transformer secondaries for low-voltage supplies are specified with drop allowance built into turns choice.

**Engineering check:** Filter capacitor-input analogies (Example A.10) peak toward Vm minus drops. ✓

### Extended study: base current from emitter current `[Combined BEEE Bridge]`

**Worked Example A.16 — bias stiffness check.**

**Problem:** Divider bias of Example A.5: `IE = 1.4053 mA`. Assume β = 100. Find IB and check the divider stiffness against β spread.

**Solution:**

1. Base current: `IB = IE/(β+1) ≈ 1.4053/101 = 0.0139 mA` (13.9 µA; the script-grade division `1.4053/100` gives 0.0141 mA as the common approximation).

2. Divider standing current: `12/57000 = 0.2105 mA` (Example 12.11 divider arithmetic, transistor context).

3. Ratio: divider current exceeds base current roughly fifteen-fold — the stiff-divider rule of Section A.5.1 quantified.

**Engineering check:** Beta spread (50–200 across devices) moves IB two-fold while VB barely shifts under stiff bias. That insensitivity is the design intent. ✓

### Extended study: amplifier input resistance `[Combined BEEE Bridge]`

**Worked Example A.17 — base input resistance, bypassed versus not.**

**Problem:** CE stage of Examples A.7/A.14: β = 100, `re' = 25 Ω`, RC = 2.2 kΩ. Find the input resistance at the base in both cases and the gains.

**Solution:**

1. Emitter fully bypassed: input resistance at base `= β·re' = 100 × 25 = 2500 Ω` (2.50 kΩ).

2. Emitter unbypassed (RE = 470 Ω): `Rin(base) = β·(re' + RE) = 100 × 495 = 49500 Ω` (49.50 kΩ).

3. Same degeneration resistor that collapsed gain twenty-fold (Example A.14: −88 → −4.4444) raises input resistance twenty-fold. Gain-bandwidth-stability trades are one resistor deep.

4. Stage input resistance puts the bias divider `R1 ∥ R2 = 47 kΩ ∥ 10 kΩ = 8.2456 kΩ` in parallel with `Rin(base)`: bypassed `Rin(stage) = 8.2456 ∥ 2.50 = 1.9184 kΩ`; unbypassed `Rin(stage) = 8.2456 ∥ 49.50 = 7.0682 kΩ`. With a 10 kΩ source the delivered fraction is `1.9184/(10 + 1.9184) = 16.10 percent` bypassed and `7.0682/(10 + 7.0682) = 41.41 percent` unbypassed — even the unbypassed stage loses most of the signal, and the bypassed stage loses five-sixths of it.

5. Design moral: bypass capacitors buy gain with input loading. Capacitor-input coupling networks (Section A.5.1 divider stiffness family) face the identical trade.

**Engineering check:** Examinations compute Rin(base) and Av in one breath. Both formulas share the `(re' + RE)` term — spot it and the algebra halves. ✓

### Extended study: full-wave ripple factor `[Combined BEEE Bridge]`

**Worked Example A.18 — ripple quality numbers.**

**Problem:** Bridge output (no filter) on 230 V rms: Vdc = 207.0728 V, Vrms = 230 V (bridge example above). Find the ripple factor of the unfiltered bridge output.

**Solution:**

1. `Ripple factor: √(Vrms² − Vdc²)/Vdc = √(52900 − 42879.11)/207.0728 = 100.105/207.0728 = 0.4834`.

2. Half-wave counterpart: 1.2114. Full-wave ripple is 2.5× cleaner before any filtering.

3. Capacitor filtering (Example A.10 ripple pp = 2.1277 V at 100 mA/470 µF) then divides ripple by orders of magnitude.

4. Regulator stages (Example A.9 zener family, IC regulators beyond bridge scope) polish the remainder.

**Engineering check:** Ripple factor definitions vary by author (rms ripple vs peak-to-peak); state the definition with every quoted figure. ✓

### Extended study: gain-bandwidth intuition `[Advanced Extension]`

Op-amp gain-bandwidth product stays roughly constant for internally compensated amplifiers: gain × bandwidth ≈ fixed.
The Example A.8 inverting gain of −10.0000 therefore carries five times the closed-loop bandwidth of a −50 design on the same device.
Emitter degeneration trades gain for the same conservation (Example A.14 arithmetic).
Bridge scope: state the trade in one sentence. Device courses derive it from pole locations.

### Extended study: op-amp summer `[Combined BEEE Bridge]`

**Worked Example A.19 — two inputs, one output.**

**Problem:** Summing amplifier: `RF = 10 kΩ`; input 1: `V1 = 1 V` via 10 kΩ; input 2: `V2 = 2 V` via 20 kΩ. Find the output voltage.

**Solution:**

1. `Output: Vout = −(RF/R1)·V1 − (RF/R2)·V2 = −(10/10)(1) − (10/20)(2) = −1 − 1 = −2 V`.

2. Each input contributes independently (virtual earth, Section A.3) — superposition (Chapter 2) in op-amp dress.

3. Scaling summers weight channels by resistor ratios; averaging amplifiers equalise them.

4. Saturation bounds the sum: rails at ±12 V class clip this example's headroom at six times current inputs.

**Engineering check:** Bridge scope: summing arithmetic plus clipping awareness. ✓

### Extended study: differential amplifier idea `[Combined BEEE Bridge]`

Two-input differential stage outputs proportional to `V+ − V−` with common-mode rejection of shared interference.
Instrumentation amplifiers chain three op-amps for high input impedance plus single-resistor gain setting.
Sensor bridges (Section A.5.5 extended study chains) terminate here: microvolt differentials become volt-level logic-ready signals.
Common-mode rejection ratio (CMRR) grades interference immunity in decibels on datasheets.
Bridge scope: configuration recognition and the subtraction formula.

### Extended study: rescaled inverting amplifier `[Combined BEEE Bridge]`

**Worked Example A.20 — same gain, smaller resistors.**

**Problem:** Inverting stage rebuilt with `Rin = 2.2 kΩ`, `RF = 22 kΩ` (Example A.8 ratios ×0.469 scaled values). Find the gain and compare it with Example A.8.

**Solution:**

1. Gain: `Av = −22000/2200 = −10`. Identical to Example A.8 (−47 kΩ/4.7 kΩ).

2. Input resistance: `Rin = 2.20 kΩ` at the virtual earth — source loading rises as resistors shrink.

3. Input current at Vin = 1 V: `I = 1/2200 = 0.4545 mA` versus 0.2128 mA in Example A.8 values.

4. Output swing audit: Vin peak 1.50 V demands −15 V output — beyond ±12 V class rails; the stage clips at the rail (see the clipping-awareness extended study in the deep dives).

**Engineering check:** Resistor scaling trades source loading against noise and bias-current offsets. Ratios set gain; absolute values set loading. Examinations test both sentences separately. ✓

### Extended study: follower as buffer `[Combined BEEE Bridge]`

Voltage follower (gain +1.0000, RF = 0) presents output impedance near zero for downstream loading.
Sensor chains (Section A.5.5 extended study) place followers between high-resistance sensors and lossy loads — divider stiffness preserved by buffering.
Buffer input resistance reaches op-amp input class (megohms), ending the loading conversation of Example A.17 at the system level.

### Extended study: follower transfer drill `[Combined BEEE Bridge]`

**Worked Example A.21 — unity gain, decisively.**

**Problem:** Voltage follower (extended-study buffer below): input `Vin = 3.30 V` DC. Find the output voltage.

**Solution:**

1. `Output: Vout = (+1) × 3.30 = 3.30 V`.

2. Input current: op-amp input class (picoampere-to-nanoampere leakage on FET-input devices) — effectively zero for divider stiffness purposes (Example A.17 loading ladder terminated).

3. Output impedance: near-zero class; a 1 kΩ load draws 3.3 mA from the op-amp output stage, not from the sensor.

4. Buffer placement rule: follower directly after high-resistance sources (Example A.5 dividers, sensor bridges), before any long cable run.

**Engineering check:** Gain-of-one stages still slew-limit and rail-clip like every op-amp configuration: ±12 V class rails bound the Example A.19/A.20 swings alike. ✓

### Extended study: comparator versus amplifier `[Combined BEEE Bridge]`

Open-loop op-amp saturates rail-to-rail by input sign: a comparator, not an amplifier.
Schmitt triggers add hysteresis so noise cannot chatter the output near threshold crossings.
ADC inputs (digitisation beyond bridge scope) depend on such disciplined thresholds.
Negative feedback (all Section A.3 configurations) is what converts the same silicon into linear service.

### Extended study: follower drive current `[Combined BEEE Bridge]`

**Worked Example A.22 — buffer delivering load current.**

**Problem:** Follower of Example A.21 (`Vin = 3.30 V`) loaded with `RL = 1 kΩ` to ground. Find the load current and the op-amp output current.

**Solution:**

1. Load current drawn from op-amp output: `I = 3.30/1000 = 0.0033 A` (3.30 mA).

2. Sensor side still supplies only op-amp input leakage class currents — the buffer's purpose quantified.

3. Output-stage dissipation (linear service, ±12 V rails): `(12 − 3.3) × 0.0033 = 0.0287 W` class for the positive half; thermal arithmetic parallels Chapter 9 loss staging.

**Engineering check:** Short-circuit protection in real op-amps limits this current internally; bridge scope stops at Ohm-law load current. ✓

### Extended study: rail headroom bookkeeping `[Combined BEEE Bridge]`

Every Example A.8–A.21 output must fit inside rails minus headroom (typically 1–2 V for non-rail-to-rail devices).
Summer Example A.19: −2.0000 V output on ±12 V rails leaves 10 V headroom — comfortable.
Inverter Example A.20 clipping case (−15.0000 V demanded) violates headroom on both polarities' peaks.
Rail-to-rail output stages shrink headroom to millivolts at doubled cost class. Datasheet literacy decides.

## A.6 Appendix summary

- Diode drop ≈0.7 V (Si), ≈2 V (LED). Rectifier averages: half-wave `V_m/π`, full-wave `2V_m/π`.
- BJT: `I_C = β I_B`. CE gain ≈ `-g_m R_C`.
- Op-amp inverting gain: `-R_f/R_in`.
- Binary weights 8-4-2-1. Gates: AND, OR, NOT and combinations.

## A.7 Problems

- **PA.1** 12 V, silicon diode, 560 Ω series. Find diode current. `[B]`
- **PA.2** Supply 9 V, LED drop 2 V. Find series resistance for 21.2121 mA LED current. `[B]`
- **PA.3** Full-wave rectifier, secondary peak 170 V. Find ideal DC average. `[B]`
- **PA.4** `β = 50`, `I_B = 40 µA`. Find `I_C`. `[B]`
- **PA.5** Inverting op-amp: `R_f = 47 kΩ`, `R_in = 4.7 kΩ`, input 1.2 V. Find output. `[B]`
- **PA.6** Inverting op-amp: `R_f = 33 kΩ`, `R_in = 2.2 kΩ`. Find gain. `[B]`
- **PA.7** Convert binary 1011 to decimal. `[A]`
- **PA.8** Half-wave rectifier, peak 60 V. Find ideal DC average. `[B]`
- **PA.9** Bias `I_C = 2 mA`, `V_T = 25 mV`. Find `g_m` in mS. `[C]`
- **PA.10** With `g_m` from PA.9 and `R_C = 1000 Ω`, find CE voltage gain. `[C]`

Answers are in Appendix C.

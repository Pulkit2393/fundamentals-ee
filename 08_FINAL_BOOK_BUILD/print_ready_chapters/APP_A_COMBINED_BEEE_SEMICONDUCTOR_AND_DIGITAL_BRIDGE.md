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

```
12 V source -> 560Ω -> silicon diode -> return
Q-point: load line vs diode curve (VD≈0.7V conducting)
```

Plan: assume conducting (0.7 V), solve, verify current positive.


**Solution:**

1. `I = (12 - 0.7)/560 = 0.0202 A = 20.2 mA`.

2. Ideal-diode approximation (0 V drop) would give 21.4 mA.

**Engineering check:** The 0.7 V correction matters at low voltages. ✓

**Common trap:** 0.7 V is the conducting drop at mA bias — verify ID > 0 after solving. (See also the Common Errors Clinic, Section A.5.)

![Figure A.1: Diode current-voltage characteristic](../../06_BOOK_ASSETS/figures/fig16_diode_iv.png)


**Worked Example A.2 — diode small-signal resistance does real work.** A diode is biased at `I_D = 1.00 mA` (DC). A small AC source `100 mV rms` drives it through `475 Ω`. Find the small-signal (incremental) resistance and the AC voltage appearing across the diode.

```
diode biased ID=1.00mA; AC 100mV via 475Ω
small-signal: rd=VT/ID=25Ω in AC divider (DC bias separate)
```

Plan: tangent resistance at the bias point prices the AC increment.

**Plan:** DC bias sets the operating point; the AC signal is small enough that the exponential only needs its tangent — superposition of DC bias point + linear AC model.

**Solution:**

1. `r_d = V_T/I_D = 25 mV/1.00 mA = 25.0 Ω`.
2. AC divider: `v_d = 100 mV × r_d/(475 + r_d) = 100 × 25/500 = 5.00 mV rms`.

**Engineering check:** reversing roles — the same 25 Ω with a 475 Ω load would pass almost all AC voltage to the load. The diode here is a *bias-set* attenuator: change `I_D` and `r_d` (hence attenuation) changes inversely. **Common trap:** using `r_d` for DC voltage drop (`V_D ≈ 0.7 V` is the DC exponential, not `I_D·r_d = 25 mV`). Small-signal resistance prices increments only.

### A.1.2 LED and seven-segment display

Light-emitting diodes emit when forward current recombines carriers. Red LEDs drop about 2 V. Series resistance sets current. Seven-segment displays arrange eight LEDs as digit segments. Common-cathode and common-anode pinouts differ. Current-limiting resistors are mandatory per segment group.

**Worked Example A.3 — LED resistor.**

**Problem:** 5 V supply, LED drop 2.0 V, target current 20 mA. Find the series resistor value and check its dissipation rating.

```
5V --- R --- LED (2.0V drop) --- return
R drops (5 − 2.0) V at 20 mA; check P = I²R rating with margin
```

Plan: resistor absorbs the leftover voltage at target current.


**Solution:**

1. `R = (5 - 2.0)/0.02 = 150 Ω`.

**Engineering check:** Resistor dissipation: `I^2R = 0.020^2 × 150 = 0.06 W`. A quarter-watt part is ample. ✓

![Figure A.2: Bridge rectifier and full-wave output](../../06_BOOK_ASSETS/figures/fig27_bridge_rectifier.png)


### A.1.3 Rectifiers

Half-wave rectification keeps one polarity half-cycle. Average output over a cycle is `V_m/π`. Full-wave keeps both half-cycles. Average is `2V_m/π`.

**Common trap:** resistor dissipation needs margin (≥2×) at target current. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.4 — rectifier averages.**

**Problem:** Secondary peak 100 V. Find the half-wave and full-wave DC average voltages.

```
secondary peak 100 V: half-wave avg = Vm/π; full-wave = 2Vm/π
(ideal diodes, no load filtering)
```

Plan: averages from the rectified sine areas.


**Solution:**

1. Half-wave: `V_dc = 100/π = 31.831 V`.

2. Full-wave: `V_dc = 200/π = 63.662 V`.

**Engineering check:** Diode drops (2 × 0.7 V full-wave) reduce real values slightly. ✓

**Common trap:** half-wave average Vm/π vs full-wave 2Vm/π — count the humps. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.5 — diode load line (graphical solution).**

**Problem:** A silicon diode in series with 1 kΩ across a 5 V source. Find the operating (Q) point graphically from the load line and the diode curve point VD = 0.70 V.

```
5 V -> 1kΩ -> diode: load line ID=(5−VD)/1k vs exponential curve
Q-point at VD=0.70V operating region
```

Plan: intersect load line with diode characteristic graphically.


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

**Common trap:** load-line intersection, not V=IR through the diode curve origin. (See also the Common Errors Clinic, Section A.5.)

## A.2 Bipolar junction transistor `[Combined BEEE Bridge]`

### A.2.1 Structure and biasing

An NPN transistor stacks N-P-N regions. Emitter injects carriers. Base controls flow. Collector collects. Forward-active bias: emitter-base forward, collector-base reverse. Small base current `I_B` controls large collector current `I_C`. Current gain is `β = I_C/I_B` (typically 50 to 300). Total emitter current: `I_E = I_C + I_B`.

**Worked Example A.6 — current gain.**

**Problem:** `β = 100`, `I_B = 20 µA`. Find the collector current IC (and emitter current IE).

```
BJT bias: β=100, IB=20µA
IC = β·IB; IE = IC + IB = (β+1)·IB
```

Plan: gain definitions directly; IE exceeds IC by IB.


**Solution:**

1. `I_C = 100 × 20 µA = 2 mA`.

2. `I_E = 2.02 mA`.

**Engineering check:** Emitter current must exceed collector current by exactly the base current: 2.02 mA = 2 mA + 20 µA, and β = 100 is recovered as 2 mA/20 µA ✓.

![Figure A.4: BJT common-emitter circuit](../../06_BOOK_ASSETS/figures/fig17_bjt_ce_circuit.png)


### A.2.2 Transistor as amplifier and as switch

As amplifier (CE configuration), small base variations modulate collector current. Voltage gain is approximately `-g_m R_C` with `g_m = I_C/V_T`, `V_T ≈ 25 mV`.

**The two small-signal models (drawn, so the formulas stop being memorised).** Both linearise the same junction at the bias point; they differ only in which current is the independent variable.

```
HYBRID-pi model (input: v_be)                T-model (input: i_e)
      i_b                                     i_e
  B o---+---+--+ C                            B o---+---v_be---+---+
        |   |  |                              |   re' = VT/IE  |
       r_pi gm*v_be  ro                       +---+---+        |
        |   v          (dependent current    ie flows through re'
  E o---+---+--+ E     gm*v_be, C to E;       E o---+---+--------+
        r_pi = beta/gm                       alpha*ie source C->E
        ro = VA/IC (Early, often neglected)
```

- **Hybrid-π:** base current develops `v_be` across `r_π = β/g_m`; collector responds with dependent source `g_m·v_be`. Voltage gain (emitter bypassed): `A_v = −g_m·R_C` — read straight off the diagram (v<sub>be</sub> × g<sub>m</sub> = i<sub>c</sub>, × R<sub>C</sub>). Output resistance `r_o = V_A/I_C` models Early effect; neglect unless `R_C` rivals it.
- **T-model:** emitter current flows through `r_e' = V_T/I_E`; collector current is `α·i_e`. Same gain: `A_v = −α·R_C/r_e'` (and `g_m = α/r_e'` — no extra α anywhere). Input resistance at the base: `R_in(base) = (β+1)·(r_e' + R_E)` with extrinsic `R_E` unbypassed — the emitter resistance reflected to the base by the current ratio `(β+1)`. Worked Example A.13 prices exactly this reflection.

As switch, the transistor drives between cutoff (off) and saturation (on). That switching view is exactly how digital inputs are driven.

**Common trap:** IE = IC + IB = (β+1)IB — the +1 is the whole emitter-current point. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.7 — CE voltage gain.**

**Problem:** Bias current `I_C = 1 mA`, collector resistor `R_C = 2200 Ω`, emitter fully bypassed. Find the transconductance gm and the voltage gain.

```
CE stage: gm=IC/VT at IC=1mA, RC=2.2kΩ, emitter bypassed
Av = −gm·RC (hybrid-pi readout)
```

Plan: transconductance times collector load, sign = inversion.


**Solution:**

1. `g_m = 0.001/0.025 = 0.04 S = 40 mS`.

2. Collector resistor `R_C = 2200 Ω`.

```
Gain: A_v = -g_m·R_C = -40×10^-3 × 2200 = -88 (equivalently -α·R_C/r_e'
with r_e' = 25 mV/I_E: g_m already carries I_C, so no α factor
multiplies g_m again — Worked Example A.11 and Worked Example A.14 price
the α correction on the r_e' form)
```

3. Minus sign means output is inverted relative to input.

**Engineering check:** At `I_C = 2 mA`, `g_m` doubles to 80 mS and gain with 1 kΩ load becomes -80. ✓

**Common trap:** Av = −gmRC (gm already carries IC; no extra α factor). (See also the Common Errors Clinic, Section A.5.)

![Figure A.3: Op-amp inverting and non-inverting configurations](../../06_BOOK_ASSETS/figures/fig18_opamp_inverting.png)


## A.3 Operational amplifiers `[Combined BEEE Bridge]`

An op-amp is a high-gain differential amplifier block. With negative feedback, gain is set by external resistors. Inverting amplifier gain:

```
A_v = -R_f / R_in
```

Non-inverting gain is `1 + R_f/R_1`. Ideal rules: inputs draw no current; driven inputs hold equal voltage (virtual earth at the inverting input). The equality is derived, not postulated: the op-amp output obeys `vo = AOL·(v+ − v−)` with `AOL` finite but huge (10<sup>5</sup>–10<sup>6</sup>).

Under negative feedback the loop drives `(v+ − v−) = vo/AOL` toward zero — e.g. `vo = 10 V` with `AOL = 10^5` leaves only 0.1 mV across the inputs, which is virtual earth to every bench accuracy that matters. Positive feedback reverses the argument and saturates instead; that contrast is the whole stability story in one line.

**Worked Example A.8 — inverting gain.**

**Problem:** `R_f = 100 kΩ`, `R_in = 10 kΩ`. Find the voltage gain.

```
op-amp inverting stage: Rin=10kΩ to virtual earth, Rf=100kΩ feedback
Av = −Rf/Rin (virtual-earth derivation, Ch. A.3)
```

Plan: input current through Rin flows entirely in Rf.


**Solution:**

1. Gain: `-100/10 = -10`.

2. Input 0.5 V gives output `-5 V`.

3. Saturation at supply rails limits real output.

**Engineering check:** Check supplies before trusting gain arithmetic. ✓

### A.3.1 Integrator and differentiator

The ideal op-amp integrator (input resistor `R`, feedback capacitor `C`) has gain `−1/(jωRC)`: its magnitude rolls off at −20 dB/decade at every frequency, crossing unity gain at `fc = 1/(2πRC)`. The practical lossy integrator shunts `C` with a feedback resistor `Rf`, giving a finite low-frequency plateau gain `−Rf/R` below the pole `fp = 1/(2πRfC)`; it integrates only above `fp`, which is where drift and saturation are tamed.

The ideal differentiator swaps `R` and `C` (gain `−jωRC`, output `vo = −RC·dvin/dt`); a small series input resistor caps its high-frequency gain at `−Rf/Rin` in practice, because otherwise gain-bandwidth, noise gain and stray input capacitance dominate long before the ideal +20 dB/decade rise survives. As frequency grows without bound the ideal integrator gain tends to zero like `1/f`; real circuits stop falling when GBW and feedthrough take over.

**Common trap:** inverting gain sign comes from virtual-earth current direction, not from the formula alone. (See also the Common Errors Clinic, Section A.5.)

## A.4 Digital electronics foundations `[Combined BEEE Bridge]`

### A.4.1 Binary numbers and codes

Digital signals take two values: 0 and 1. Binary weights are powers of two: 8, 4, 2, 1 for four bits. `1011_2 = 8 + 0 + 2 + 1 = 11_10`.

### A.4.2 Logic gates

AND outputs 1 only when all inputs are 1. OR outputs 1 when any input is 1. NOT inverts its input. NAND, NOR and XOR combine these primitives. Truth tables define each gate completely. CMOS gates draw near-zero static power. Logic families interface rules (voltages, fan-out) belong to electronics courses. BEE bridge scope stops at truth tables, number systems and gate identities.

### A.4.3 MOSFET switch and CMOS inverter `[Combined BEEE Bridge]`

The enhancement MOSFET is a voltage-controlled switch: gate insulated from the channel, so steady gate current is (ideally) zero and drain current is set by gate voltage above threshold. As a switch it drops millivolts when on and blocks the supply when off, dissipating appreciable power only during transitions. Pair a P-channel device (source to +VDD) with an N-channel device (source to ground), gates tied as one input, drains tied as output: the CMOS inverter. Input high turns the N-device on and the P-device off, pulling output low; input low reverses both.

Between transitions one device is always off, so static power is leakage-scale — the reason CMOS dominates digital integration. Truth table: Vin 0 → Vout 1; Vin 1 → Vout 0 (logic levels, not volts, in the digital abstraction). Quantitative device equations (the bridge's one MOSFET model): with `k = μCox(W/L)` and threshold `Vth`, triode: `ID = k[(VGS − Vth)VDS − VDS^2/2]` (`VDS < VGS − Vth`); saturation: `ID = (k/2)(VGS − Vth)^2(1 + λVDS)` (`VDS ≥ VGS − Vth`, `λ` the channel-length modulation). On-resistance in deep triode is `≈ 1/[k(VGS − Vth)]` — the "millivolts when on" of the switch picture, with its controlling variables named.

**Worked Example A.9 — enhancement MOSFET as switch and as amplifier.** `V_th = 2.00 V`, `k = 2.00 mA/V^2` (λ ≈ 0), `V_DD = 10.0 V`, `R_D = 2.00 kΩ`. (a) Switch ON: `V_GS = 10.0 V` — find `r_DS(on)` and `V_DS`. (b) Amplifier bias: `V_GS = 3.00 V` — verify the region, then find `I_D`, `V_DS`, `g_m` and gain.

```
MOSFET: Vth=2V, k=2mA/V², VDD=10V, RD=2kΩ
(a) VGS=10V switch: rDS(on)=1/[k(VGS−Vth)] triode
(b) VGS=3V: saturation ID=(k/2)(VGS−Vth)², gm, Av=−gmRD
```

Plan: (a) on-resistance; (b) assume saturation then verify inequality.

**Plan:** (a) deep triode → on-resistance formula. (b) assume saturation, compute, then *verify* the saturation inequality.

**Solution:**

(a) `r_DS(on) ≈ 1/[k(V_GS − V_th)] = 1/[2.00 mA/V^2 × 8.00 V] = 62.5 Ω`. Current `I_D ≈ V_DD/(R_D + r_DS(on)) = 10.0/2062 = 4.85 mA`; `V_DS = I_D × 62.5 = 0.303 V` — millivolts-scale drop, as a switch should (check triode: `0.303 < V_GS − V_th = 8` ✓).

(b) Saturation guess: `I_D = (k/2)(V_GS − V_th)^2 = 1.00 mA/V^2 × (1.00 V)^2 = 1.00 mA`. Then `V_DS = 10.0 − 1.00 mA × 2.00 kΩ = 8.00 V ≥ V_GS − V_th = 1.00 V` ✓ saturation confirmed. `g_m = k(V_GS − V_th)(1 + λV_DS) ≈ 2.00 mA/V`; gain `A_v = −g_m·R_D = −4.00`.

**Engineering check:** (a) dissipation while ON: `V_DS·I_D ≈ 1.47 mW` vs (b) bias dissipation `V_DS·I_D = 8.00 mW` — switches burn least when fully on or fully off. **Common trap:** computing (b) gain without verifying saturation first; if `V_DS` came out below `V_GS − V_th`, the formula `A_v = −g_m R_D` would be fiction (triode gain is far lower).



### A.4.4 Divider bias worked

**Worked Example A.10 — divider bias point (compact drill).**

**Problem:** 12 V, divider 47k/10k, `RE = 1 kΩ`, β = 100, VBE = 0.7 V. Loaded VB, IB, IC.

```
12V --- 47k ---+--- base B
               | 10k      (Thevenin: VB,th, Rth at base)
  gnd ---------+   E via RE=1k to gnd; C via RC
```

Plan: Thevenin the divider, then base loop with VBE drop.


**Answer:** `VB,th = 2.1053 V` behind `Rth = 8.2456 kΩ`; `IB = 12.9 µA`, `IC = 1.2863 mA`, `IE = 1.2992 mA`; `VB = 1.9992 V` (5% droop). Standing divider current 210.5 µA ≈ 16×IB — stiff.

**Engineering check:** Divider stiffness is the design lesson.
### A.4.5 Gain-bandwidth intuition

Op-amp gain-bandwidth product stays roughly constant for internally compensated amplifiers, but an inverting stage's bandwidth scales with its noise gain `1 + |Av|`, not with `|Av|` itself: gain −10 has noise gain 11 and gain −50 has noise gain 51, so the −10 stage carries `51/11 ≈ 4.64` times the bandwidth — close to five, and the difference is exactly why noise gain, not signal gain, is the design variable.

Emitter degeneration trades gain for the same conservation (Example A.17 arithmetic). Bridge scope: state the trade in one sentence. Device courses derive it from pole locations.












### A.4.6 Differential amplifier idea

Two-input differential stage outputs proportional to `V+ − V−` with common-mode rejection of shared interference. Instrumentation amplifiers chain three op-amps for high input impedance plus single-resistor gain setting. Sensor bridges (Section A.4.19 chains) terminate here: microvolt differentials become volt-level logic-ready signals. Common-mode rejection ratio (CMRR) grades interference immunity in decibels on datasheets. Bridge scope: configuration recognition and the subtraction formula.


### A.4.7 Rail headroom bookkeeping

Every op-amp example output must fit inside rails minus headroom (typically 1–2 V for non-rail-to-rail devices). Summer Worked Example A.16: −2.0000 V output on ±12 V rails leaves 10 V headroom — comfortable. The PA.7 case demanding −12.0 V violates headroom on ±12 V rails. Rail-to-rail output stages shrink headroom to millivolts at doubled cost class. Datasheet literacy decides.


### A.4.8 Transistor ratings landscape

Collector stands off supply plus inductive kick transients; VCEO/VCE ratings in datasheets bound safe operation. Base-emitter junctions tolerate only volts; reverse protection diodes guard careless drive circuits. Thermal resistance (junction-to-case-to-ambient chain) converts dissipation into temperature rise exactly like Chapter 1 conduction arithmetic. Safe-operating-area curves bound simultaneous voltage-current excursions, especially in linear service. Bridge scope: vocabulary and the thermal-chain analogy.


### A.4.9 Comparator versus amplifier

Open-loop op-amp saturates rail-to-rail by input sign: a comparator, not an amplifier. Schmitt triggers add hysteresis so noise cannot chatter the output near threshold crossings. ADC inputs (digitisation beyond bridge scope) depend on such disciplined thresholds. Negative feedback (all Section A.3 configurations) is what converts the same silicon into linear service.


### A.4.10 Temperature sensitivity and diode drift

Diode and BJT voltages drift with temperature. Silicon pn forward voltage falls roughly 2 mV per °C rise. Leakage current doubles roughly every 10 °C. Compensation diodes and emitter degeneration fight that drift. Bridge scope flags the effect; device courses quantify it.

A 25°C rise shifts a silicon diode drop by roughly −50 mV. Bias networks with emitter degeneration absorb analogous BJT VBE drift by holding IE steadier than VBE. Diode-connected transistor temperature sensors exploit the drift law deliberately (PTAT cores in IC sensors). Bridge scope: sign, magnitude order, one compensation idea.



### A.4.11 How to use this appendix

Students from combined BEEE syllabi will recognise Sections A.2-A.4 immediately. Pure-BEE students should read for orientation only. Assessment scope still follows their own university tag. Nothing in this appendix replaces dedicated electronics courses.


### A.4.12 Concept check

**Q1.** Diode forward drop (Si)? **Answer:** About 0.7 V.
**Q2.** Ideal op-amp input current? **Answer:** Zero.
**Q3.** NOT gate output for input 1? **Answer:** 0.
**Q4.** Emitter resistor purpose? **Answer:** Bias stability (degeneration).

### A.4.13 CE amplifier gain worked `[Combined BEEE Bridge]`

**Common trap:** loaded divider: Thevenin resistance (47k∥10k) feeds the base loop. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.11 — small-signal gain.**

**Problem:** Emitter current IE = 0.5 mA. Thermal voltage 25 mV, β = 120. Find re', the voltage gain with RC = 4.7 kΩ (emitter fully bypassed), and Rin(base).

```
bypassed CE: IE=0.5mA, VT=25mV, β=120, RC=4.7kΩ
re'=VT/IE; Av=−RC/re' (α≈1); Rin(base)=(β+1)·re'
```

Plan: T-model readout — emitter resistance sets gain and Rin.


**Solution:**

1. Emitter resistance: `re' = 25/IE = 25/0.5 = 50 Ω` (with IE in mA).

2. Collector resistor RC = 4.7 kΩ, emitter fully bypassed (RE<sub>ac</sub> = 0).

```
Voltage gain: Av = −α·RC/re' = −(120/121) × 4700/50 = −93.22 ≈ −94 (the
bare −RC/re′ form drops α; keep it only when β ≫ 1 is stated)
```

3. Negative sign: collector swings opposite the base.

4. Input resistance at base (bypassed): `Rin(base) = (β+1)·re' = 121 × 50 = 6050 Ω` (6.05 kΩ) — emitter resistance `re'` reflects to the base multiplied by `(β+1)`, not `β`, because base current is `IE/(β+1)`.

5. Bias stability (Section A.4.4) guarantees IE stays near design despite β spread.

6. Emitter bypass capacitors remove RE from AC gain while keeping DC stability.

7. That split (DC bias vs AC gain paths) is the core design trick.

**Engineering check:** Saturation clipping caps undistorted swing at the quiescent point. ✓

### A.4.14 Logic families: CMOS and TTL

CMOS: complementary MOSFETs, near-zero static current, rail-to-rail swings. TTL legacy: bipolar loads with defined thresholds; largely historical now. LVCMOS and 1.8 V/3.3 V rails dominate embedded interfacing. Noise margins shrink as supplies fall. Input thresholds sit near half-supply (CMOS) with wide forbidden zones. Never tie inputs floating: leakage plus noise equals random states. Pull-ups/pull-downs define idle states deterministically. Level shifting connects unlike families safely. Microcontroller pins announce thresholds in datasheets; read them before wiring. Bridge scope: state conventions and safe practices; device courses quantify timing.


### A.4.15 LEDs, photodiodes and optoisolators

LED forward voltage depends on semiconductor bandgap (colour). Red ≈ 1.8 V, green ≈ 2.2 V, blue/white ≈ 3.2 V class. Series resistor sets current: `R = (Vsupply − Vf)/If`. Example: 9 V supply, red LED at 10 mA: `R = (9 − 1.8)/0.010 = 720 Ω`. Photodiodes reverse-operate as light-controlled current sources. Solar cells are photodiodes harvesting power (Section 12.7 survey). Optical isolators pair LED with photodiode for galvanic signal crossing. Indicator and sensing roles dominate bridge awareness. Brightness follows current, not voltage. Never drive LEDs from stiff voltage sources directly.


### A.4.16 Combinational logic essentials

Enumerate all input combinations row by row. AND: output 1 only when all inputs 1. OR: output 1 when any input 1. XOR: output 1 when inputs differ. NAND and NOR are universal: either alone builds all others. De Morgan: `NOT(A AND B) = (NOT A) OR (NOT B)`. Minimisation (Karnaugh maps) is beyond bridge scope but named for recognition. Combinational outputs depend only on present inputs; sequential circuits remember. Flip-flops (memory elements) belong to the sequential family. Bridge scope ends at confident truth-table reading.

### A.4.17 Capacitor-input filter ripple `[Combined BEEE Bridge]`

**Common trap:** Rin(base) = (β+1)(re′ + RE) — RE reflected, not added raw. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.12 — ripple sizing (compact drill).**

**Problem:** Full-wave, load 100 mA, reservoir 470 µF (ripple at 100 Hz). Peak-to-peak ripple.

```
full-wave rectifier + reservoir: Iload=100mA, C=470µF, ripple 100Hz
ΔV ≈ I/(2fC) discharge between peaks
```

Plan: charge lost per half-cycle divided by capacitance.


**Answer:** `Vr(pp) = I/(2fC) = 2.1277 V`; DC ≈ peak − Vr/2. Halve ripple by doubling C or halving I; capacitor ripple-current rating often binds first.

**Engineering check:** Capacitor size is set by load current and allowable ripple, in that order.
### A.4.18 Transistor as a switch

The same BJT serves two masters. As amplifier it idles mid-load-line for linear swing. As switch it slams between cutoff and saturation for minimal dissipation. Saturation voltage `VCE(sat)` near 0.2–0.3 V times collector current gives on-state loss. Storage time delays turn-off from saturation; Baker clamps and Schottky transistors shorten it.

Base drive `IB = IC/forced-beta` (10 in switching design) guarantees saturation across device spread. MOSFET switches displaced BJTs in most power roles for gate-drive simplicity. Bridge scope: state the two operating philosophies and the forced-beta rule. Relays, displays and motor interfaces all switch transistors this way daily.


### A.4.19 Sensor signal chains

Resistive sensor → divider (Section A.4.4 divider arithmetic) → buffer (gain +1 follower) → scaling amplifier (Example A.6 gains) → ADC or meter. Each stage's input impedance protects the previous stage's calibration. Loading errors (Appendix B on meter loading) apply identically. Offset errors accumulate: zero the chain with a known input before recording signals. Shielding and twisted pairs guard microvolt nodes against mains pickup. Bridge students will design these chains; pure-BEE students recognise the architecture in instruments (Chapter 12).

### A.4.20 Bias stiffness check

**Common trap:** ripple ΔV ≈ I/(2fC) for full-wave (100 Hz discharge rate on 50 Hz mains). (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.13 — bias stiffness check (compact drill).**

**Problem:** Divider bias of Example A.10 (`VB,th = 2.1053 V`, `Rth = 8.2456 kΩ`, `RE = 1 kΩ`), β = 50/100/200. IB, IC, VB each; judge stiffness.

```
β=100, re'=25Ω, RC=2.2kΩ, divider 47k/10k, source 10kΩ, RE=470Ω
bypassed vs not: Rin(base)=(β+1)(re'+RE) collapses when RE bypassed
```

Plan: emitter resistance reflected ×(β+1); compare stage input fractions.


**Answer:** IC = 1.186 / 1.2863 / 1.3432 mA (−7.8% / +4.4% across 4:1 β spread) while IB moves 23.72 / 12.86 / 6.72 µA (3.5-fold); VB = 1.9097 / 1.9992 / 2.0499 V.

**Engineering check:** Stiff divider absorbs β variation into the base loop — the design intent.
### A.4.21 Amplifier input resistance `[Combined BEEE Bridge]`

**Common trap:** bypassing RE collapses Rin(base) by RE/(re′) — compare both cases. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.14 — base input resistance, bypassed versus not (compact drill).**

**Problem:** β = 100, `re' = 25 Ω`, RC = 2.2 kΩ, divider 47k/10k, source 10 kΩ, RE = 470 Ω. Rin(base) and gain bypassed vs unbypassed; stage Rin and delivered fractions.

```
base <- Rin(base) = (β+1)(re' + RE)   re'=25Ω, RE=470Ω or bypassed (0Ω)
stage input = divider (47k∥10k) ∥ Rin(base); source 10k sees the
fraction
```

Plan: emitter resistance reflected ×(β+1); compare stage input fractions.


**Answer:** Bypassed: `Rin(base) = (β+1)re' = 2525 Ω`, `Av = −87.13`. Unbypassed: `49995 Ω`, `Av = −4.40`. Stage (divider ∥ base): `1.9331 kΩ` / `7.0782 kΩ`; delivered from 10 kΩ source: 16.20% / 41.45%.

**Engineering check:** Rin(base) and Av share the `(re' + RE)` term — spot it and algebra halves.
### A.4.22 Full-wave ripple factor `[Combined BEEE Bridge]`

**Common trap:** diode drops subtract from peak before averaging (two diodes in bridge). (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.15 — ripple quality numbers (compact drill).**

**Problem:** Bridge (no filter) on 110 V rms, 1.4 V total diode drop. Vdc and ripple factor (conduction-angle integral).

```
bridge rectifier, no filter: 110V rms − 1.4V diode drop
Vdc=(2Vm/π)−drop correction; ripple factor from conduction-angle
integral
```

Plan: average of rectified sine with drop-corrected peak.


**Answer:** `θ0 = sin^-1(1.4/155.5635) = 0.00900 rad`; `Vdc = 97.6 V`, `Vrms = 109 V`, ripple factor `0.4903` (half-wave 1.2114; ideal-diode 0.4834 — fixed drops coarsen the ratio at lower voltage).

**Engineering check:** State the ripple-factor definition with every quoted figure.
### A.4.23 Summer and buffer worked

**Common trap:** summing amp: currents through Rin/Rf sum at virtual earth (sign negative). (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.16 — two inputs, one output (compact drill).**

**Problem:** Summer: `RF = 10 kΩ`; V1 = 1 V via 10 kΩ, V2 = 2 V via 20 kΩ. Output voltage.

```
summing amp: RF=10kΩ; V1=1V via 10kΩ, V2=2V via 20kΩ to virtual earth
Vout = −RF(V1/R1 + V2/R2)
```

Plan: currents sum at the virtual-earth node into Rf.

**Answer:** `Vout = −(10/10)(1) − (10/20)(2) = −2 V` by superposition at the virtual earth; rails ±12 V class clip at ~6× these inputs.

**Engineering check:** Scaling summers weight channels by resistor ratios.

**Common trap:** virtual-earth summing holds only while the op-amp output stays within the rails. (See also the Common Errors Clinic, Section A.5.)

**Worked Example A.17 — buffer delivering load current (compact drill).**

**Problem:** Follower (`Vin = 3.30 V`) loaded with `RL = 1 kΩ`. Load current and op-amp output current.

```
voltage follower (gain +1) driving RL=1kΩ from Vin=3.30V
op-amp output current = load current (feedback holds Vout=Vin)
```

Plan: follower supplies the load current itself — buffer action.


**Answer:** `Iload = 3.30 mA` from the op-amp output (input side still supplies only leakage-class currents); output dissipation ≈0.0287 W on ±12 V rails.

**Engineering check:** The buffer's purpose, quantified: current from the output stage, not the sensor.

**Common trap:** follower output current is supplied by the op-amp, not the source. (See also the Common Errors Clinic, Section A.5.)

## A.5 Common errors clinic

- **Op-amp open-loop thinking.** Negative feedback is the operating mode.
- **Logic level mixing.** TTL, CMOS and 5 V assumptions differ. Check datasheets.
- **BJT region confusion.** Saturation vs active regions flip gain assumptions.
- **Diode idealisation beyond scope.** 0.7 V is an approximation, not a law.


## A.6 Chapter summary

- Diode drop ≈0.7 V (Si), ≈2 V (LED). Rectifier averages: half-wave `V_m/π`, full-wave `2V_m/π`.
- BJT: `I_C = β I_B`. CE gain ≈ `-g_m R_C`.
- Op-amp inverting gain: `-R_f/R_in`.
- Binary weights 8-4-2-1. Gates: AND, OR, NOT and combinations.

## A.7 Problems

**Section A — conceptual.**

### Tier A — Foundation and physical intuition `[A]`

- **PA.1** Find the unity-gain (corner) frequency of an op-amp integrator with `R = 10 kΩ`, `C = 0.1 µF`. `[A]`
- **PA.2** State the cut-in (knee) voltage of a silicon diode and an ideal diode, and the approximate forward resistance above the knee. `[A]`
- **PA.3** Limiting case: as frequency → ∞, what does an ideal op-amp integrator gain tend to, and what practical effect then dominates real integrators? `[A]`
**Section B — standard.**

- **PA.4** Supply 9 V, LED drop 2 V, target LED current 20 mA. Find series resistance. `[B]`
- **PA.5** Full-wave rectifier, secondary peak 170 V. Find ideal DC average. `[B]`
- **PA.6** `β = 50`, `I_B = 40 µA`. Find `I_C`. `[B]`
### Tier B — Standard university mastery `[B]`

- **PA.7** Inverting op-amp on ±12 V rails: `R_f = 47 kΩ`, `R_in = 4.7 kΩ`, input 1.2 V. (a) Find the ideal output. (b) Can a standard non-rail-to-rail op-amp on ±12 V rails actually deliver it? State the required headroom and the approximately saturated output. `[B]`
- **PA.8** Inverting op-amp: `R_f = 33 kΩ`, `R_in = 2.2 kΩ`. Find gain. `[B]`
- **PA.9** Common-emitter stage: `β = 100`, `Ic = 1 mA`, `RC = 4.7 kΩ`, emitter fully bypassed. Find the midband voltage gain (VT = 25 mV). `[B]`
- **PA.10** Half-wave rectifier, peak 60 V. Find ideal DC average. `[B]`
- **PA.11** Summing amplifier: `Rf = 10 kΩ`, inputs 1 V and 0.5 V through 10 kΩ each. Find the output voltage. `[B]`
- **PA.12** Zener regulator: `Vs = 12 V`, series `R = 100 Ω`, `Vz = 5.1 V`, minimum zener current 5 mA. Find the minimum load resistance for regulation. `[B]`
- **PA.13** Differentiator: `R = 10 kΩ`, `C = 0.1 µF`, input ramp 2 V/ms (constant slope). Find the output voltage. `[B]`
- **PA.14** Half-wave rectifier: peak secondary 325.2691 V (230 V rms), silicon diode drop 0.7 V. Find approximate dc output voltage. `[B]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **PA.15** CE stage input resistance including bias divider: `R1 = 47 kΩ`, `R2 = 10 kΩ`, `β = 100`, `Ic = 1 mA`, `RE = 470 Ω` unbypassed (re = 25 Ω). Find Rin(stage). `[B]`
- **PA.16** Clipper levels: an ideal-diode clipper has +5 V and −5 V reference rails. Between which voltages does the output follow the input unchanged? `[B]`
**Section C — extension.**

- **PA.17** Derive the bypassed-emitter CE gain `Av = −gm·RC` from the small-signal model (state where RE goes when bypassed). `[C]`
- **PA.18** Design: choose RC for a bypassed-emitter gain of −200 with `Ic = 1 mA` (VT = 25 mV). `[C]`
- **PA.19** MOSFET region check: `V_th = 1.50 V`, `k = 1.00 mA/V^2` (λ ≈ 0), `V_DD = 12.0 V`, `R_D = 3.00 kΩ`, `V_GS = 4.00 V`. Find `I_D`, `V_DS`, state the operating region with the inequality checked, and give `g_m` and small-signal gain. `[C]`
- **PA.20** Diode small-signal check: a diode biased at `I_D = 2.00 mA` carries a `200 mV` rms AC signal through `487.5 Ω` series resistance. Find `r_d` and the AC voltage across the diode. `[C]`

Answers are in Appendix C.

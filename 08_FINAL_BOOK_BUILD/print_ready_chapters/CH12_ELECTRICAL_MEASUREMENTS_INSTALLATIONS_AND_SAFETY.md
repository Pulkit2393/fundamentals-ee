# Chapter 12 — Electrical Measurements, Installations and Safety

Measuring instruments, domestic installations, earthing. — meter connections, energy metering, protection devices.

### Why This Matters

A meter is never a silent observer: connected carelessly it loads the circuit, drops voltage, and reports the behaviour of the instrument instead of the machine. Choosing ranges, impedances, and connections is therefore measurement design, not clerical work. The same discipline scales up into installations: earthing that gives fault current a safe path, fuse and MCB coordination that clears faults before wiring cooks, and voltage-drop limits that keep far loads alive. This chapter turns circuit theory into measurements you can trust and wiring that protects people.

## 12.0 Measuring without disturbing

Every measurement instrument interacts with its circuit. A perfect ammeter would have zero resistance. A perfect voltmeter would draw zero current. Real instruments approximate those ideals by design. This chapter explains the two classic mechanisms, range extension, power and energy metering, then domestic installation practice. Bench procedures are staged in Appendix B (L12, L14–L16).

## 12.1 Moving-coil and moving-iron instruments

### 12.1.1 Permanent-magnet moving-coil (PMMC)

A coil sits in a permanent-magnet field. Current in the coil feels torque proportional to current. A control spring opposes rotation. Deflection angle is proportional to current. Scale is therefore linear. PMMC works accurately on DC. On AC the average torque is zero, so it reads zero. Temperature and stray fields affect it. It remains the laboratory DC standard movement.

**Derivation (PMMC deflection torque).** A coil of `N` turns, area `A`, carrying `i` in radial flux density `B` feels conductor force `F = B·N·i·l` per side; the torque about the spindle is `Td = N·B·A·i`. With a control spring of stiffness `ks`, equilibrium `ks·θ = Td` gives `θ = (N·B·A/ks)·i`: deflection proportional to average current, hence DC-correct and linear-scaled — the PMMC signature.

### 12.1.2 Moving-iron instruments

A soft-iron vane is drawn into a coil regardless of current direction. Torque is proportional to current squared. Deflection follows the square of rms current. The same instrument reads DC and AC correctly (rms). Scale is nonlinear, crowded at the low end. Moving-iron movements dominate switchboard AC measurement.

**Derivation (moving-iron deflection torque).** Torque from co-energy (Chapter 7, Section 7.6.2): at fixed current, `Td = ∂W'm/∂θ = (1/2)·i^2·dL/dθ`. No permanent magnet is involved, so the law follows `i^2` for either polarity — true RMS response on AC and DC alike — at the price of a square-law scale (`θ ∝ i^2` when `dL/dθ` is constant; shaped vanes vary `dL/dθ` with deflection to approach `θ ∝ i`) and the `dL/dθ` shaping that vanes provide.

### 12.1.3 Resistance burden

A voltmeter must draw little current. High movement resistance plus multiplier achieves that. An ammeter must drop little voltage. Low resistance plus shunt achieves that. Loading error follows when burden is ignored. Appendix B experiments quantify burden on real benches.

## 12.2 Range extension

### 12.2.1 Ammeter shunt

A low resistance `R_sh` in parallel diverts most current around the movement. For full-scale movement current `I_m`, range `I`, movement resistance `R_m`:

```
R_sh = I_m R_m / (I - I_m)
```

**Worked Example 12.1 — shunt design.**

**Problem:** Movement: `I_m = 1 mA`, `R_m = 50 Ω`. Desired range: 10 A. Find the shunt resistance for a 10 A range.

**Solution:**

1. `R_sh = 0.001 × 50/(10 - 0.001) = 0.0050005 Ω` (= 50/9999 Ω).

2. About five milliohms carries 9.999 A of the 10 A (shunt dissipation `9.999^2 × 0.0050005 ≈ 0.50 W` at full scale).

**Engineering check:** Shunt wattage rating must exceed `I_shunt^2 × R_sh` with margin. ✓

![Figure 12.1: PMMC versus moving-iron instrument principles](../../06_BOOK_ASSETS/figures/fig24_pmmc_vs_moving_iron.png)


### 12.2.2 Voltmeter multiplier

A high resistance in series limits movement current at full voltage.

```
R_mult = V/I_m - R_m
```

**Worked Example 12.2 — multiplier design.**

**Problem:** Movement: `I_m = 1 mA`, `R_m = 50 Ω`. Desired range: 250 V. Find the multiplier resistance for a 250 V range.

**Solution:**

1. `R_mult = 250/0.001 - 50 = 249950 Ω = 249.95 kΩ`.

2. Total voltmeter resistance is 250 kΩ.

**Engineering check:** At 250 V it draws `250/250000 = 1 mA`, exactly full scale. ✓

![Figure 12.2: Balanced Wheatstone bridge](../../06_BOOK_ASSETS/figures/fig25_wheatstone_bridge.png)


## 12.3 Wattmeter and energy meter

### 12.3.1 Dynamometer wattmeter

Two coils interact: current coil (series) and pressure coil (parallel). Average torque is proportional to `V I cos φ`. Deflection therefore reads average power directly. Connection polarity matters. Reversed pressure coil on lagging loads can drive the pointer backward. Chapter 6 two-wattmeter theory uses single-phase readings as building blocks.

**Worked Example 12.3 — single-phase wattmeter.**

**Problem:** `V = 230 V`, `I = 20 A`, pf 0.8. Find the wattmeter reading.

**Solution:**

1. `Reading: P = 230 × 20 × 0.8 = 3680 W`.

**Engineering check:** Limiting cases: at pf = 1 the meter would read V·I = 4600 W, and on a purely reactive load (pf = 0) it would read zero — the 0.8 factor sits correctly between ✓.

![Figure 12.3: Protective earthing and fuse/MCB trip curves](../../06_BOOK_ASSETS/figures/fig26_earthing_and_trip_curves.png)


### 12.3.2 Induction energy meter

An aluminium disc spins under two energised coils. Speed is proportional to power. Revolutions count energy through a meter constant `K` (rev/kWh):

```
Energy (kWh) = revolutions / K
```

**Worked Example 12.4 — disc revolutions.**

**Problem:** Meter constant `K = 1200 rev/kWh`. Disc makes 60 revolutions. Find the energy consumed.

**Solution:**

1. `Energy: 60/1200 = 0.05 kWh`.

2. At a steady 2 kW load, time taken is `0.05/2 h = 90 s`.

**Engineering check:** Utilities read the same constant disc count on every domestic meter. ✓

### 12.3.3 Wheatstone bridge for resistance measurement

Four arms form two dividers across a supply; a detector bridges their midpoints. Balance (zero detector current) occurs when the divider ratios match:

```
R1/R2 = R3/Rx
so Rx = R2·R3/R1
```

At balance the supply voltage and detector resistance drop out of the result, which is why null bridges measure resistance precisely with an uncalibrated detector.

**Worked Example 12.5 — bridge balance.**

**Problem:** Bridge arms `R1 = 100 Ω`, `R2 = 200 Ω`, `R3 = 47 Ω`, unknown `Rx` in the fourth arm. Find `Rx` at balance.

**Solution:**

1. Balance condition: `100/200 = 47/Rx`.

2. `Rx = 200 × 47/100 = 94 Ω`.

**Engineering check:** Ratios, not absolute voltages, set the null — a sagging supply moves both dividers together and leaves balance untouched. ✓

## 12.4 Domestic installations and protection

### 12.4.1 Wiring anatomy

A domestic supply brings phase and neutral to a distribution board. A main switch, energy meter, RCCB and branch MCBs/fuses follow. Ring or radial circuits feed socket outlets and lighting points. Conductor colours identify phase, neutral and earth. Circuit sizing follows load current with safety margin. Voltage drop limits conductor length for a given size. A commonly applied design limit is 5 percent of nominal voltage for power circuits, as used in Worked Example 1.16. The companion customary limit for lighting circuits is 3 percent.

### 12.4.2 Fuses and MCBs

A fuse melts when current exceeds rating for long enough. An MCB trips magnetically on short circuit and thermally on overload. Rating must exceed normal load current. Rating must stay below conductor damage current. That two-sided rule sizes every protective device.

**Worked Example 12.6 — fuse choice.**

**Problem:** A 2000 W heater on 230 V. Find the running current drawn.

**Solution:**

1. A 2000 W heater on 230 V draws `2000/230 = 8.70 A`.

2. Next standard rating above load: 10 A fuse.

**Engineering check:** Operating at 87 percent of rating leaves margin without oversizing wire protection. ✓

### 12.4.3 Earthing and touch voltage

Earthing connects exposed metalwork to the general mass of earth. During an insulation fault (a live conductor touching the metalwork) the fault loop runs source → line conductor → fault → earth path → back. A person touching the equipment bridges the same two points as the earth electrode, so body resistance `Rbody` stands in PARALLEL with earth-electrode resistance `RE` — not in series with it:

```
Ifault (TN-S) = Vph / [Rsource + Rline + (Rn ∥ (RB + (RE ∥ Rbody)))]
Ifault (TT) = Vph / [Rsource + Rline + RB + (RE ∥ Rbody)]
Vtouch (TT) = Ifault × (RE ∥ Rbody) ≈ Ifault × RE   (Rbody >> RE)
Vtouch (TN-S) = Ifault × (PE portion inside the installation)
Ibody = Vtouch / Rbody
```

Here `Rn` is the TN-S protective-earth return resistance and `RB` the source transformer's earth resistance in the TT loop (the TT fault returns through earth, electrode to electrode, never through a neutral conductor). In TT, low `RE` protects twice: it raises fault current so the breaker or RCD trips fast, and it keeps the touch voltage down to the `Ifault × RE` share. A high-resistance earth is doubly dangerous — touch voltage stays high while fault current may stay too small to trip an overcurrent device — which is why residual-current devices (Section 12.4.4) accompany earthing. **TN-S versus TT.** In a TN-S system the fault returns through a low-impedance protective-earth conductor (`Rext = 2.0 Ω` taken as the already-combined loop equivalent `Rsource + Rline + (Rn ∥ (RB + (RE ∥ Rbody)))`, with local electrode `RE = 0.5 Ω`): `Ifault = 230/2.0 = 115 A`, which trips a 16 A Type-B MCB magnetically in under 0.1 s, and the touch voltage is only the drop across the PE portion inside the installation.

In a TT earth-electrode system (`RE = 10 Ω` or `100 Ω`) the return path is the electrode itself: `Ifault` falls to `19.3 A` or `2.48 A` — neither trips a 32 A MCB — while `Vtouch` remains `191 V` to `225 V`, lethal and persistent. That contrast is why a TT electrode must be paired with a 30 mA RCD, which senses the imbalance directly and clears the fault in milliseconds. The quoted TT currents already include the source transformer's earth resistance `RB` inside the 2.0 Ω external-loop lump of Worked Example 12.7 (source + line + `RB`), so no further lowering applies beyond them; a larger `RB` would throw more of the 230 V drop outside the protected installation — one more reason the RCD, not the MCB, carries TT protection duty.

**Worked Example 12.7 — touch voltage versus earth resistance.**

**Problem:** Supply 230 V (phase to earth). Fault-loop resistance outside the body/earth parallel pair totals 2.0 Ω (in TT: source + line + source-transformer earth `RB`; the TN-S contrast in step 4 instead takes 2.0 Ω as the already-combined TN-S loop equivalent of Section 12.4.3). Body resistance 1000 Ω (dry skin). Find fault current, touch voltage and body current for RE = 10 Ω and for RE = 100 Ω.

**Solution:**

1. Parallel pair: at RE = 10 Ω, `RE ∥ Rbody = 10×1000/1010 = 9.901 Ω`; at RE = 100 Ω, `100×1000/1100 = 90.9091 Ω`.

2. RE = 10 Ω: `Ifault = 230/(2.0 + 9.901) = 19.3261 A`; `Vtouch = 19.3261 × 9.901 = 191.3478 V`; `Ibody = 191.3478/1000 = 191.35 mA`.

3. RE = 100 Ω: `Ifault = 230/(2.0 + 90.9091) = 2.4755 A`; `Vtouch = 2.4755 × 90.9091 = 225.0489 V`; `Ibody = 225.05 mA`.

4. The tenfold earth resistance barely changes touch voltage (fault current collapses in compensation) — but neither 2.48 A nor 19.3 A trips a 32 A overcurrent device, so 191–225 V touch voltage persists indefinitely without an RCD. Both TT fault currents trip a 30 mA RCD in tens of milliseconds, cutting exposure time to a survivable minimum. Contrast a TN-S system (2.0 Ω as the already-combined loop equivalent above, with `RE = 0.5 Ω`): `Ifault = 230/2.0 = 115 A` trips a 16 A Type-B MCB magnetically in under 0.1 s, with touch voltage only the PE-portion drop; only the TT cases above (19.3 A and 2.48 A, neither tripping a 32 A MCB) depend on the RCD.

**Engineering check:** Body current follows touch voltage over body resistance (191 mA vs 225 mA here): survival depends on trip speed, and low RE guarantees a trippable fault current. ✓

### 12.4.4 Residual-current protection awareness

An RCCB compares phase and neutral currents. Imbalance above threshold trips the circuit in milliseconds. It protects people where fuses cannot (small leakage currents). It complements, never replaces, earthing and overcurrent protection. Wet skin drops `Rbody` sharply, so the same fault touch voltage drives an even higher `Ibody = Vtouch/Rbody` when wet, and rapid 30 mA RCD disconnection becomes essential. Chapter problems quantify both cases.

## 12.5 Illumination note

Illuminance is luminous flux per unit area, unit lux. A point source obeys an inverse-square falloff with distance. Workshop lighting design starts from required lux and room geometry. Lamp efficacy (lumens per watt) sets installed power. Full lighting design belongs to building-services courses. BEE scope needs units, the inverse-square idea and efficacy awareness.

## 12.6 Electrical power sources survey

The sources-of-power survey covers primary-energy sources. Most sources end at the same place: a turbine or engine turning an alternator (Chapter 11), with only the prime mover and fuel differing. Solar photovoltaic and fuel cells are the exceptions: they generate DC directly, with power electronics interfacing them to AC grids.

- **Hydroelectric:** falling water spins turbines. Civil structure dominates cost. Output follows reservoir and river flow.
- **Thermal-steam:** coal, gas or oil raises steam for a turbine. Fuel handling and emissions dominate design.
- **Diesel and gas engines:** fast-starting reciprocating or turbine sets for peaking and standby duty.
- **Nuclear:** fission heat raises steam. High energy density, heavy regulation and waste duties.
- **Wind:** kinetic energy of moving air. Output follows weather; forecasting joins dispatch.
- **Solar photovoltaic:** light converts directly to DC electricity with no moving parts. Inverters interface to AC grids.
- **Fuel cells:** electrochemical reaction makes DC electricity and heat. Hydrogen or reformate is the usual fuel.
- **Tidal and geothermal:** tidal range or earth heat drives turbines where geography allows.
- **Cogeneration (CHP):** electricity and useful heat are produced together, lifting total efficiency.
- **Distributed generation:** generation embedded in distribution networks, from rooftop PV to small wind.

BEE scope needs recognition of each source, its prime mover, and its variability character. Dispatch priority, grid codes and market design belong to power-system courses.

## 12.7 Deep dives


### 12.7.1 Inverse-square illuminance worked

**Worked Example 12.8 — inverse-square illumination.**

**Problem:** Source intensity 400 cd. Distance 4 m, normal incidence. Find the illuminance at the bench.

**Solution:**

1. `E = I/d^2 = 400/16 = 25 lux`.

2. At 8 m: `400/64 = 6.25 lux` (quarter).

3. Doubling distance quarters illuminance.

4. Lamp placement and luminaire distribution therefore dominate lighting design.

**Engineering check:** Off-normal incidence multiplies by cosine of incidence angle. ✓



### 12.7.2 Pioneer spotlight: Kelvin

William Thomson, Lord Kelvin, built cable signalling and precision galvanometers. Compass and mirror galvanometer sensitivity underpinned telegraphy worldwide. Modern digital meters are his measurement philosophy miniaturised. Section 12.1.1 deflection principles descend from his instruments.

### 12.7.3 Common errors clinic

- **Burden ignorance.** Meter impedance perturbs the measured circuit.
- **CT secondary open-circuit.** Dangerous voltage. Never open in service.
- **Fuse reuse.** Blown fuses are replaced, never bridged.
- **Earth as afterthought.** Fault clearance depends on it.
- **Lux linear distance assumption.** Inverse-square always.

### 12.7.4 Estimating format recap

Estimate = quantities × schedule rates + contingency (20 points × Rs. 450, plus 10 percent contingency: Rs. 9900). Sanction levels split estimates by value; measurement books record executed quantities for billing. Running-cost estimates (energy-cost arithmetic) complete the life-cycle picture. The three-line format (quantity build-up, rate application, contingency statement) keeps the estimate auditable.





### 12.7.5 Earthing resistance awareness

Fault current must return through earth path to trip protection. High earth resistance limits fault current and prolongs danger. Combined earth plus neutral systems manage return paths deliberately. Electrode geometry, soil resistivity and moisture dominate resistance. Measurement by fall-of-potential belongs to installation practice. BEE scope: know why electrode maintenance matters.


### 12.7.6 Concept check

**Q1.** PMMC responds to? **Answer:** Average (DC) current.
**Q2.** Moving-iron responds to? **Answer:** RMS (AC or DC).
**Q3.** CT ratio example 800/5 means? **Answer:** 800 A primary gives 5 A secondary.
**Q4.** Illuminance unit? **Answer:** Lux (lm/m<sup>2</sup>).

### 12.7.7 Meter extension worked

**Worked Example 12.9 — Ayrton multi-range shunt.**

**Problem:** Movement: resistance `Rm = 50 Ω`, full-scale current `Ig = 1 mA` (50 mV full-scale PMMC movement). Design a two-range Ayrton shunt for 10 A and 100 A full-scale: find the section resistances and the worst-case dissipations.

**Solution:**

1. Topology: the movement sits across the whole series string `r1 + r2` (bottom common node to top node). On the 10 A range the main current enters at the top node, so the movement fraction is `(r1+r2)/(r1+r2+Rm) = 1 mA/10 A`, giving `r1 + r2 = 50/9999 = 0.0050005 Ω`.

2. On the 100 A range the main current enters at the tap between `r1` and `r2`: the movement fraction becomes `r1/(r1+r2+Rm) = 1 mA/100 A`, giving `r1 = 0.00050005 Ω` (`5/9999 Ω`). Hence `r2 = 0.0050005 − 0.00050005 = 0.00450045 Ω` (`5/1111 Ω`).

3. Worst dissipations: on the 100 A range `r1` carries `99.999 A`, so `P = 99.999^2 × 0.00050005 = 5.0004 W` (rate `r1` at 10 W class, manganin). On the 10 A range `r2` carries `9.999 A`, so `P = 9.999^2 × 0.00450045 = 0.45 W`.

4. One movement calibration serves both ranges: at full scale it always takes exactly 1 mA, and range switching never open-circuits the movement.

**Engineering check:** Fractions audit: each range sends exactly one part in `10^4` (10 A range) or `10^5` (100 A range) of the line current to the movement. ✓


### 12.7.8 Energy meter revolutions worked

**Worked Example 12.10 — revolutions to kilowatts.**

**Problem:** Meter constant: 1200 revolutions per kWh. The disc makes 120 revolutions in the 60 s observation. Find the average power.

**Solution:**

1. During a 60 s observation the disc makes 120 revolutions.

```
Energy: 120/1200 = 0.10 kWh
```

2. Elapsed time: `60 s = 1/60 h`.

3. Average power: `0.10/(1/60) = 6 kW`.

4. Stopwatch plus disc counting remains a legitimate laboratory power measurement.

5. Digital meters integrate internally to the same arithmetic.

6. Creep (slow rotation unloaded) indicates meter faults or leakage paths.

7. Testing laboratories verify constants against standard power sources.

**Engineering check:** Billing disputes reduce to this one multiplication, audited properly. ✓


### 12.7.9 Percentage error worked

**Worked Example 12.11 — percentage error.**

**Problem:** True voltage 5 V; instrument reads 4.90 V. Find the signed percentage error.

**Solution:**

1. Absolute error: `−0.10 V`.

2. Percentage error: `−0.10/5 × 100 = −2%`.

3. Accuracy class 1.0 means ±1 percent of full scale, not of reading.

4. A class-1 meter on 10 V range measuring 5 V can err ±0.1 V (±2 percent of reading).

5. Range selection is error selection.

6. Resolution, zero offset and loading add further terms.

7. Appendix B reports combine these into uncertainty statements.

**Engineering check:** Signed errors with units carry the lesson; unsigned magnitudes lose it. ✓

### 12.7.10 Fuse selection worked

**Worked Example 12.12 — heater circuit.**

**Problem:** Heater 2300 W at 230 V. Find the running current.

**Solution:**

1. Heater 2300 W at 230 V: running current `= 2300/230 = 10 A`.

2. Next standard fuse rating above running current (with margin practice): 16 A.

3. Wire must be rated above fuse rating (2.5 mm<sup>2</sup> copper ≈ 20 A class handles this).

4. Fuse protects wire first, appliance second. That hierarchy is non-negotiable.

5. Motor circuits use HRC or thermal-magnetic protection allowing starting surges.

6. Rewirable fuses invite dangerous field improvisation; HRC cartridges replaced them.

7. Disconnection time requirements for shock protection (0.4 s class rules) govern earthing.

**Engineering check:** Section 12.4.2 protection coordination is these comparisons, tabulated. ✓

### 12.7.11 Illumination design essentials

Utilisation factor: fraction of lamp lumens reaching the working plane. Depreciation (maintenance) factor derates for dirt and lamp ageing. Number of lamps: `N = (E × A)/(Φ_lamp × UF × MF)`.
**Worked Example 12.13 — installed lumens from target lux.**

**Problem:** Target 200 lux on 20 m<sup>2</sup>: lumens needed at plane `= 4000 lm`. With UF 0.6 and MF 0.8, find the installed lumens allowing for UF and MF.

**Solution:**

1. With UF 0.6 and MF 0.8: installed lumens `= 4000/(0.48) = 8333.3333 lm`.

2. Eight 1100-lumen lamps (8800 lm installed) meet it with margin.

3. Spacing-to-height ratios keep uniformity acceptable.

4. Glare control (shielding angles) guards comfort.

5. Stroboscopic effects on rotating machinery fittings demand attention near lathes.

**Engineering check:** Lighting design is photometry plus ergonomics, not bulb shopping. ✓

### 12.7.12 Illumination quantities recap

Luminous flux (lumens) measures total light output. Luminous intensity (candela) measures flux per steradian in a direction. Illuminance (lux) measures flux landing per square metre. The three quantities chain: source lumens → directional candela → surface lux. Section 12.7.1 inverse-square arithmetic is the last link. Luminance (cd/m<sup>2</sup>) measures perceived brightness of a surface and governs glare assessment.

Colour rendering and correlated colour temperature extend photometry into perception quality. Task lighting standards specify lux by activity: corridors tens of lux, offices hundreds, precision inspection near a thousand. Standard questions compute E = I/d<sup>2</sup> with cosine correction and luminaire counts with utilisation factors (Example 12.13). Both methods are in this chapter; label which one the question invokes.


### 12.7.13 Safe isolation sequence

Isolation, locking, proving dead, earthing applied, permit signed: the five-step sequence precedes hands-on work on presumed-live systems. Prove-dead testers are tested before and after use against a known live source (test-before-test principle). Insulated tools and rated gloves match voltage class; household gloves do not improvise onto 11 kV switchgear.

Residual-current devices are test-button checked on schedule, not assumed. Incident investigations repeatedly find skipped proving steps, not exotic physics failures. Appendix B B.0 safety rules are this audit culture at bench scale. Carry the habit: every energisation in this book was preceded by a verification sentence. Imitate it professionally.


### 12.7.14 Tariffs and load factor

Energy charges bill kWh consumed; demand charges bill maximum kVA drawn in any settlement window. Two consumers with identical kWh pay differently when one's peak is spiky. Load factor (average ÷ maximum demand) grades schedule flatness. High load factor amortises infrastructure best. Power-factor clauses (Section 4.8.13; Chapter 5) penalise lagging var carriage. Time-of-day tariffs shift discretionary load off peaks via price signals. Smart meters record interval data enabling all four mechanisms simultaneously. BEE scope: definitions and the kWh/kW separation drill of Example 12.10. Industrial energy audits begin from billing analysis before touching hardware.

### 12.7.15 Voltmeter multiplier worked

**Worked Example 12.14 — extending a milliampere movement.**

**Problem:** Movement: `Rm = 100 Ω`, full-scale `Ig = 0.5 mA`. Extend it to a dual-range voltmeter: 10 V and 50 V full-scale. Find both multiplier resistors and the sensitivity.

**Solution:**

1. Full-scale movement voltage: `Vg = 0.0005 × 100 = 0.05 V`.

2. Total multiplier resistance for each range (in a tapped cumulative string the added 50 V section is 80000 Ω):

```
R(10 V) = (10/0.0005) − 100 = 19900 Ω
R(50 V) = (50/0.0005) − 100 = 99900 Ω
```

3. Worst-case multiplier dissipation (50 V range): `I^2R = (0.0005)^2 × 99900 = 0.025 W` — any standard 0.25 W part suffices.

4. Sensitivity: `S = 1/Ig = 2000 Ω/V` on both ranges — check: total `20000 Ω / 10 V = 2000 Ω/V`; `100000 Ω / 50 V = 2000 Ω/V` ✓. Sensitivity is a movement property, range-independent.

5. Loading consequence (Appendix B Example B.2): modest sensitivity meters disturb high-resistance nodes. Electronic voltmeters break the trade with active input stages.

6. Dual of shunt extension (Example 12.9): series for volts, parallel for amps. State the dual explicitly in every answer.

**Engineering check:** at 50 V full-scale the chain current is exactly 0.5 mA; movement drops 0.05 V, multiplier drops 49.95 V. ✓


### 12.7.16 Insulation resistance testing

Megohmmeters test insulation resistance at elevated voltage (500 V class instruments), reading leakage through creepage and bulk paths. Insulation resistance falls with humidity, contamination and ageing; trending matters more than single readings. Cables under thermal ageing halve life per 8–10°C (Section 8.8.12 law, same chemistry). Earth-fault loops (Worked Example 12.7) fail safely only while insulation coordination holds. BEE scope: test purpose, trend habit, life law.


### 12.7.17 CT burden budget worked

**Worked Example 12.15 — burden budget.**

**Problem:** CT: secondary rated 5 A, burden class 10 VA. Find the permissible secondary loop impedance.

**Solution:**

1. Permissible loop impedance: `Zloop = VA/I^2 = 10/25 = 0.40 Ω`.

2. That budget must cover meter resistance plus both lead runs plus terminal joints.

3. Exceed it (long thin leads are the usual culprit) and ratio error grows, especially near fault multiples.

4. Protection cores demand accuracy at 10–20× rated current; metering cores at load currents. Mixing core purposes is a specification error.

**Engineering check:** Never open-circuit in service (Section 12.7.3 clinic): the 0.40 Ω budget collapses to infinite impedance and voltage surges. ✓

### 12.7.18 CT secondary readings

**Worked Example 12.16 — reading a 200:1 CT.**

**Problem:** CT 1000/5 A, ratio 200, burden class 10 VA (as in Worked Example 12.15). Find the secondary current for a 600 A primary and the permissible secondary loop impedance.

**Solution:**

1. Primary current 600 A → secondary `600/200 = 3 A`.

2. Panel ammeter scaled 0–1000 A primary reads via that 3 A secondary — dial multiplication by ratio is the operator's constant task.

3. Burden budget: 10 VA at 5 A rated secondary allows a total secondary loop impedance of only `10/5^2 = 0.40 Ω` (CT winding + leads + relay burden). At 3 A operating current the same 0.40 Ω loop absorbs just `3^2 × 0.40 = 3.6 VA`, inside rating — but the permissible loop impedance does not rise: accuracy class is guaranteed only within the rated burden at rated duty, so leads must keep the loop at or below 0.40 Ω however the load varies.

**Engineering check:** Ratio errors grow with burden and with current multiples beyond metering accuracy band — protection cores exist for the high multiples. ✓


### 12.7.19 Ninety-second energy count worked

**Worked Example 12.17 — ninety seconds of revolutions.**

**Problem:** Meter constant 1800 rev/kWh. Observation: 150 revolutions in 90 s. Find the energy consumed and the average power.

**Solution:**

1. Energy: `150/1800 = 0.0833 kWh`. Elapsed: `90/3600 = 0.025 h`.

2. Counting error analysis: ±1 revolution counting uncertainty is ±0.67 percent here; longer windows shrink it. Stopwatch reaction (±0.2 s class) adds comparably.

3. Smart-meter pulse outputs (LED flashes per kWh) are this disc, digitised — same arithmetic, better patience.

**Engineering check:** Average power: `0.0833/0.025 = 3.33 kW` — a lighter load than Example 12.10's 6 kW, on a different meter constant; the longer window buys counting accuracy, not the same answer. ✓

### 12.7.20 Oblique-incidence illuminance

**Worked Example 12.18 — cosine law at four metres.**

**Problem:** Source 400 cd (Example 12.8 family), bench point at 4 m but 45° off normal. Find the illuminance at 45° incidence.

**Solution:**

1. Normal illuminance: `400/16 = 25 lux`.

```
Oblique: E = 25 × cos45° = 25 × 0.7071 = 17.6777 lux
```

2. Geometry note: oblique bench points are also farther along the ray for fixed mounting height; luminaire photometric files encode both effects per direction.

3. Task-area uniformity fails first at edges where cosine and distance compound — layout spacing rules (Section 12.7.11, Worked Example 12.13) exist to bound this falloff.

**Engineering check:** Glare assessment additionally uses source luminance in view direction, a stricter quantity than task illuminance. ✓

### 12.7.21 Modern digital instrumentation

Analog movements (Section 12.1) survive in laboratories, but measurement practice is digital, and its error physics differs. An ADC samples a waveform at `fs`; sampling below twice the highest significant frequency aliases components into false low frequencies, so anti-alias filtering or adequate `fs` is a measurement-design decision, not a detail. A digital storage oscilloscope presents `1 MΩ ∥ ~15 pF` at its input: at 50 Hz that parallel pair draws about `230 µA` at 230 V (loading a high-impedance node measurably), and at 10 MHz the 15 pF alone is a `≈1.06 kΩ` shunt — probe compensation (a ×10 probe's 9 MΩ divider trimmed against its own capacitance) exists to keep that load from rewriting the circuit under test, and the compensated probe's effective input is `10 MΩ ∥ ~10–15 pF`.

Bench true-RMS digital multimeters compute RMS from samples, so peak (crest) factor (Chapter 4) and bandwidth, not form factor, set their accuracy on distorted waves — the average-responding meter's `1.1107` assumption is designed out. Two classical torque laws complete the picture: the electrodynamometer wattmeter develops instantaneous torque `i1·i2·dM/dθ` (Chapter 7 co-energy) whose cycle mean `(dM/dθ)·⟨i1·i2⟩` the movement's inertia averages, hence reads average power directly (Section 12.3.1); the induction energy meter is a different machine — its aluminium disc is driven by eddy-current Lorentz forces (`J×B`) between two phase-shifted fluxes and braked by speed-proportional eddy-current drag, the balance settling disc speed proportional to average power. Both are now mostly replaced by sampled-power arithmetic that computes `Σv(t)·i(t)/N` explicitly.

## 12.8 Chapter summary

- PMMC: torque ∝ i, DC only, linear scale. Moving-iron: torque ∝ i<sup>2</sup>, AC/DC rms.
- Shunt: `R_sh = I_m R_m/(I - I_m)`. Multiplier: `R_mult = V/I_m - R_m`.
- Wattmeter reads `VI cos φ`. Energy meter: `kWh = revolutions/K`.
- Protection rating sits between load current and conductor damage current.
- Touch voltage rises with earth resistance. Maintain earthing; add RCCB protection.

## 12.9 Problems

**Section A — conceptual.**
- **P12.1** Find the sensitivity (Ω/V) of a PMMC movement rated 50 Ω, 1 mA full-scale. `[A]`
- **P12.2** A 50 Ω, 1 mA movement is to read up to 5 A. Find the shunt resistance. `[A]`
- **P12.3** A 300/5 A CT feeds a 5 A meter. Primary current is 281.25 A. Find the secondary current. `[A]`
- **P12.4** Why does a moving-iron meter read RMS current regardless of waveform polarity, while a PMMC meter does not? `[A]`
- **P12.5** Why is a PMMC scale essentially uniform (linear) while a moving-iron scale is cramped at the low end? `[A]`

**Section B — standard.**
- **P12.6** A wattmeter sees 230 V, 10 A, pf 0.866. Find its reading. `[B]`
- **P12.7** Prospective fault current at a socket is 50 A. Touch voltage must not exceed 25 V. Using `Vt ≈ If·RE`, find the maximum permissible earth resistance RE. `[B]`
- **P12.8** Find load current for 1500 W at 230 V. State a suitable fuse reasoning. `[B]`
- **P12.9** Balanced three-phase load: `V_ph = 230 V`, `I_ph = 5 A`, pf 0.9. Find total power. `[B]`
- **P12.10** Meter constant 1000 rev/kWh. A 2 kW load runs 1.5 hours. Find disc revolutions. `[B]`
- **P12.11** Wheatstone bridge at balance with `Rx = P·S/R`, where `P = 100 Ω`, `S = 470 Ω`, `R = 100.4 Ω`. Find Rx. `[B]`
- **P12.12** A 50 Ω, 1 mA PMMC movement is extended to a dual-range voltmeter covering 10 V and 50 V full-scale. Find the series multiplier resistance for each range and the voltmeter sensitivity in Ω/V. `[B]`
- **P12.13** Running cost: a 1 kW heater runs for 0.3 h. Find the energy used, in kWh. `[B]`

**Section C — extension.**
- **P12.14** Supply 230 V, body 1000 Ω, earth 20 Ω, fault-loop resistance outside the parallel pair 2.0 Ω (lumping source + line + `RB`/neutral return, Section 12.4.3). Find fault current, touch voltage and body current, and state which protective device must clear the fault. `[C]`
- **P12.15** A lamp emits 2000 lumens isotropically. Find the illuminance at 2 m. `[C]`
- **P12.16** Wet skin: body resistance 500 Ω, earth 10 Ω, supply 230 V, fault-loop resistance outside the parallel pair 2.0 Ω (lumping source + line + `RB`/neutral return, Section 12.4.3). Find Ifault, Vtouch and Ibody, and compare with the dry-skin case. `[C]`
- **P12.17** Two-wattmeter sum check: `V_L = 400 V`, `I_L = 5 A`, pf 0.8 balanced. Find total power. `[C]`
- **P12.18** Derive PMMC deflection torque `Td = N·B·A·I` (N turns, coil area A = l·w) from the force on a current-carrying conductor, and evaluate for N = 100, B = 0.2 T, A = 2×10<sup>-4</sup> m<sup>2</sup>, I = 1 mA. `[C]`
- **P12.19** Design: scale the 50 Ω, 1 mA movement to a 20 A ammeter. Find the shunt. `[C]`

Answers to all problems are in Appendix C.

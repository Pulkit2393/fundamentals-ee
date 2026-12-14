# Chapter 12 — Electrical Measurements, Installations and Safety

Measuring instruments, domestic installations, earthing. — meter connections, energy metering, protection devices.

### Why This Matters

A meter is never a silent observer: connected carelessly it loads the circuit, drops voltage, and reports the behaviour of the instrument instead of the machine. Choosing ranges, impedances, and connections is therefore measurement design, not clerical work. The same discipline scales up into installations: earthing that gives fault current a safe path, fuse and MCB coordination that clears faults before wiring cooks, and voltage-drop limits that keep far loads alive. This chapter turns circuit theory into measurements you can trust and wiring that protects people.

## 12.0 Measuring without disturbing

Every measurement instrument interacts with its circuit.
A perfect ammeter would have zero resistance.
A perfect voltmeter would draw zero current.
Real instruments approximate those ideals by design.
This chapter explains the two classic mechanisms, range extension,
power and energy metering, then domestic installation practice.
Bench procedures live in Appendix B. Nothing here is repeated there.

## 12.1 Moving-coil and moving-iron instruments

### 12.1.1 Permanent-magnet moving-coil (PMMC)

A coil sits in a permanent-magnet field.
Current in the coil feels torque proportional to current.
A control spring opposes rotation.
Deflection angle is proportional to current.
Scale is therefore linear.
PMMC works accurately on DC.
On AC the average torque is zero, so it reads zero.
Temperature and stray fields affect it.
It remains the laboratory DC standard movement.

**Derivation (PMMC deflection torque).** A coil of `N` turns, area `A`, carrying `i` in radial flux density `B` feels conductor force `F = B·N·i·l` per side; the torque about the spindle is `Td = N·B·A·i`. With a control spring of stiffness `ks`, equilibrium `ks·θ = Td` gives `θ = (N·B·A/ks)·i`: deflection proportional to average current, hence DC-correct and linear-scaled — the PMMC signature.

### 12.1.2 Moving-iron instruments

A soft-iron vane is drawn into a coil regardless of current direction.
Torque is proportional to current squared.
Deflection follows the square of rms current.
The same instrument reads DC and AC correctly (rms).
Scale is nonlinear, crowded at the low end.
Moving-iron movements dominate switchboard AC measurement.

**Derivation (moving-iron deflection torque).** Torque from co-energy (Chapter 7, Section 7.6.2): at fixed current, `Td = ∂W'm/∂θ = (1/2)·i²·dL/dθ`. No permanent magnet is involved, so the law follows `i²` for either polarity — true RMS response on AC and DC alike — at the price of a square-law scale (`θ ∝ i²` for shaped vanes) and the `dL/dθ` shaping that vanes provide.

### 12.1.3 Resistance burden

A voltmeter must draw little current.
High movement resistance plus multiplier achieves that.
An ammeter must drop little voltage.
Low resistance plus shunt achieves that.
Loading error follows when burden is ignored.
Appendix B experiments quantify burden on real benches.

## 12.2 Range extension

### 12.2.1 Ammeter shunt

A low resistance `R_sh` in parallel diverts most current around the movement.
For full-scale movement current `I_m`, range `I`, movement resistance `R_m`:

```
R_sh = I_m R_m / (I - I_m)
```

**Worked Example 12.1 — shunt design.**

**Problem:** Movement: `I_m = 1 mA`, `R_m = 100 Ω`. Desired range: 10 A. Find the shunt resistance for a 10 A range.

**Solution:**

1. `R_sh = 0.001 × 100/(10 - 0.001) = 0.010001 Ω`.

2. About ten milliohms carries 9.999 A of the 10 A.

**Engineering check:** Shunt wattage rating must exceed `I_shunt² × R_sh` with margin. ✓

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

## 12.3 Wattmeter and energy meter

### 12.3.1 Dynamometer wattmeter

Two coils interact: current coil (series) and pressure coil (parallel).
Average torque is proportional to `V I cos φ`.
Deflection therefore reads average power directly.
Connection polarity matters.
Reversed pressure coil on lagging loads can drive the pointer backward.
Chapter 6 two-wattmeter theory uses single-phase readings as building blocks.

**Worked Example 12.3 — single-phase wattmeter.**

**Problem:** `V = 230 V`, `I = 20 A`, pf 0.8. Find the wattmeter reading.

**Solution:**

1. `Reading: P = 230 × 20 × 0.8 = 3680 W`.

**Engineering check:** Limiting cases: at pf = 1 the meter would read V·I = 4600 W, and on a purely reactive load (pf = 0) it would read zero — the 0.8 factor sits correctly between ✓.

### 12.3.2 Induction energy meter

An aluminium disc spins under two energised coils.
Speed is proportional to power.
Revolutions count energy through a meter constant `K` (rev/kWh):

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

Four arms form two dividers across a supply; a detector bridges their midpoints.
Balance (zero detector current) occurs when the divider ratios match:

```
R1/R2 = R3/Rx   so   Rx = R2·R3/R1
```

At balance the supply voltage and detector resistance drop out of the result, which is why null bridges measure resistance precisely with an uncalibrated detector (Figure 12.2).

**Worked Example 12.5 — bridge balance.**

**Problem:** Bridge arms `R1 = 100 Ω`, `R2 = 200 Ω`, `R3 = 47 Ω`, unknown `Rx` in the fourth arm. Find `Rx` at balance.

**Solution:**

1. Balance condition: `100/200 = 47/Rx`.

2. `Rx = 200 × 47/100 = 94 Ω`.

**Engineering check:** Ratios, not absolute voltages, set the null — a sagging supply moves both dividers together and leaves balance untouched. ✓

## 12.4 Domestic installations and protection

### 12.4.1 Wiring anatomy

A domestic supply brings phase and neutral to a distribution board.
A main switch, energy meter, RCCB and branch MCBs/fuses follow.
Ring or radial circuits feed socket outlets and lighting points.
Conductor colours identify phase, neutral and earth.
Circuit sizing follows load current with safety margin.
Voltage drop limits conductor length for a given size.

### 12.4.2 Fuses and MCBs

A fuse melts when current exceeds rating for long enough.
An MCB trips magnetically on short circuit and thermally on overload.
Rating must exceed normal load current.
Rating must stay below conductor damage current.
That two-sided rule sizes every protective device.

**Worked Example 12.5 — fuse choice.**

**Problem:** A 2000 W heater on 230 V. Find the running current drawn.

**Solution:**

1. A 2000 W heater on 230 V draws `2000/230 = 8.695652 A`.

2. Next standard rating above load: 10 A fuse.

**Engineering check:** Operating at 87 percent of rating leaves margin without oversizing wire protection. ✓

### 12.4.3 Earthing and touch voltage

Earthing connects exposed metalwork to the general mass of earth.
During an insulation fault (a live conductor touching the metalwork) the fault loop runs source → line conductor → fault → earth path → back. A person touching the equipment bridges the same two points as the earth electrode, so body resistance `Rbody` stands in PARALLEL with earth-electrode resistance `RE` — not in series with it:

```
Ifault = Vph / [Rsource + Rline + Rn + (RE ∥ Rbody)]
Vtouch = Ifault × (RE ∥ Rbody) ≈ Ifault × RE   (Rbody >> RE)
Ibody = Vtouch / Rbody
```

Low `RE` protects twice: it raises fault current so the breaker or RCD trips fast, and it keeps the touch voltage down to the `Ifault × RE` share. A high-resistance earth is doubly dangerous — touch voltage stays high while fault current may stay too small to trip an overcurrent device — which is why residual-current devices (Section 12.4.4) accompany earthing.

**Worked Example 12.6 — touch voltage versus earth resistance.**

**Problem:** Supply 230 V (phase to earth). Fault-loop resistance outside the body/earth parallel pair (source + line + neutral) totals 2.0 Ω. Body resistance 1000 Ω (dry skin). Find fault current, touch voltage and body current for RE = 10 Ω and for RE = 100 Ω.

**Solution:**

1. Parallel pair: at RE = 10 Ω, `RE ∥ Rbody = 10×1000/1010 = 9.9010 Ω`; at RE = 100 Ω, `100×1000/1100 = 90.9091 Ω`.

2. RE = 10 Ω: `Ifault = 230/(2.0 + 9.9010) = 19.3261 A`; `Vtouch = 19.3261 × 9.9010 = 191.3478 V`; `Ibody = 191.3478/1000 = 191.35 mA`.

3. RE = 100 Ω: `Ifault = 230/(2.0 + 90.9091) = 2.4755 A`; `Vtouch = 2.4755 × 90.9091 = 225.0489 V`; `Ibody = 225.05 mA`.

4. The tenfold earth resistance barely changes touch voltage (fault current collapses in compensation) — but 2.48 A never trips a 32 A overcurrent device, so 225 V persists indefinitely. At 10 Ω the 19.3 A fault trips a 30 mA RCD in tens of milliseconds, cutting exposure time.

**Engineering check:** Body current follows touch voltage over body resistance (191 mA vs 225 mA here): survival depends on trip speed, and low RE guarantees a trippable fault current. ✓


### 12.4.4 Residual-current protection awareness

An RCCB compares phase and neutral currents.
Imbalance above threshold trips the circuit in milliseconds.
It protects people where fuses cannot (small leakage currents).
It complements, never replaces, earthing and overcurrent protection.
Wet-body contact lowers body resistance sharply.
The same fault that gives 4.5 V on dry assumptions can give dangerous current when wet.
Chapter problems quantify both cases.

## 12.5 Illumination note

Illuminance is luminous flux per unit area, unit lux.
A point source obeys an inverse-square falloff with distance.
Workshop lighting design starts from required lux and room geometry.
Lamp efficacy (lumens per watt) sets installed power.
Full lighting design belongs to building-services courses.
BEE scope needs units, the inverse-square idea and efficacy awareness.

## 12.6 Electrical power sources survey

AICTE Module 6 (Sources of Electrical Power) surveys primary-energy sources.
Every source ends at the same place: a turbine or engine turning an alternator (Chapter 11).
Only the prime mover and fuel differ.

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

BEE scope needs recognition of each source, its prime mover, and its variability character.
Dispatch priority, grid codes and market design belong to power-system courses.

## 12.7 Deep dives

### 12.7.1 Illuminance falloff worked

**Worked Example 12.10 — inverse-square illumination.**

**Problem:** Source intensity 400 cd. Distance 4 m, normal incidence. Find the illuminance at the bench.

**Solution:**

1. `E = I/d² = 400/16 = 25 lux`.

2. At 8 m: `400/64 = 6.25 lux` (quarter).

3. Doubling distance quarters illuminance.

4. Lamp placement and luminaire distribution therefore dominate lighting design.

**Engineering check:** Off-normal incidence multiplies by cosine of incidence angle. ✓

### 12.7.2 Voltage drop in feeders

Copper loop resistance: `R_loop = 2ρl/A`.
A 30 m run of 2.5 mm² copper (ρ = 1.68×10⁻⁸ ohm-m):
`R_loop = 2 × 1.68e-8 × 30 / 2.5e-6 = 0.4032 Ω`.
At 16 A the drop is `6.4512 V` (about 2.8 percent of 230 V).
Long thin runs eat voltage budget and waste heat.
Conductor sizing balances drop, heating and protection together (Chapter 1, Section 12.5).

### 12.7.3 Earthing resistance awareness

Fault current must return through earth path to trip protection.
High earth resistance limits fault current and prolongs danger.
Combined earth plus neutral systems manage return paths deliberately.
Electrode geometry, soil resistivity and moisture dominate resistance.
Measurement by fall-of-potential belongs to installation practice.
BEE scope: know why electrode maintenance matters.

### 12.7.4 Pioneer spotlight: Kelvin

William Thomson, Lord Kelvin, built cable signalling and precision galvanometers.
Compass and mirror galvanometer sensitivity underpinned telegraphy worldwide.
Modern digital meters are his measurement philosophy miniaturised.
Section 12.2 deflection principles descend from his instruments.

### 12.7.5 Common errors clinic

- **Burden ignorance.** Meter impedance perturbs the measured circuit.
- **CT secondary open-circuit.** Dangerous voltage. Never open in service.
- **Fuse reuse.** Blown fuses are replaced, never bridged.
- **Earth as afterthought.** Fault clearance depends on it.
- **Lux linear distance assumption.** Inverse-square always.

### 12.7.6 Concept check

**Q1.** PMMC responds to? *Answer:* Average (DC) current.
**Q2.** Moving-iron responds to? *Answer:* RMS (AC or DC).
**Q3.** CT ratio example 800/5 means? *Answer:* 800 A primary gives 5 A secondary.
**Q4.** Illuminance unit? *Answer:* Lux (lm/m²).

### Extended study: meter extension worked

**Worked Example 12.11 — shunt sizing.**

**Problem:** Movement: resistance `Rm = 50 Ω`, full-scale current `Ig = 1 mA` (50 mV full-scale PMMC movement). Find the multiplying factor, the shunt resistance for a 10 A range, and the shunt dissipation at full scale.

**Solution:**

1. Target: measure 10 A full-scale. Multiplying factor `n = 10/0.001 = 10000`.

```
Shunt: Rs = Rm/(n − 1) = 50/9999 = 0.0050005 Ω (5.0005 mΩ)
```

2. At 10 A line current the movement branch takes exactly 1 mA (50 mV across the parallel pair); the shunt carries `10 − 0.001 = 9.999 A`.

3. Shunt dissipation at full scale: `P = 9.999² × 0.0050005 = 0.50 W`. Real pointer movements are millivolt devices (tens of ohms, milliamps), so a half-watt-class shunt with margin suffices; a hypothetical 1 A movement would demand a 900 W shunt, which is why such movements do not exist.

4. Temperature coefficient matching (manganin shunts) preserves ratio with heating.

5. Voltmeter multipliers obey the dual: series resistor adds range at microampere cost.

**Engineering check:** Chapter 12 burden errors (Section 12.7.5) are these calculations read backwards. ✓


### Extended study: energy meter constant use

**Worked Example 12.12 — revolutions to kilowatts.**

**Problem:** Meter constant: 1200 revolutions per kWh. Find the average power over the 60 s observation.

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

### Extended study: error language quantified

**Worked Example 12.13 — percentage error.**

**Problem:** True voltage 5 V; instrument reads 4.90 V. Find the signed percentage error.

**Solution:**

1. Absolute error: `−0.10 V`.

2. Percentage error: `−0.10/5 × 100 = −2%`.

3. Accuracy class 1.0 means ±1 percent of full scale, not of reading.

4. A class-1 meter on 10 V range measuring 5 V can err ±0.1 V (±2 percent of reading).

5. Range selection is error selection.

6. Resolution, zero offset and loading add further terms.

7. Appendix B reports combine these into uncertainty statements.

**Engineering check:** Examiners reward signed errors with units. Unsigned magnitudes lose the lesson. ✓

### Extended study: fuse selection worked

**Worked Example 12.14 — heater circuit.**

**Problem:** Heater 2300 W at 230 V. Find the running current.

**Solution:**

1. Heater 2300 W at 230 V: running current `= 2300/230 = 10 A`.

2. Next standard fuse rating above running current (with margin practice): 16 A.

3. Wire must be rated above fuse rating (2.5 mm² copper ≈ 20 A class handles this).

4. Fuse protects wire first, appliance second. That hierarchy is non-negotiable.

5. Motor circuits use HRC or thermal-magnetic protection allowing starting surges.

6. Rewirable fuses invite dangerous field improvisation; HRC cartridges replaced them.

7. Disconnection time requirements for shock protection (0.4 s class rules) govern earthing.

**Engineering check:** Chapter 12.5 protection coordination is these comparisons, tabulated. ✓

### Extended study: wiring systems survey

Cleat wiring: porcelain cleats, VIR cables — heritage installs.
Wood casing (legacy): concealed in grooved timber — fire-caution heritage.
PVC conduit (surface or concealed): the modern default for buildings.
Steel conduit: mechanical protection for industrial runs.
Armoured cables: direct burial and harsh environments.
Trunking and cable trays organise dense industrial routing.
Underground cable systems dominate distribution feeders in cities.
Each system trades cost, protection, maintainability and fire behaviour.
BEE scope: recognition and rule awareness, not installation design.
Earthing continuity through conduit systems needs bonding joints verified.

### Extended study: illumination design essentials

Utilisation factor: fraction of lamp lumens reaching the working plane.
Depreciation (maintenance) factor derates for dirt and lamp ageing.
Number of lamps: `N = (E × A)/(Φ_lamp × UF × MF)`.
**Worked Example 12.15 (method).**

**Problem:** Target 200 lux on 20 m²: lumens needed at plane `= 4000 lm`. Find the installed lumens allowing for UF and MF.

**Solution:**

1. With UF 0.6 and MF 0.8: installed lumens `= 4000/(0.48) = 8333.3333 lm`.

2. Eight 1100-lumen lamps (8800 lm installed) meet it with margin.

3. Spacing-to-height ratios keep uniformity acceptable.

4. Glare control (shielding angles) guards comfort.

5. Stroboscopic effects on rotating machinery fittings demand attention near lathes.

**Engineering check:** Lighting design is photometry plus ergonomics, not bulb shopping. ✓

### Extended study: current transformers worked

**Worked Example 12.16 — ratio and burden.**

**Problem:** CT rated 1000/5 A. Find the CT ratio and the secondary burden limit.

**Solution:**

1. Ratio: `1000/5 = 200`.

2. Primary current 1000 A produces secondary 5 A into the meter and lead burden.

3. Burden rating (VA) bounds total secondary loop impedance: at 5 A, a 10 VA burden allows `Z = 10/25 = 0.40 Ω` of loop (meter plus leads).

4. Exceeding burden saturates the CT core and distorts ratio, worst during faults.

5. Secondaries are earthed at one point to define potentials and clear insulation stress.

6. Opening a live CT secondary removes the opposing ampere-turns; core flux surges and terminal voltage can reach lethal kilovolts. Shorting links before disconnecting instruments is mandatory procedure, repeated in Section 12.7.5 clinic.

7. Protection CTs specify accuracy limits under fault multiples (5P10 class style); metering CTs specify ratio accuracy at load currents.

**Engineering check:** BEE scope: ratio arithmetic, burden concept, never-open rule. Saturation curves belong to protection courses. ✓

### Extended study: earthing arithmetic

**Worked Example 12.17 — fault current magnitude.**

**Problem:** Fault loop: 230 V source, total earth-path resistance 5 Ω (electrode plus soil return). Find the fault current magnitude.

**Solution:**

1. Fault current: `I = 230/5 = 46 A`.

2. A 32 A protective device sees 46 A — enough for magnetic trip if curve-selected, or thermal trip in seconds. Body-contact safety during those seconds depends on equipotential bonding and RCD augmentation.

3. Halve electrode resistance to 2.5 Ω and fault current doubles to 92 A, clearing faster. Electrode maintenance is therefore protection maintenance.

4. Touch voltage during the fault is the electrode-potential rise; stepping gradients near electrodes govern site safety rules.

5. Fall-of-potential testing measures electrode resistance seasonally; soil drying raises it.

6. TN, TT and IT earthing systems (named in Section 12.5) each define where this resistance sits in the fault loop.

**Engineering check:** BEE scope: Ohm-law magnitude work plus system naming. Detailed electrode design is civil-electrical practice. ✓

### Extended study: illumination quantities recap

Luminous flux (lumens) measures total light output. Luminous intensity (candela) measures flux per steradian in a direction. Illuminance (lux) measures flux landing per square metre.
The three quantities chain: source lumens → directional candela → surface lux. Section 12.7.1 inverse-square arithmetic is the last link.
Luminance (cd/m²) measures perceived brightness of a surface and governs glare assessment.
Colour rendering and correlated colour temperature extend photometry into perception quality.
Task lighting standards specify lux by activity: corridors tens of lux, offices hundreds, precision inspection near a thousand.
Examination questions compute E = I/d² with cosine correction and luminaire counts with utilisation factors (Example 12.15). Both methods are in this chapter; label which one the question invokes.

### Extended study: safety audit habits

Isolation, locking, proving dead, earthing applied, permit signed: the five-step sequence precedes hands-on work on presumed-live systems.
Prove-dead testers are tested before and after use against a known live source (test-before-test principle).
Insulated tools and rated gloves match voltage class; household gloves do not improvise onto 11 kV switchgear.
Residual-current devices are test-button checked on schedule, not assumed.
Incident investigations repeatedly find skipped proving steps, not exotic physics failures.
Appendix B B.0 safety rules are this audit culture at bench scale.
Carry the habit: every energisation in this book was preceded by a verification sentence. Imitate it professionally.

### Extended study: lighting count drill

**Worked Example 12.18 — luminaire numbers from the lumen method.**

**Problem:** Target average illuminance 300 lux over a 30 m² work area (classroom/office class task). Find the lumens at the working plane and the installed lumens.

**Solution:**

1. Lumens required at the working plane: `300 × 30 = 9000 lm`.

2. Utilisation factor UF = 0.5; maintenance factor MF = 0.8 (product 0.4).

3. Installed lumens required: `9000/0.4 = 22500 lm`.

4. Lamp choice 2000 lm each: `N = 22500/2000 = 11.25` → install 12 lamps.

5. Installed flux becomes 24000 lm; achieved average ≈ `24000 × 0.4/30 = 320 lux` — modest headroom for ageing.

6. Layout then matters as much as count: spacing-to-height ratios near 1.0–1.5 keep uniformity acceptable (Section 12.15 extended study method).

7. Glare, colour quality and emergency lighting overlay the arithmetic in real design.

**Engineering check:** Examiners set UF/MF counting questions with exactly this chain. Show each substitution; rounding direction (always up) earns the final mark. ✓

### Extended study: tariff and demand literacy

Energy charges bill kWh consumed; demand charges bill maximum kVA drawn in any settlement window. Two consumers with identical kWh pay differently when one's peak is spiky.
Load factor (average ÷ maximum demand) grades schedule flatness. High load factor amortises infrastructure best.
Power-factor clauses (Section 4.4 extended study) penalise lagging var carriage.
Time-of-day tariffs shift discretionary load off peaks via price signals.
Smart meters record interval data enabling all four mechanisms simultaneously.
BEE scope: definitions and the kWh/kVA separation drill of Example 12.12.
Industrial energy audits begin from billing analysis before touching hardware.

### Extended study: point-source illuminance drill

**Worked Example 12.19 — two metres from an 800 cd source.**

**Problem:** Normal incidence on a surface 2 m from an 800 cd source. Find the illuminance.

**Solution:**

1. Normal incidence: `E = I/d² = 800/2² = 200 lux`.

2. At 4 m the same source gives `800/16 = 50 lux` (quarter, inverse-square).

3. At 45° incidence from 2 m: `E = (I/d²)·cos45° = 200 × 0.7071 = 141.42 lux`.

4. Cosine correction punishes oblique placement; luminaire distribution curves (photometric data) encode directionality in real design.

5. Office-class tasks want a few hundred lux (Example 12.18); a bare 800 cd source forces uncomfortably close mounting for such levels.

6. Workplace lighting therefore prefers distributed luminaires over heroic single sources.

**Engineering check:** Glare limits cap source intensity in view regardless of illuminance arithmetic. ✓

### Extended study: voltmeter multiplier worked

**Worked Example 12.21 — extending a milliampere movement.**

**Problem:** Movement: `Rm = 100 Ω`, full-scale `Ig = 1 mA` (0.001 A). Find the multiplier resistor to read 230 V full-scale.

**Solution:**

1. Full-scale movement voltage: `Vg = 0.001 × 100 = 0.10 V`.

2. Target range: 230 V. Multiplier resistor in series:

```
Rseries = (Vrange/Ig) − Rm = (230/0.001) − 100 = 229900 Ω
```

3. Multiplier power rating: `I²R = (0.001)² × 229900 = 0.2299 W` — choose 0.5 W class.

4. Sensitivity of the resulting voltmeter: S = 1/Ig = 1000 Ω/V for the movement; on the 230 V range the total resistance is `229900 + 100 = 230000 Ω`, and `230000/230 = 1000 Ω/V` confirms it.

5. Loading consequence (Appendix B Example B.2): modest sensitivity meters disturb high-resistance nodes. Electronic voltmeters break the trade with active input stages.

6. Dual of shunt extension (Example 12.11): series for volts, parallel for amps. State the dual explicitly in examinations.

**Engineering check:** at 230 V the series chain current is exactly 1 mA; movement drops 0.10 V, multiplier drops 229.90 V. ✓

### Extended study: insulation and leakage awareness

Megohmmeters test insulation resistance at elevated voltage (500 V class instruments), reading leakage through creepage and bulk paths.
Insulation resistance falls with humidity, contamination and ageing; trending matters more than single readings.
Cables under thermal ageing halve life per 8–10°C (Section 8.8 extended study law, same chemistry).
Earth-fault loops (Example 12.17) fail safely only while insulation coordination holds.
BEE scope: test purpose, trend habit, life law.

### Extended study: CT burden in VA

**Worked Example 12.22 — burden budget.**

**Problem:** CT of Example 12.16: secondary rated 5 A, burden class 10 VA. Find the permissible secondary loop impedance.

**Solution:**

1. Permissible loop impedance: `Zloop = VA/I² = 10/25 = 0.40 Ω`.

2. That budget must cover meter resistance plus both lead runs plus terminal joints.

3. Exceed it (long thin leads are the usual culprit) and ratio error grows, especially near fault multiples.

4. Protection cores demand accuracy at 10–20× rated current; metering cores at load currents. Mixing core purposes is a specification error.

**Engineering check:** Never open-circuit in service (Sections 12.7.5, 12.16 extended studies): the 0.40 Ω budget collapses to infinite impedance and voltage surges. ✓

### Extended study: meter sensitivity classes

Ω/V sensitivity (Example 12.21: 1000 Ω/V movement) predicts loading on any range: multiply by range volts for resistance presented.
A 1000 Ω/V meter on 10 V range presents 10 kΩ — the Example B.2 loading trap in catalogue form.
Digital meters present fixed 10 MΩ class inputs regardless of range.
Catalogue literacy prevents bench surprises: read sensitivity before connecting.
Appendix B L14 stages the comparison physically.

### Extended study: energy cost drills

**Worked Example 12.23 — evening load cost.**

**Problem:** 2 kW average load sustained for 6 hours. Find the energy.

**Solution:**

1. 2 kW average load sustained for 6 hours: energy `= 2 × 6 = 12 kWh`.

2. At Rs. 7.50 per kWh energy charge: `12 × 7.50 = Rs. 90`.

3. Demand and fixed charges sit above this energy-only figure in real tariffs (Section 12.7 extended study tariff literacy).

4. Scaling drill: the same load around the clock for 30 days draws `2 × 24 × 30 = 1440 kWh` — two orders above the evening figure. Time multiplication dominates billing surprises.

**Engineering check:** Load-factor improvement (flattening the same energy over more hours) cuts demand charges without cutting energy — Section 12.20 extended study estimating theme continued into operations. ✓

### Extended study: CT secondary readings

**Worked Example 12.24 — reading a 200:1 CT.**

**Problem:** Ratio 200 (Example 12.16 class). Find the secondary current for a 600 A primary.

**Solution:**

1. Primary current 600 A → secondary `600/200 = 3 A`.

2. Panel ammeter scaled 0–1000 A primary reads via that 3 A secondary — dial multiplication by ratio is the operator's constant task.

3. Burden budget: 10 VA at 5 A rated secondary allows a total secondary loop impedance of only `10/5² = 0.40 Ω` (CT winding + leads + relay burden). At 3 A operating current the same 0.40 Ω loop absorbs just `3² × 0.40 = 3.6 VA`, inside rating — but the permissible loop impedance does not rise: accuracy class is guaranteed only within the rated burden at rated duty, so leads must keep the loop at or below 0.40 Ω however the load varies.

**Engineering check:** Ratio errors grow with burden and with current multiples beyond metering accuracy band — protection cores exist for the high multiples. ✓

### Extended study: shunt dissipation rating

**Worked Example 12.25 — watts in the Example 12.11 shunt.**

**Problem:** Shunt `Rs = 0.0050005 Ω` carries `10 − 0.001 = 9.999 A` at full scale (Example 12.11 shunt). Find the shunt dissipation at full scale.

**Solution:**

1. Shunt dissipation: `P = 9.999² × 0.0050005 = 0.50 W` continuous at full scale for the 50 mV movement.

2. Millivolt shunts (50 mV class) dissipate proportionally less burden power but identical division physics: burden voltage at full scale is just the movement's 50 mV.

3. Rating rule: shunt wattage class must exceed worst-case continuous `I²Rs` with margin; pulse overloads (faults) ride on thermal time constants.

4. Manganin elements keep ratio stable as the shunt warms through its dissipation — temperature coefficient matching from Section 12.11 extended study.

**Engineering check:** Panel meter accuracy budgets include shunt self-heating drift at sustained full scale. Derating charts exist; BEE scope is the I²R sizing sentence. ✓


### Extended study: disc-counting drill variant

**Worked Example 12.26 — two minutes of revolutions.**

**Problem:** Meter constant 1200 rev/kWh (Example 12.12 family). Observation: 240 revolutions in 120 s. Find the energy consumed and the average power.

**Solution:**

1. Energy: `240/1200 = 0.20 kWh`. Elapsed: `120/3600 = 0.0333 h` (1/30 h).

2. Counting error analysis: ±1 revolution counting uncertainty is ±0.42 percent here; longer windows shrink it. Stopwatch reaction (±0.2 s class) adds comparably.

3. Smart-meter pulse outputs (LED flashes per kWh) are this disc, digitised — same arithmetic, better patience.

**Engineering check:** Average power: `0.20/(1/30) = 6 kW`. ✓ (Same 6 kW class as Example 12.12 — longer window, same load.). ✓

### Extended study: oblique-incidence illuminance

**Worked Example 12.27 — cosine law at four metres.**

**Problem:** Source 400 cd (Example 12.10 family), bench point at 4 m but 45° off normal. Find the illuminance at 45° incidence.

**Solution:**

1. Normal illuminance: `400/16 = 25 lux`.

```
Oblique: E = 25 × cos45° = 25 × 0.7071 = 17.6777 lux
```

2. Geometry note: oblique bench points are also farther along the ray for fixed mounting height; luminaire photometric files encode both effects per direction.

3. Task-area uniformity fails first at edges where cosine and distance compound — layout spacing rules (Section 12.15 extended study luminaire counts) exist to bound this falloff.

**Engineering check:** Glare assessment additionally uses source luminance in view direction, a stricter quantity than task illuminance. ✓

### Extended study: estimating format recap

Estimate = quantities × schedule rates + contingency (20 points × Rs. 450, plus 10 percent contingency: Rs. 9900).
Sanction levels split estimates by value; measurement books record executed quantities for billing.
Running-cost estimates (Example 12.23 energy drills) complete the life-cycle picture.
Examiners reward the three-line format: quantity build-up, rate application, contingency statement.

## 12.8 Chapter summary

- PMMC: torque ∝ i, DC only, linear scale. Moving-iron: torque ∝ i², AC/DC rms.
- Shunt: `R_sh = I_m R_m/(I - I_m)`. Multiplier: `R_mult = V/I_m - R_m`.
- Wattmeter reads `VI cos φ`. Energy meter: `kWh = revolutions/K`.
- Protection rating sits between load current and conductor damage current.
- Touch voltage falls with earth resistance. Maintain earthing; add RCCB protection.

## 12.9 Problems

**Section A — conceptual.**
- **P12.1** Movement `I_m = 1 mA`, `R_m = 50 Ω`. Find shunt for a 5 A range. `[A]`
- **P12.2** Movement `I_m = 1 mA`, `R_m = 100 Ω`. Find multiplier for a 100 V range. `[A]`
- **P12.11** Movement `I_m = 1 mA`, `R_m = 100 Ω`. Find multiplier in kilohms for a 500 V range. `[A]`

**Section B — standard.**
- **P12.3** A wattmeter sees 230 V, 10 A, pf 0.866. Find its reading. `[B]`
- **P12.4** A meter (K = 1200 rev/kWh) disc makes 240 revolutions. Find energy. `[B]`
- **P12.5** Find load current for 1500 W at 230 V. State a suitable fuse reasoning. `[B]`
- **P12.8** Balanced three-phase load: `V_ph = 230 V`, `I_ph = 5 A`, pf 0.9. Find total power. `[B]`
- **P12.9** Meter constant 1000 rev/kWh. A 2 kW load runs 1.5 hours. Find disc revolutions. `[B]`

**Section C — extension.**
- **P12.6** Supply 230 V, body 1000 Ω, earth 20 Ω, fault-loop resistance outside the parallel pair 2.0 Ω. Find fault current, touch voltage and body current, and state which protective device must clear the fault. `[C]`
- **P12.7** A 2300 W load at 230 V: find load current and justify a 16 A fuse choice over 10 A. `[C]`
- **P12.10** Wet skin: body resistance 500 Ω, earth 10 Ω, supply 230 V, fault-loop resistance outside the parallel pair 2.0 Ω. Find Ifault, Vtouch and Ibody, and compare with the dry-skin case. `[C]`
- **P12.12** Two-wattmeter sum check: `V_L = 400 V`, `I_L = 5 A`, pf 0.8 balanced. Find total power. `[C]`

Answers to all problems are in Appendix C.

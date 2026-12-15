# Chapter 12 — Electrical Measurements, Installations and Safety

Measuring instruments, domestic installations, earthing. — meter connections, energy metering, protection devices.

### Why This Matters

A meter is never a silent observer: connected carelessly it loads the circuit, drops voltage, and reports the behaviour of the instrument instead of the machine. Choosing ranges, impedances, and connections is therefore measurement design, not clerical work. The same discipline scales up into installations: earthing that gives fault current a safe path, fuse and MCB coordination that clears faults before wiring cooks, and voltage-drop limits that keep far loads alive. This chapter turns circuit theory into measurements you can trust and wiring that protects people.

## 12.0 Measuring without disturbing

Every measurement instrument interacts with its circuit. A perfect ammeter would have zero resistance. A perfect voltmeter would draw zero current. Real instruments approximate those ideals by design. This chapter explains the two classic mechanisms, range extension, power and energy metering, then domestic installation practice. Chapter map: the core thread runs instruments and range extension (moving-coil/moving-iron, shunts, multipliers), power and energy metering with resistance bridges, domestic installations and protection (wiring anatomy, fuses/MCBs, earthing and touch voltage, residual-current protection), the core measurement deep dives (Ayrton shunt, accuracy class, CT burden, insulation testing, safe isolation) and modern digital instrumentation — all examinable core.

The university syllabus annex then follows contiguously at the end (illumination, power-sources survey, estimating format, tariffs): tagged `[University / BEEE Syllabus Annex]`, fully examinable where syllabi require it, and safe to skip without breaking the core thread. Bench procedures are staged in Appendix B (L12, L14–L16).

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

```
movement 1mA/50Ω (50 mV FSD) shunted for 10 A range
shunt Rs across movement: Rs = Im·Rm/(I−Im)
```

Plan: shunt carries almost all current; millivolt drop shared.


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

**Common trap:** shunt formula uses (I − Im) in the denominator (movement takes its own share). (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.2 — multiplier design.**

**Problem:** Movement: `I_m = 1 mA`, `R_m = 50 Ω`. Desired range: 250 V. Find the multiplier resistance for a 250 V range.

```
movement 1mA/50Ω multiplied for 250 V range in series
multiplier Rm' = V/Im − Rm
```

Plan: series resistor drops the excess voltage at FSD current.


**Solution:**

1. `R_mult = 250/0.001 - 50 = 249950 Ω = 249.95 kΩ`.

2. Total voltmeter resistance is 250 kΩ.

**Engineering check:** At 250 V it draws `250/250000 = 1 mA`, exactly full scale. ✓

**Common trap:** multiplier must subtract Rm — net series addition is V/Im − Rm. (See also the Common Errors Clinic, Section 12.10.)

![Figure 12.2: Balanced Wheatstone bridge](../../06_BOOK_ASSETS/figures/fig25_wheatstone_bridge.png)


## 12.3 Wattmeter and energy meter

### 12.3.1 Dynamometer wattmeter

Two coils interact: current coil (series) and pressure coil (parallel). Average torque is proportional to `V I cos φ`. Deflection therefore reads average power directly. Connection polarity matters. Reversed pressure coil on lagging loads can drive the pointer backward. Chapter 6 two-wattmeter theory uses single-phase readings as building blocks.

**Worked Example 12.3 — single-phase wattmeter.**

**Problem:** `V = 230 V`, `I = 20 A`, pf 0.8. Find the wattmeter reading.

```
wattmeter on 230 V × 20 A load, pf 0.8
reading = V·I·cosφ (pressure coil across supply, current coil in line)
```

Plan: wattmeter reads average power, not VA.


**Solution:**

1. `Reading: P = 230 × 20 × 0.8 = 3680 W`.

**Engineering check:** Limiting cases: at pf = 1 the meter would read V·I = 4600 W, and on a purely reactive load (pf = 0) it would read zero — the 0.8 factor sits correctly between ✓.

![Figure 12.3: Protective earthing and fuse/MCB trip curves](../../06_BOOK_ASSETS/figures/fig26_earthing_and_trip_curves.png)


### 12.3.2 Induction energy meter

An aluminium disc spins under two energised coils. Speed is proportional to power. Revolutions count energy through a meter constant `K` (rev/kWh):

```
Energy (kWh) = revolutions / K
```

**Common trap:** wattmeter reads VIcosφ; VA alone (2300) is not the reading. (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.4 — disc revolutions.**

**Problem:** Meter constant `K = 1200 rev/kWh`. Disc makes 60 revolutions. Find the energy consumed.

```
energy meter K=1200 rev/kWh, disc 60 rev
energy = rev/K kWh
```

Plan: revolutions divided by meter constant.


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

**Common trap:** meter constant is rev/kWh — revolutions divided gives kWh directly. (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.5 — bridge balance.**

**Problem:** Bridge arms `R1 = 100 Ω`, `R2 = 200 Ω`, `R3 = 47 Ω`, unknown `Rx` in the fourth arm. Find `Rx` at balance.

```
Wheatstone diamond: R1=100, R2=200, R3=47, Rx unknown (fourth arm)
balance (detector zero): R1/R2 = R3/Rx (ratio arms)
```

Plan: at balance the bridge ratio gives Rx directly.


**Solution:**

1. Balance condition: `100/200 = 47/Rx`.

2. `Rx = 200 × 47/100 = 94 Ω`.

**Engineering check:** Ratios, not absolute voltages, set the null — a sagging supply moves both dividers together and leaves balance untouched. ✓

**Common trap:** bridge balance ratio: R1/R2 = R3/Rx with arms as drawn (label before algebra). (See also the Common Errors Clinic, Section 12.10.)

## 12.4 Domestic installations and protection

### 12.4.1 Wiring anatomy

A domestic supply brings phase and neutral to a distribution board. A main switch, energy meter, RCCB and branch MCBs/fuses follow. Ring or radial circuits feed socket outlets and lighting points. Conductor colours identify phase, neutral and earth. Circuit sizing follows load current with safety margin. Voltage drop limits conductor length for a given size.

Customary building practice allows about 3% drop on lighting circuits and about 5% on power circuits. The Chapter 1 feeder design (Problem P1.19) deliberately imposes a tighter 1% limit with margin to spare — do not quote its 1% as the customary allowance, nor the customary limits as its design spec.

### 12.4.2 Fuses and MCBs

A fuse melts when current exceeds rating for long enough. An MCB trips magnetically on short circuit and thermally on overload. Rating must exceed normal load current. Rating must stay below conductor damage current. That two-sided rule sizes every protective device.

**Worked Example 12.6 — fuse choice.**

**Problem:** A 2000 W heater on 230 V. Find the running current drawn.

```
2000 W heater on 230 V supply
running current I = P/V (resistive, pf≈1)
```

Plan: current from power; fuse/MCB sized above it.


**Solution:**

1. A 2000 W heater on 230 V draws `2000/230 = 8.70 A`.

2. Next standard rating above load: 10 A fuse.

**Engineering check:** Operating at 87 percent of rating leaves margin without oversizing wire protection. ✓

### 12.4.3 Earthing and touch voltage

Earthing connects exposed metalwork to the general mass of earth. Two fault loops must be drawn separately, because `RE` (the installation earth electrode) sits in different places in each:

```
TN-S loop: source → line conductor (Rline) → fault → PE conductor (RPE)
           → source neutral earth (RB at the transformer).
           The TT earth path (RE) is a parallel leakage path, outside
           the main fault loop.
           Ifault = Vph/(Rsource + Rline + RPE)
           (neutral-earthing resistance included in Rsource)
           Vtouch = Ifault × RPE,inside  (PE drop, fault to earth bar)
TT loop:   source → line conductor (Rline) → fault → installation
           electrode RE → earth → source electrode RB → source.
           Ifault = Vph/(Rsource + Rline + RB + (RE ∥ Rbody))
           Vtouch = Ifault × (RE ∥ Rbody) ≈ Ifault × RE   (Rbody ≫ RE)
Ibody = Vtouch/Rbody   (both systems; in TT the body stands in parallel
                        with RE, in TN-S across the PE-inside drop)
```

In TN-S the return is a metallic PE conductor of low resistance: fault current is large, protection trips magnetically in well under a cycle, and touch voltage is only the PE-portion drop for that brief interval. In TT the return is the earth itself, electrode to electrode: `RE` dominates the loop, fault current collapses, and the full `Ifault × RE` drop stands on the metalwork until something trips. Low `RE` in TT protects twice — it raises fault current toward trippable values and lowers the touch-voltage share — but against a 32 A overcurrent device even `RE = 10 Ω` leaves 19.3 A flowing indefinitely (Example 12.6), which is why TT installations pair the electrode with a 30 mA RCD (Section 12.4.4) that senses imbalance directly.

**Worked contrast:** TN-S loop equivalent 2.0 Ω (source + line + PE): `Ifault = 230/2.0 = 115 A`, tripping a 16 A Type-B MCB magnetically in under 0.1 s. TT with `RE = 10 Ω` or `100 Ω`: `Ifault = 19.3 A` or `2.48 A` (Example 12.6, body current included), neither tripping a 32 A MCB, with `Vtouch` 191–225 V persisting — lethal until the RCD clears it in milliseconds. Same numeral `2.0 Ω`, different physical content in the two systems: in TN-S it is a metallic loop; in TT it is source + line + `RB` outside the electrode pair. Never carry the symbol across systems.

**Common trap:** fuse rating above running current with margin, below conductor damage — both bounds. (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.7 — touch voltage versus earth resistance.**

**Problem:** Supply 230 V (phase to earth). Fault-loop resistance outside the body/earth parallel pair totals 2.0 Ω (in TT: source + line + source-transformer earth `RB`, all outside the `RE ∥ Rbody` pair; the TN-S contrast in step 4 instead takes 2.0 Ω as the metallic TN-S loop of Section 12.4.3 — same numeral, different content). Body resistance 1000 Ω (dry skin). Find fault current, touch voltage and body current for RE = 10 Ω and for RE = 100 Ω.

```
TT fault loop: source -> line -> fault -> RE∥Rbody -> source earth RB
touch voltage = Ifault × (RE∥Rbody) — body sees only its share
```

Plan: current divider at the earth pair sets touch voltage.


**Solution:**

1. Parallel pair: at RE = 10 Ω, `RE ∥ Rbody = 10×1000/1010 = 9.901 Ω`; at RE = 100 Ω, `100×1000/1100 = 90.9 Ω`.

2. RE = 10 Ω: `Ifault = 230/(2.0 + 9.901) = 19.3 A`; `Vtouch = 19.3 × 9.901 = 191 V`; `Ibody = 191/1000 = 191.35 mA`.

3. RE = 100 Ω: `Ifault = 230/(2.0 + 90.9) = 2.4755 A`; `Vtouch = 2.4755 × 90.9 = 225.0489 V`; `Ibody = 225.05 mA`.

4. The tenfold earth resistance barely changes touch voltage (fault current collapses in compensation) — but neither 2.48 A nor 19.3 A trips a 32 A overcurrent device, so 191–225 V touch voltage persists indefinitely without an RCD. Both TT fault currents trip a 30 mA RCD in tens of milliseconds, cutting exposure time to a survivable minimum. Contrast a TN-S system (2.0 Ω as the metallic loop equivalent — source + line + PE, Section 12.4.3): `Ifault = 230/2.0 = 115 A` trips a 16 A Type-B MCB magnetically in under 0.1 s, with touch voltage only the PE-portion drop for that brief interval; only the TT cases above (19.3 A and 2.48 A, neither tripping a 32 A MCB) depend on the RCD.

**Engineering check:** Body current follows touch voltage over body resistance (191 mA vs 225 mA here): survival depends on trip speed, and low RE guarantees a trippable fault current. ✓

### 12.4.4 Residual-current protection awareness

An RCCB compares phase and neutral currents. Imbalance above threshold trips the circuit in milliseconds. It protects people where fuses cannot (small leakage currents). It complements, never replaces, earthing and overcurrent protection. Wet skin drops `Rbody` sharply, so the same fault touch voltage drives an even higher `Ibody = Vtouch/Rbody` when wet, and rapid 30 mA RCD disconnection becomes essential. Chapter problems quantify both cases.

**Common trap:** touch voltage is the body-share of fault voltage (parallel pair), not the full loop drop. (See also the Common Errors Clinic, Section 12.10.)

## 12.5 Core deep dives



### 12.5.1 Earthing resistance awareness

Fault current must return through earth path to trip protection. High earth resistance limits fault current and prolongs danger. Combined earth plus neutral systems manage return paths deliberately. Electrode geometry, soil resistivity and moisture dominate resistance. Measurement by fall-of-potential belongs to installation practice. BEE scope: know why electrode maintenance matters.



### 12.5.2 Concept check

**Q1.** PMMC responds to? **Answer:** Average (DC) current.
**Q2.** Moving-iron responds to? **Answer:** RMS (AC or DC).
**Q3.** CT ratio example 800/5 means? **Answer:** 800 A primary gives 5 A secondary.
**Q4.** Illuminance unit? **Answer:** Lux (lm/m<sup>2</sup>).


### 12.5.3 Meter extension worked

**Worked Example 12.8 — Ayrton multi-range shunt (compact drill).**

**Problem:** `Rm = 50 Ω`, `Ig = 1 mA`. Two-range Ayrton shunt 10 A / 100 A: sections and worst dissipations.

```
Ayrton ring: Rm=50Ω, Ig=1mA, ranges 10A/100A via tapped shunt sections
each range: parallel combo across movement = Ig·Rm/(range−Ig)
```

Plan: ring sections from successive parallel combinations.


**Answer:** `r1 + r2 = 0.0050005 Ω`, `r1 = 0.00050005 Ω`, `r2 = 0.0045 Ω`. Worst: r1 `5.0004 W` on 100 A range (10 W class); r2 `0.45 W` on 10 A range.

**Engineering check:** Each range sends exactly 1 part in 10<sup>4</sup> (10 A) / 10<sup>5</sup> (100 A) to the movement.
### 12.5.4 Safe isolation sequence

Isolation, locking, proving dead, earthing applied, permit signed: the five-step sequence precedes hands-on work on presumed-live systems. Prove-dead testers are tested before and after use against a known live source (test-before-test principle). Insulated tools and rated gloves match voltage class; household gloves do not improvise onto 11 kV switchgear.

Residual-current devices are test-button checked on schedule, not assumed. Incident investigations repeatedly find skipped proving steps, not exotic physics failures. Appendix B §B.0 safety rules are this audit culture at bench scale. Carry the habit: every energisation in this book was preceded by a verification sentence. Imitate it professionally.



### 12.5.5 Insulation resistance testing

Megohmmeters test insulation resistance at elevated voltage (500 V class instruments), reading leakage through creepage and bulk paths. Insulation resistance falls with humidity, contamination and ageing; trending matters more than single readings. Cables under thermal ageing halve life per 8–10°C (Section 8.7.11 law, same chemistry). Earth-fault loops (Worked Example 12.7) fail safely only while insulation coordination holds. BEE scope: test purpose, trend habit, life law.



### 12.5.6 CT burden budget worked

**Common trap:** Ayrton ring: each range uses its tapped section pair — do not reuse the 10 A shunt for 100 A. (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.9 — burden budget (compact drill).**

**Problem:** CT secondary rated 5 A, burden class 10 VA. Permissible secondary loop impedance.

```
CT 5 A secondary, 10 VA burden class
permissible loop Z = VA/I²
```

Plan: burden VA at rated secondary current caps loop impedance.


**Answer:** `Zloop = 10/5^2 = 0.40 Ω` covering meter + both lead runs + joints; long thin leads are the usual culprit.

**Engineering check:** Never open-circuit a CT in service (Section 12.5.1 clinic).
### 12.5.7 CT secondary readings

**Worked Example 12.10 — reading a 200:1 CT (compact drill).**

**Problem:** CT 1000/5 (ratio 200), 10 VA class. Secondary current at 600 A primary; permissible loop impedance.

```
CT 1000/5 (200:1): primary 600 A -> secondary current = 600/200
loop Z limit from 10 VA at 5 A
```

Plan: ratio scales current; VA/I<sup>2</sup> scales impedance.


**Answer:** `600/200 = 3 A`; loop budget `10/25 = 0.40 Ω` (absorbs only 3.6 VA at 3 A, but permissible impedance does not rise).

**Engineering check:** Protection cores serve 10–20× multiples; metering cores serve load currents.

**Common trap:** CT secondary current scales by turns ratio (600/200 = 3 A), burden check at 5 A rating. (See also the Common Errors Clinic, Section 12.10.)

## 12.6 Modern digital instrumentation

Analog movements (Section 12.1) survive in laboratories, but measurement practice is digital, and its error physics differs. An ADC samples a waveform at `fs`; sampling below twice the highest significant frequency aliases components into false low frequencies, so anti-alias filtering or adequate `fs` is a measurement-design decision, not a detail. A digital storage oscilloscope presents `1 MΩ ∥ ~15 pF` at its input: at 50 Hz that parallel pair draws about `230 µA` at 230 V (loading a high-impedance node measurably), and at 10 MHz the 15 pF alone is a `≈1.06 kΩ` shunt — probe compensation (a ×10 probe's 9 MΩ divider trimmed against its own capacitance) exists to keep that load from rewriting the circuit under test, and the compensated probe's effective input is `10 MΩ ∥ ~10–15 pF`.

Bench true-RMS digital multimeters compute RMS from samples, so peak (crest) factor (Chapter 4) and bandwidth, not form factor, set their accuracy on distorted waves — the average-responding meter's `1.1107` assumption is designed out. Two classical torque laws complete the picture: the electrodynamometer wattmeter develops instantaneous torque `i1·i2·dM/dθ` (Chapter 7 co-energy) whose cycle mean `(dM/dθ)·⟨i1·i2⟩` the movement's inertia averages, hence reads average power directly (Section 12.3.1); the induction energy meter is a different machine — its aluminium disc is driven by eddy-current Lorentz forces (`J×B`) between two phase-shifted fluxes and braked by speed-proportional eddy-current drag, the balance settling disc speed proportional to average power. Both are now mostly replaced by sampled-power arithmetic that computes `Σv(t)·i(t)/N` explicitly.

**ADC sampling and Nyquist aliasing.** An ADC samples at `fs`; components above `fs/2` fold back as false low frequencies (aliasing). Rule: `fs > 2·f_max` for the highest significant component. *Worked alias:* sampling a 900 Hz sine at `fs = 1000 Hz` produces a false **100 Hz** tone (`900 = 1000 − 100`: the sampler cannot tell 900 Hz from 100 Hz advancing backward). Anti-alias filtering before the ADC, or a decisively higher `fs`, is a measurement-design decision — no amount of post-processing un-folds an alias.

**Oscilloscope probe compensation (×10 probe).** The probe tip is `R1 = 9 MΩ` in parallel with trimmer `C1`, feeding the scope input `R2 = 1 MΩ ∥ C2`. The divider is flat at all frequencies iff the two time constants match:

```
        C1                 C2
  o---||---+----------||---+--- scope input
       R1=9MΩ        R2=1MΩ
  signal            at scope: Vsig · R2/(R1+R2) at DC (÷10)
```

DC division is set by resistances (`R2/(R1+R2) = 1/10`); high-frequency division is set by capacitances (`C2/(C1+C2)`). Flat response needs both ratios equal, i.e. **`R1·C1 = R2·C2`** (then `C1 = C2/9`: about 11 pF trim for 100 pF input). Under-compensated (`C1` too small): square-wave corners round off (high frequencies under-read). Over-compensated: corners spike/overshoot. This is why every lab scope has a compensation trimmer and a 1 kHz cal output.

**Differential/isolation safety.** A bench DSO's ground clip is bonded to mains earth. Clipping it to a live node shorts that node to earth — sparks, trips, destroyed probes. Measuring mains-referenced or floating circuits needs a differential probe (rated for the common-mode voltage) or an isolation transformer, chosen before connecting anything.

**Kelvin four-wire sensing.** Measuring milliohm shunts or motor winding `Ra`, force leads carry the test current and separate sense leads (high-impedance voltmeter, ~no current, no drop) read the voltage at the element itself:

```
 force+ o----[lead R]----+----[element R]----+----[lead R]----o force-
                         |   sense taps on element only   |
 sense+ o----------------+                    +--------------o sense-
 (voltmeter draws ~0 A → no error from lead resistance)
```

Two-wire measurement folds lead resistance into the result — fatal at milliohms, invisible at kilohms. Four-wire eliminates it by construction.


## 12.7 Illumination note `[University / BEEE Syllabus Annex]`

Illuminance is luminous flux per unit area, unit lux. A point source obeys an inverse-square falloff with distance. Workshop lighting design starts from required lux and room geometry. Lamp efficacy (lumens per watt) sets installed power. Full lighting design belongs to building-services courses. BEE scope needs units, the inverse-square idea and efficacy awareness.

## 12.8 Electrical power sources survey `[University / BEEE Syllabus Annex]`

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

## 12.9 Annex deep dives `[University / BEEE Syllabus Annex]`

Annex deep dives: illumination design, estimating and tariffs (optional, Section 12.0 map).

### 12.9.1 Inverse-square illuminance worked

**Worked Example 12.11 — inverse-square illumination.**

**Problem:** Source intensity 400 cd. Distance 4 m, normal incidence. Find the illuminance at the bench.

```
point source 400 cd at 4 m, normal incidence on bench
E = I/d² (inverse square, lux)
```

Plan: illuminance falls with square of distance.


**Solution:**

1. `E = I/d^2 = 400/16 = 25 lux`.

2. At 8 m: `400/64 = 6.25 lux` (quarter).

3. Doubling distance quarters illuminance.

4. Lamp placement and luminaire distribution therefore dominate lighting design.

**Engineering check:** Off-normal incidence multiplies by cosine of incidence angle. ✓




### 12.9.2 Pioneer spotlight: Kelvin

William Thomson, Lord Kelvin, built cable signalling and precision galvanometers. Compass and mirror galvanometer sensitivity underpinned telegraphy worldwide. Modern digital meters are his measurement philosophy miniaturised. Section 12.1.1 deflection principles descend from his instruments.


### 12.9.3 Estimating format recap

Estimate = quantities × schedule rates + contingency (20 points × Rs. 450, plus 10 percent contingency: Rs. 9900). Sanction levels split estimates by value; measurement books record executed quantities for billing. Running-cost estimates (energy-cost arithmetic) complete the life-cycle picture. The three-line format (quantity build-up, rate application, contingency statement) keeps the estimate auditable.






### 12.9.4 Illumination design essentials

Utilisation factor: fraction of lamp lumens reaching the working plane. Depreciation (maintenance) factor derates for dirt and lamp ageing. Number of lamps: `N = (E × A)/(Φ_lamp × UF × MF)`.

**Common trap:** inverse square: E at 4 m from 400 cd is 25 lux (400/16). (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.12 — installed lumens from target lux (compact drill).**

**Problem:** Target 200 lux on 20 m<sup>2</sup>, UF 0.6, MF 0.8. Installed lumens.

```
target 200 lux × 20 m² with UF=0.6, MF=0.8
installed lumens = E·A/(UF·MF)
```

Plan: utilisation and maintenance factors inflate lamp lumens.


**Answer:** Plane lumens `4000`; installed `4000/(0.6×0.8) = 8330 lm` (eight 1100-lm lamps = 8800 lm with margin).

**Engineering check:** Lighting design is photometry plus ergonomics, not bulb shopping.
### 12.9.5 Illumination quantities recap

Luminous flux (lumens) measures total light output. Luminous intensity (candela) measures flux per steradian in a direction. Illuminance (lux) measures flux landing per square metre. The three quantities chain: source lumens → directional candela → surface lux. Section 12.9.1 inverse-square arithmetic is the last link. Luminance (cd/m<sup>2</sup>) measures perceived brightness of a surface and governs glare assessment.

Colour rendering and correlated colour temperature extend photometry into perception quality. Task lighting standards specify lux by activity: corridors tens of lux, offices hundreds, precision inspection near a thousand. Standard questions compute E = I/d<sup>2</sup> with cosine correction and luminaire counts with utilisation factors (Examples 12.11 and 12.12). Both methods are in this chapter; label which one the question invokes.



### 12.9.6 Tariffs and load factor

Energy charges bill kWh consumed; demand charges bill maximum kVA drawn in any settlement window. Two consumers with identical kWh pay differently when one's peak is spiky. Load factor (average ÷ maximum demand) grades schedule flatness. High load factor amortises infrastructure best. Power-factor clauses (Section 4.7.10; Chapter 5) penalise lagging var carriage. Time-of-day tariffs shift discretionary load off peaks via price signals. Smart meters record interval data enabling all four mechanisms simultaneously. BEE scope: definitions and the kWh/kW separation drill of Example 12.4. Industrial energy audits begin from billing analysis before touching hardware.


### 12.9.7 Oblique-incidence illuminance

**Common trap:** installed lumens divide by UF×MF (>1× target lumens). (See also the Common Errors Clinic, Section 12.10.)

**Worked Example 12.13 — cosine law at four metres (compact drill).**

**Problem:** Source 400 cd, bench point at 4 m, 45° off normal. Illuminance.

```
400 cd source, point 4 m away at 45° to normal
E = I·cos45°/d² (cosine law)
```

Plan: slant distance plus cosine projection.


**Answer:** Normal `400/16 = 25 lux`; oblique `25cos45° = 17.7 lux` (photometric files encode distance + cosine per direction).

**Engineering check:** Uniformity fails first at edges where cosine and distance compound.

**Common trap:** cosine law uses the angle at the surface normal (cos45° here). (See also the Common Errors Clinic, Section 12.10.)

## 12.10 Common errors clinic

- **Burden ignorance.** Meter impedance perturbs the measured circuit.
- **CT secondary open-circuit.** Dangerous voltage. Never open in service.
- **Fuse reuse.** Blown fuses are replaced, never bridged.
- **Earth as afterthought.** Fault clearance depends on it.
- **Lux linear distance assumption.** Inverse-square always.



## 12.11 Chapter summary

- PMMC: torque ∝ i, DC only, linear scale. Moving-iron: torque ∝ i<sup>2</sup>, AC/DC rms.
- Shunt: `R_sh = I_m R_m/(I - I_m)`. Multiplier: `R_mult = V/I_m - R_m`.
- Wattmeter reads `VI cos φ`. Energy meter: `kWh = revolutions/K`.
- Protection rating sits between load current and conductor damage current.
- Touch voltage rises with earth resistance. Maintain earthing; add RCCB protection.

## 12.12 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P12.1** Find the sensitivity (Ω/V) of a PMMC movement rated 50 Ω, 1 mA full-scale. `[A]`
- **P12.2** A 50 Ω, 1 mA movement is to read up to 5 A. Find the shunt resistance. `[A]`
- **P12.3** A 300/5 A CT feeds a 5 A meter. Primary current is 281.25 A. Find the secondary current. `[A]`
- **P12.4** Why does a moving-iron meter read RMS current regardless of waveform polarity, while a PMMC meter does not? `[A]`
- **P12.5** Why is a PMMC scale essentially uniform (linear) while a moving-iron scale is cramped at the low end? `[A]`

**Section B — standard.**
- **P12.6** A wattmeter sees 230 V, 10 A, pf 0.866. Find its reading. `[B]`
### Tier B — Standard university mastery `[B]`

- **P12.7** Prospective fault current at a socket is 50 A. Touch voltage must not exceed 25 V. Using `Vt ≈ If·RE`, find the maximum permissible earth resistance RE. `[B]`
- **P12.8** Find load current for 1500 W at 230 V. State a suitable fuse reasoning. `[B]`
- **P12.9** Balanced three-phase load: `V_ph = 230 V`, `I_ph = 5 A`, pf 0.9. Find total power. `[B]`
- **P12.10** Meter constant 1000 rev/kWh. A 2 kW load runs 1.5 hours. Find disc revolutions. `[B]`
- **P12.11** Wheatstone bridge (Section 12.3.3) at balance with `R1 = 100 Ω`, `R2 = 470 Ω`, `R3 = 200 Ω`. Find `Rx`. `[B]`
- **P12.12** A 50 Ω, 1 mA PMMC movement is extended to a dual-range voltmeter covering 10 V and 50 V full-scale. Find the series multiplier resistance for each range and the voltmeter sensitivity in Ω/V. `[B]`
- **P12.13** Running cost: a 1 kW heater runs for 0.3 h. Find the energy used, in kWh. `[B]`

**Section C — extension.**
- **P12.14** Supply 230 V, body 1000 Ω, earth 20 Ω, fault-loop resistance outside the parallel pair 2.0 Ω (TT loop: source + line + `RB` outside the `RE ∥ Rbody` pair, Section 12.4.3). Find fault current, touch voltage and body current, and state which protective device must clear the fault. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P12.15** A lamp emits 2000 lumens isotropically. Find the illuminance at 2 m. `[C]`
- **P12.16** Wet skin: body resistance 500 Ω, earth 10 Ω, supply 230 V, fault-loop resistance outside the parallel pair 2.0 Ω (TT loop: source + line + `RB` outside the `RE ∥ Rbody` pair, Section 12.4.3). Find Ifault, Vtouch and Ibody, and compare with the dry-skin case. `[C]`
- **P12.17** Two-wattmeter sum check: `V_L = 400 V`, `I_L = 5 A`, pf 0.8 balanced. Find total power. `[C]`
- **P12.18** Derive PMMC deflection torque `Td = N·B·A·I` (N turns, coil area A = l·w) from the force on a current-carrying conductor, and evaluate for N = 100, B = 0.2 T, A = 2×10<sup>-4</sup> m<sup>2</sup>, I = 1 mA. `[C]`
- **P12.19** Design: scale the 50 Ω, 1 mA movement to a 20 A ammeter. Find the shunt. `[C]`

- **P12.20** TT system: 230 V, external loop (source + line + RB) 3 Ω, body 1000 Ω. Find Ifault, Vtouch and Ibody for RE = 20 Ω and RE = 5 Ω; does a 32 A MCB clear either? `[C]`
- **P12.21** Voltmeter loading: 20 V across equal 100 kΩ divider resistors; 1 MΩ voltmeter across the lower resistor. Find the reading, the error, and the corrected value using source resistance 50 kΩ. `[C]`
Answers to all problems are in Appendix C.

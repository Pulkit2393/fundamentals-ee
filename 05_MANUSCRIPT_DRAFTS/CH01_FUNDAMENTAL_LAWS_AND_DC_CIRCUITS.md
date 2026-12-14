# Chapter 1 — Fundamental Laws and DC Circuits

Charge, current, voltage, resistance, Kirchhoff's laws, mesh and nodal analysis. Magnetic-circuit definitions bridge to Chapter 7.

### Why This Matters

Real wiring is warm, drifting, and three-dimensional, yet first analysis pretends it is a tidy network of ideal resistors. The pretence works because Ohm's law localises: voltage drop per metre, current per cross-section, and resistance growth in a heating conductor can each be measured and folded into one resistance value. Kirchhoff's laws then make the network solvable with plain algebra, so fuse ratings, heater elements, and battery droop are predicted before copper is cut. The limits are explicit: heating bends real resistance, and fuses are chosen exactly where the ideal law starts to fail.

## 1.0 What a DC circuit is

A direct-current (DC) circuit carries current in one fixed direction. These elementary concepts are a prerequisite for every later chapter, from conductor materials and resistivity here to electromagnetism in Chapter 7.
Steady DC means every voltage and current is constant in time.
That constancy makes DC the right starting point.
Two conservation laws govern every DC circuit.
Charge is conserved at each junction.
Energy is conserved around each closed loop.
Those two statements are Kirchhoff's current law and Kirchhoff's voltage law.
This chapter builds both laws from physical definitions.
It then uses them to solve real circuits by hand.

### 1.0.1 The lumped-circuit idea (why KCL and KVL are allowed)

Circuit laws look like bookkeeping rules, but they rest on a physical idealisation worth stating once. A lumped circuit is one whose every connection is short compared with the wavelength `λ` of the signals it carries (`ℓ << λ`): at 50 Hz, `λ = c/f ≈ 6000 km`, so bench wiring is lumped by an enormous margin, and even at 1 MHz (`λ = 300 m`) a laboratory circuit qualifies. Two consequences follow. Charge cannot accumulate at a node (the `∂q/∂t` displacement term is negligible inside the wiring), so currents entering a node must sum to zero — that is KCL. And the changing flux through any measurement loop is negligible (the `∂Φ/∂t` induction term belongs inside the labelled inductors, not in empty space), so voltage drops around a loop sum to zero — that is KVL. When a circuit stops being lumped (long transmission lines, antennas, high-speed board traces), these gifts expire and fields must be solved directly; everything in this book lives safely inside the lumped idealisation.

## 1.1 Charge, current, voltage, power and energy

### 1.1.1 Electric charge and current

Charge is the basic electrical quantity.
It is measured in coulombs, symbol C.
Current is the rate at which charge passes a point.
Current is measured in amperes, symbol A.
One ampere means one coulomb per second.

```
i = dq/dt        q = ∫ i dt
```

In steady DC, `q = i × t` because `i` is constant.
Five amperes flowing for two minutes move `5 × 120 = 600 C` of charge.

Current direction needs a convention.
This book uses passive sign convention.
Current enters the positive voltage terminal of a load.
With that convention, absorbed power is `p = v × i`.
Generated power is negative absorbed power.
One convention, used everywhere, prevents sign chaos.

### 1.1.2 Voltage and potential difference

Voltage is energy per unit charge.
It is measured in volts, symbol V.
One volt means one joule per coulomb.
A voltage drop is energy given up by charges.
A voltage rise is energy supplied to charges.
Batteries and generators provide rises.
Resistors and motors produce drops across themselves.

### 1.1.3 Power and energy

Power is the rate of energy transfer.
It is measured in watts, symbol W.
Energy is accumulated power.
It is measured in joules, symbol J.
In steady DC, `w = p × t`.
Electricity billing uses the kilowatt-hour.
One kilowatt-hour equals `1000 W × 3600 s = 3.6 × 10^6 J`.

**Worked Example 1.1 — resistor power.**

**Problem:** A 12 V source drives a 4 Ω resistor. Find the resistor current and the power it absorbs.

**Solution:**

1. By Ohm's law (next section), current is `12/4 = 3 A`.

2. Power absorbed by the resistor is `V × I = 12 × 3 = 36 W`.

3. *Check by the second form:* `V²/R = 144/4 = 36 W`.

**Engineering check:** Both forms agree. ✓

**Worked Example 1.2 — energy over one minute.**

**Problem:** A 10 Ω resistor carries a steady 2 A for 60 s. Find the energy consumed in one minute.

**Solution:**

1. Power is `I²R = 4 × 10 = 40 W`.

2. Energy is `40 × 60 = 2400 J`.

3. In kilowatt-hours this is `2400 / 3.6×10^6 = 0.000667 kWh`.

**Engineering check:** The joule figure is the useful one for circuit work. ✓

## 1.2 Resistance and Ohm's law

### 1.2.1 Ohm's law

For a metallic conductor at fixed temperature,
voltage across it is proportional to current through it.

```
v = i R
```

`R` is resistance in ohms (Ω).
The law says the `v–i` graph is a straight line through the origin.
Its slope is `R`.
A steep slope means large resistance.
A shallow slope means small resistance.

Conductance is the reciprocal of resistance.

```
G = 1/R        unit: siemens (S)
```

Conductance measures how easily current flows.
Resistance measures how strongly flow is opposed.
Use whichever makes the equations shorter.

### 1.2.2 Resistance from material and shape

Resistance grows with length.
Resistance falls with cross-sectional area.
Resistance depends on the material through resistivity `ρ` (rho).

```
R = ρ l / A
```

A long thin wire resists strongly.
A short thick bar resists weakly.
Copper has `ρ ≈ 1.72 × 10^-8 Ω·m` at room temperature.

**Worked Example 1.3 — wire resistance.**

**Problem:** A copper wire is 50 m long with area 2.5 mm². Find the resistance of the wire.

**Solution:**

1. `R = (1.72×10^-8 × 50) / (2.5×10^-6) = 0.344 Ω`.

2. 0.344 Ω is plausible.

**Engineering check:** 50 m of thick copper should be well under one ohm. ✓

### 1.2.3 Temperature dependence

Resistance rises with temperature for metals.
The linear model is:

```
R2 = R1 [1 + α (T2 - T1)]
```

Here `α` is the temperature coefficient of resistance.
For copper, `α ≈ 0.00393 per °C` near room temperature.
For aluminium, `α ≈ 0.00403 per °C`.
Carbon is a non-metallic resistive conductor with semiconductor-like behaviour: its resistance falls as temperature rises, the opposite sign to copper. True insulators (glass, mica, porcelain) sit orders of magnitude higher in resistance, so carbon belongs with resistive heating elements and NTC thermistors, not with them.

**Worked Example 1.4 — hot copper winding.**

**Problem:** A copper coil measures 10 Ω at 20 °C. Find its resistance at 75 °C.

**Solution:**

1. Use `R2 = R1[1 + α(T2 − T1)]` with α = 0.00393 per °C for copper:

```
R2 = 10 [1 + 0.00393 × (75 - 20)] = 10 × 1.21615 = 12.16 Ω
```

2. Heating raised resistance by about 22 percent.

**Engineering check:** Motor designers allow for exactly this rise. ✓

## 1.3 Series and parallel combinations

### 1.3.1 Series resistors

Series elements share one current.
Their voltages add.
So resistances add too:

```
R_eq = R1 + R2 + R3 + ...
```

### 1.3.2 Parallel resistors

Parallel elements share one voltage.
Their currents add.
Conductances add:

```
G_eq = G1 + G2 + G3 + ...        1/R_eq = 1/R1 + 1/R2 + ...
```

For two resistors only, `R_eq = R1 R2 / (R1 + R2)`.
That shortcut is called product-over-sum.
The equivalent is always smaller than the smallest branch.
That fact is a fast sanity check.

### 1.3.3 Voltage division

Series resistors divide voltage in proportion to resistance.
The voltage across `R2` in a series pair fed by `V` is:

```
V2 = V × R2 / (R1 + R2)
```

**Worked Example 1.5 — voltage division.**

**Problem:** Resistors 2 kΩ and 4 kΩ in series across 24 V. Find the voltage across the 4 kΩ resistor.

**Solution:**

1. `Current is 24 / 6000 = 0.004 A = 4 mA`.

2. Voltage across the 4 kΩ resistor is `24 × 4000/6000 = 16 V`.

3. The other resistor takes the remaining 8 V.

**Engineering check:** 16 + 8 = 24 V, the full supply. ✓

### 1.3.4 Current division

Parallel resistors divide current in inverse proportion.
The current through `R1` fed by total current `I` is:

```
I1 = I × R2 / (R1 + R2)
```

The smaller resistor takes the larger share.
That surprises beginners, so remember it as a slogan:
current favours the easy path.

**Worked Example 1.6 — current division.**

**Problem:** Resistors 6 Ω and 3 Ω in parallel carry a total of 3 A. Find the current through the 6 Ω resistor.

**Solution:**

1. Current through the 6 Ω resistor: `3 × 3/(6+3) = 1 A`.

2. Current through the 3 Ω resistor: `3 × 6/(6+3) = 2 A`.

3. Voltage across both is `1 × 6 = 6 V` and `2 × 3 = 6 V`.

4. Both checks pass.

**Engineering check:** 1 + 2 = 3 A. ✓

## 1.4 Kirchhoff's laws

### 1.4.1 Current law: charge cannot pile up

Kirchhoff's current law (KCL) states charge conservation at a node.
The algebraic sum of currents entering a node is zero.
Equivalently, current in equals current out.
A node is any junction of three or more branches.
KCL holds at every instant, even during transients.

### 1.4.2 Voltage law: energy around a loop

Kirchhoff's voltage law (KVL) states energy conservation around a loop.
Traverse a closed loop in one direction.
Add rises and subtract drops (or the reverse, consistently).
The algebraic sum around the loop is zero.
Equivalently, total rise equals total drop.
KVL also holds at every instant.
Chapter 3 relies on that fact when voltages change with time.

**Worked Example 1.7 — KVL with two sources.**

**Problem:** A single loop connects a 12 V source and a 6 V source aiding each other in series with a 4 Ω resistor and a 2 Ω resistor. Find the loop current, the voltage drop across each resistor, and verify KVL around the loop.

**Solution:**

1. Total driving voltage: `12 + 6 = 18 V` (the sources aid, so the rises add).

2. Total resistance: `4 + 2 = 6 Ω`.

3. Loop current: `I = 18/6 = 3 A`, the same everywhere in the single loop.

4. Resistor drops: `4 Ω × 3 A = 12 V` and `2 Ω × 3 A = 6 V`.

**Engineering check:** rises `12 + 6 = 18 V` equal drops `12 + 6 = 18 V`. ✓

## 1.5 Mesh and nodal analysis

### 1.5.1 Mesh analysis in four steps

Mesh analysis assigns one circulating current to each window (mesh).
Step one: draw the circuit and mark every mesh clockwise.
Step two: write KVL around each mesh.
A resistor shared by two meshes carries the difference of mesh currents.
Step three: solve the simultaneous equations (Chapter 0, Section 0.5).
Step four: branch currents are mesh currents or their differences.

**Worked Example 1.8 — two-mesh circuit.**

**Problem:** Two meshes side by side. Left branch: 12 V source in series with 3 Ω. Middle branch (shared): 2 Ω. Right branch: 6 Ω in series with a 4 V source oriented against clockwise mesh-2 travel. Find `i1`, `i2`, and the shared-resistor current.

**Solution:**

1. Mesh equations (clockwise currents `i1`, `i2`):

```
3 i1 + 2 (i1 - i2) = 12
2 (i2 - i1) + 6 i2 = -4
```

2. Simplified:
```
5 i1 - 2 i2 = 12
-2 i1 + 8 i2 = -4
```

3. Solution: `i1 = 2.4444 A`, `i2 = 0.1111 A`.

4. Current in the shared 2 Ω resistor, downward, is `i1 - i2 = 2.3333 A`.

**Engineering check:** Mesh 1: `5(2.4444) - 2(0.1111) = 12.222 - 0.222 = 12.00` and mesh 2: `-2(2.4444) + 8(0.1111) = -4.889 + 0.889 = -4.00` ✓.
### 1.5.2 Nodal analysis in four steps

Nodal analysis assigns one voltage to each essential node.
Step one: choose a reference node (ground, 0 V).
Step two: write KCL at each remaining node.
Currents leaving through resistors are `(V_node - V_other)/R`.
Step three: solve the simultaneous equations.
Step four: branch currents follow from Ohm's law on each branch.

**Worked Example 1.9 — single-node circuit.**

**Problem:** One node `V` connects to ground through 6 Ω, to a 20 V source through 4 Ω, and to a 10 V source through 2 Ω. Find `V` and the 6 Ω current.

**Solution:**

1. KCL at the node (currents leaving = 0):

```
(V - 20)/4 + V/6 + (V - 10)/2 = 0
```

2. Multiply by 12: `3(V - 20) + 2V + 6(V - 10) = 0`, so `11V = 120`.

3. Node voltage is `V = 10.9091 V`.

4. Current in the 6 Ω resistor is `10.9091/6 = 1.8182 A` downward.

**Engineering check:** Currents leaving: `(10.9091-20)/4 = -2.2727 A` (meaning 2.2727 A enters), `10.9091/6 = 1.8182 A` leaves, `(10.9091-10)/2 = 0.4545 A` leaves. Sum: `-2.2727 + 1.8182 + 0.4545 = 0` ✓.
**Worked Example 1.20 — nodal analysis with a current source.**

**Problem:** Node A receives 9 V through 3 Ω and a 3 A current source (directed into A); a 6 Ω load connects A to ground. Find `VA`, the load current, and the current in the 9 V branch.

**Solution:**

1. Currents leaving node A: through the load `VA/6`; back through the 3 Ω branch `(VA − 9)/3`. Currents entering A: the 3 A source.

2. KCL at A: `(VA − 9)/3 + VA/6 = 3`.

3. Multiply by 6: `2VA − 18 + VA = 18`, so `3VA = 36` and `VA = 12 V`.

4. Load current: `12/6 = 2 A` downward. Source-branch current: `(12 − 9)/3 = 1 A` flowing backward into the 9 V source — the current source drives 1 A back through it.

5. KCL audit: leaving A: load 2 A plus back-flow 1 A equals the 3 A entering. ✓

**Engineering check:** A negative branch current is information, not an error: the current source is strong enough to reverse-feed the voltage source. ✓

**Worked Example 1.21 — mesh analysis with a current source.**

**Problem:** Two meshes share a 3 Ω branch. Mesh 1 contains a 10 V source and its own 2 Ω resistor. Mesh 2 contains its own 4 Ω resistor and a 1 A current source in its outer branch (directed so mesh 2's clockwise current equals the source current). Find both mesh currents and the voltage across the shared 3 Ω resistor.

**Solution:**

1. The current source fixes mesh 2 current directly: `i2 = 1 A` clockwise.

2. KVL around mesh 1 (clockwise): rises 10 V; drops `2·i1` in its own resistor and `3·(i1 − i2)` in the shared branch (the two mesh currents oppose there).

3. `2·i1 + 3·(i1 − 1) = 10` gives `5·i1 = 13`, so `i1 = 2.6 A`.

4. Shared-branch current: `i1 − i2 = 1.6 A`, so the shared voltage is `3 × 1.6 = 4.8 V`.

**Engineering check:** Mesh 2 needs no KVL equation — the source dictates its current, and mesh 1 simply feels the 1 A opposition in the shared resistor. ✓

## 1.6 Magnetic vocabulary, deferred to Chapter 7

Magnetomotive force, flux, reluctance, permeability, leakage, fringing, Faraday's law and Fleming's rules are developed completely in Chapter 7, once the circuit laws of this chapter are secure. Only one bridge sentence is needed here: a coil carrying current `i` links flux to current through inductance, defined and used in Chapter 3 for energy storage and in Chapter 7 for magnetic circuits.

## 1.8 Deep dives

### 1.8.1 Series-parallel combinations

Real boards mix both patterns.
Reduce innermost groups first.
Untouched branches keep their values.

**Worked Example 1.11 — mixed reduction.**

**Problem:** A 10 Ω resistor feeds a parallel pair of 20 Ω resistors. Find the total resistance, the supply current and the voltage across the parallel pair.

**Solution:**

1. Equivalent: `20 ∥ 20 = 10 Ω`. Total: `10 + 10 = 20 Ω`.

2. On 100 V, supply current is `100/20 = 5 A`.

3. Drop across the lone resistor: `5 × 10 = 50 V`.

4. Drop across the pair: 50 V.

**Engineering check:** drops sum to supply. Each parallel branch carries 2.5 A. Total 5 A ✓

### 1.8.2 Energy billing arithmetic

Meters count kilowatt-hours.
A 2 kW heater runs 3 hours daily for 30 days.
Monthly energy: `2 × 3 × 30 = 180 kWh`.
At an illustrative tariff of ₹8 per unit, bill contribution is `180 × 8 = ₹1440`.
Tariffs vary by state and slab. The multiplication habit does not.
Always separate energy (kWh) from demand charge (kW).

### 1.8.3 Aluminium heating worked

An aluminium conductor measures 0.403 Ω at 20 °C (`α = 0.00403/°C`).
At 120 °C (rise of 100 °C): `R2 = 0.403 × (1 + 0.00403 × 100) = 0.5654 Ω`.
Resistance rose 40 percent.
Joint heating spirals: hotter joints resist more, dissipate more, heat further.
Copper (`α = 0.00393`) behaves similarly.
Thermal margins belong in every installation design.

### 1.8.4 Three power forms, one answer

For `V = 48 V`, `I = 4 A`, `R = 12 Ω`:
`P = VI = 192 W`. `P = I²R = 16 × 12 = 192 W`. `P = V²/R = 2304/12 = 192 W`.
Three routes, one value.
Examiners accept any form. Verification uses a second form.

### 1.8.5 Pioneer spotlight: Georg Simon Ohm

Georg Simon Ohm (1789–1854) published his law in 1827.
Colleagues initially mocked the abstract treatment.
Within decades the inverse-square style experiments became engineering bedrock.
His name now units resistance worldwide.
The law itself is empirical for metals at fixed temperature.
Chapter 1, Section 1.2.3 showed where it bends: heating changes resistance.
Respect the domain of every law in this book.

### 1.8.6 Common errors clinic

- **KCL sign chaos.** Pick entering positive once; never flip mid-node.
- **Voltage division with current source feeding.** Division formulas assume the stated topology. Re-derive when topology changes.
- **Forgetting heating.** Resistor values drift during measurements. Record temperature or keep currents modest.
- **Scalar KVL in AC-preview.** DC chapter only. AC loops are Chapter 4 phasor sums.

### 1.8.7 Concept check

**Q1.** Why do resistances add in series? *Answer:* One current, voltages add (KVL).
**Q2.** Why do conductances add in parallel? *Answer:* One voltage, currents add (KCL).
**Q3.** A hotter copper coil: resistance up or down? *Answer:* Up. Metals have positive temperature coefficients.
**Q4.** Street-light energy metering unit? *Answer:* Kilowatt-hour (kWh).

### 1.8.8 Lived example: torch lamp circuit

Two cells give 3 V. A torch bulb presents about 6 Ω when hot.
Current is `3/6 = 0.5 A`. Power in the filament is `3 × 0.5 = 1.5 W`.
Cold filament resistance is far lower, so switch-on current surges briefly.
Filament lamps therefore often fail at switch-on.
The same thermal logic explains fuse behaviour in Chapter 12.
Qualitative physics, quantitative habit: always ask what temperature does to resistance.

### 1.8.9 Ladder reduction worked

**Worked Example 1.12 — three-rung ladder.**

**Problem:** Ladder on 100 V: a near 10 Ω resistor in series with a parallel combination — a middle 10 Ω resistor across a far branch of 10 Ω + 10 Ω in series. Find the supply current.

**Solution:**

1. Start at the far end: 10 Ω in series with 10 Ω gives 20 Ω.
2. Parallel with the middle 10 Ω: `20 ∥ 10 = 6.6667 Ω`.

3. Add the near 10 Ω in series: total `16.6667 Ω`.

4. On 100 V, supply current is `100/16.6667 = 6 A`.

5. The near 10 Ω resistor drops `6 × 10 = 60 V`, leaving 40 V across the 6.6667 Ω combination.

6. Ladder reduction is the folded form of repeated series-parallel steps.

7. Automotive and house wiring are ladders in disguise.

**Engineering check:** middle branch current `40/10 = 4 A`; far branch `40/20 = 2 A`; sum 6 A ✓

### 1.8.10 Equipotential nodes and shorts

Wires of negligible resistance join points at equal potential.
Collapse each wire-connected group to one node before analysis.
Chapter 1 nodal analysis already assumes this.
A perfect short circuit is the limiting case: zero resistance, arbitrary current.
Real shorts have wire resistance. Worked Example 0.18 quantified wire resistance.
Short-circuit currents are therefore finite and calculable.
Protection sizing in Chapter 12 depends on that finiteness.

### 1.8.11 When Ohm's law bends

Ohm's law is a material property near fixed temperature and modest fields.
Filament lamps, thermistors and semiconductor junctions depart visibly.
Their `v–i` curves bend.
Appendix A handles junctions. Chapter 12 handles heated filaments through temperature coefficients.
Linear network theorems (Chapter 2) assume straight `v–i` lines.
Recognising nonlinearity before applying linearity is professional judgement.
Plot first. Theorise second.

### Extended study: temperature changes resistance

**Worked Example 1.12 — hot copper.**

**Problem:** Copper winding measures 10 ohm at 20°C. Temperature coefficient `α = 0.00393 /°C`. Find its resistance at 75 °C.

**Solution:**

1. At 75°C operating temperature:

```
R = 10 × [1 + 0.00393 × (75 - 20)] = 10 × 1.21615 = 12.1615 Ω
```

2. Resistance rose 21.6 percent.

3. Motor windings therefore draw less current hot than cold at fixed voltage.

4. Cold-start inrush partly reflects low winding resistance.

5. Insulation class limits that operating temperature rise.

6. Measure winding resistance cold, correct hot, and compare with nameplate data.

**Engineering check:** Hospitals of machine maintenance run on exactly this arithmetic. ✓

### Extended study: parallel combinations and current division

**Worked Example 1.13 — three-way parallel.**

**Problem:** Resistors 6 Ω, 10 Ω and 15 Ω in parallel. Find the equivalent resistance of the three parallel resistors.

**Solution:**

1. `Conductance: 1/6 + 1/10 + 1/15 = 0.1667 + 0.10 + 0.0667 = 0.3333 S`.

2. Equivalent resistance: `1/0.3333 = 3 Ω`.

3. Note the equivalent is below the smallest branch (6 Ω). Parallels always pull below the minimum.

4. At 30 V across the combination: branch currents are 5 A, 3 A and 2 A.

5. Total: 10 A. Check: `30/3 = 10 A`. Agreement confirms the arithmetic.

6. Current divides inversely with resistance. The 6 Ω branch takes the largest share.

**Engineering check:** Designers exploit that inverse law in current-divider networks and meter shunts (Chapter 12). ✓

### Extended study: two-loop Kirchhoff analysis

**Worked Example 1.14 — mesh currents.**

**Problem:** Two meshes share a 2 Ω resistor. Mesh 1 has 4 Ω own resistance plus the 2 Ω shared resistor and is driven by 24 V. Mesh 2 has 6 Ω own resistance plus the 2 Ω shared resistor and is driven by 12 V aiding the same circulation. Find the mesh currents I1 and I2.

**Solution:**

1. Equations: `6I1 - 2I2 = 24` and `-2I1 + 8I2 = 12`.

2. Solve: determinant `48 - 4 = 44`.

```
I1 = (24×8 + 2×12)/44 = 216/44 = 4.9091 A
```

```
I2 = (6×12 + 2×24)/44 = 120/44 = 2.7273 A
```

3. Shared-resistor current: `I1 - I2 = 2.1818 A` downward.

4. If the 12 V source opposed instead, `I2` turns negative: `-0.5455 A`.

5. Negative mesh current simply means the assumed circulation was backwards.

6. Nothing is wrong. Report magnitudes with true directions.

**Engineering check:** Chapter 2 systematises this with matrices and Cramer's rule (Chapter 0). ✓

### Extended study: energy billing arithmetic

**Worked Example 1.15 — household energy charge.**

**Problem:** Loads average 750 W over an evening of 5 hours, daily for 30 days. Find the total energy consumed in 30 days, in kWh.

**Solution:**

1. Daily energy: `0.75 × 5 = 3.75 kWh`.

```
Monthly: 3.75 × 30 = 112.5 kWh
```

2. Add daytime loads totalling 37.5 kWh monthly: total 150 kWh.

3. At an energy charge of Rs. 6 per kWh: `150 × 6 = Rs. 900`.

4. Fixed charges, duties and taxes sit on top in real bills.

5. The calculation chain is power (kW) × time (h) = energy (kWh), always.

6. Confusing kW with kWh is the classic billing error.

**Engineering check:** Sanity anchor: 1 kWh runs a 100 W bulb for 10 hours. ✓

### Extended study: heating effects quantified

Joule heating `P = I²R` sizes every conductor in this book.
**Worked Example 1.16.**

**Problem:** A joint of 0.5 Ω carrying 10 A. Find the power dissipated in the joint.

**Solution:**

1. A joint of 0.5 Ω carrying 10 A dissipates `100 × 0.5 = 50 W`.

2. Fifty watts concentrated at one loose joint is a fire starter, not a rounding error.

3. Voltage drop across it: `10 × 0.5 = 5 V`, visible to a voltmeter.

4. That is why torque-checked terminations and periodic thermography exist.

5. Fuses exploit the same law deliberately: controlled melting at a designed weak point.

6. Chapter 12 returns to protection sizing with these numbers.

**Engineering check:** Heat first, protection second, elegance third — in that order on site. ✓

### Extended study: source internal resistance `[Advanced Extension]`

Real sources sag under load: `V_terminal = E - I·r`.
A 12 V battery of internal resistance 0.1 Ω feeding 11.9 A shows terminal voltage `12 - 1.19 = 10.81 V`.
Short-circuit current is `E/r = 120 A`, which is why terminals are fused.
Maximum power transfer (Chapter 2) occurs when load equals internal resistance.
Efficiency at that point is only 50 percent.
Power systems therefore operate far from matched condition by design.
The transformer equivalent circuit (Chapter 8) is this same source model, refined.

### Extended study: designing a heater element

**Worked Example 1.17 — resistance from power.**

**Problem:** A 1000 W immersion heater operates at 230 V. Find the required hot resistance of the element.

**Solution:**

1. Required hot resistance: `R = V²/P = 230²/1000 = 52.90 Ω`.

2. Running current: `I = P/V = 1000/230 = 4.3478 A`.

3. Nichrome wire is chosen because its resistivity is high (about 70 times copper) and it resists oxidation at red heat. A designer picks wire gauge and length to land near 52.9 Ω hot, remembering that nichrome resistance changes little with temperature — precisely why it, and not copper, forms heating elements.

4. Cold resistance is marginally lower, so switch-on current barely exceeds running current. Contrast copper windings, whose cold resistance invites surge (Section 1.2.3).

5. Heater ratings therefore tolerate wide voltage variation gracefully: at 200 V the same element gives `(200²)/52.9 = 756.14 W`.

6. Power marketed on a plate is always at rated voltage. Examiners test that sentence relentlessly.

**Engineering check:** Element life falls sharply when surface loading (W/mm²) is excessive, because local hot spots oxidise the wire. Good design spreads length generously. The laboratory observes element colour as a rough temperature indicator: dull red is normal service; bright yellow signals impending failure. ✓

### Extended study: feeder resistance and voltage drop

**Worked Example 1.18 — a 50 m copper run.**

**Problem:** Copper conductor, length 50 m, cross-section 2.5 mm², resistivity `1.68×10⁻⁸ Ω·m`. Find the one-way resistance of the run.

**Solution:**

1. `One-way resistance: R = ρl/A = 1.68×10⁻⁸ × 50 / 2.5×10⁻⁶ = 0.336 Ω`.

2. At 16 A the one-way drop is `0.336 × 16 = 5.376 V`; the loop (go and return) doubles this to 10.752 V, about 4.7 percent of 230 V.

3. That percentage is the real design constraint on long socket circuits, not heating alone. Standards therefore cap circuit voltage drop (commonly 5 percent for power circuits in Indian practice) and force larger conductors on long runs.

4. Heating check: `I²R` per conductor is `256 × 0.336 = 86.016 W` dissipated along the run — the economic cost of undersizing, paid forever as energy.

5. Aluminium feeders appear cheaper per metre but need roughly 1.6 times the cross-section for equal resistance, and jointing demands care. Copper dominates final circuits for exactly these reasons.

**Engineering check:** Section 12.7.2 computed a shorter run; this longer one shows drop, not heat, becoming the binding limit. Always check both criteria and report the governing one. ✓

### Extended study: cells, EMF and terminal behaviour

A cell's EMF is its open-circuit voltage; its internal resistance converts part of that EMF into internal heat under load. Terminal voltage therefore sags linearly with current: `V = E − Ir`. Two measurements at different loads determine both E and r from simultaneous equations, which is the principle behind battery-condition tests.
Short-circuit current `E/r` can reach hundreds of amperes even from small cells, which is why battery terminals are insulated and fused — a dropped spanner across a truck battery becomes a welding arc.
Series cells add EMFs and internal resistances together; parallel cells average EMF but divide internal resistance. Mixed groups trade voltage against capacity and current capability.
State of charge moves both E and r, so a single-load test can mislead. Professional battery testers apply a standardised load near half the rated cranking amps and read voltage under that known stress.
Chapter 9 generators obey the same terminal equation with armature resistance in the r role. The source model learned here returns throughout the book wearing different component costumes.

## 1.9 Chapter summary

- `v = iR`, `G = 1/R`, `R = ρl/A`, and `R2 = R1[1 + α(T2 - T1)]`.
- Series resistances add. Parallel conductances add.
- Voltage divides with resistance. Current divides against resistance.
- KCL: currents at a node sum to zero. KVL: voltages around a loop sum to zero.
- Mesh currents solve loops. Node voltages solve junctions.
- `F = Ni`, `Φ = F/R_m`, `B = Φ/A`, `H = Ni/l`.
- Induced emf opposes the flux change that caused it (Lenz).

## 1.10 Problems

**Section A — conceptual.**
- **P1.1** A 48 V source feeds a 12 Ω resistor. Find the current and the power absorbed. `[A]`
- **P1.2** Find the resistance of 100 m of copper wire of 1 mm² cross-section. (Copper resistivity 1.72×10^-8 Ω·m.) `[A]`
- **P1.3** A coil is 5 Ω at 20 °C with temperature coefficient 0.004 per °C. Find its resistance at 80 °C. `[A]`

**Section B — standard.**
- **P1.4** Resistors 5 kΩ and 10 kΩ are in series across 30 V. Find the voltage across the 10 kΩ resistor. `[B]`
- **P1.5** A total current of 5 A enters parallel resistors of 4 Ω and 8 Ω. Find the current in the 4 Ω resistor. `[B]`
- **P1.6** A 1 kW heater runs for 5 hours. Find the energy consumed in kilowatt-hours. `[B]`
- **P1.7** A loop has voltage rises totalling 18 V and one known drop of 6 V. Find the remaining drop voltage. `[B]`
- **P1.8** A node connects to 20 V through 4 Ω, to ground through 6 Ω, and to 10 V through 2 Ω. Find the node voltage and the current in the 6 Ω resistor. `[B]`
- **P1.9** A 10 Ω resistor carries 2 A for 60 s. Find the energy dissipated in joules. `[B]`

**Section C — extension.**
- **P1.10** Five amperes flow for two minutes through a conductor. Find the charge transferred in coulombs. `[C]`
- **P1.11** Invert Worked Example 1.3: a wire 50 m long with resistance 0.344 Ω has area 2.5 mm². Find its resistivity. `[C]`
- **P1.12** A magnetic core joins `N = 200` turns carrying 2 A, mean length 0.4 m, `μr = 1000`, area 10^-3 m². Find mmf, flux and flux density. `[C]`

Answers to all problems are in Appendix C.

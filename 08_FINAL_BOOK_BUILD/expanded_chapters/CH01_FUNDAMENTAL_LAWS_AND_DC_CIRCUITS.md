# Chapter 1 — Fundamental Laws and DC Circuits

Charge, current, voltage, resistance, Kirchhoff's laws, mesh and nodal analysis.

### Why This Matters

Real wiring is warm, drifting, and three-dimensional, yet first analysis pretends it is a tidy network of ideal resistors. The pretence works because Ohm's law localises: voltage drop per metre, current per cross-section, and resistance growth in a heating conductor can each be measured and folded into one resistance value. Kirchhoff's laws then make the network solvable with plain algebra, so fuse ratings, heater elements, and battery droop are predicted before copper is cut. The limits are explicit: heating bends real resistance, and fuses are chosen exactly where the ideal law starts to fail.

## 1.0 What a DC circuit is

A direct-current (DC) circuit carries current in one fixed direction. These elementary concepts are a prerequisite for every later chapter, from conductor materials and resistivity here to electromagnetism in Chapter 7. Steady DC means every voltage and current is constant in time. That constancy makes DC the right starting point. Two laws govern every DC circuit. Charge is conserved at each junction — that is Kirchhoff's current law.

The electric field round a lumped loop is conservative (no external changing flux threads the loop), so voltages sum to zero round it — that is Kirchhoff's voltage law (Section 1.4.2). Energy conservation is the consequence when both hold together, not either law alone. This chapter builds both laws from physical definitions. It then uses them to solve real circuits and DC networks by hand.

### 1.0.1 The lumped-circuit idea (why KCL and KVL are allowed)

Circuit laws look like bookkeeping rules, but they rest on a physical idealisation worth stating once. A lumped circuit is one whose every connection is short compared with the wavelength `λ` of the signals it carries (`ℓ << λ`): at 50 Hz, `λ = c/f ≈ 6000 km`, so bench wiring is lumped by an enormous margin, and even at 1 MHz (`λ = 300 m`) a laboratory circuit qualifies. Two consequences follow.

Charge cannot accumulate at a node (the `∂q/∂t` displacement term is negligible inside the wiring), so currents entering a node must sum to zero — that is KCL. And the changing flux through any measurement loop is negligible (the `∂Φ/∂t` induction term belongs inside the labelled inductors, not in empty space), so voltage drops around a loop sum to zero — that is KVL. When a circuit stops being lumped (long transmission lines, antennas, high-speed board traces), these gifts expire and fields must be solved directly; everything in this book lives safely inside the lumped idealisation.

## 1.1 Charge, current, voltage, power and energy

### 1.1.1 Electric charge and current

Charge is the basic electrical quantity. It is measured in coulombs, symbol C. Current is the rate at which charge passes a point. Current is measured in amperes, symbol A. One ampere means one coulomb per second.

```
i = dq/dt
q = ∫ i dt
```

In steady DC, `q = i × t` because `i` is constant. Five amperes flowing for two minutes move `5 × 120 = 600 C` of charge.

Current direction needs a convention. This book uses passive sign convention. Current enters the positive voltage terminal of a load. With that convention, absorbed power is `p = v × i`. Generated power is negative absorbed power. One convention, used everywhere, prevents sign chaos.

### 1.1.2 Voltage and potential difference

Voltage is energy per unit charge. It is measured in volts, symbol V. One volt means one joule per coulomb. A voltage drop is energy given up by charges. A voltage rise is energy supplied to charges. Batteries and generators provide rises. Resistors and motors produce drops across themselves.

### 1.1.3 Power and energy

Power is the rate of energy transfer. It is measured in watts, symbol W. Energy is accumulated power. It is measured in joules, symbol J. In steady DC, `w = p × t`. Electricity billing uses the kilowatt-hour. One kilowatt-hour equals `1000 W × 3600 s = 3.6 × 10^6 J`.

### 1.1.4 The circuit elements and their `v-i` pictures

Every circuit in this book is built from six ideal elements. Picture each element by its `v-i` graph: voltage `v` vertical, current `i` horizontal, current arrow entering the `+` terminal (passive sign convention).

```
Ideal resistor          Ideal voltage source    Ideal current source
v ^       / slope=R     v ^                     v ^        | i=Is
  |      /                |--------- v=Vs         |        |
  |     /                 |                       |        |
  |    /                  |                       |        |
  +----> i                +----> i                +--------+--> i
```

- **Resistor:** `v = iR`, a straight line through the origin. It absorbs power.
- **Ideal voltage source:** `v = Vs` no matter what current flows. The graph is a horizontal line at height `v = Vs` (parallel to the horizontal `i`-axis, just like a short circuit `v = 0`). It can absorb a negative power (deliver) when current leaves its `+` terminal.
- **Ideal current source:** `i = Is` no matter what voltage appears across it. The graph is a vertical line at `i = Is` (parallel to the vertical `v`-axis, just like an open circuit `i = 0`).
- **Open circuit:** `i = 0` at any `v` (infinite resistance; the vertical axis itself).
- **Short circuit:** `v = 0` at any `i` (zero resistance; the horizontal axis itself).
- **Dependent source:** like an independent source, but its value is set by another voltage or current in the circuit, e.g. `v = mu x v_control`. Its graph is the same shape, but the line moves when the controlling quantity moves.

Read any `v-i` picture with one question: *what stays constant as the other quantity is free to change?* Constant voltage means a **horizontal** source line; constant current means a **vertical** source line. This one picture prevents most beginner sign errors, because the passive sign convention is already drawn into every graph.

**Worked Example 1.1 — resistor power.**

**Problem:** A 12 V source drives a 4 Ω resistor. Find the resistor current and the power it absorbs.

```
[12 V source] + terminal top rail---[4 Ω]---+ back to (−)
current i leaves source +, enters resistor + end (passive sign),
clockwise
```

Plan: Ohm's law gives the one loop current; power follows from `P = V·I`.


**Solution:**

1. By Ohm's law `v = iR` (Section 1.1.4 picture, slope `R = 4 Ω`): current is `12/4 = 3 A`.

2. Power absorbed by the resistor is `V × I = 12 × 3 = 36 W`.

3. *Check by the second form:* `V^2/R = 144/4 = 36 W`.

**Engineering check:** Both forms agree. ✓

**Common trap:** using P = V<sup>2</sup>/R with the wrong V (source voltage instead of resistor voltage when in series). (See also the Common Errors Clinic, Section 1.6.)

![Figure 1.1: Voltage divider and current divider (passive sign convention)](../../06_BOOK_ASSETS/figures/fig22_voltage_current_dividers.png)


**Worked Example 1.2 — energy over one minute.**

**Problem:** A 10 Ω resistor carries a steady 2 A for 60 s. Find the energy consumed in one minute.

```
resistor 10 Ω carrying steady i = 2 A (direction into + terminal)
no source drawn: the element and its current are the whole problem
```

Plan: power first (`I^2R`), energy is power × time.


**Solution:**

1. Power is `I^2R = 4 × 10 = 40 W`.

2. Energy is `40 × 60 = 2400 J`.

3. In kilowatt-hours this is `2400 / 3.6×10^6 = 0.000667 kWh`.

**Engineering check:** The joule figure is the useful one for circuit work. ✓

**Common trap:** reporting energy in joules when the question (or bill) needs kWh — factor 3.6×10<sup>6</sup>. (See also the Common Errors Clinic, Section 1.6.)

![Figure 1.2: Kirchhoff's current and voltage laws](../../06_BOOK_ASSETS/figures/fig23_kcl_kvl_laws.png)


## 1.2 Resistance and Ohm's law

### 1.2.1 Ohm's law

For a metallic conductor at fixed temperature, voltage across it is proportional to current through it.

```
v = i R
```

`R` is resistance in ohms (Ω). The law says the `v–i` graph is a straight line through the origin. Its slope is `R`. A steep slope means large resistance. A shallow slope means small resistance.

Conductance is the reciprocal of resistance.

```
G = 1/R        unit: siemens (S)
```

Conductance measures how easily current flows. Resistance measures how strongly flow is opposed. Use whichever makes the equations shorter.

### 1.2.2 Resistance from material and shape

Resistance grows with length. Resistance falls with cross-sectional area. Resistance depends on the material through resistivity `ρ` (rho).

```
R = ρ l / A
```

A long thin wire resists strongly. A short thick bar resists weakly. Copper has `ρ ≈ 1.72 × 10^-8 Ω·m` at room temperature.

**Worked Example 1.3 — wire resistance.**

**Problem:** A copper wire is 50 m long with area 2.5 mm<sup>2</sup>. Find the resistance of the wire.

```
copper wire, length 50 m, cross-section 2.5 mm²
modelled as one resistor R = ρ·l/A (no circuit drawn — material problem)
```

Plan: resistivity formula directly; mind mm<sup>2</sup> → m<sup>2</sup> conversion.


**Solution:**

1. `R = (1.72×10^-8 × 50) / (2.5×10^-6) = 0.344 Ω`.

2. 0.344 Ω is plausible.

**Engineering check:** 50 m of thick copper should be well under one ohm. ✓

### 1.2.3 Temperature dependence

Resistance rises with temperature for metals. The linear model is:

```
R2 = R1 [1 + α (T2 - T1)]
```

Here `α` is the temperature coefficient of resistance. For copper, `α ≈ 0.00393 per °C` near room temperature. For aluminium, `α ≈ 0.00403 per °C`. Carbon is a non-metallic resistive conductor with semiconductor-like behaviour: its resistance falls as temperature rises, the opposite sign to copper. True insulators (glass, mica, porcelain) sit orders of magnitude higher in resistance, so carbon belongs with resistive heating elements and NTC thermistors, not with them.

**Common trap:** leaving area in mm<sup>2</sup> while ρ is per metre — the 10<sup>-6</sup> conversion is the whole problem. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.4 — hot copper winding.**

**Problem:** A copper coil measures 10 Ω at 20 °C. Find its resistance at 75 °C.

```
copper coil, R = 10 Ω measured at 20 °C
modelled as one resistor whose value drifts with temperature
```

Plan: temperature law `R2 = R1[1+α(T2−T1)]` with copper α.


**Solution:**

1. Use `R2 = R1[1 + α(T2 − T1)]` with α = 0.00393 per °C for copper:

```
R2 = 10 [1 + 0.00393 × (75 - 20)] = 10 × 1.22 = 12.16 Ω
```

2. Heating raised resistance by about 22 percent.

**Engineering check:** Motor designers allow for exactly this rise. ✓

### 1.2.4 When Ohm's law bends

Ohm's law is a material property near fixed temperature and modest fields. Filament lamps, thermistors and semiconductor junctions depart visibly. Their `v–i` curves bend. Appendix A handles junctions. Section 1.2.3 handles heated conductors through temperature coefficients. Linear network theorems (Chapter 2) assume straight `v–i` lines. Recognising nonlinearity before applying linearity is professional judgement. Plot first. Theorise second.

Two resistances must never be confused on a bent curve. **Static (chord) resistance** is `v/i` at the operating point: the slope of the straight chord from the origin to the point. **Dynamic (incremental) resistance** is `dv/di` at that same point: the slope of the tangent there.

Linear circuit theory is nothing more than zooming into a sufficiently small neighbourhood of an operating point `Q` and replacing the curve by its tangent. The chord answers "what resistance would draw this current at this voltage?"; the tangent answers "how will voltage respond to a small extra current?". Both are legitimate — for different questions.

**Common trap:** using α at the wrong reference temperature (20 °C here, not 0 °C). (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.5 — a nonlinear load meets a source: the load line.**

**Problem:** A 10 V source with 100 Ω series resistance feeds a nonlinear load whose terminal law is `v = 50i + 200i^2` (v in volts, i in amperes). Find the operating current without a linear-equivalent shortcut.

```
10 V source (+)---[100 Ω]---+--- nonlinear load ---+--- back to (−)
load law v = 50i + 200i²; operating point = intersection with source
line v = 10 − 100i
```

Plan: plot source line and load curve; solve their intersection (quadratic).


**Solution:**

1. Source line (the load line): source KVL gives `v = 10 − 100i` — a straight line on the `v–i` plane.
2. Load curve `v = 50i + 200i^2` bends upward. The operating point is their intersection: `10 − 100i = 50i + 200i^2`, i.e. `200i^2 + 150i − 10 = 0`.
3. Positive root: `i = (−150 + √(150^2 + 8000))/400 = 61.6 mA`. Load voltage: `v = 10 − 100(0.0616) = 3.84 V`.
4. Graphical audit: at 50 mA the source line sits at 5.00 V against the load curve's 3.00 V; at 70 mA the order has reversed (3.00 V against 4.48 V), so the crossing lies between, as found.

**Engineering check:** No single resistance describes this load (chord resistance at the crossing `3.84/0.0616 = 62.3 Ω`; slope resistance `dv/di = 50 + 400i = 74.6 Ω` there) — Chapter 2's linear theorems are forbidden until a small-signal linearisation about the crossing point is declared. ✓

**Common trap:** accepting the negative quadratic root as a physical current in a passive load. (See also the Common Errors Clinic, Section 1.6.)

## 1.3 Series and parallel combinations



### 1.3.1 Series resistors

Series elements share one current. Their voltages add. So resistances add too:

```
R_eq = R1 + R2 + R3 + ...
```

### 1.3.2 Parallel resistors

Parallel elements share one voltage. Their currents add. Conductances add:

```
G_eq = G1 + G2 + G3 + ...
1/R_eq = 1/R1 + 1/R2 + ...
```

For two resistors only, `R_eq = R1 R2 / (R1 + R2)`. That shortcut is called product-over-sum. The equivalent is always smaller than the smallest branch. That fact is a fast sanity check.

### 1.3.3 Voltage division

Series resistors divide voltage in proportion to resistance. The voltage across `R2` in a series pair fed by `V` is:

```
V2 = V × R2 / (R1 + R2)
```

**Worked Example 1.6 — voltage division.**

**Problem:** Resistors 2 kΩ and 4 kΩ in series across 24 V. Find the voltage across the 4 kΩ resistor.

```
24 V source (+)---+--[2 kΩ]--+--[4 kΩ]--+--- back to (−)
current enters 2 kΩ first; find voltage across the 4 kΩ (second)
resistor
```

Plan: total resistance, loop current, then drop across 4 kΩ.


**Solution:**

1. `Current is 24 / 6000 = 0.004 A = 4 mA`.

2. Voltage across the 4 kΩ resistor is `24 × 4000/6000 = 16 V`.

3. The other resistor takes the remaining 8 V.

**Engineering check:** 16 + 8 = 24 V, the full supply. ✓

### 1.3.4 Current division

Parallel resistors divide current in inverse proportion. The current through `R1` fed by total current `I` is:

```
I1 = I × R2 / (R1 + R2)
```

The smaller resistor takes the larger share. That surprises beginners, so remember it as a slogan: current favours the easy path.

**Common trap:** applying the divider to total resistance instead of the 4 kΩ branch alone. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.7 — current division.**

**Problem:** Resistors 6 Ω and 3 Ω in parallel carry a total of 3 A. Find the current through the 6 Ω resistor.

```
3 A source feeds node T; from T to ground: [6 Ω] and [3 Ω] in parallel
currents leave T through each branch; KCL: branch currents sum to 3 A
```

Plan: current division — the 3 Ω branch takes the larger share.


**Solution:**

1. Current through the 6 Ω resistor: `3 × 3/(6+3) = 1 A`.

2. Current through the 3 Ω resistor: `3 × 6/(6+3) = 2 A`.

3. Voltage across both is `1 × 6 = 6 V` and `2 × 3 = 6 V`.

4. Both checks pass.

**Engineering check:** 1 + 2 = 3 A. ✓

**Common trap:** splitting current proportionally to resistance instead of conductance (inverse). (See also the Common Errors Clinic, Section 1.6.)

## 1.4 Kirchhoff's laws

### 1.4.1 Current law: charge cannot pile up

Kirchhoff's current law (KCL) states charge conservation at a node. The algebraic sum of currents at a node is zero, with currents entering taken as positive and currents leaving as negative. Equivalently, current in equals current out. A node is any point where two or more elements meet; an essential node joins three or more branches and carries a KCL equation. A two-element junction (a plain series connection) is a node but needs no equation — a trivial node. KCL holds at every instant, even during transients.

### 1.4.2 Voltage law: the field round a lumped loop is conservative

Kirchhoff's voltage law (KVL) states that the algebraic sum of voltages round a lumped loop is zero. The reason is a field statement, not energy conservation: round any closed path, `∮E·dl = −dΦ/dt` (Faraday's law), where `Φ` is the magnetic flux threading the loop. In a lumped circuit the loop threads no external time-varying flux at circuit scale (Section 1.0.1: loop size `ℓ ≪ λ`, and no core or magnet sweeping flux through the wiring loop), so `∮E·dl ≈ 0`: the electric field outside the elements is conservative (`∇×E = 0` there) and voltage drops are path-independent.

KVL then holds exactly for the lumped loop — but only because the enclosed-flux term vanishes; a loop threaded by a changing external flux (a pickup coil round a core) violates plain KVL by exactly `dΦ/dt`. Power balance is a separate consequence: summing `v_k i_k` over branches gives zero only when KCL and KVL hold together (Tellegen's theorem, Section 2.8). KVL alone conserves nothing. Traverse a closed loop in one direction. Add rises and subtract drops (or the reverse, consistently). The algebraic sum around the loop is zero. Equivalently, total rise equals total drop. KVL also holds at every instant. Chapter 3 relies on that fact when voltages change with time.

**Student question:** if an inductor's flux is changing, how can KVL still sum to zero round a loop containing it? **Answer:** the changing flux is confined inside the inductor's own core and winding — a small, local region that the lumped element replaces by its two terminals. Along the external wires, which enclose no changing flux, `E` is conservative and drops are path-independent. The inductor's terminal voltage `v_L = L·di/dt` is exactly the lumped bookkeeping entry that accounts for the confined flux change, so KVL round the external loop (source, wires, inductor terminals) balances. KVL fails only when changing flux threads the *external* wiring loop itself — for example a measuring loop wrapped round a transformer core. That is a measurement-loop error, not a circuit-law failure.

**Worked Example 1.8 — KVL with two sources.**

**Problem:** A single loop connects a 12 V source and a 6 V source aiding each other in series with a 4 Ω resistor and a 2 Ω resistor. Find the loop current, the voltage drop across each resistor, and verify KVL around the loop.

```
single loop clockwise: rises 12 V + 6 V (aiding), drops across [4 Ω]
then [2 Ω]
loop current i clockwise, same everywhere
```

Plan: total rise ÷ total resistance; drops by Ohm's law.


**Solution:**

1. Total driving voltage: `12 + 6 = 18 V` (the sources aid, so the rises add).

2. Total resistance: `4 + 2 = 6 Ω`.

3. Loop current: `I = 18/6 = 3 A`, the same everywhere in the single loop.

4. Resistor drops: `4 Ω × 3 A = 12 V` and `2 Ω × 3 A = 6 V`.

**Engineering check:** rises `12 + 6 = 18 V` equal drops `12 + 6 = 18 V`. ✓

**Common trap:** summing rises and drops with mixed signs — draw the loop arrow first. (See also the Common Errors Clinic, Section 1.6.)

## 1.5 Mesh and nodal analysis

### 1.5.1 Mesh analysis in four steps

Mesh analysis assigns one circulating current to each window (mesh). A window exists only for a planar circuit graph — one drawable on paper without any branch crossing another. When a graph cannot be drawn crossing-free (the classic case is a bridge strapped across a bridge; complete-graph strapping in utility wiring is the practical example), mesh currents are undefined as drawn: use nodal analysis, or fundamental-loop (tie-set) analysis on the abstract graph.

Never add a node at a crossing to force planarity: a junction dot joins conductors electrically and builds a different circuit whose crossing wires are shorted together. Supermesh bookkeeping handles shared current sources, not crossings. Step one: draw the circuit and mark every mesh clockwise. Step two: write KVL around each mesh. A resistor shared by two meshes carries the difference of mesh currents. Step three: solve the simultaneous equations (Chapter 0, Section 0.5). Step four: branch currents are mesh currents or their differences.

**Worked Example 1.9 — two-mesh circuit.**

**Problem:** Two meshes side by side. Left branch: 12 V source in series with 3 Ω. Middle branch (shared): 2 Ω. Right branch: 6 Ω in series with a 4 V source oriented against clockwise mesh-2 travel. Find `i1`, `i2`, and the shared-resistor current.

```
two meshes sharing middle [2 Ω] branch
left mesh: 12 V source (+) up, [3 Ω] in left arm; shared branch vertical
right mesh: [6 Ω] + 4 V source opposing clockwise travel; mesh currents
i1, i2 clockwise
```

Plan: two KVL loops sharing the middle branch current (i1 − i2).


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

![Figure 1.3: Two-mesh circuit](../../06_BOOK_ASSETS/figures/fig03_two_mesh_circuit.png)

### 1.5.2 Nodal analysis in four steps

Nodal analysis assigns one voltage to each essential node. Step one: choose a reference node (ground, 0 V). Step two: write KCL at each remaining node. Currents leaving through resistors are `(V_node - V_other)/R`. Step three: solve the simultaneous equations. Step four: branch currents follow from Ohm's law on each branch.

**Common trap:** double-counting the shared branch: its current is (i1 − i2), not i1 + i2, for same-direction meshes. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.10 — single-node circuit.**

**Problem:** One node `V` connects to ground through 6 Ω, to a 20 V source through 4 Ω, and to a 10 V source through 2 Ω. Find `V` and the 6 Ω current.

```
node V (top rail) to ground rail below
V-to-ground [6 Ω]; V—to 20 V source (+) through [4 Ω]; V—to 10 V source
(+) through [2 Ω]
```

Plan: one unknown node voltage — KCL at V with currents leaving.


**Solution:**

1. KCL at the node (currents leaving = 0):

```
(V - 20)/4 + V/6 + (V - 10)/2 = 0
```

2. Multiply by 12: `3(V - 20) + 2V + 6(V - 10) = 0`, so `11V = 120`.

3. Node voltage is `V = 10.9 V`.

4. Current in the 6 Ω resistor is `10.9/6 = 1.8182 A` downward.

**Engineering check:** Currents leaving: `(10.9-20)/4 = -2.2727 A` (meaning 2.2727 A enters), `10.9/6 = 1.8182 A` leaves, `(10.9-10)/2 = 0.4545 A` leaves. Sum: `-2.2727 + 1.8182 + 0.4545 = 0` ✓.

**Common trap:** forgetting that the 20 V source branch also carries its own current in the KCL sum. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.11 — nodal analysis with a current source.**

**Problem:** Node A receives 9 V through 3 Ω and a 3 A current source (directed into A); a 6 Ω load connects A to ground. Find `VA`, the load current, and the current in the 9 V branch.

```
node A to ground [6 Ω load]; A fed by 9 V (+) through [3 Ω]; 3 A source
arrow INTO A
KCL at A: currents leaving sum to 3 A entering
```

Plan: KCL at A; a negative branch result means reverse flow, not error.


**Solution:**

1. Currents leaving node A: through the load `VA/6`; back through the 3 Ω branch `(VA − 9)/3`. Currents entering A: the 3 A source.

2. KCL at A: `(VA − 9)/3 + VA/6 = 3`.

3. Multiply by 6: `2VA − 18 + VA = 18`, so `3VA = 36` and `VA = 12 V`.

4. Load current: `12/6 = 2 A` downward. Source-branch current: `(12 − 9)/3 = 1 A` flowing backward into the 9 V source — the current source drives 1 A back through it.

5. KCL audit: leaving A: load 2 A plus back-flow 1 A equals the 3 A entering. ✓

**Engineering check:** A negative branch current is information, not an error: the current source is strong enough to reverse-feed the voltage source. ✓

**Common trap:** treating a negative branch current as an arithmetic error instead of reversed flow. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.12 — two essential nodes, solved by elimination.**

**Problem:** A 20 V source feeds node A through 2 Ω. Resistor 12 Ω connects A to ground, 4 Ω connects A to B, and 6 Ω connects B to ground. Find `VA`, `VB` and every branch current.

```
      2 Ω        4 Ω
20V -WWW-+-------+---+
         | A     | B |
        12Ω     6Ω
         |       |
  gnd ---+-------+--->
 source + enters A from left; currents below leave A, B toward ground
```

**Plan:** Two essential nodes (A, B) plus ground reference — write one KCL equation per non-reference node, then eliminate.

**Solution:**

1. KCL at A (sum of currents leaving = 0): `(VA - 20)/2 + VA/12 + (VA - VB)/4 = 0`. Multiply by 12: `10·VA - 3·VB = 120`.
2. KCL at B: `(VB - VA)/4 + VB/6 = 0`. Multiply by 12: `-3·VA + 5·VB = 0`, so `VA = (5/3)·VB`.
3. Substitute: `10·(5/3)·VB - 3·VB = 120`, i.e. `(41/3)·VB = 120`, so `VB = 360/41 = 8.78 V` and `VA = (5/3)·VB = 600/41 = 14.6 V`.
4. Branch currents (leaving toward ground): A→B: `(14.634 - 8.780)/4 = 1.46 A`; B→ground: `8.780/6 = 1.46 A`; A→ground: `14.634/12 = 1.22 A`; source branch into A: `(20 - 14.634)/2 = 2.68 A`.

**Engineering check:** KCL at A: `2.68 = 1.22 + 1.46` ✓. KCL at B: `1.46` in from A, `1.46` out to ground ✓. Power: source delivers `20 × 2.68 = 53.7 W`; the four resistors absorb `2×2.68^2 + 12×1.22^2 + 4×1.46^2 + 6×1.46^2 = 14.4 + 17.9 + 8.56 + 12.8 = 53.7 W` ✓ balanced.

**Common trap:** the 20 V does not appear across the 12 Ω resistor. Only `VA = 14.6 V` does — the 2 Ω feed resistor takes the remaining `5.37 V`.

**Worked Example 1.13 — mesh analysis with a current source.**

**Problem:** Two meshes share a 3 Ω branch. Mesh 1 contains a 10 V source and its own 2 Ω resistor. Mesh 2 contains its own 4 Ω resistor and a 1 A current source in its outer branch (directed so mesh 2's clockwise current equals the source current). Find both mesh currents and the voltage across the shared 3 Ω resistor.

```
two meshes share [3 Ω]; mesh1 clockwise: 10 V source + own [2 Ω]
mesh2 clockwise: own [4 Ω], outer branch is 1 A source fixing i2 = 1 A
```

Plan: current source dictates mesh 2; mesh 1 feels shared-branch opposition.


**Solution:**

1. The current source fixes mesh 2 current directly: `i2 = 1 A` clockwise.

2. KVL around mesh 1 (clockwise): rises 10 V; drops `2·i1` in its own resistor and `3·(i1 − i2)` in the shared branch (the two mesh currents oppose there).

3. `2·i1 + 3·(i1 − 1) = 10` gives `5·i1 = 13`, so `i1 = 2.6 A`.

4. Shared-branch current: `i1 − i2 = 1.6 A`, so the shared voltage is `3 × 1.6 = 4.8 V`.

**Engineering check:** Mesh 2 needs no KVL equation — the source dictates its current, and mesh 1 simply feels the 1 A opposition in the shared resistor. ✓


### 1.5.3 Series-parallel combinations

Real boards mix both patterns. Reduce innermost groups first. Untouched branches keep their values.

**Common trap:** using the current source as a voltage rise in mesh 1 — it fixes mesh 2 only. (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.14 — mixed reduction (compact drill).**

**Problem:** A 10 Ω resistor on a 100 V supply feeds a parallel pair of 20 Ω resistors. Find total resistance, supply current and voltage across the pair.

```
100 V supply (+)---[10 Ω]---+ node T; T to (−) rail: two [20 Ω] in
parallel
expect ≈ half the supply voltage at T (10 Ω vs 10 Ω equivalent)
```

Plan: reduce parallel pair first, then total current and pair voltage.


**Answer:** `20 ∥ 20 = 10 Ω`; total `20 Ω`; supply current `5 A`; pair voltage `50 V` (each branch 2.5 A, drops sum to 100 V).

**Engineering check:** Reduction first, currents second.
### 1.5.4 Temperature coefficient of resistance

An aluminium conductor measures 0.403 Ω at 20 °C (`α = 0.00403/°C`). At 120 °C (rise of 100 °C): `R2 = 0.403 × (1 + 0.00403 × 100) = 0.5654 Ω`. Resistance rose 40 percent. Joint heating spirals: hotter joints resist more, dissipate more, heat further. Copper (`α = 0.00393`) behaves similarly. Thermal margins belong in every installation design.

### 1.5.5 Pioneer spotlight: Georg Simon Ohm

Georg Simon Ohm (1789–1854) published his law in 1827. Colleagues initially mocked the abstract treatment. Within decades the inverse-square style experiments became engineering bedrock. His name now units resistance worldwide. The law itself is empirical for metals at fixed temperature. Chapter 1, Section 1.2.3 showed where it bends: heating changes resistance. Respect the domain of every law in this book.

### 1.5.6 Three power forms, one answer

For `V = 48 V`, `I = 4 A`, `R = 12 Ω`: `P = VI = 192 W`. `P = I^2R = 16 × 12 = 192 W`. `P = V^2/R = 2304/12 = 192 W`. Three routes, one value. Any correct form gives the same value. Verification uses a second form.


### 1.5.7 Concept check

**Q1.** Why do resistances add in series? **Answer:** One current, voltages add (KVL).
**Q2.** Why do conductances add in parallel? **Answer:** One voltage, currents add (KCL).
**Q3.** A hotter copper coil: resistance up or down? **Answer:** Up. Metals have positive temperature coefficients.
**Q4.** Street-light energy metering unit? **Answer:** Kilowatt-hour (kWh).



### 1.5.8 Wires as equipotential nodes

Wires of negligible resistance join points at equal potential. Collapse each wire-connected group to one node before analysis. Chapter 1 nodal analysis already assumes this. A perfect short circuit is the limiting case: zero wire resistance, so the current is set entirely by the source EMF and the remaining loop resistance (unbounded for an ideal voltage source shorted directly). Real shorts have wire resistance. Worked Example 1.3 quantified wire resistance. Short-circuit currents are therefore finite and calculable. Protection sizing in Chapter 12 depends on that finiteness.

### 1.5.9 Two-loop Kirchhoff analysis

**Common trap:** reducing the parallel pair after computing total current (order matters). (See also the Common Errors Clinic, Section 1.6.)

**Worked Example 1.15 — mesh currents (compact drill).**

**Problem:** Two meshes share 2 Ω. Mesh 1: 4 Ω own + 2 Ω shared, 24 V. Mesh 2: 6 Ω own + 2 Ω shared, 12 V aiding same circulation. Find I1, I2.

```
two meshes share [2 Ω]; mesh1: own [4 Ω] + 24 V; mesh2: own [6 Ω] + 12 V
aiding
both mesh currents clockwise; shared branch carries (i1 − i2)
```

Plan: two KVL equations, solve the 2×2 system.


**Answer:** `6I1 − 2I2 = 24`, `−2I1 + 8I2 = 12` → `I1 = 4.9091 A`, `I2 = 2.7273 A`; shared current `2.1818 A`. Opposing 12 V source: `I2 = −0.5455 A` (sign = true direction reversed).

**Engineering check:** Chapter 2 systematises this with matrices.
### 1.5.10 Source internal resistance `[Advanced Extension]`

Real sources sag under load: `V_terminal = E - I·r`. A 12 V battery of internal resistance 0.1 Ω feeding 11.9 A shows terminal voltage `12 - 1.19 = 10.81 V`. Short-circuit current is `E/r = 120 A`, which is why terminals are fused. Maximum power transfer (Chapter 2) occurs when load equals internal resistance. Efficiency at that point is only 50 percent. Power systems therefore operate far from matched condition by design. The transformer equivalent circuit (Chapter 8) is this same source model, refined.

### 1.5.11 Cells, EMF and terminal behaviour

A cell's EMF is its open-circuit voltage; its internal resistance converts part of that EMF into internal heat under load. Terminal voltage therefore sags linearly with current: `V = E − Ir`. Two measurements at different loads determine both E and r from simultaneous equations, which is the principle behind battery-condition tests. Short-circuit current `E/r` can reach hundreds of amperes even from small cells, which is why battery terminals are insulated and fused — a dropped spanner across a truck battery becomes a welding arc. Series cells add EMFs and internal resistances together; parallel identical cells keep the EMF and divide the internal resistance by the number of cells.

Unequal cells in parallel settle at the conductance-weighted mean EMF, `Eeq = (E1/r1 + E2/r2)/(1/r1 + 1/r2)` with `req = r1∥r2`, and circulate current between themselves even unloaded. Mixed groups trade voltage against capacity and current capability. State of charge moves both E and r, so a single-load test can mislead. Professional battery testers apply a standardised load near half the rated cranking amps and read voltage under that known stress. Chapter 9 generators obey the same terminal equation with armature resistance in the r role. The source model learned here returns throughout the book wearing different component costumes.

**Common trap:** sign of the shared-resistance terms in mesh equations (always −R<sub>shared</sub> off-diagonal). (See also the Common Errors Clinic, Section 1.6.)

## 1.6 Common errors clinic

- **KCL sign chaos.** Pick entering positive once; never flip mid-node.
- **Voltage division with current source feeding.** Division formulas assume the stated topology. Re-derive when topology changes.
- **Forgetting heating.** Resistor values drift during measurements. Record temperature or keep currents modest.
- **Scalar KVL in AC-preview.** DC chapter only. AC loops are Chapter 4 phasor sums.


## 1.7 Chapter summary

- `v = iR`, `G = 1/R`, `R = ρl/A`, and `R2 = R1[1 + α(T2 - T1)]`.
- Series resistances add. Parallel conductances add.
- Voltage divides with resistance. Current divides against resistance.
- KCL: currents at a node sum to zero. KVL: voltages around a loop sum to zero.
- Mesh currents solve loops. Node voltages solve junctions.

## 1.8 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P1.1** A 48 V source feeds a 12 Ω resistor. Find the current and the power absorbed. `[A]`
- **P1.2** Find the resistance of 100 m of copper wire of 1 mm<sup>2</sup> cross-section. (Copper resistivity 1.72×10<sup>-8</sup> Ω·m.) `[A]`
- **P1.3** A coil is 5 Ω at 20 °C with temperature coefficient 0.004 per °C. Find its resistance at 80 °C. `[A]`
- **P1.4** Limiting case: a 12 V source with 1 Ω series resistance feeds a variable load R. As `R → 0`, what do supply current and load voltage tend to? `[A]`
- **P1.5** Current enters the positive terminal of a resistor (passive sign convention). What is the sign of absorbed power, and why? `[A]`

**Section B — standard.**
- **P1.6** A 10 V source is applied across a 5 kΩ potentiometer track. The wiper is set 40% of the way from the grounded end, and a 10 kΩ load connects wiper to ground (loaded divider). Find the wiper voltage. `[B]`
### Tier B — Standard university mastery `[B]`

- **P1.7** A 12 A source feeds three resistors in parallel: 4 Ω, 6 Ω and 12 Ω. Find each branch current and verify KCL. `[B]`
- **P1.8** A 24 V source feeds 3 Ω and 6 Ω in series; the junction between them is tapped. Find the tap voltage above the bottom rail. `[B]`
- **P1.9** A single loop contains a 12 V source aiding, a 4 V source opposing, and 4 Ω and 6 Ω resistors in series. Find the loop current and the voltage across the 6 Ω resistor. `[B]`
- **P1.10** Two nodes A and B: a 20 V source feeds A through 5 Ω; 10 Ω connects A to B; 5 Ω connects B to ground; a 10 V source feeds B through 10 Ω. Find VA and VB. `[B]`
- **P1.11** A 48 V DC source feeds a 20 Ω load through 0.8 Ω of cable resistance. Find the load current, the load voltage, and the power wasted in the cable. `[B]`
- **P1.12** Two meshes share 3 Ω. Mesh 1: 10 V source, own 2 Ω, clockwise i1. Mesh 2: own 1 Ω and an independent 5 V source opposing clockwise mesh-2 travel (a drop in the clockwise traversal), clockwise i2. Find i1 and i2. `[B]`

**Section C — extension.**
- **P1.13** Ladder design: a 24 V source feeds a 2 Ω series arm, a 6 Ω shunt arm to ground, a second 2 Ω series arm, and a 6 Ω load to ground. Find the load voltage, load current and load power, the source current, and the delivery efficiency. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P1.14** Derive the current-divider rule `I1 = Is·R2/(R1 + R2)` for two parallel resistors from KCL and Ohm's law. `[C]`
- **P1.15** A heater element rated 1000 W at 230 V (hot resistance) is connected to a 200 V supply. Find its hot resistance and the power drawn, stating the constant-resistance assumption. `[C]`
- **P1.16** Design a nichrome heater element (ρ = 1.1×10<sup>-6</sup> Ω·m) of 2 m length for 8 Ω hot resistance. Find the required wire diameter. `[C]`
- **P1.17** Tellegen check (numeric): a 15 V source drives a 5 Ω load. Compute each branch's absorbed power with passive sign convention and show they sum to zero. `[C]`

- **P1.18** A 12 V source with 47 Ω series resistance feeds a nonlinear load `v = 30i + 500i^2` (v volts, i amperes). Find the operating current and load voltage from the load-line intersection. `[C]`
- **P1.19** Design a copper feeder: 15 m one-way, 8 A, 230 V, voltage drop at most 1 percent. Choose from 1.5, 2.5, 4 mm<sup>2</sup> (ρ = 1.72×10<sup>-8</sup> Ω·m); state loop resistance, drop percent and heating for the choice. (Design practice: lighting feeders are usually held to about 3% drop and power feeders to about 5%; this problem imposes the tighter 1%.) `[C]`
Answers to all problems are in Appendix C.

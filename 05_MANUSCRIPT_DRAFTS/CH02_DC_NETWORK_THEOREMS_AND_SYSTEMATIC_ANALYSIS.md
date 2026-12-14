# Chapter 2 — DC Network Theorems and Systematic Analysis

Superposition (independent sources), Thevenin and Norton equivalents. — maximum power, source transformation, delta-star, reciprocity. `[Advanced Extension]` — dependent-source systems and graph concepts.

### Why This Matters

Utilities and circuit designers rarely control both sides of an interface: the grid feeds the load, the amplifier drives the speaker, the sensor feeds the converter. Theorem-based analysis respects that boundary by collapsing everything upstream into two terminal numbers, an open-circuit voltage and a resistance. Load behaviour, maximum power transfer, and even fault currents then follow from a two-element circuit anyone can solve on paper. Superposition adds the matching discipline for several sources at once. This modular thinking is how real systems are specified, bought, and debugged at their interfaces.

## 2.0 Why theorems exist

Mesh or nodal analysis (Chapter 1) always works.
Theorems exist to shorten repeated work.
A good theorem replaces a whole network by two numbers.
Then changing one load resistor needs no fresh analysis.
This chapter proves each theorem by using it once and checking the answer directly.
Every check in this chapter was verified with computer algebra.

## 2.1 Superposition

### 2.1.1 Statement and rules

In a linear circuit, the response to several sources equals the sum of responses to each source acting alone.
Three rules make the method safe.
Rule one: deactivate every independent source except one.
A voltage source becomes a short circuit.
A current source becomes an open circuit.
Rule two: dependent sources are never deactivated.
They belong to the circuit, not to the excitation.
Rule three: powers do not superpose.
Superpose voltages and currents only.
Compute power after summing, never before.

Superposition needs linearity.
Resistors, inductors and capacitors are linear elements here.
Diodes and saturated cores are not.
Appendix A handles device nonlinearity separately.

**Structural proof (superposition).** Linearity means two things: scaling (response to `k·x` is `k` times response to `x`) and adding (response to `x1 + x2` is the sum of responses). Every resistor, source and dependent source in a linear network obeys both, and KCL/KVL are linear equations, so the node-voltage vector of the full circuit is the sum of the node-voltage vectors with each independent source acting alone. Deactivating the other independent sources (shorting voltage sources, opening current sources) is exactly "acting alone" for those elements. Superposition is therefore not a trick: it is linearity read as a solving strategy.

### 2.1.2 Worked circuit used three times

Sections 2.1 to 2.4 reuse one circuit.
Node `A` connects to a 12 V source through 2 Ω.
Node `A` connects to a 6 V source through 1 Ω.
Node `A` connects through a 4 Ω load to ground.
All voltages are node-A-to-ground voltages.

Direct nodal analysis first.
KCL at `A`: `(VA - 12)/2 + VA/4 + (VA - 6)/1 = 0`.
Multiply by 4: `2VA - 24 + VA + 4VA - 24 = 0`.
So `7 VA = 48` and `VA = 6.8571 V`.
Load current is `VA/4 = 1.7143 A` downward.

**Worked Example 2.1 — superposition.**

**Problem:** Node A joins a 12 V source through 2 Ω and a 6 V source through 1 Ω, with a 4 Ω load from A to ground. Find VA by superposition.

**Solution:**

1. Equivalent load: `4 ∥ 1 = 0.8 Ω`.

```
Contribution: VA1 = 12 × 0.8/(2 + 0.8) = 3.4286 V
```

2. 6 V source alone (12 V source shorted): the 4 Ω load parallels the 2 Ω shorting path.

3. Equivalent load: `4 ∥ 2 = 1.3333 Ω`, that is `4/3 Ω` in fractions.

```
Contribution: VA2 = 6 × (4/3)/(1 + 4/3) = 3.4286 V
```

```
Sum: VA = 3.4286 + 3.4286 = 6.8571 V
```

**Engineering check:** This matches the direct nodal result exactly. ✓

## 2.2 Thevenin equivalent

### 2.2.1 Statement

Any linear two-terminal network behaves, at its terminals, exactly like:

```
one voltage source Vth in series with one resistance Rth
```

`Vth` is the open-circuit voltage at the terminals.
`Rth` is the resistance seen from the terminals with independent sources dead.
Dependent sources stay alive when `Rth` is measured.
Then `Rth = V_oc / I_sc` is the safe general definition.
`I_sc` is the short-circuit current at the terminals.

**Structural proof (Thevenin).** Any linear one-port obeys an affine terminal law `V = a − R·I` (two unknowns, fixed by two measurements: open-circuit voltage and any one loaded point). The Thevenin claim is that this law is the whole behaviour of the port: the port's interior can be replaced by one source `Vth = a` in series with one resistance `Rth = R` without changing any terminal current for any load, because an affine law has exactly two degrees of freedom and the equivalent circuit supplies exactly two. Norton's form is the same line read as `I = Isc − V/Rth`. Substitution (Chapter 2.8) is the operational twin: two networks with identical terminal laws are interchangeable everywhere.

### 2.2.2 Recipe

Step one: remove the load branch.
Step two: find open-circuit voltage by nodal or mesh analysis.
Step three: find `Rth` by deactivation, or by `V_oc/I_sc` when dependent sources block deactivation.
Step four: reconnect the load to `Vth` in series with `Rth` and solve one loop.

**Worked Example 2.2 — Thevenin equivalent of the Section 2.1 circuit.**

**Problem:** Remove the 4 Ω load. Find the Thevenin equivalent (Vth and Rth) at the load terminals.

**Solution:**

1. Open-circuit KCL: `(VA - 12)/2 + (VA - 6)/1 = 0`.

2. Multiply by 2: `VA - 12 + 2VA - 12 = 0`, so `3 VA = 24`.

```
Vth = 8 V
```

3. Resistance: kill both sources. From the terminals,

4. 2 Ω and 1 Ω appear in parallel.

```
Rth = 2 ∥ 1 = 0.6667 Ω
```

```
Load current: I = Vth/(Rth + 4) = 8/4.6667 = 1.7143 A
```

5. This matches Sections 2.1 direct analysis.

**Engineering check:** One division replaced a fresh nodal solution. ✓

## 2.3 Norton equivalent

### 2.3.1 Statement

The same network also behaves like:

```
one current source IN in parallel with one resistance RN
```

`RN = Rth` always.
`IN = Vth/Rth`, directed from the positive terminal out of the network.
Thevenin and Norton forms are interchangeable.
Choose the form matching the load connection.
Series loads favour Thevenin.
Parallel loads favour Norton.

**Worked Example 2.3 — Norton equivalent.**

**Problem:** From Worked Example 2.2, find the Norton equivalent of the same network.

**Solution:**

1. From Worked Example 2.2: `IN = 8/0.6667 = 12 A`, `RN = 0.6667 Ω`.

2. Current divider into the 4 Ω load:

```
I = 12 × 0.6667/(0.6667 + 4) = 1.7143 A
```

3. Third method, same answer.

**Engineering check:** Three independent routes agreeing is strong verification. ✓

### 2.3.2 Matrix formulation: nodal equations as Gv = i

Nodal analysis writes one KCL equation per node. Stacked, they form a linear system `Gv = i`: `G` is the conductance matrix (self-conductances on the diagonal, negative mutual conductances off it, for resistive networks), `v` the node-voltage vector, and `i` the vector of independent current-source injections. Cramer's rule (Chapter 0) solves such systems determinant by determinant — exact but blind; Gaussian elimination solves the same system by operations that scale to large networks. The theorem content is identical: the matrix form is nodal analysis with the bookkeeping made explicit, and `det(G) = 0` would signal a singular network (redundant nodes or inconsistent sources).

## 2.4 Source transformation

A voltage source `V` in series with `R` equals a current source `V/R` in parallel with `R`.
The two forms are identical at their terminals.
Transformation lets you move sources across a circuit to simplify it.
Direction matters.
The current source arrow points toward the positive terminal of the original voltage source.

**Worked Example 2.4 — transformation.**

**Problem:** 12 V in series with 2 Ω. Find the equivalent current source.

**Solution:**

1. 12 V in series with 2 Ω becomes: current source `12/2 = 6 A` in parallel with 2 Ω.

2. Attach any load to both forms.

3. Terminal voltage and load current are identical.

**Engineering check:** Only the internal drawing differs. ✓

## 2.5 Maximum power transfer

### 2.5.1 Condition and formula

With Thevenin source `Vth`, series `Rth`, load `RL`,
load power is `P = Vth² RL / (Rth + RL)²`.
This is maximum when `RL = Rth`.
Maximum load power is:

```
P_max = Vth² / (4 Rth)
```

**Worked Example 2.5 — maximum power.**

**Problem:** For the running circuit: `Vth = 8 V`, `Rth = 0.6667 Ω`. Find the load resistance for maximum power transfer and the maximum power.

**Solution:**

1. Optimal load: `RL = 0.6667 Ω`.

```
Maximum power: P_max = 64 / (4 × 0.6667) = 24 W
```

2. *Warning:* efficiency at maximum power transfer is only 50 percent.

3. Half the generated power heats the source resistance.

4. Power systems therefore never operate at maximum transfer.

5. They operate for efficiency and regulation instead.

6. Maximum-power matching matters in small-signal electronics.

**Engineering check:** Appendix A returns to that case. ✓

**Worked Example 2.17 — supernode analysis.**

**Problem:** Node A connects to a 12 V source through 2 Ω and to ground through 8 Ω. Node B connects to ground through 6 Ω. A 4 V source connects directly between A and B (positive terminal at A). Find `VA` and `VB`.

**Solution:**

1. The voltage source ties the nodes: `VA − VB = 4` (supernode constraint). One KCL equation serves both nodes together, since the source current is internal to the pair.

2. Currents leaving the A∪B supernode: through 2 Ω toward the 12 V source `(VA − 12)/2`, through 8 Ω `VA/8`, through 6 Ω `VB/6`. Sum: zero (no independent source injects into the supernode).

3. Substitute `VB = VA − 4`: `(VA − 12)/2 + VA/8 + (VA − 4)/6 = 0`.

4. Multiply by 24: `12(VA − 12) + 3VA + 4(VA − 4) = 0`, so `19VA = 160` and `VA = 8.4211 V`; then `VB = 4.4211 V`.

**Engineering check:** Node currents: `(8.4211 − 12)/2 = −1.7895 A` (actually entering A from the 12 V branch), `8.4211/8 = 1.0526 A` leaving via 8 Ω, `4.4211/6 = 0.7368 A` leaving via 6 Ω; leaving total `1.7895 A` equals entering. ✓

**Worked Example 2.18 — supermesh analysis.**

**Problem:** Two meshes share a middle branch containing a 2 A current source directed downward. Mesh 1 (left) contains a 12 V source and a 2 Ω resistor in its top arm. Mesh 2 (right) contains a 4 Ω load in its right arm. Both mesh currents are clockwise. Find both mesh currents and the voltage across the current source.

**Solution:**

1. Middle-branch current downward equals `i1 − i2` (mesh 1 descends it, mesh 2 ascends it). The source fixes it: `i1 − i2 = 2`.

2. The source voltage `Vm` (top positive) is unknown, so write one supermesh KVL combining both meshes (the source voltage cancels): going clockwise around the outer boundary, drops are `2·i1` (mesh-1 top) and `4·i2` (mesh-2 right arm), rise is 12 V: `2·i1 + 4·i2 = 12`.

3. From step 1, `i1 = i2 + 2`. Substitute: `2(i2 + 2) + 4·i2 = 12`, so `6·i2 = 8` and `i2 = 1.3333 A`; then `i1 = 3.3333 A`.

4. Source voltage from mesh 2 alone: `Vm = 4·i2 = 5.3333 V` (top positive).

**Engineering check:** Outer-boundary audit: drops `2 × 3.3333 + 4 × 1.3333 = 6.6667 + 5.3333 = 12 V` balance the source. ✓

**Worked Example 2.19 — Thevenin resistance by test source (dependent sources only).**

**Problem:** A one-port contains an 8 Ω resistor between terminals A–B in parallel with a dependent current source directed from B to A with value `0.1·VAB` (VAB is the terminal voltage). There are no independent sources. Find `Rth` at the terminals.

**Solution:**

1. Open-circuit test: with no excitation, `VAB = 0`, so the dependent source is also zero: `Voc = 0`. Short-circuit test likewise gives `Isc = 0`. The ratio `Voc/Isc` is `0/0` — undefined, which is exactly why this method is needed.

2. Test-source method: deactivate independent sources (there are none to deactivate), apply `vtest` at A–B, and measure the drawn current `itest`. KCL at A: `itest` supplies the resistor current `vtest/8` minus the upward dependent source `0.1·vtest`: `itest = vtest/8 − 0.1·vtest = 0.025·vtest`.

3. `Rth = vtest/itest = 1/0.025 = 40 Ω`.

**Engineering check:** The dependent source acts as a negative conductance of `−0.1 S` in parallel with the 8 Ω (`0.125 S`): net `0.025 S` is the reciprocal of 40 Ω. ✓

## 2.6 Dependent sources `[Advanced Extension]`

A dependent (controlled) source value is set by another voltage or current.
Examples are `k·Vx` voltage sources and `g·Vx` current sources.
Dependent sources stay active during superposition and Thevenin deactivation.
KCL or KVL writes itself once the controlling variable is expressed in node voltages.
No new law is needed.

**Worked Example 2.6 — dependent current source.**

**Problem:** Node `A` receives 12 V through 3 Ω. A 6 Ω resistor goes from `A` to ground. A dependent current source draws `0.25 × VA` amperes from `A` to ground. Find `VA`.

**Solution:**

1. KCL at `A` (currents leaving):

```
(VA - 12)/3 + VA/6 + 0.25 VA = 0
```

2. Multiply by 12: `4VA - 48 + 2VA + 3VA = 0`, so `9 VA = 48`.

3. `VA = 5.3333 V`. Dependent source current: `0.25 × 5.3333 = 1.3333 A`.

**Engineering check:** Entering current `(12 - 5.3333)/3 = 2.2222 A`. Leaving: `5.3333/6 + 1.3333 = 0.8889 + 1.3333 = 2.2222 A` ✓.
## 2.7 Delta-star transformation

Three-terminal resistor groups appear as delta (Δ) or star (Y).
Balanced groups convert by simple factors.
Delta to star: divide each delta resistor by 3.
Star to delta: multiply each star resistor by 3.

**Worked Example 2.7 — conversion both ways.**

**Problem:** A delta with three 30 Ω resistors. Find the equivalent balanced star.

**Solution:**

1. Conversely, a star of three 10 Ω resistors equals a delta of three 30 Ω resistors.

2. Terminal resistances agree in both directions by construction.

3. Unbalanced groups need the general formulas.

4. This book needs only the balanced case for motor starting (Chapter 10).

**Engineering check:** Unbalanced conversion is left as guided reading in Appendix C notes. ✓

## 2.8 Reciprocity, substitution and Tellegen: statements

**Substitution theorem.** Any branch can be replaced by a source of equal voltage (or current) without changing other branches.
It justifies replacing a load by its Thevenin source.

**Reciprocity theorem.** In a two-port with only resistors (and inductors/capacitors),
transfer impedance is equal in both directions: `z12 = z21`.
Response at port 2 to excitation at port 1 mirrors the reverse experiment.

**Worked Example 2.8 — reciprocity check.**

**Problem:** T-network: series arm 2 Ω at port 1, shunt 3 Ω, series arm 5 Ω at port 2. Find the short-circuit current in each direction and verify reciprocity.

**Solution:**

1. Forward drive: 12 V at port 1 with port 2 short-circuited. From the shunt node, the 3 Ω shunt stands in parallel with the 5 Ω arm into the short: `3×5/(3+5) = 1.875 Ω`.

2. Total current from the source: `12/(2 + 1.875) = 3.0968 A`.

3. Shunt-node voltage: `3.0968 × 1.875 = 5.8065 V`.

4. Short-circuit current through the 5 Ω arm: `Isc,f = 5.8065/5 = 1.1613 A`.

5. Reverse drive: 12 V at port 2 with port 1 short-circuited. The shunt-side parallel is now `3×2/(3+2) = 1.2 Ω`.

6. Total current: `12/(5 + 1.2) = 1.9355 A`.

7. Shunt-node voltage: `1.9355 × 1.2 = 2.3226 V`.

8. Short-circuit current: `Isc,r = 2.3226/2 = 1.1613 A`.

9. Equal 12 V drives give equal short-circuit currents (1.1613 A both ways), so the transfer impedance is identical in the two directions, exactly as reciprocity requires.

**Engineering check:** The shared 3 Ω arm is the only coupling path between the ports, which is why the two directions must agree. ✓


**Tellegen's theorem.** In any circuit, sum over branches of `v_k i_k` = 0 with consistent reference directions.
It is power balance generalised to every branch.
Chapter 4 recovers ordinary power balance from it.

## 2.9 Choosing a method `[Advanced Extension]`

| Situation | Fastest safe method |
|---|---|
| One load variable, repeated trials | Thevenin equivalent |
| Many parallel branches at one node | Nodal analysis |
| Planar ladder / few windows | Mesh analysis |
| Several independent sources only | Superposition |
| Dependent sources present | Nodal or mesh, then `V_oc/I_sc` if Thevenin needed |
| Balanced three-terminal group | Delta-star conversion |

Graph viewpoint (extension): branches and nodes form a graph.
A tree spans all nodes with the fewest branches.
Tie-set (fundamental loop) matrices write every KVL equation at once.
Cut-set matrices write every KCL equation at once.
Computer circuit simulators solve exactly those matrix equations.
Hand analysis in this book is the same mathematics, done transparently.

## 2.10 Deep dives

### 2.10.1 Thevenin with a dependent source `[Advanced Extension]`

Dependent sources block plain deactivation.
The ratio `Rth = Voc/Isc` is valid only while at least one independent source is alive in the circuit: with no independent source present, both `Voc` and `Isc` are zero and the ratio is `0/0` — indeterminate, not a resistance. The general method is the external test source: deactivate every independent source (voltage sources shorted, current sources opened), leave the dependent sources active, apply a test voltage `vtest` at the load terminals, measure the drawn current `itest`, and read `Rth = vtest/itest`. The worked test-source example in Section 2.2 applies this directly.

**Worked Example 2.9 — dependent-source Thevenin.**

**Problem:** Node `A` receives 12 V through 3 Ω. A dependent current source draws `0.2 VA` from `A` to ground. Load is 6 Ω from `A` to ground. Find Vth and Rth at node A with the dependent source present.

**Solution:**

1. Open circuit (load removed): `(V-12)/3 + 0.2V = 0` gives `Vth = 7.50 V`.

2. Short circuit: `VA = 0`, dependent source is zero, short current is `12/3 = 4 A`.

```
Rth = 7.5/4 = 1.875 Ω
```

3. Load current: `7.5/(1.875 + 6) = 0.9524 A`. Node voltage: `0.9524 × 6 = 5.7143 V`.

**Engineering check:** *Direct check:* KCL `(5.7143-12)/3 + 5.7143/6 + 0.2(5.7143) = -2.0952 + 0.9524 + 1.1429 = 0.0001` (rounding) ✓

### 2.10.2 Tellegen balance numerically

Section 2.1 circuit power audit (values from Worked Example 2.1):
12 V source delivers `12 × 2.5714 = 30.8571 W`.
Absorbed: 2 Ω resistor 13.2245 W, 4 Ω load 11.7551 W, 1 Ω resistor 0.7347 W, 6 V source absorbs 5.1429 W (its terminal voltage exceeds its emf).
Total absorbed: `13.2245 + 11.7551 + 0.7347 + 5.1429 = 30.8572 W` (rounding).
Generation equals absorption. Tellegen's theorem is bookkeeping with teeth.
Use it to catch sign errors before they become design errors.

### 2.10.3 Maximum-power curve shape

For `Vth = 20 V`, `Rth = 8 Ω`:
`RL = 4 Ω` gives `P = 400×4/12² = 11.1111 W`.
`RL = 8 Ω` gives `12.5000 W` (peak).
`RL = 16 Ω` gives `11.1111 W`.
The curve is symmetric on a log-resistance axis.
Half-maximum loads sit well away from match.
Efficiency at match is 50 percent. Away from match, efficiency rises toward 100 percent for small loads while delivered power falls.
Choose operating points by purpose: signal matching or power efficiency.

### 2.10.4 Pioneer spotlight: Kirchhoff

Gustav Kirchhoff (1824–1887) stated the junction and loop laws in 1845 as a student.
He was twenty-one.
Both laws are conservation statements: charge and energy.
Every simulator, including the companion sims in this book, solves his equations millions of times per second.
The rules have needed no correction since.

### 2.10.5 Common errors clinic

- **Deactivating dependent sources.** They stay. Always.
- **Superposing power.** Currents and voltages superpose; squares do not.
- **Thevenin resistance by deactivation with dependent sources.** Use `V_oc/I_sc`.
- **Maximum power everywhere.** Power systems optimise efficiency and regulation instead.
- **Delta-star on unbalanced groups with ÷3.** Balanced shortcut only. Unbalanced needs full formulas.

### 2.10.6 Concept check

**Q1.** Norton resistance versus Thevenin resistance? *Answer:* Always equal.
**Q2.** Source transformation changes terminal behaviour? *Answer:* No. Identical externally.
**Q3.** Reciprocity requires which elements? *Answer:* Linear bilateral elements (R, L, C); dependent sources break it.
**Q4.** Fastest method for repeated load trials? *Answer:* Thevenin equivalent.

### 2.10.7 Stepwise simplification worked

**Worked Example 2.10 — transform and reduce.**

**Problem:** A 20 V source feeds 5 Ω in series with a parallel pair: 10 Ω alone, and 5 Ω + 5 Ω in series. Find the supply current.

**Solution:**

1. Inner series: `5 + 5 = 10 Ω`.

2. Parallel: `10 ∥ 10 = 5 Ω`.

3. Total circuit resistance: `5 + 5 = 10 Ω`.

4. Supply current: `20/10 = 2 A`.

5. Voltage across the parallel pair: `2 × 5 = 10 V`.

6. Branch currents: `10/10 = 1 A` each.

7. Transform the 20 V + 5 Ω source to Norton form (4 A ∥ 5 Ω) if the pair becomes a current-fed problem.

8. Terminal behaviour is unchanged. Only the drawing moves.

9. Stepwise reduction plus transformation dismantles most examination networks.

**Engineering check:** 1 + 1 = 2 A ✓. Drops: `2×5 + 10 = 20 V` ✓

### 2.10.8 Choosing methods under time pressure `[Advanced Extension]`

Examination strategy follows structure, not habit.

| Circuit shape | First choice | Why |
|---|---|---|
| One node, many branches | Nodal | One equation dominates |
| Planar, two-three windows | Mesh | Loop equations stay small |
| One load, varied trials | Thevenin | Two numbers replace re-solves |
| Many independent sources | Superposition | Each part is simpler |
| Dependent sources | Nodal/mesh + Voc/Isc | Deactivation blocked |
| Balanced bridge (no current) | Symmetry/delta-star | Symmetry kills a branch |

Bridge recognition deserves emphasis.
A balanced Wheatstone bridge carries zero galvanometer current.
Spotting balance deletes a branch before any equation.
Laboratory Appendix B Experiment L4 uses the same instinct.

### 2.10.9 Lived example: car battery cranking

A car battery is a Thevenin source: about 12 V behind milliohms.
Starter draw near 100 A drops terminals by `100 × 0.02 = 2 V` with 0.02 Ω internal resistance.
Terminal voltage during cranking is about 10 V.
Lights dim visibly at crank. Thevenin explains why.
Jump-starting parallels a second Thevenin source.
Internal resistance, not open-circuit voltage, decides cranking strength.
Battery testers load the battery precisely to measure `Rth`.
Chapter theorems earn their keep outside examinations.

### Extended study: Thevenin worked end-to-end

**Worked Example 2.5 — reduce, then load.**

**Problem:** Network: 12 V source behind 6 Ω feeding a 4 Ω resistor to ground. Find the Thevenin equivalent at the 4 Ω terminals and the maximum power the load can receive.

**Solution:**

1. Terminal pair sits across the 4 Ω resistor.

2. Open-circuit (Thevenin) voltage: the 4 Ω sees divider share `12 × 4/(6+4) = 4.80 V`.

```
So Vth = 4.80 V
```

3. Thevenin resistance: short the 12 V source; 6 Ω and 4 Ω stand in parallel: `24/10 = 2.40 Ω`.

4. Load check: with RL = 2.4 Ω the current is `4.8/4.8 = 1 A`.

5. Maximum power to load: `Vth²/(4Rth) = 23.04/9.6 = 2.40 W`.

6. Half the source effort heats the network at match. Efficient systems avoid match.

7. Thevenin's gift is reuse: one equivalent serves every load value instantly.

**Engineering check:** Always remove the load before computing Vth and Rth. Reattach afterwards. ✓

### Extended study: maximum power transfer derived

Load power: `P = Vth²·RL/(Rth + RL)²`.
Differentiate with respect to RL and set the derivative to zero.
The algebra (Chapter 0 calculus) collapses to `RL = Rth`.
At match: `Pmax = Vth²/(4Rth)`.
**Worked Example 2.6.**

**Problem:** `Vth = 20 V`, `Rth = 8 Ω`. Find the maximum power delivered and the load voltage at match.

**Solution:**

1. Maximum power: `Pmax = Vth²/(4 Rth) = 400/32 = 12.50 W`.

2. Terminal voltage at match is exactly `Vth/2 = 10 V`.

3. Efficiency of power delivery is 50 percent at match.

4. Signal circuits want maximum power. Power grids want maximum efficiency.

**Engineering check:** Same theorem, opposite operating choices — examinations love that contrast. Norton form obeys the mirror rule: load equals Norton resistance. ✓
### Extended study: star-delta conversion both ways

**Worked Example 2.7 — Y to delta.**

**Problem:** Star arms 10 Ω each. Find the equivalent delta branches.

**Solution:**

1. Star arms 10 Ω each convert to delta branches of `3 × 10 = 30 Ω` each.

2. Equal-arm shortcut: multiply by three.

3. Reverse: delta branches of 30 Ω convert to star arms of `30/3 = 10 Ω`.

4. General formulas: each delta branch sums the two adjacent star arms plus their product over the third.

5. Use conversions when two meshes share three nodes without a common junction.

6. Bridge networks (Section 2.6) yield only after such a conversion.

7. After conversion, recheck terminal resistance before continuing; most errors die there.

**Engineering check:** Three-phase loads (Chapter 6) are star-delta conversions at industrial scale. ✓

### Extended study: superposition discipline

Switch off voltage sources to short circuits; switch off current sources to open circuits.
Solve each single-source circuit completely, then add branch values algebraically.
**Worked Example 2.8 (method).**

**Problem:** A 12 V source drives a divider in one sub-circuit. Find each source's contribution to the divider voltage.

**Solution:**

1. A 6 V source, shorting the first, drives the same resistors in the second.

2. Branch current is the algebraic sum of the two partial currents.

3. Signs matter: opposing contributions subtract.

4. Power never superposes. Compute total current first, then square it.

5. Dependent sources cannot be switched off; they ride along in every sub-circuit.

**Engineering check:** Superposition shines when sources differ in frequency (Chapter 4), where phasor addition per frequency keeps responses separate. ✓

### Extended study: reciprocity and substitution checks `[Advanced Extension]`

Reciprocity: swap source and response positions in a linear network; the ratio repeats.
Substitution: replace an element with a source that passes identical current at identical voltage; the rest of the network cannot tell.
Both are verification tools, not solution recipes.
Use reciprocity to cross-check a transfer measurement.
Use substitution logic to justify Thevenin replacements rigorously.
Linearity is the silent assumption everywhere in this chapter.
Saturating iron (Chapter 7) and diodes (Appendix A) break linearity by design.

### Extended study: solving strategy for examinations

1. Count nodes and meshes before calculating anything.
2. Choose the theorem the question wording hints at.
3. Simplify series-parallel parts first; they shrink every later step.
4. Keep fractions symbolic until the final substitution.
5. Verify with KCL at one node and power balance at the end.
Power balance is the examiner's favourite trap and the student's best audit.
Total generated power must equal total absorbed power, to rounding.
If it does not, an arithmetic slip exists. Find it before moving on.

### Extended study: Norton equivalent worked

**Worked Example 2.9 — current-source form.**

**Problem:** Take the Example 2.5 network: 12 V source behind 6 Ω, terminal pair across a 4 Ω resistor to ground. Thevenin values were `Vth = 4.80 V`, `Rth = 2.40 Ω`. Find the Norton equivalent at the terminals.

**Solution:**

1. Norton current is the short-circuit current at the terminals: `IN = Vth/Rth = 4.80/2.40 = 2 A`.

2. Norton resistance equals Thevenin resistance: `RN = 2.40 Ω`.

3. Verify by direct reasoning: shorting the terminals puts 6 Ω across the 12 V source through the short. The short-circuit current flows through the 6 Ω resistor only, since the 4 Ω is bypassed: `Isc = 12/6 = 2 A`. Agreement confirms the conversion.

4. Attach any load RL: Norton form computes load current by current division between RN and RL, which is often faster than the Thevenin voltage loop. Choose the form that makes the asked quantity a single division.

5. Source transformation is reversible and chainable: Thevenin → Norton → Thevenin conversions can walk a source across a network, simplifying as it travels. That walking technique solves ladder networks elegantly.

**Engineering check:** Examinations accept either equivalent provided terminal behaviour matches. State which form you present and keep its resistance attached. ✓

### Extended study: the balanced bridge

**Worked Example 2.10 — null detection.**

**Problem:** Bridge arms: R1 = 10 Ω, R2 = 20 Ω on one divider; R3 = 5 Ω and unknown Rx on the other. Find Rx at balance.

**Solution:**

1. Balance condition `R1/R2 = R3/Rx`, i.e. `10/20 = 5/Rx`, giving `Rx = 10 Ω`.

2. At balance the detector branch carries no current, so neither its resistance nor the supply voltage enters the result. That independence is why null methods anchor precision measurement: the galvanometer only needs sensitivity, not calibration.

3. Unbalance a single arm by 1 percent and deflection reappears proportionally near balance, giving the bridge its measuring sensitivity. AC bridges extend the idea with reactances and phase balance conditions in impedance bridges such as Maxwell and Hay bridges (Chapter 12 references).

4. Wheatstone bridges with strain gauges (Appendix A sensors) convert micro-resistance changes into measurable unbalance voltages.

5. Star-delta conversion (Section 2.7 extended study) reduces bridge networks with no null arm into solvable ladders.

6. Guard the distinction: conversion solves any bridge; balance condition solves only the null case. Examiners exploit confusion between them.

**Engineering check:** Power balance verification (Section 2.6 extended study) closes every network solution: generated equals absorbed, to rounding. ✓
### Extended study: ladder networks and repeated reduction `[Advanced Extension]`

Series-shunt ladders fold from the far end inward. Start at the termination, combine the last series and shunt elements, then step toward the source. Each fold consumes one rung and produces one equivalent element. The procedure is mechanical and therefore reliable under examination pressure.
Filter networks (Chapter 5) are ladders with reactances. Transmission-line models are ladders with infinitesimal rungs. The same folding algorithm serves both.
When a rung contains an independent source, folding pauses: superpose or convert sources at that rung first. Dependent sources forbid the pause entirely; mesh analysis takes over.
Exhaustive reduction fails gracefully: if arms refuse to fold, a delta or bridge topology hides inside. Convert it, fold onward.
Document each fold on the rough page with an arrow. Graders follow arrows; untraceable algebra earns suspicion.
Final verification battery: KCL at the input node, KVL around one loop, power balance overall. Three checks, ninety seconds, most errors caught.

### Extended study: unequal star-delta conversion

**Worked Example 2.11 — general arms.**

**Problem:** Star arms: `Ra = 5 Ω`, `Rb = 10 Ω`, `Rc = 15 Ω` meeting at the star point. Find the three delta branch resistances Rab, Rbc and Rca.

**Solution:**

1. Delta branches (each sums the two adjacent arms plus their product over the third):

```
Rab = Ra + Rb + Ra·Rb/Rc = 5 + 10 + 50/15 = 18.3333 Ω
```

```
Rbc = Rb + Rc + Rb·Rc/Ra = 10 + 15 + 150/5 = 55 Ω
```

```
Rca = Rc + Ra + Rc·Ra/Rb = 15 + 5 + 75/10 = 27.50 Ω
```

2. Equal-arm shortcut (×3) fails here; the general product rule is mandatory. The smallest delta branch (18.3333 Ω) sits opposite the largest star arm (15 Ω). Check mapping carefully in examinations: branch Rab connects nodes A–B and uses the product term Ra·Rb/Rc.

3. Always verify one arm on the reverse trip. Conversion errors otherwise propagate silently into every following mesh equation.

4. Three-phase loads (Chapter 6) apply identical algebra at system scale.

**Engineering check:** Reverse conversion check: from these delta values the star arms recover as `Ra = Rab·Rca/(Rab+Rbc+Rca) = 18.3333 × 27.5/100.8333 = 5 Ω`. ✓ (Denominator 18.3333+55+27.5 = 100.8333.). ✓

### Extended study: nodal analysis systematised `[Advanced Extension]`

KCL at every non-reference node yields one equation per node. Conductances diagonal-dominate the matrix whenever the network is passive resistive, guaranteeing clean Gaussian elimination.
Supernodes form around voltage sources connected between two non-reference nodes: one combined KCL equation replaces both node equations, with the voltage constraint appended.
Dependent sources enter the conductance matrix as extra terms; sign discipline decides everything (Chapter 0 determinants).
Mesh analysis mirrors nodal with KVL around loops. Choose the smaller count: fewer nodes → nodal; fewer meshes → mesh.
Source-free nodes connected only by resistors contribute elimination shortcuts (series-parallel pre-reduction).
Examination strategy: write equations symbolically with the matrix layout visible, substitute numbers last. Partial credit follows visible method even when arithmetic slips.
Cramer's rule (Chapter 0) suits 2×2 and 3×3 systems; larger systems want systematic elimination, which later courses formalise as matrices.

### Extended study: dependent sources revisited

Dependent sources are controlled by circuit quantities elsewhere: a current source of value `2·Vx`, a voltage source `3·Ix`. They model amplifier output stages, machine back-EMF behaviour and feedback paths.
Superposition still applies to independent sources only; dependents persist in every sub-circuit with their controlling quantities recomputed per sub-circuit.
Thevenin equivalents can go negative-resistance with dependents present. That is physically meaningful (active networks deliver gain), not an error.
Short-circuit currents can exceed open-circuit voltage divided by naive resistance sums; trust the simultaneous equations over intuition.
Measurement chapter instruments embody dependents: op-amp outputs (Appendix A) are controlled sources par excellence.
Always name the controlling variable explicitly in the circuit diagram before writing equations.

### Extended study: two-port networks `[Advanced Extension]`

A two-port (quadripole) describes any network by its port voltages and currents without opening the box: `V1, I1` at the input pair, `V2, I2` at the output pair. Four parameter sets characterise it, chosen by which variables are independent.

Impedance (Z) parameters: `V1 = Z11·I1 + Z12·I2` and `V2 = Z21·I1 + Z22·I2`. Measure Z11 and Z21 with the output open-circuited (I2 = 0); measure Z22 and Z12 with the input open-circuited (I1 = 0).

**Worked Example 2.12 — open-circuit tests.**

**Problem:** Network measures `Z11 = 40 Ω`, `Z21 = 20 Ω` with output open. Drive `I1 = 0.5 A`. Find `V1`, `V2`, and test reciprocity.

**Solution:**

1. Input voltage: `V1 = Z11·I1 = 40 × 0.5 = 20 V`.

2. Transferred voltage: `V2 = Z21·I1 = 20 × 0.5 = 10 V`.

3. Reciprocity condition for passive bilateral networks: `Z12 = Z21`. A second test with the input open yields Z12 directly; equality confirms a reciprocal network.

4. Admittance (Y) parameters invert the relation (currents from voltages, short-circuit tests). Hybrid (h) and transmission (ABCD) parameters serve transistor and line modelling respectively.

5. Cascading ports multiplies ABCD matrices — composition becomes matrix multiplication, the deep reason the formalism exists.

6. Terminating a port in a load reduces the four parameters to a one-port driving-point impedance by substitution. Every earlier chapter's input impedance is a two-port collapsed this way.

**Engineering check:** BEE scope: Z-parameters, open-circuit measurement, reciprocity test. Full parameter conversion algebra belongs to network-theory courses. ✓
## 2.11 Chapter summary

- Superposition sums responses to independent sources acting alone. Power never superposes.
- Thevenin: `Vth` open-circuit volts in series with `Rth`. Norton: `IN = Vth/Rth` in parallel.
- Source transformation swaps series-voltage and parallel-current forms freely.
- Maximum power: `RL = Rth`, `P_max = Vth²/(4Rth)`, efficiency only 50 percent.
- Dependent sources stay alive in every theorem. Use `Rth = V_oc/I_sc` when deactivation fails.
- Balanced delta to star divides by 3. Star to delta multiplies by 3.

## 2.12 Problems

**Section A — conceptual.**
- **P2.1** A 20 V source feeds a 10 Ω load through 5 Ω. Find load current and load voltage. `[A]`
- **P2.2** Find the current when 10 V feeds 4 Ω and 6 Ω in series. `[A]`
- **P2.3** Transform an 18 V source in series with 3 Ω into Norton form. State `IN` and the parallel resistance. `[A]`

**Section B — standard.**
- **P2.4** A 24 V source feeds a node through 6 Ω. The node has a removable 3 Ω resistor to ground. Find the Thevenin equivalent seen by that resistor. `[B]`
- **P2.5** A balanced delta has three 60 Ω resistors. Find the equivalent balanced star. `[B]`
- **P2.6** A 30 V source feeds a node through 3 Ω; the node has 6 Ω to ground. Find the node voltage. `[B]`
- **P2.7** Using single-source analysis, find the node voltage where 9 V feeds through 2 Ω a node with 4 Ω to ground. `[B]`
- **P2.8** A balanced star has three 10 Ω resistors. Find the equivalent balanced delta. `[B]`

**Section C — extension.**
- **P2.9** A network has `Vth = 12 V` and `Rth = 8 Ω`. Find the maximum load power and the optimal load. `[C]`
- **P2.10** Node `A` receives 15 V through 5 Ω, has 10 Ω to ground, and a dependent current source drawing `VA/8` amperes to ground. Find `VA`. `[C]`
- **P2.11** A network has `Vth = 20 V` and `Rth = 8 Ω`. Find the optimal load resistance and the maximum power. `[C]`
- **P2.12** In the Worked Example 2.8 T-network (2 Ω, 3 Ω, 5 Ω), verify reciprocity numerically in both directions. `[C]`

Answers to all problems are in Appendix C.

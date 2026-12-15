# Chapter 2 — DC Network Theorems and Systematic Analysis

Superposition (independent sources), Thevenin and Norton equivalents. — maximum power, source transformation, delta-star, reciprocity. `[Advanced Extension]` — dependent-source systems and graph concepts.

### Why This Matters

Utilities and circuit designers rarely control both sides of an interface: the grid feeds the load, the amplifier drives the speaker, the sensor feeds the converter. Theorem-based analysis respects that boundary by collapsing everything upstream into two terminal numbers, an open-circuit voltage and a resistance. Load behaviour, maximum power transfer, and even fault currents then follow from a two-element circuit anyone can solve on paper. Superposition adds the matching discipline for several sources at once. This modular thinking is how real systems are specified, bought, and debugged at their interfaces.

## 2.0 Why theorems exist

Mesh or nodal analysis (Chapter 1) always works. Theorems exist to shorten repeated work. A good theorem replaces a whole network by two numbers. Then changing one load resistor needs no fresh analysis. Every check in this chapter was verified with computer algebra.

## 2.1 Superposition and systematic analysis

### 2.1.1 Statement and rules

In a linear circuit, the response to several sources equals the sum of responses to each source acting alone. Three rules make the method safe. Rule one: deactivate every independent source except one. A voltage source becomes a short circuit. A current source becomes an open circuit. Rule two: dependent sources are never deactivated. They belong to the circuit, not to the excitation. Rule three: powers do not superpose. Superpose voltages and currents only. Compute power after summing, never before.

Superposition needs linearity. Resistors, inductors and capacitors are linear elements here. Diodes and saturated cores are not. Appendix A handles device nonlinearity separately.

**Structural proof (superposition).** Write every nodal equation of the circuit as one matrix equation `A·x = b`, where `x` collects the node voltages. Two facts do all the work. (1) The matrix `A` is built only from passive elements and dependent sources — resistors, and the coefficients that dependent sources contribute — because KCL at a node always has the form "(conductances)·(voltages)" for every branch that is not an independent source. (2) The right-hand side `b` is built only from the independent sources: each independent voltage source contributes its `V/R` terms, each independent current source its current. The sources enter `b` additively, so with several independent sources `b = b1 + b2 +...`, one contribution per source. The solution is `x = A^-1·b = A^-1·(b1 + b2 +...) = A^-1b1 + A^-1b2 +...`. Each term `A^-1bk` is exactly the solution with only source `k` active and the others deactivated (a shorted voltage source contributes nothing to `b`; an opened current source likewise). That is the whole proof, and it explains the method's rules in plain words: *independent sources take turns acting alone because they are the only things in `b`; dependent sources stay in every sub-circuit forever because they live inside `A`, never in `b`.* Note the subtlety the matrix makes obvious: an independent voltage source `v = Vs` is not itself a linear element (its graph is a horizontal line that does not pass through the origin) — superposition works anyway, because the source only shifts the right-hand side of a linear system.

### 2.1.2 Worked circuit used three times

Sections 2.1 to 2.4 reuse one circuit. Node `A` connects to a 12 V source through 2 Ω. Node `A` connects to a 6 V source through 1 Ω. Node `A` connects through a 4 Ω load to ground. All voltages are node-A-to-ground voltages.

Direct nodal analysis first. KCL at `A`: `(VA - 12)/2 + VA/4 + (VA - 6)/1 = 0`. Multiply by 4: `2VA - 24 + VA + 4VA - 24 = 0`. So `7 VA = 48` and `VA = 6.8571 V`. Load current is `VA/4 = 1.7143 A` downward.

**Worked Example 2.1 — superposition.**

**Problem:** Node A joins a 12 V source through 2 Ω and a 6 V source through 1 Ω, with a 4 Ω load from A to ground. Find VA by superposition.

```
node A to ground [4 Ω load]; A fed by 12 V (+) via [2 Ω] and by 6 V (+)
via [1 Ω]
superposition: (a) 12 V alone (6 V shorted), (b) 6 V alone (12 V
shorted)
```

Plan: solve each single-source sub-circuit, add node voltages.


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

![Figure 2.1: Chapter 2 running circuit (node A joins three branches)](../../06_BOOK_ASSETS/figures/fig30_ch2_running_circuit.png)


### 2.1.3 Matrix formulation: nodal equations as Gv = i

Nodal analysis writes one KCL equation per node. Stacked, they form a linear system `Gv = i`: `G` is the conductance matrix (self-conductances on the diagonal, negative mutual conductances off it, for resistive networks), `v` the node-voltage vector, and `i` the vector of independent current-source injections. Gaussian elimination (Chapter 0, Section 0.5.2) solves the system by row operations that scale to large networks; Cramer's rule (Chapter 0, Section 0.5.1) is retained there for 2×2 systems only and is not used on matrices of this size.

Modified Nodal Analysis extends it with source currents as extra unknowns where a voltage source meets a node directly. The theorem content is identical: the matrix form is nodal analysis with the bookkeeping made explicit, and `det(G) = 0` would signal a singular network (redundant nodes or inconsistent sources).

**Common trap:** superposing powers of the sub-circuits — only voltages/currents superpose. (See also the Common Errors Clinic, Section 2.10.)

**Worked Example 2.2 — a conductance matrix built entry by entry, with a dependent source.**

**Problem:** Nodes A, B, C (ground is reference). A 12 V source reaches A through 2 Ω; A–B 3 Ω; B–C 4 Ω; B–ground 6 Ω; C–ground 5 Ω; A–ground 4 Ω. A dependent current source injects `0.05·VA` (amperes per volt) from ground into B. Write `Gv = i` and solve by Gaussian elimination.

```
nodes A, B, C above ground rail; C is reference-defined node network:
12 V (+)—[2 Ω]—A; A—B [3 Ω]; B—C [4 Ω]; B—gnd [6 Ω]; C—gnd [5 Ω]; A—gnd
[4 Ω]
dependent source: injects 0.05·VA from ground into node B
```

Plan: build G row by row — self-conductances on diagonal, −mutual off it.


**Solution:**

1. KCL at A (currents leaving positive): `(VA−12)/2 + VA/4 + (VA−VB)/3 = 0`, i.e. `1.0833VA − 0.3333VB = 6`.
2. KCL at B with the dependent injection entering: `(VB−VA)/3 + VB/6 + (VB−VC)/4 − 0.05VA = 0`, i.e. `−0.3833VA + 0.7500VB − 0.2500VC = 0`.
3. KCL at C: `−0.2500VB + 0.4500VC = 0`.
4. Stacked:

```
[ 1.0833  −0.3333   0     ] [VA]   [6]
[−0.3833   0.7500  −0.2500] [VB] = [0]
[ 0       −0.2500   0.4500] [VC]   [0]
```

Note `G12 = −0.3333 ≠ G21 = −0.3833`: the dependent source sits in row B only, so G loses the symmetry that passive reciprocal networks enjoy (G equals its transpose). Symmetry is a property to check, never an assumption.
5. Eliminate: from row 3, `VC = (0.25/0.45)VB = 0.5556VB`. Row 2 becomes `−0.3833VA + 0.6111VB = 0`, so `VB = 0.6273VA`. Row 1: `(1.0833 − 0.3333×0.6273)VA = 0.8742VA = 6`.
6. `VA = 6.86 V`, `VB = 4.31 V`, `VC = 2.39 V`.

**Engineering check:** Row audit: `1.0833(6.8631) − 0.3333(4.3050) = 6.000` ✓; `−0.3833(6.8631) + 0.7500(4.3050) − 0.2500(2.3917) = 0.000` ✓; `−0.2500(4.3050) + 0.4500(2.3917) = 0.000` ✓.


### 2.1.4 Supernode and supermesh analysis

**Common trap:** letting the dependent source break matrix symmetry without noticing the asymmetric entry. (See also the Common Errors Clinic, Section 2.10.)

**Worked Example 2.3 — supernode analysis.**

**Problem:** Node A connects to a 12 V source through 2 Ω and to ground through 8 Ω. Node B connects to ground through 6 Ω. A 4 V source connects directly between A and B (positive terminal at A). Find `VA` and `VB`.

```
node A fed by 12 V via [2 Ω], A-to-ground [8 Ω]; node B-to-ground [6 Ω]
4 V source connects A (+) to B directly — A and B form one supernode
```

Plan: supernode KCL around A+B together; the 4 V fixes VA − VB = 4.


**Solution:**

1. The voltage source ties the nodes: `VA − VB = 4` (supernode constraint). One KCL equation serves both nodes together, since the source current is internal to the pair.

2. Currents leaving the A∪B supernode: through 2 Ω toward the 12 V source `(VA − 12)/2`, through 8 Ω `VA/8`, through 6 Ω `VB/6`. Sum: zero (no independent source injects into the supernode).

3. Substitute `VB = VA − 4`: `(VA − 12)/2 + VA/8 + (VA − 4)/6 = 0`.

4. Multiply by 24: `12(VA − 12) + 3VA + 4(VA − 4) = 0`, so `19VA = 160` and `VA = 8.4211 V`; then `VB = 4.4211 V`.

**Engineering check:** Node currents: `(8.4211 − 12)/2 = −1.7895 A` (actually entering A from the 12 V branch), `8.4211/8 = 1.0526 A` leaving via 8 Ω, `4.4211/6 = 0.7368 A` leaving via 6 Ω; leaving total `1.7895 A` equals entering. ✓

**Common trap:** writing two KCL equations for a supernode instead of one combined equation plus VA−VB = 4. (See also the Common Errors Clinic, Section 2.10.)

**Worked Example 2.4 — supermesh analysis.**

**Problem:** Two meshes share a middle branch containing a 2 A current source directed downward. Mesh 1 (left) contains a 12 V source in its left arm, positive terminal at the top (a rise for clockwise mesh-1 travel), and a 2 Ω resistor in its top arm. Mesh 2 (right) contains a 4 Ω load in its right arm. Both mesh currents are clockwise. Find both mesh currents and the voltage across the current source.

```
two meshes share middle branch with 2 A source pointing DOWN
mesh1 clockwise left: 12 V rise; mesh2 right: supermesh around the
shared current source
```

Plan: supermesh KVL around the outside of the two meshes.


**Solution:**

1. Middle-branch current downward equals `i1 − i2` (mesh 1 descends it, mesh 2 ascends it). The source fixes it: `i1 − i2 = 2`.

2. The source voltage `Vm` (top positive) is unknown, so write one supermesh KVL combining both meshes (the source voltage cancels): going clockwise around the outer boundary, drops are `2·i1` (mesh-1 top) and `4·i2` (mesh-2 right arm), rise is 12 V: `2·i1 + 4·i2 = 12`.

3. From step 1, `i1 = i2 + 2`. Substitute: `2(i2 + 2) + 4·i2 = 12`, so `6·i2 = 8` and `i2 = 1.3333 A`; then `i1 = 3.3333 A`.

4. Source voltage from mesh 2 alone: `Vm = 4·i2 = 5.3333 V` (top positive).

**Engineering check:** Outer-boundary audit: drops `2 × 3.3333 + 4 × 1.3333 = 6.6667 + 5.3333 = 12 V` balance the source. ✓

**Common trap:** treating the shared current source as two independent mesh currents. (See also the Common Errors Clinic, Section 2.10.)

![Figure 2.2: Thevenin equivalent circuit (Vth in series with Rth)](../../06_BOOK_ASSETS/figures/fig29_thevenin_equivalent.png)


## 2.2 Thevenin equivalent

### 2.2.1 Statement

Any linear two-terminal network behaves, at its terminals, exactly like:

```
one voltage source Vth in series with one resistance Rth
```

`Vth` is the open-circuit voltage at the terminals. `Rth` is the resistance seen from the terminals with independent sources dead. Dependent sources stay alive when `Rth` is measured. Here `I_sc` is the short-circuit current at the terminals. The general method is the external test source: deactivate the independent sources, leave any dependent sources active, apply a test voltage `vtest` at the terminals, measure the drawn current `itest`, and read `Rth = vtest/itest`. The ratio `Rth = V_oc/I_sc` works only when `Isc ≠ 0`.

**Structural proof (Thevenin, by superposition and a test source).** Apply superposition at the port. (a) With the port open and the internal independent sources active, the terminal voltage is `V = Voc`. (b) Deactivate every independent source (voltage sources shorted, current sources opened) and draw an external test current `itest` out of the positive terminal: dependent sources stay active. By the passive sign convention, current leaving the positive terminal means the entering current is `−itest`, so the port voltage is `V = −Rth·itest`, where `Rth` is whatever resistance the deactivated interior presents — the external test-source method of Section 2.2.2. (c) Superpose (a) and (b): with the sources live and a load drawing current `I` from the port, `V = Voc − Rth·I`. That affine law is therefore derived, not assumed: `Vth = Voc` and `Rth` from step (b) reproduce every terminal pair the interior can produce, which is exactly the claim of Thevenin's theorem. Norton's form is the same line read as `I = Isc − V/Rth` with `Isc = Voc/Rth`. Substitution (Section 2.8) is the operational twin: two networks with identical terminal laws are interchangeable everywhere.

### 2.2.2 Recipe

Step one: remove the load branch. Step two: find open-circuit voltage by nodal or mesh analysis. Step three: find `Rth` by deactivation, or by the external test-source method (`Rth = vtest/itest`, independent sources deactivated, dependent sources active) when dependent sources block deactivation. (`V_oc/I_sc` works only when `Isc ≠ 0`.) Step four: reconnect the load to `Vth` in series with `Rth` and solve one loop.

**Worked Example 2.5 — Thevenin equivalent of the Section 2.1 circuit.**

**Problem:** Remove the 4 Ω load. Find the Thevenin equivalent (Vth and Rth) at the load terminals.

```
running circuit of 2.1 with [4 Ω load] REMOVED: terminals A–ground open
Vth = open-circuit VA; Rth by deactivating independents (no dependent
sources here)
```

Plan: Voc first, then resistance seen from the open terminals.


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

**Common trap:** computing Rth with the load still attached. (See also the Common Errors Clinic, Section 2.10.)

## 2.3 Norton equivalent

### 2.3.1 Statement

The same network also behaves like:

```
one current source IN, in parallel with one resistance RN
```

`RN = Rth` always. `IN = Vth/Rth`, directed from the positive terminal out of the network. Thevenin and Norton forms are interchangeable. Choose the form matching the load connection. Series loads favour Thevenin. Parallel loads favour Norton.

**Worked Example 2.6 — Norton equivalent.**

**Problem:** From Worked Example 2.5, find the Norton equivalent of the same network.

```
same terminals as 2.5: Norton = current source IN from A to ground ∥ RN
= Rth
IN = Vth/Rth (short-circuit current)
```

Plan: convert the Thevenin pair just found.


**Solution:**

1. From Worked Example 2.5: `IN = 8/0.6667 = 12 A`, `RN = 0.6667 Ω`.

2. Current divider into the 4 Ω load:

```
I = 12 × 0.6667/(0.6667 + 4) = 1.7143 A
```

3. Third method, same answer.

**Engineering check:** Three independent routes agreeing is strong verification. ✓

**Common trap:** reversing Norton arrow direction (IN flows from A to ground through the parallel RN). (See also the Common Errors Clinic, Section 2.10.)

## 2.4 Source transformation

A voltage source `V` in series with `R` equals a current source `V/R` in parallel with `R`. The two forms are identical at their terminals. Transformation lets you move sources across a circuit to simplify it. Direction matters. The current source arrow points toward the positive terminal of the original voltage source.

**Worked Example 2.7 — transformation.**

**Problem:** 12 V in series with 2 Ω. Find the equivalent current source.

```
source transformation: [12 V source (+) in series 2 Ω] ≡ [current source
6 A into top node ∥ 2 Ω]
terminal behaviour identical; internal power differs
```

Plan: IN = V/R, parallel resistor unchanged.


**Solution:**

1. 12 V in series with 2 Ω becomes: current source `12/2 = 6 A` in parallel with 2 Ω.

2. Attach any load to both forms.

3. Terminal voltage and load current are identical.

**Engineering check:** Only the internal drawing differs. ✓

**Common trap:** equating internal dissipation of source-transformed equivalents (terminal-only equivalence). (See also the Common Errors Clinic, Section 2.10.)

## 2.5 Maximum power transfer

### 2.5.1 Condition and formula

With Thevenin source `Vth`, series `Rth`, load `RL`, load power is `P = Vth^2 RL / (Rth + RL)^2`. This is maximum when `RL = Rth`. Maximum load power is:

```
P_max = Vth² / (4 Rth)
```

**Worked Example 2.8 — maximum power.**

**Problem:** For the running circuit: `Vth = 8 V`, `Rth = 0.6667 Ω`. Find the load resistance for maximum power transfer and the maximum power.

```
Thevenin source Vth = 8 V, Rth = 0.667 Ω driving variable load RL to
ground
PL(RL) peaks where RL = Rth (efficiency then 50%)
```

Plan: match condition directly; power from the divider.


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

**Engineering check:** §2.10.3 contrasts match with efficient operation. ✓

**Common trap:** choosing RL = Rth for maximum *efficiency* — that condition gives 50% efficiency (max power). (See also the Common Errors Clinic, Section 2.10.)

## 2.6 Dependent sources `[Advanced Extension]`

A dependent (controlled) source value is set by another voltage or current. Examples are `k·Vx` voltage sources and `g·Vx` current sources. Dependent sources stay active during superposition and Thevenin deactivation. KCL or KVL writes itself once the controlling variable is expressed in node voltages. No new law is needed.

### 2.6.1 Thevenin with a dependent source `[Advanced Extension]`

Dependent sources block plain deactivation. The ratio `Rth = Voc/Isc` is valid only when `Isc ≠ 0`: with no independent source present both `Voc` and `Isc` are zero, and a balanced port can give `Voc = Isc = 0` even with live sources, so the ratio can be `0/0` — indeterminate, not a resistance.

The general method is the external test source: deactivate every independent source (voltage sources shorted, current sources opened), leave the dependent sources active, apply a test voltage `vtest` at the load terminals, measure the drawn current `itest`, and read `Rth = vtest/itest`. The two worked examples immediately below apply this directly: first with an independent source present (cross-checked against direct nodal analysis), then with none at all, where `Voc/Isc` is `0/0` and only the test source survives.

**Worked Example 2.9 — dependent-source Thevenin.**

**Problem:** Node `A` receives 12 V through 3 Ω. A dependent current source draws `0.2 VA` from `A` to ground. Load is 6 Ω from `A` to ground. Find Vth and Rth at node A with the dependent source present.

```
node A fed by 12 V via [3 Ω]; dependent source draws 0.2·VA from A to
ground
load terminals A–ground; 6 Ω load shown dashed for the final step
```

Plan: open-circuit VA for Vth; test source (12 V killed) for Rth.


**Solution:**

1. Open circuit (load removed): `(V-12)/3 + 0.2V = 0` gives `Vth = 7.50 V`.

2. Short circuit: `VA = 0`, dependent source is zero, short current is `12/3 = 4 A`.

```
Rth = 7.5/4 = 1.875 Ω
```

3. Load current: `7.5/(1.875 + 6) = 0.9524 A`. Node voltage: `0.9524 × 6 = 5.7143 V`.

**Engineering check:** *Direct check:* KCL `(5.7143-12)/3 + 5.7143/6 + 0.2(5.7143) = -2.0952 + 0.9524 + 1.1429 = 0.0001` (rounding) ✓

**Common trap:** killing the dependent source when finding Rth — only independents are deactivated. (See also the Common Errors Clinic, Section 2.10.)

**Worked Example 2.10 — Thevenin resistance with no independent source at all.**

**Problem:** A port consists of a 10 Ω resistor from node A to ground, in parallel with a dependent current source directed from ground into A, value `0.2·VA`. There is no independent source anywhere. Find `Vth` and `Rth` at the port.

```
        A o----+
        |      |
       10Ω   ↑ 0.2·VA (into A)
        |      |
  gnd --+------+--
```

**Plan:** With no independent source, `Voc = 0` and `Isc = 0`, so `Voc/Isc` is `0/0` — useless. Apply a test voltage and measure the current it draws.

**Solution:**

1. `Vth = Voc = 0` (no independent source can lift the port; the zero state is a solution, and linearity makes it the only one).
2. Test source: apply `vtest` at A, kill nothing (there is nothing independent to kill), leave dependent source alive. KCL at A: currents leaving A sum to the injected `itest`: `vtest/10 = itest + 0.2·vtest`.
3. So `itest = vtest·(0.1 - 0.2) = -0.1·vtest`, and `Rth = vtest/itest = -10 Ω`.
4. *Cross-check by direct BVP:* connect a load `RL` drawing `VA/RL`. KCL: `VA/RL + VA/10 = 0.2·VA` → `VA(0.2 - 0.1 - 1/RL) = 0` → nonzero `VA` exists only if `RL = 10 Ω` exactly — the port behaves as a `0 V` source in series with `-10 Ω`, which presents exactly that singular load. ✓

**Engineering check:** the negative sign is physical, not a mistake: the dependent source pushes current *into* any external test source, so the port delivers power like an amplifier output in its active region (or an oscillator tank at threshold). A negative `Rth` means the linear model is an active device — handle load stability with care.

**Common trap:** deactivating the dependent source "to find Rth" gives `+10 Ω` — the resistance of a different, passive circuit that does not exist here.

## 2.7 Delta-star transformation

Three-terminal resistor groups appear as delta (Δ) or star (Y). Balanced groups convert by simple factors. Delta to star: divide each delta resistor by 3. Star to delta: multiply each star resistor by 3.

**Worked Example 2.11 — conversion both ways.**

**Problem:** A delta with three 30 Ω resistors. Find the equivalent balanced star.

```
delta: three [30 Ω] branches A–B, B–C, C–A (triangle)
→ star: three arms from centre N to A, B, C
```

Plan: balanced Δ→Y divides each branch by 3.


**Solution:**

1. Delta to star: `R_star = 30/3 = 10 Ω` per arm.

2. Conversely, a star of three 10 Ω resistors equals a delta of three 30 Ω resistors.

3. Terminal resistances agree in both directions by construction.

4. Unbalanced groups need the general formulas.

5. With delta branch impedances `ZAB`, `ZBC`, `ZCA` (branches AB, BC, CA), the equivalent star branches are `ZA = ZAB·ZCA/(ZAB+ZBC+ZCA)`, `ZB = ZBC·ZAB/(ZAB+ZBC+ZCA)`, `ZC = ZCA·ZBC/(ZAB+ZBC+ZCA)` — products sharing the corner, over the perimeter sum. Balanced check: all branches `Z` give `Z/3` per star arm, recovering step 2. (The balanced case is the one motor starting in Chapter 10 needs; the general form belongs in every unbalanced analysis and in Appendix C.)

**Engineering check:** Balanced limit `Z/3` per arm ✓ against step 2 (10 Ω star ↔ 30 Ω delta); the unbalanced corner-product form is verified by terminal resistances agreeing in both conversion directions. ✓

**Common trap:** dividing star→delta by 3 (it multiplies); direction of conversion matters. (See also the Common Errors Clinic, Section 2.10.)

## 2.8 Reciprocity, substitution and Tellegen: statements

**Substitution theorem.** Any branch can be replaced by a source of equal voltage (or current) without changing other branches.
It justifies replacing a load by its Thevenin source.

**Reciprocity theorem.** In a two-port with only resistors (and inductors/capacitors),
transfer impedance is equal in both directions: `z12 = z21`. Response at port 2 to excitation at port 1 mirrors the reverse experiment.

**Worked Example 2.12 — reciprocity check.**

**Problem:** T-network: series arm 2 Ω at port 1, shunt 3 Ω, series arm 5 Ω at port 2. Find the short-circuit current in each direction and verify reciprocity.

```
T-network: port1 (+)—[2 Ω]—node M—[5 Ω]—port2 (+); M-to-bottom-rail [3
Ω]
reciprocity test: drive one port with 12 V, short the other, compare Isc
both ways
```

Plan: solve each directional short-circuit test; currents must match.


**Solution:**

1. Forward drive: 12 V at port 1 with port 2 short-circuited. From the shunt node, the 3 Ω shunt stands in parallel with the 5 Ω arm into the short: `3×5/(3+5) = 1.875 Ω`.

2. Total current from the source: `12/(2 + 1.875) = 3.0968 A`.

3. Shunt-node voltage: `3.0968 × 1.875 = 5.8065 V`.

4. Short-circuit current through the 5 Ω arm: `Isc,f = 5.8065/5 = 1.1613 A`.

5. Reverse drive: 12 V at port 2 with port 1 short-circuited. The shunt-side parallel is now `3×2/(3+2) = 1.2 Ω`.

6. Total current: `12/(5 + 1.2) = 1.9355 A`.

7. Shunt-node voltage: `1.9355 × 1.2 = 2.3226 V`.

8. Short-circuit current: `Isc,r = 2.3226/2 = 1.1613 A`.

9. Equal 12 V drives give equal short-circuit currents (1.1613 A both ways), so the transfer admittance `Isc/12 = 0.0968 S` is identical in the two directions, exactly as reciprocity requires. Naming matters: this short-circuit experiment measures the transfer admittance `y21`, so the equality proved here is `y12 = y21`. The open-circuit statement `z12 = z21` is the same reciprocity in the inverted parameter set, equivalent only when both sets exist — i.e. when the Y matrix is invertible (non-zero determinant) so that `Z = Y^-1` can be formed at all.

**Engineering check:** The shared 3 Ω arm is the only coupling path between the ports, which is why the two directions must agree. ✓


**Tellegen's theorem (the topological form).** Take any graph. Take *any* set of branch voltages `{v_k}` that satisfies KVL on that graph, and *any* set of branch currents `{i_k}` that satisfies KCL on the *same* graph. Then `Σ v_k·i_k = 0` — identically, whatever elements sit in the branches, and even if the voltages come from one circuit at time `t1` and the currents from a completely different circuit at time `t2`. Only the two laws, never the element laws, are used. **Corollary (power conservation):** set `t1 = t2` on the real circuit, so every `v_k·i_k` is a genuine branch absorbed power, and the theorem becomes ordinary instantaneous power balance: total absorbed power is zero at every instant. Three-line audit that catches sign errors faster than any other check: (1) list every branch absorbed power with passive signs; (2) sum them; (3) if the sum is not zero, a sign is wrong somewhere — find it before doing anything else. Section 2.9.1 audits the Section 2.1 circuit this way numerically.

**Common trap:** comparing short-circuit currents from different test voltages without normalising. (See also the Common Errors Clinic, Section 2.10.)

## 2.9 Choosing a method `[Advanced Extension]`

| Situation | Fastest safe method |
|---|---|
| One load variable, repeated trials | Thevenin equivalent |
| Many parallel branches at one node | Nodal analysis |
| Planar ladder / few windows | Mesh analysis |
| Several independent sources only | Superposition |
| Dependent sources present | Nodal or mesh, then test-source `Rth = vtest/itest` if Thevenin needed |
| Balanced three-terminal group | Delta-star conversion |

Graph viewpoint (extension, named only): branches and nodes form a graph, and every KVL/KCL equation of this chapter is a row of a tie-set (fundamental-loop) or cut-set matrix built from that graph. Simulator software assembles and factorises exactly those matrices; the hand methods above are their small transparent cases. Matrix construction from graphs belongs to advanced network theory and is not worked here.


### 2.9.1 Tellegen balance numerically

Section 2.1 circuit power audit (values from Worked Example 2.1): 12 V source delivers `12 × 2.5714 = 30.9 W`. Absorbed: 2 Ω resistor 13.2 W, 4 Ω load 11.8 W, 1 Ω resistor 0.7347 W, 6 V source absorbs 5.1429 W (node voltage `VA = 6.8571 V` exceeds the 6 V emf, reversing the branch current into its positive terminal). Total absorbed: `13.2 + 11.8 + 0.7347 + 5.1429 = 30.9 W` (rounding). Generation equals absorption. Tellegen's theorem is bookkeeping with teeth. Use it to catch sign errors before they become design errors.

### 2.9.2 Maximum-power curve shape

For `Vth = 20 V`, `Rth = 8 Ω`: `RL = 4 Ω` gives `P = 400×4/12^2 = 11.1111 W`. `RL = 8 Ω` gives `12.5 W` (peak). `RL = 16 Ω` gives `11.1111 W`. The curve is symmetric on a log-resistance axis. Half-maximum loads sit well away from match. Efficiency at match is 50 percent. Away from match, efficiency rises toward 100 percent for large loads while delivered power falls. Choose operating points by purpose: signal matching or power efficiency.

### 2.9.3 Pioneer spotlight: Kirchhoff

Gustav Kirchhoff (1824–1887) stated the junction and loop laws in 1845 as a student. He was twenty-one. KCL is charge conservation at a node. KVL is not energy conservation: it is the conservative-field statement `∮E·dl ≈ 0` round a lumped loop (Section 1.4.2), and power balance follows only when both laws hold together. Every simulator, including the companion sims in this book, solves his equations millions of times per second. The rules have needed no correction since.

### 2.9.4 Concept check

**Q1.** Norton resistance versus Thevenin resistance? **Answer:** Always equal.
**Q2.** Source transformation changes terminal behaviour? **Answer:** No. Identical externally.
**Q3.** Reciprocity requires which elements? **Answer:** Linear bilateral elements (R, L, C); dependent sources break it.
**Q4.** Fastest method for repeated load trials? **Answer:** Thevenin equivalent.

### 2.9.5 Problem-solving strategy

1. Count nodes and meshes before calculating anything.
2. Choose the theorem the question wording hints at.
3. Simplify series-parallel parts first; they shrink every later step.
4. Keep fractions symbolic until the final substitution.
5. Verify with KCL at one node and power balance at the end.
Power balance is the classic trap and the student's best audit. Total generated power must equal total absorbed power, to rounding. If it does not, an arithmetic slip exists. Find it before moving on.

### 2.9.6 Two-port networks `[Advanced Extension]`

A two-port (quadripole) describes any network by its port voltages and currents without opening the box: `V1, I1` at the input pair, `V2, I2` at the output pair (both currents defined *entering* the top terminal of their port). Four parameter sets characterise it; choose by which pair of variables is easiest to impose in the lab:

| Set | Equations | Measure by | Does not exist when |
|---|---|---|---|
| Z (impedance) | `V1 = Z11·I1 + Z12·I2`, `V2 = Z21·I1 + Z22·I2` | open-circuit tests (`I2 = 0`, then `I1 = 0`) | the two port currents cannot be chosen independently (single series element: always `I1 = −I2`) |
| Y (admittance) | `I1 = Y11·V1 + Y12·V2`, `I2 = Y21·V1 + Y22·V2` | short-circuit tests | the two port voltages cannot be chosen independently (single shunt element forces `V1 = V2`) |
| h (hybrid) | `V1 = h11·I1 + h12·V2`, `I2 = h21·I1 + h22·V2` | input shorted, output open | one test is impractical (impedance too high/low) |
| ABCD (chain) | `V1 = A·V2 − B·I2`, `I1 = C·V2 − D·I2` | cascading sections | rarely; preferred for cascaded stages |

The existence column is the insight beginners miss: a single series resistor `R` between the ports has **no Z matrix** (you cannot impose `I1` and `I2` independently, since KCL forces `I2 = −I1`), but it has Y (`Y11 = Y22 = 1/R`, `Y12 = Y21 = −1/R`) and ABCD. A single shunt resistor has the mirror problem: **no Y matrix**, but Z and ABCD exist. Always ask which tests the network physically allows before choosing parameters. Reciprocity (linear bilateral elements) appears as `Z12 = Z21` and `Y12 = Y21` simultaneously whenever both sets exist.

**Worked Example 2.13 — Z and Y of a T-network, terminated.**

**Problem:** T-network: 2 Ω series arm at port 1, 3 Ω shunt arm, 5 Ω series arm at port 2. (a) Find Z parameters. (b) Invert to Y and verify reciprocity in both sets. (c) Terminate port 2 in 6 Ω, drive port 1 with 24 V. Find loaded input impedance, input current, output voltage and gain.

```
 port1 o--+--2Ω--+---+--5Ω--+--o port2
          |      |   |       |
         [+]    3Ω  [V]     6Ω load (part c)
          |      |   |       |
 port1 o--+------+---+-------+--o port2
```

**Plan:** Open-circuit tests give Z directly from the topology; invert the 2×2 for Y; terminate with the standard input-impedance formula, then verify by direct circuit currents.

**Solution:**

1. Output open (`I2 = 0`): all of `I1` flows in the 2 Ω and 3 Ω arms, so `V1 = (2 + 3)·I1` → `Z11 = 5 Ω`. The shunt voltage is `V2 = 3·I1` → `Z21 = 3 Ω`.
2. Input open (`I1 = 0`): symmetrically `Z22 = 3 + 5 = 8 Ω`, `Z12 = 3 Ω`. Reciprocity: `Z12 = Z21 = 3 Ω` ✓.
3. `det(Z) = 5×8 − 3×3 = 31`. `Y = Z^-1 = (1/31)·[[8, −3], [−3, 5]]`: `Y11 = 0.258 S`, `Y12 = Y21 = −0.0968 S`, `Y22 = 0.161 S`. Reciprocity in Y: `Y12 = Y21` ✓ (the same physical symmetry, inverted).
4. Terminated (`RL = 6 Ω`): `Zin = Z11 − Z12^2/(Z22 + RL) = 5 − 9/14 = 4.36 Ω`. Input current `I1 = 24/4.357 = 5.51 A`.
5. Shunt-node voltage: `24 − 2×5.508 = 12.98 V`. Output loop current (5 Ω + 6 Ω): `12.98/11 = 1.18 A`, so `V2 = 1.180×6 = 7.08 V`. Loaded gain `V2/V1 = 7.08/24 = 0.295`, versus the open-circuit gain `Z21/Z11 = 3/5 = 0.6`: the load drags the gain down by more than half.

**Engineering check:** power in: `24 × 5.508 = 132.2 W`. Absorbed: `2×5.508^2 + 3×(12.98/3)^2 + 5×1.180^2 + 6×1.180^2 = 60.7 + 56.2 + 6.97 + 8.36 = 132.2 W` ✓.

**Common trap:** quoting `Z21/Z11 = 0.6` as "the gain" without naming the termination. A two-port gain is meaningless until the load is stated.

**Common trap:** quoting Z21/Z11 = 0.6 as the loaded gain — gain is meaningless without the termination. (See also the Common Errors Clinic, Section 2.10.)

## 2.10 Common errors clinic

- **Deactivating dependent sources.** They stay. Always.
- **Superposing power.** Currents and voltages superpose; squares do not.
- **Thevenin resistance by deactivation with dependent sources.** Use the external test source (`Rth = vtest/itest`); `V_oc/I_sc` works only when `Isc ≠ 0`.
- **Maximum power everywhere.** Power systems optimise efficiency and regulation instead.
- **Delta-star on unbalanced groups with ÷3.** Balanced shortcut only. Unbalanced needs full formulas.


## 2.11 Chapter summary

- Superposition sums responses to independent sources acting alone. Power never superposes.
- Thevenin: `Vth` open-circuit volts in series with `Rth`. Norton: `IN = Vth/Rth` in parallel.
- Source transformation swaps series-voltage and parallel-current forms freely.
- Maximum power: `RL = Rth`, `P_max = Vth^2/(4Rth)`, efficiency only 50 percent.
- Dependent sources stay alive in every theorem. Use the external test source (`Rth = vtest/itest`, independent sources deactivated, dependent sources active) when deactivation fails; `Rth = V_oc/I_sc` works only when `Isc ≠ 0`.
- Balanced delta to star divides by 3. Star to delta multiplies by 3.

## 2.12 Problems

**Section A — conceptual.**
### Tier A — Foundation and physical intuition `[A]`

- **P2.1** A 20 V source feeds a 10 Ω load through 5 Ω. Find load current and load voltage. `[A]`
- **P2.2** Find the current when 10 V feeds 4 Ω and 6 Ω in series. `[A]`
- **P2.3** Transform an 18 V source in series with 3 Ω into Norton form. State `IN` and the parallel resistance. `[A]`
- **P2.4** Limiting case: a port's Rth → 0. What does the port behave like, and what happens to the current into a short circuit? `[A]`
- **P2.5** In superposition sub-circuits, why do dependent sources stay active in every sub-circuit while independent sources are deactivated one at a time? `[A]`

**Section B — standard.**
- **P2.6** A 24 V source feeds a node through 6 Ω. The node has a removable 3 Ω resistor to ground. Find the Thevenin equivalent seen by that resistor. `[B]`
### Tier B — Standard university mastery `[B]`

- **P2.7** Find the Thevenin equivalent at terminals A–B: a 18 V source feeds A through 6 Ω; a 4 Ω resistor connects A to B; a dependent current source `0.25·VA` (VA = terminal voltage) flows from A to B. Find Vth and Rth. `[B]`
- **P2.8** A 30 V source feeds a node through 3 Ω; the node has 6 Ω to ground. Find the node voltage. `[B]`
- **P2.9** Using single-source analysis, find the node voltage where 9 V feeds through 2 Ω a node with 4 Ω to ground. `[B]`
- **P2.10** A balanced star has three 10 Ω resistors. Find the equivalent balanced delta. `[B]`
- **P2.11** Three-source superposition: node A receives 12 V through 2 Ω and 6 V through 1 Ω; a 3 A source directed into A; load 4 Ω from A to ground. Find VA by nodal equation (superposition sum). `[B]`
- **P2.12** Node A joins a 20 V source through 4 Ω and a 10 V source through 2 Ω, with a 5 Ω load from A to ground. Find VA by superposition. `[B]`
- **P2.13** Reciprocity numeric: T-network with 1 Ω (port-1 arm), 4 Ω shunt, 9 Ω (port-2 arm). With 8 V driving port 1 (port 2 open), find the open-circuit voltage at port 2; repeat reversed (8 V at port 2) and compare transfer impedances. (Reciprocity equates transfer impedances, not voltage gains: the two voltage ratios differ because the port arms differ.) `[B]`

**Section C — extension.**
- **P2.14** A network has `Vth = 12 V` and `Rth = 8 Ω`. Find the maximum load power and the optimal load. `[C]`
- **P2.15** Node `A` receives 15 V through 5 Ω, has 10 Ω to ground, and a dependent current source drawing `VA/8` amperes to ground. Find `VA`. `[C]`
### Tier C — MIT-grade depth, derivations and design `[C]`

- **P2.16** Nodes A and B: A connects to ground through 5 Ω; B through 5 Ω; a 10 V source connects directly between A (positive) and B; a 12 V source feeds A through 3 Ω. Find VA and VB (supernode). `[C]`
- **P2.17** A one-port has a 10 Ω resistor in parallel with a dependent current source `0.2·V` directed upward (V = port voltage), opposing a test source. No independent sources. Find Rth by the test-source method and comment on Voc/Isc. `[C]`
- **P2.18** Derive the maximum-power condition RL = Rth for a DC Thevenin source by differentiating `PL = Vth^2·RL/(Rth + RL)^2` with respect to RL. `[C]`
- **P2.19** Design: a source has Vth = 20 V, Rth = 2 Ω. Choose RL for at least 90% delivery efficiency; find RL and the delivered power at that choice. `[C]`
- **P2.20** Two meshes share 3 Ω. Mesh 1: 10 V source (rise aiding clockwise travel), own 2 Ω, clockwise i1. Mesh 2: own 1 Ω and a dependent voltage source `2·i1` opposing clockwise mesh-2 travel, clockwise i2. Find i1 and i2. `[C]`

- **P2.21** Terminals at node A: 10 V reaches A through 4 Ω; a dependent current source draws `0.2·VA` from A to ground. Find Vth and Rth (test-source method), and the current in a 5 Ω load. `[C]`
- **P2.22** T two-port (series 1 Ω, shunt 2 Ω, series 2 Ω) terminated in 4 Ω, driven at port 1 by 12 V. Find loaded input impedance, voltage gain V2/V1, V2 and I1. `[C]`
Answers to all problems are in Appendix C.

"""Phase-3 first-principles derivation inserts (Ch1-12 + AppA).

All new-worked-example numbers verified in /tmp/bee_p3_verify.py.
Gate-16 vertical structure for every new Worked Example block
(Problem with explicit Find, numbered steps, single-check Engineering check).
Idempotent via guard substrings; narrow anchors only.
"""
import glob

D = '05_MANUSCRIPT_DRAFTS'
def ch(n): return glob.glob(f'{D}/CH{n:02d}*.md')[0]
def app(x): return glob.glob(f'{D}/APP_{x}*.md')[0]
def load(p): return open(p).read()
def save(p, t): open(p, 'w').write(t)

applied = []
def ins_before(path, anchor, text, label, guard):
    t = load(path)
    if guard in t:
        print(f'  skip (done): {label}'); return
    assert t.count(anchor) == 1, f'{label}: anchor count {t.count(anchor)}'
    save(path, t.replace(anchor, text + anchor))
    applied.append(label); print(f'  applied: {label}')

def ins_after(path, anchor, text, label, guard):
    t = load(path)
    if guard in t:
        print(f'  skip (done): {label}'); return
    assert t.count(anchor) == 1, f'{label}: anchor count {t.count(anchor)}'
    save(path, t.replace(anchor, anchor + text))
    applied.append(label); print(f'  applied: {label}')

def block(path, start_hdr, end_marker, new_block, label, guard):
    t = load(path)
    if guard in t:
        print(f'  skip (done): {label}'); return
    i = t.index(start_hdr); j = t.index(end_marker, i)
    save(path, t[:i] + new_block + t[j:])
    applied.append(label); print(f'  applied: {label}')

# ============ CH01 ============
p = ch(1)
ins_before(p, "## 1.1 Charge, current, voltage, power and energy",
"""### 1.0.1 The lumped-circuit idea (why KCL and KVL are allowed)

Circuit laws look like bookkeeping rules, but they rest on a physical idealisation worth stating once. A lumped circuit is one whose every connection is short compared with the wavelength `λ` of the signals it carries (`ℓ << λ`): at 50 Hz, `λ = c/f ≈ 6000 km`, so bench wiring is lumped by an enormous margin, and even at 1 MHz (`λ = 300 m`) a laboratory circuit qualifies. Two consequences follow. Charge cannot accumulate at a node (the `∂q/∂t` displacement term is negligible inside the wiring), so currents entering a node must sum to zero — that is KCL. And the changing flux through any measurement loop is negligible (the `∂Φ/∂t` induction term belongs inside the labelled inductors, not in empty space), so voltage drops around a loop sum to zero — that is KVL. When a circuit stops being lumped (long transmission lines, antennas, high-speed board traces), these gifts expire and fields must be solved directly; everything in this book lives safely inside the lumped idealisation.

""", '1.0.1 lumped abstraction', guard='The lumped-circuit idea (why KCL and KVL are allowed)')
ins_before(p, "## 1.6 Magnetic circuits: the definitions bridge",
"""**Worked Example 1.20 — nodal analysis with a current source.**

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

""", '1.20/1.21 current-source examples', guard='Worked Example 1.20 — nodal analysis with a current source.')
block(p, "## 1.6 Magnetic circuits: the definitions bridge", "## 1.8 Deep dives",
"""## 1.6 Magnetic vocabulary, deferred to Chapter 7

Magnetomotive force, flux, reluctance, permeability, leakage, fringing, Faraday's law and Fleming's rules are developed completely in Chapter 7, once the circuit laws of this chapter are secure. Only one bridge sentence is needed here: a coil carrying current `i` links flux to current through inductance, defined and used in Chapter 3 for energy storage and in Chapter 7 for magnetic circuits.

""", '1.6/1.7 relocation pointer', guard='Magnetic vocabulary, deferred to Chapter 7')

# ============ CH02 ============
p = ch(2)
ins_before(p, "### 2.1.2 Worked circuit used three times",
"""**Structural proof (superposition).** Linearity means two things: scaling (response to `k·x` is `k` times response to `x`) and adding (response to `x1 + x2` is the sum of responses). Every resistor, source and dependent source in a linear network obeys both, and KCL/KVL are linear equations, so the node-voltage vector of the full circuit is the sum of the node-voltage vectors with each independent source acting alone. Deactivating the other independent sources (shorting voltage sources, opening current sources) is exactly "acting alone" for those elements. Superposition is therefore not a trick: it is linearity read as a solving strategy.

""", '2.1 superposition proof', guard='Structural proof (superposition).')
ins_before(p, "### 2.2.2 Recipe",
"""**Structural proof (Thevenin).** Any linear one-port obeys an affine terminal law `V = a − R·I` (two unknowns, fixed by two measurements: open-circuit voltage and any one loaded point). The Thevenin claim is that this law is the whole behaviour of the port: the port's interior can be replaced by one source `Vth = a` in series with one resistance `Rth = R` without changing any terminal current for any load, because an affine law has exactly two degrees of freedom and the equivalent circuit supplies exactly two. Norton's form is the same line read as `I = Isc − V/Rth`. Substitution (Chapter 2.8) is the operational twin: two networks with identical terminal laws are interchangeable everywhere.

""", '2.2 Thevenin structural proof', guard='Structural proof (Thevenin).')
ins_before(p, "## 2.4 Source transformation",
"""### 2.3.2 Matrix formulation: nodal equations as Gv = i

Nodal analysis writes one KCL equation per node. Stacked, they form a linear system `Gv = i`: `G` is the conductance matrix (self-conductances on the diagonal, negative mutual conductances off it, for resistive networks), `v` the node-voltage vector, and `i` the vector of independent current-source injections. Cramer's rule (Chapter 0) solves such systems determinant by determinant — exact but blind; Gaussian elimination solves the same system by operations that scale to large networks. The theorem content is identical: the matrix form is nodal analysis with the bookkeeping made explicit, and `det(G) = 0` would signal a singular network (redundant nodes or inconsistent sources).

""", '2.3.2 matrix Gv=i', guard='Matrix formulation: nodal equations as Gv = i')
ins_before(p, "## 2.6 Dependent sources `[Advanced Extension]`",
"""**Worked Example 2.17 — supernode analysis.**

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

""", '2.17-2.19 supernode/supermesh/test-source', guard='Worked Example 2.17 — supernode analysis.')

# ============ CH03 ============
p = ch(3)
ins_before(p, "## 3.3 Non-zero initial energy and complete response",
"""### 3.2.2 Combining inductors and capacitors

Inductors combine like resistors when they share current (series) or voltage (parallel): series inductors aiding (fluxes add) give `Leq = L1 + L2`, and aiding flux sign flips for opposing connection (`Leq = L1 + L2 − 2M` with mutual term M, Chapter 7). Parallel inductors give `1/Leq = 1/L1 + 1/L2` (uncoupled). Capacitors combine in the dual way: parallel shares voltage, so `Ceq = C1 + C2`; series shares charge, so `1/Ceq = 1/C1 + 1/C2`. The pairing is worth memorising as a table: inductors in series add like resistors in series; capacitors in series combine reciprocally like resistors in parallel — because the shared variable, not the element, decides.

### 3.2.3 Switching onto AC: the transient term

An RL circuit switched onto AC carries the steady-state phasor response plus a decaying homogeneous term that satisfies the initial condition — the same complete-response pattern as DC, with a sinusoidal particular solution. The switching instant decides how large the transient is: switching at the voltage peak starts the steady-state current near its own peak in opposition, minimising the transient; switching at voltage zero maximises it.

**Worked Example 3.20 — switched-AC RL transient.**

**Problem:** Series RL: `R = 10 Ω`, `L = 0.1 H`, switched onto `230 V rms, 50 Hz` at the voltage zero crossing, with zero initial current. Find the current expression and the transient magnitude.

**Solution:**

1. Steady-state impedance: `Z = 10 + j31.4159 Ω`, `|Z| = 32.9691 Ω`, angle `72.3432°`. Steady current: `Iss = 230/32.9691 = 6.9762 A rms` lagging by `72.3432°`; peak value `9.8659 A`.

2. Time constant: `τ = L/R = 0.01 s` (decay rate `R/L = 100 s⁻¹`).

3. Complete response: `i(t) = 9.8659·sin(314.1593t − 72.3432°) + K·e^(−100t) A`. Initial condition `i(0+) = 0`: `K = −9.8659·sin(−72.3432°) = +9.4011 A`.

4. So `i(t) = 9.8659·sin(314.1593t − 72.3432°) + 9.4011·e^(−100t) A`: a transient nearly as large as the steady peak, decaying in about 10 ms, is the price of switching at voltage zero.

**Engineering check:** At `t = 0`: `9.8659·sin(−72.3432°) = −9.4011 A` cancels the transient term exactly. ✓

""", '3.2.2/3.2.3 combining + switched AC', guard='Combining inductors and capacitors')
ins_before(p, "### 3.4.2 Parallel RLC",
"""**Derivation (characteristic equation).** For the source-free series RLC loop, KVL gives `L·di/dt + R·i + (1/C)∫i dt = 0`; differentiating once: `i'' + (R/L)·i' + (1/LC)·i = 0`. Writing `2α = R/L` and `ω0² = 1/(LC)` gives the standard form `s² + 2αs + ω0² = 0` for trial solutions `e^(st)`. The roots `s = −α ± √(α² − ω0²)` select the regime: real distinct roots (α > ω0) overdamped, repeated root (α = ω0) critically damped, complex pair (α < ω0) underdamped. Three worked source-free cases follow with the Section 3.6.9 component set `L = 0.1 H`, `C = 100 µF`.

**Worked Example 3.17 — overdamped ring-down worked.**

**Problem:** Series RLC: `R = 2000 Ω`, `L = 0.1 H`, `C = 100 µF`, initial capacitor voltage 10 V, initial current zero. Find α, the characteristic roots, and i(t).

**Solution:**

1. `α = R/(2L) = 2000/0.2 = 10000 s⁻¹`; `ω0² = 1/(LC) = 100000 rad²/s²`. Since α > ω0, overdamped.

2. Roots of `s² + 20000s + 100000 = 0`: `s1 = −5.0013 s⁻¹`, `s2 = −19994.9987 s⁻¹` (both real, negative).

3. Form `i(t) = A1·e^(s1·t) + A2·e^(s2·t)`. Initial current zero: `A1 + A2 = 0`.

4. KVL at t = 0+: `L·di/dt(0+) = −vC(0) = −10`, so `di/dt(0+) = −100 A/s`. Slope condition: `A1·s1 + A2·s2 = −100` with `A2 = −A1`: `A1·(−5.0013 + 19994.9987) = −100` gives `A1 = −0.0050025 A`, `A2 = +0.0050025 A`.

5. `i(t) = 0.0050025·(e^(−19994.9987t) − e^(−5.0013t)) A`: a fast 50 µs spike term dies instantly, leaving the slow `−5.0013 s⁻¹` tail (time constant ≈ 0.2 s).

**Engineering check:** Slow-root dominance: at t = 10 ms the fast exponential is `e^(−200) ≈ 0`, and |i| ≈ `0.0050025·e^(−0.05) = 0.0048 A`. ✓

**Worked Example 3.18 — critically damped ring-down worked.**

**Problem:** Series RLC: `R = 63.2456 Ω`, `L = 0.1 H`, `C = 100 µF`, initial capacitor voltage 10 V, initial current zero. Find α, ω0, and i(t).

**Solution:**

1. `α = 63.2456/0.2 = 316.2278 s⁻¹`; `ω0 = 1/√(0.1 × 100×10⁻⁶) = 316.2278 rad/s`. Equal, so critically damped with repeated root `s = −316.2278 s⁻¹`.

2. Form `i(t) = (A1 + A2·t)·e^(−316.2278t)`. Initial current zero gives `A1 = 0`.

3. Slope at zero: `di/dt(0+) = −vC(0)/L = −10/0.1 = −100 A/s = A2`, so `i(t) = −100·t·e^(−316.2278t) A`.

4. Peak magnitude at `t = 1/α = 3.1623 ms`: `|i| = 100 × 0.0031623 × e^(−1) = 0.1163 A`, negative sign meaning current flows opposite to the assumed passive discharge direction.

**Engineering check:** Critical damping reaches zero fastest without overshoot — the `t·e^(−αt)` shape rises once (in magnitude) and decays, never crossing zero. ✓

**Worked Example 3.19 — forced step response (2nd order).**

**Problem:** Series RLC: `R = 20 Ω`, `L = 0.1 H`, `C = 100 µF` (α = 100 s⁻¹, ωd = 300 rad/s), zero initial conditions. A 10 V DC step is applied at t = 0. Find `vC(t)` and its value at 5 ms.

**Solution:**

1. Particular solution (steady state): capacitor acts open, so `vC(∞) = 10 V`.

2. Homogeneous form: `vC(t) = 10 + e^(−100t)·(C1·cos(300t) + C2·sin(300t))`. Zero initial voltage: `C1 = −10`.

3. Initial current zero means `dvC/dt(0+) = 0` (since `i = C·dvC/dt`). Differentiating: `−100·C1 + 300·C2 = 0`, so `C2 = 100·C1/300 = −3.3333`.

4. `vC(t) = 10 − e^(−100t)·(10·cos(300t) + 3.3333·sin(300t)) V`.

5. At t = 5 ms: `e^(−0.5) = 0.6065`; bracket `10·cos(1.5) + 3.3333·sin(1.5) = 0.7074 + 3.3251 = 4.0325`; `vC = 10 − 0.6065 × 4.0325 = 7.5543 V`.

**Engineering check:** The capacitor voltage overshoots 10 V later in the cycle (underdamped step response), then settles — the sine coefficient C2 is what lets `vC` start flat, as zero initial current requires. ✓

""", '3.4.1 characteristic + 3 regimes + forced step', guard='Derivation (characteristic equation).')
ins_before(p, "## 3.5 Step response bookkeeping `[Advanced Extension]`",
"""### 3.4.4 State-space form

Storage elements are states: with `x1 = vC` and `x2 = iL` for the series RLC loop, KVL and the capacitor law give `dx1/dt = x2/C` and `dx2/dt = −(R/L)·x2 − x1/L`, i.e. `ẋ = Ax` with `A = [[−R/L, −1/L], [1/C, 0]]` (source-free; an input adds a `Bu` term). The eigenvalues of A — roots of `det(sI − A) = 0` — are the characteristic roots of Section 3.4: `det(sI − A) = s² + (R/L)s + 1/(LC) = s² + 2αs + ω0²`. For the Section 3.6.9 values (R = 2000 Ω): `s² + 20000s + 100000 = 0`, roots `−5.0013` and `−19994.9987 s⁻¹`, matching the overdamped worked example exactly. State-space is therefore not a second theory: it is the same characteristic equation wearing matrix clothes, and the form that generalises to multi-state systems.

""", '3.4.4 state-space', guard='State-space form\n\nStorage elements are states')
# ============ CH04 ============
p = ch(4)
ins_before(p, "## 4.4 Each element alone",
"""**Derivation (why phasors work).** Write any sinusoid as the real part of a rotating complex exponential: `v(t) = Re{**V**·e^(jωt)}` with constant complex amplitude **V**. Differentiation acts on the exponential alone: `dv/dt = Re{jω·**V**·e^(jωt)}`. Differentiation has become multiplication by `jω` — proved, not asserted — and products of sinusoids at one frequency behave the same way, so every `d/dt` in a circuit equation maps to `jω` and every `∫dt` to `1/(jω)`. Convention lock for this book: phasors below are RMS phasors unless a peak value is written explicitly; the reference direction (current leaving the positive terminal, cosine reference) is fixed in Section 4.0 and never changes mid-example.

""", '4.3 phasor eigenfunction derivation', guard='Derivation (why phasors work).')
ins_before(p, "## 4.7 Phasor-domain systematic analysis `[Advanced Extension]`",
"""**Worked Example 4.17 — AC nodal analysis.**

**Problem:** A 100∠0° V source feeds node A through j10 Ω. Node A connects to ground through 10 Ω and through (5 − j5) Ω in parallel. Find VA and the current in the 10 Ω branch.

**Solution:**

1. Nodal equation at A (currents leaving sum to zero): `(VA − 100)/(j10) + VA/10 + VA/(5 − j5) = 0`.

2. Admittances: `1/10 = 0.1 S`; `1/(5 − j5) = 0.1 + j0.1 S`; source branch `1/(j10) = −j0.1 S`. Total: `0.2 + j0.0 S` — the susceptances cancel exactly.

3. `VA × 0.2 = 100/(j10) = −j10`, so `VA = −j50 = 50∠−90° V`.

4. 10 Ω branch current: `VA/10 = −j5 = 5∠−90° A`. Source-branch current (leaving A toward the source): `(VA − 100)/(j10) = (−100 − j50)/(j10) = −5 + j10 = 11.1803∠116.5651° A`.

**Engineering check:** KCL at A — currents leaving: source branch `(−5 + j10)`, 10 Ω branch `(−j5)`, (5 − j5) branch `VA/(5 − j5) = −j50 × (0.1 + j0.1) = 5 − j5`. Sum: `(−5 + 5) + j(10 − 5 − 5) = 0`. ✓

**Worked Example 4.18 — AC Thevenin equivalent (full steps).**

**Problem:** A 230∠0° V source feeds node A through (2 + j3) Ω; node A connects to neutral through j4 Ω. Find the Thevenin equivalent at A–neutral, then the current in a (4 − j2) Ω load.

**Solution:**

1. Open-circuit voltage (load removed, voltage-divider over the series/shunt pair): `Vth = 230 × j4/(2 + j3 + j4) = 230 × j4/(2 + j7)`.

2. Rationalise: `j4/(2 + j7) = j4(2 − j7)/53 = (28 + j8)/53`. So `Vth = 230 × (28 + j8)/53 = 121.5094 + j34.7170 = 126.3717∠15.9454° V`.

3. Thevenin impedance (source shorted): `Zth = (2 + j3) ∥ (j4) = (2 + j3)(j4)/(2 + j7) = (−12 + j8)/(2 + j7)`.

4. Rationalise: `(−12 + j8)(2 − j7)/53 = (−24 + 56 + j(84 + 16))/53 = (32 + j100)/53 = 0.6038 + j1.8868 Ω`.

5. Load current: `I = Vth/(Zth + ZL) = (121.5094 + j34.7170)/(4.6038 − j0.1132) = 26.1922 + j8.1851 = 27.4416∠17.3549° A`.

6. Load power: `P = |I|² × 4 = 753.02 × 4 = 3012.1 W` (using |I| = 27.4416 A).

**Engineering check:** Power-balance audit: source current `Is = (230 − VA)/(2 + j3)` with load voltage `VA = I×(4 − j2) = 121.139 − j19.644 V` gives `Is = 21.281 − j22.100 A`; generated `P = 230 × 21.281 = 4894.7 W` equals losses `|Is|²×2 + 3012.1 = 1882.6 + 3012.1 = 4894.7 W`. ✓

""", '4.17/4.18 AC nodal + AC Thevenin', guard='Worked Example 4.17 — AC nodal analysis.')

# ============ CH05 ============
p = ch(5)
ins_before(p, "## 5.2 Power-factor correction",
"""**Derivation (instantaneous and complex power).** Let `v(t) = Vm·sin(ωt)` and a lagging load draw `i(t) = Im·sin(ωt − φ)`. Multiplying:

`p(t) = v·i = (Vm·Im/2)·[cos φ − cos(2ωt − φ)]`

Expand with `cos(2ωt − φ) = cos2ωt·cosφ + sin2ωt·sinφ` and name `P = Vrms·Irms·cosφ`, `Q = Vrms·Irms·sinφ`:

`p(t) = P·(1 − cos 2ωt) − Q·sin 2ωt`

The oscillation amplitude is `√(P² + Q²) = |S|`, which is why Worked Example 5.7 extrema sit at `P ± |S|`. In phasors, average products pick the conjugate: `**S** = **V**·**I*** = P + jQ`, because `Re{**V**·**I***} = Vrms·Irms·cosφ` while `Im{**V**·**I***} = Vrms·Irms·sinφ` for lagging current — the conjugate is what turns the current angle negative in the product. This one convention (current conjugate, never both) is used book-wide.

""", '5.1 p(t) and S derivations', guard='Derivation (instantaneous and complex power).')
ins_after(p, "Communications receivers care. Power systems avoid both rules.",
"""
**Derivation (conjugate matching).** With load `ZL = RL + jXL` on a Thevenin source `Zth = Rth + jXth`, average load power is `PL = |Vth|²·RL / [(Rth + RL)² + (Xth + XL)²]`. The denominator is minimised over XL when `XL = −Xth` (reactances cancel; any residue only adds loss). With XL fixed at cancellation, `PL = |Vth|²·RL/(Rth + RL)²`, whose derivative over RL vanishes at `RL = Rth`. Hence `ZL = Rth − jXth = Zth*`: resistance matches for magnitude, reactance conjugates for cancellation. Plain `RL = Rth` (the DC rule) is the special case `Xth = 0`.
""", '5.6.2 conjugate derivation', guard='Derivation (conjugate matching).')
ins_after(p, "Sketch slopes before plotting points.",
"""
Transfer-function view: with `H(jω) = **V**out/**V**in`, magnitude and phase versus log frequency (Figure 5.4) replace point-by-point phasor arithmetic. For the first-order RC low-pass `H(jω) = 1/(1 + jω/ωc)`: flat at 0 dB below `ωc`, falling at −20 dB/decade (6.02 dB per octave) above, phase 0° → −45° at `ωc` → −90°. For the second-order series RLC band-pass across R (Section 5.3 values): asymptotes rise at +20 dB/decade to the 0 dB peak at `ω0` and fall at −20 dB/decade beyond, phase swinging +90° → 0° → −90° through resonance. Sketch the asymptotes first; the exact curves round the corners.
""", '5.6.3 H(jw) Bode text', guard='Transfer-function view: with `H(jω) = **V**out/**V**in`')

# ============ CH06 ============
p = ch(6)
ins_before(p, "## 6.2 Delta connection",
"""**Derivation (line voltage from phase voltages).** With `VR = Vph∠0°`, `VY = Vph∠−120°`, `VB = Vph∠+120°` (balanced positive sequence), subtract phasors: `VRY = VR − VY = Vph·(1 − (−0.5 − j0.866)) = Vph·(1.5 + j0.866) = √3·Vph∠30°`. Magnitude √3 times phase voltage, leading the R-phase voltage by 30° — the origin of every 30° in two-wattmeter work (Section 6.4). Similarly `VYB = √3·Vph∠−90°` and `VBR = √3·Vph∠150°`.

""", '6.1 VL derivation', guard='Derivation (line voltage from phase voltages).')
ins_before(p, "## 6.4 The two-wattmeter method",
"""**Derivation (constant instantaneous power).** Each phase delivers `pR(t) = Vph·Iph·[1 − cos(2ωt − 2φ)]`-type pulsation at twice line frequency, phase-shifted 120° from its sisters. Adding the three (balanced, same φ):

`p3φ(t) = 3·Vph·Iph·cosφ` — constant.

The three `2ωt` terms are phasors 120° apart and cancel identically, for any load angle φ. That cancellation is the deep reason three-phase machines run without torque pulsation (single-phase torque pulsates at 2ω) and why this chapter's title fact — constant power — needs no flywheel smoothing.

""", '6.3 constant power proof', guard='Derivation (constant instantaneous power).')
ins_before(p, "## 6.6 Why three phases save copper (qualitative)",
"""**Millman's theorem (floating neutral).** For an unbalanced star load whose neutral is NOT wired to the source neutral, the load-star point N shifts by `VNn = (VA/ZA + VB/ZB + VC/ZC) / (1/ZA + 1/ZB + 1/ZC)` (admittance-weighted average of source phase voltages). Each load then sees `VA − VNn` etc., not the nominal phase voltage — the mechanism behind neutral-displacement overvoltage on one phase when another phase opens.

**Worked Example 6.17 — floating-neutral shift.**

**Problem:** Balanced 230 V phase source (phases to source neutral) feeds an unbalanced star load `ZA = 10 Ω`, `ZB = 20 Ω`, `ZC = 30 Ω` with floating neutral. Find the neutral displacement voltage and the three load currents.

**Solution:**

1. Admittances: `1/10 = 0.1`, `1/20 = 0.05`, `1/30 = 0.0333 S`; sum `0.1833 S`.

2. Weighted sum: `230/10 + 230∠−120°/20 + 230∠120°/30 = 23 + (−5.75 − j9.9618) + (−3.8333 + j6.6390) = 13.4167 − j3.3228`.

3. `VNn = (13.4167 − j3.3228)/0.1833 = 73.1818 − j18.1078 = 75.3888∠−13.8979° V`.

4. Load currents (phase voltage minus VNn, over each impedance): `IA = (230 − 73.1818 + j18.1078)/10 = 15.6818 + j1.8108 = 15.7860∠6.5817° A`; `IB = (230∠−120° − VNn)/20 = (−115 − j199.1859 − 73.1818 + j18.1078)/20 = −9.4091 − j9.0539 = 13.0537∠−136.0851° A`; `IC = (230∠120° − VNn)/30 = (−115 + j199.1859 − 73.1818 + j18.1078)/30 = −6.2727 + j7.2431 = 9.5758∠130.8793° A`.

**Engineering check:** Sum `IA + IB + IC = (15.6818 − 9.4091 − 6.2727) + j(1.8108 − 9.0539 + 7.2431) = 0 + j0` — with a floating neutral the three currents must sum to zero, and they do. ✓

""", '6.5 Millman + example', guard='Worked Example 6.17 — floating-neutral shift.')

# ============ CH07 ============
p = ch(7)
ins_before(p, "## 7.3 The air-gap lesson",
"""### 7.2.1 Reluctance grounded in field laws

Ampere's law `∮H·dl = Ni` (total enclosed current) applied around a closed core path of mean length `l` gives `H·l = Ni`, so `H = Ni/l`. Flux linkage stays in closed loops because Gauss's law for magnetism `∮B·dA = 0` forbids magnetic charge: flux leaving one face of a volume enters another, which is why a core guides flux around a closed path like a current in a wire loop. With `B = μH` uniform over cross-section `A`, total flux `Φ = B·A = μ·A·Ni/l`, and reluctance `ℛ = Ni/Φ = l/(μA)` is Ampere's law rearranged — an exact consequence for the uniform-path idealisation, not an analogy borrowed from Ohm's law. The analogy `F = Φℛ` ↔ `V = IR` then holds structurally, with leakage and fringing as the corrections (Section 7.7 deep dives).

""", '7.2.1 Ampere/Gauss grounding', guard='Reluctance grounded in field laws')
ins_before(p, "## 7.5 Inductance from geometry",
"""**Worked Example 7.18 — B-H load-line operating point.**

**Problem:** Core: mean iron path `le = 0.4 m`, air gap `lg = 0.5 mm`, cross-section `A = 4×10⁻⁴ m²`, coil `N = 200` carrying `i = 5 A`. The B-H curve is bilinear: relative permeability 1000 up to B = 1.0 T, then incremental μr = 50 beyond the knee. Find the operating flux density and flux.

**Solution:**

1. Applied mmf: `F = N·i = 200 × 5 = 1000 A-t`. Load line: `F = H_iron·le + H_gap·lg` with `H_gap = B/μ0`.

2. At the knee (B = 1.0 T): iron `H = 1.0/(μ0×1000) = 795.77 A/m`, mmf share `795.77 × 0.4 = 318.31 A-t`; gap `H = 1.0/μ0 = 795774.7 A/m`, share `795774.7 × 0.0005 = 397.89 A-t`. Knee mmf total: `716.20 A-t < 1000` — operating point is past the knee (saturated segment).

3. Above the knee each extra tesla costs `(le/(μ0·50) + lg/μ0) = (6366.20 + 397.89) = 6764.09 A-t/T`. Excess mmf: `1000 − 716.20 = 283.80 A-t`, so `ΔB = 283.80/6764.09 = 0.04196 T`.

4. Operating point: `B = 1.0420 T`; flux `Φ = B·A = 1.0420 × 4×10⁻⁴ = 4.168×10⁻⁴ Wb (0.4168 mWb)`.

**Engineering check:** Linear extrapolation would have predicted B = 1.396 T; saturation absorbs the excess mmf at 13× the incremental cost, leaving B just past the knee. ✓

""", '7.18 B-H load line', guard='Worked Example 7.18 — B-H load-line operating point.')
# CH07 coupled coils + co-energy promotion + solenoid
ins_before(p, "## 7.7 Deep dives",
"""### 7.6.1 Coupled-inductor terminal equations

For two coils sharing flux, terminal voltages carry self and mutual terms (dots mark terminals where currents enter producing aiding flux):

`v1 = L1·di1/dt ± M·di2/dt`,   `v2 = ±M·di1/dt + L2·di2/dt`

plus signs when both currents enter dotted terminals (aiding), minus when one enters undotted. In sinusoidal steady state `d/dt → jω`, giving the mesh-ready impedance form used by every transformer model in Chapter 8.

**Worked Example 7.19 — two-mesh AC coupled coils.**

**Problem:** Source 100∠0° V drives primary coil (R1 = 5 Ω series, L1 = 0.1 H); secondary coil L2 = 0.05 H feeds a 10 Ω load; mutual inductance M = 0.02 H with dots aligned (aiding). At 50 Hz, with mesh currents i1 (primary, clockwise) and i2 (secondary, counterclockwise as drawn in the mesh equations), find both mesh currents and the load voltage magnitude.

**Solution:**

1. Reactances at 50 Hz: `jωL1 = j31.4159 Ω`, `jωM = j6.2832 Ω`, `jωL2 = j15.7079 Ω`.

2. Mesh equations (self + mutual terms, dots aiding): `(5 + j31.4159)·i1 + j6.2832·i2 = 100`; `j6.2832·i1 + (10 + j15.7079)·i2 = 0`.

3. Solving the pair: `i1 = 0.6705 − j3.2363 = 3.3051∠−78.2900° A`; `i2 = −0.7773 + j0.7997 = 1.1152∠134.1907° A` (secondary mesh direction; delivered load current magnitude 1.1152 A).

4. Load voltage magnitude: `|Vout| = 1.1152 × 10 = 11.1521 V`. Primary current lags the supply by 78.29° — most of the 3.3051 A is magnetising current through L1, not load current.

**Engineering check:** Secondary KVL audit: `j6.2832×i1 + (10 + j15.7079)×i2 = (20.336 + j4.213) + (−20.335 − j4.211) ≈ 0`. ✓

""", '7.6.1 coupled equations + example', guard='Coupled-inductor terminal equations')
# move co-energy box from deep-dive tail into main flow (before 7.7)
t = load(p)
if '### 7.6.2 Magnetic co-energy, force and torque' not in t:
    i0 = t.index('### Extended study: magnetic co-energy and reluctance torque')
    j0 = t.index('\n## 7.8 Chapter summary', i0)
    box = t[i0:j0].rstrip() + '\n\n'
    box = box.replace('### Extended study: magnetic co-energy and reluctance torque `[Advanced Extension]`',
                      '### 7.6.2 Magnetic co-energy, force and torque', 1)
    t = t[:i0] + t[j0 + 1:]
    anchor = '## 7.7 Deep dives'
    assert t.count(anchor) == 1
    t = t.replace(anchor, box + anchor)
    save(p, t)
    applied.append('7.6.2 co-energy promotion (move)'); print('  applied: 7.6.2 co-energy promotion (move)')
else:
    print('  skip (done): 7.6.2 co-energy promotion (move)')
ins_before(p, "## 7.7 Deep dives",
"""**Worked Example 7.20 — solenoid pull force from co-energy.**

**Problem:** A plunger solenoid has position-dependent inductance `L(x) = 0.05 + 2x H` (x in metres, 0 ≤ x ≤ 0.05). The coil current is held at 3 A. Find the pull force and the co-energy stored at x = 20 mm.

**Solution:**

1. Co-energy at fixed current: `W'm = (1/2)·L(x)·i²`.

2. Force: `F = ∂W'm/∂x|i = (1/2)·i²·dL/dx = 0.5 × 9 × 2 = 9.0 N`, independent of x in this linear model — the pull is set by current and inductance gradient, not by remaining travel.

3. At x = 0.02 m: `W'm = 0.5 × (0.05 + 0.04) × 9 = 0.405 J`.

**Engineering check:** Force scales with `i²`: doubling current to 6 A quadruples pull to 36 N — the same square law as the moving-iron instrument (Chapter 12). ✓

""", '7.20 solenoid force', guard='Worked Example 7.20 — solenoid pull force from co-energy.')

# ============ CH08 ============
p = ch(8)
ins_before(p, "## 8.5 Voltage regulation",
"""**Derivation (equivalent circuits from coupled coils).** Start from the Chapter 7 terminal equations with secondary current referred by the turns ratio. Split each self-inductance into a magnetising part (common flux) and a leakage part (flux not linking the other winding): `L1 = Lm1 + Ll1`, `L2' = Lm2 + Ll2'`, with `M = √(Lm1·Lm2')` for the ideal core. The terminal equations then separate physically: leakage terms stay in series with each winding (the `R1, jX1` and `R2', jX2'` arms), while the common magnetising inductance appears once, as a shunt branch across the internal node — that is the exact T equivalent (Figure 8.2), completed by `Rc` in parallel for core loss. Sliding the shunt branch to the supply end (neglecting the small drop it causes in the primary series arm) gives the cantilever approximation: one series arm `Req = R1 + R2'`, `Xeq = X1 + X2'`, shunt `Rc ∥ jXm` at the far end. Tests in Section 8.4 measure exactly these grouped quantities.

""", '8.4 T/cantilever derivation', guard='Derivation (equivalent circuits from coupled coils).')
ins_before(p, "## 8.8 Deep dives",
"""**Worked Example 8.21 — three-phase Y–Δ transformer currents.**

**Problem:** A three-phase transformer has a delta HV winding (400 V line) and a star LV winding (230 V line). The LV star delivers 20 A line current. Find the per-phase turns ratio, the HV phase current, and the HV line current; verify power balance.

**Solution:**

1. Per-phase voltages: HV delta phase voltage equals line voltage, `400 V`. LV star phase voltage `230/√3 = 132.7906 V`.

2. Per-phase turns ratio: `a = 400/132.7906 = 3.0123`.

3. LV star: phase current equals line current, `20 A`. Referred HV phase current: `20/3.0123 = 6.6395 A`.

4. HV delta: line current is √3 times phase current: `√3 × 6.6395 = 11.5000 A`.

5. Power audit: HV side `√3 × 400 × 11.5000 = 7967.4 W`; LV side `√3 × 230 × 20 = 7967.4 W`. Equal, as an ideal transformer demands.

**Engineering check:** The √3 from the delta line/phase relation and the √3 inside the star ratio conspire to make the line ratio exactly `400:230` while phase quantities differ — always convert to per-phase before applying turns ratios. ✓

""", '8.21 Y-Delta example', guard='Worked Example 8.21 — three-phase Y–Δ transformer currents.')

# ============ CH09 ============
p = ch(9)
ins_before(p, "## 9.2 DC generator",
"""**Torque from co-energy (bridge to Chapter 7).** The `T = kΦ·Ia` law of this chapter is the conductor-level view of `T = ∂W'm/∂θ` at fixed current (Section 7.6.2): slotted iron teeth moving through the air-gap field change the magnetic co-energy with rotor position, and the derivative is the torque — acting on teeth as well as on the conductors in them. The two views agree numerically; the co-energy view explains why torque persists (with ripple) even when conductor force geometry is awkward, and why reluctance machines (Chapter 11) produce torque with no conductor force at all.

""", '9.1 co-energy torque note', guard='Torque from co-energy (bridge to Chapter 7).')
ins_before(p, "## 9.4 Efficiency stages",
"""**Worked Example 9.17 — coupled electromechanical dynamic model.**

**Problem:** Shunt motor: `V = 230 V`, `Ra = 0.2 Ω`, `La = 0.05 H`, constant `kΦ = 1.4069 N·m/A` (Sections 9.3/9.7.21), inertia `J = 0.5 kg·m²`, friction coefficient `B = 0.02 N·m·s/rad`, constant load torque `TL = 50 N·m`. The coupled model is `va = La·dia/dt + Ra·ia + kΦ·ω` and `J·dω/dt + B·ω = kΦ·ia − TL`. Find the steady speed and armature current, and both time constants.

**Solution:**

1. Steady state (derivatives zero): `230 = 0.2·Ia + 1.4069·ω` and `1.4069·Ia = 50 + 0.02·ω`.

2. From the mechanical equation: `Ia = (50 + 0.02·ω)/1.4069`. Substitute into the electrical equation: `230 = 0.1421·(50 + 0.02·ω) + 1.4069·ω = 7.1065 + 1.4097·ω`.

3. `ω = (230 − 7.1065)/1.4097 = 158.1084 rad/s` (1509.9 rpm). Then `Ia = (50 + 0.02 × 158.1084)/1.4069 = 37.7867 A`.

4. Electrical time constant: `τe = La/Ra = 0.05/0.2 = 0.25 s`. Mechanical time constant: `τm = J/(B + kΦ²/Ra) = 0.5/(0.02 + 1.4069²/0.2) = 0.5/9.917 = 0.0504 s`.

**Engineering check:** Back-emf audit: `kΦ·ω = 1.4069 × 158.1084 = 222.44 V` plus `Ia·Ra = 7.56 V` equals the 230 V supply. ✓

""", '9.17 dynamic model', guard='Worked Example 9.17 — coupled electromechanical dynamic model.')

# ============ CH10 ============
p = ch(10)
ins_before(p, "## 10.2 Induction and slip",
"""**Derivation (traveling MMF wave).** Three stator windings displaced 120° electrically carry balanced currents `im·cos(ωt − k·120°)`. Each winding's fundamental MMF is a standing wave `Fk(θ,t) = Fm·cos(θ − k·120°)·cos(ωt − k·120°)` (θ = electrical angle around the air gap, Fm the peak MMF of one phase). Sum the three with product-to-sum identities: the backward waves cancel and the forward waves add, leaving `F(θ,t) = (3/2)·Fm·cos(θ − ωt)` — a wave of constant amplitude `1.5·Fm` traveling at synchronous speed ω. That 3/2 factor and the single traveling wave are the whole reason the per-phase Steinmetz circuit (Section 10.3) can represent a three-phase machine as one single-phase equivalent.

""", '10.1 MMF wave derivation', guard='Derivation (traveling MMF wave).')
ins_before(p, "### Exam Derivation — induction motor torque and maximum-torque slip",
"""**Derivation (Steinmetz circuit, torque, breakdown slip).** Per phase, stator resistance `R1` and leakage `jX1` feed a parallel magnetising branch (`Rc` for core loss, `jXm`), then the rotor branch `jX2' + R2'/s` (Figure 10.2). Thevenin-reducing everything left of the rotor branch (voltage **Vth**, impedance `Rth + jXth`) gives air-gap power `Pg = 3·|I2'|²·R2'/s` and torque

`T(s) = (3/ωs)·|Vth|²·(R2'/s) / [(Rth + R2'/s)² + (Xth + X2')²]`.

Setting `dT/ds = 0` yields the exact breakdown slip `sm = R2'/√(Rth² + (Xth + X2')²)`. Letting stator impedance vanish (`Rth, Xth → 0`, the rotor-only textbook limit) collapses this to `sm = R2'/X2'` — a limit, not the general result. Figure 10.3 plots T(s) with starting torque (s = 1), breakdown (s = sm), the rated running region, and synchronous speed (s = 0, T = 0).

""", '10.3 Steinmetz T(s) derivation', guard='Derivation (Steinmetz circuit, torque, breakdown slip).')
ins_before(p, "## 10.4 Cage and wound rotors",
"""**Worked Example 10.15 — no-load and blocked-rotor parameter extraction.**

**Problem:** Three-phase motor, 400 V star, 50 Hz. No-load test at 400 V: line current 6 A, total power 900 W. Blocked-rotor test: 120 V line, 30 A line, 2400 W total; stator resistance R1 = 0.4 Ω/phase known. Extract Rc, Xm, R2', and the split of total leakage reactance (assume X1 = X2').

**Solution:**

1. Per-phase no-load voltage: `Vph = 400/√3 = 230.9401 V`. Core-loss resistance (stator copper at 6 A neglected against the stated 900 W, an approximation to declare): `Rc = Vph²/(900/3) = 53333.3/300 = 177.7778 Ω`.

2. Magnetising current: core component `Ic = 230.9401/177.7778 = 1.2990 A`; magnetising component `Imag = √(6² − 1.2990²) = 5.8577 A`; `Xm = 230.9401/5.8577 = 39.4251 Ω`.

3. Blocked rotor (s = 1): per-phase power `800 W` at 30 A gives `Req = 800/30² = 0.8889 Ω = R1 + R2'`, so `R2' = 0.8889 − 0.4 = 0.4889 Ω`.

4. Blocked-rotor per-phase voltage `120/√3 = 69.2820 V`; `Zeq = 69.2820/30 = 2.3094 Ω`; `Xeq = √(2.3094² − 0.8889²) = 2.1315 Ω = X1 + X2'`, split evenly: `X1 = X2' = 1.0657 Ω`.

**Engineering check:** With `sm = R2'/√(Rth² + (Xth + X2')²)` from the Section 10.3 derivation, these extracted values place breakdown in the usual 15–25% slip band — a plausibility audit on the test arithmetic. ✓

""", '10.15 extraction example', guard='Worked Example 10.15 — no-load and blocked-rotor parameter extraction.')

# ============ CH11 ============
p = ch(11)
ins_before(p, "## 11.3 Special motors survey",
"""### 11.2.3 Power-angle relation (derivation)

Round-rotor skeleton per phase (Figure 11.1): generated emf **Ef** behind synchronous reactance `jXs`, terminal voltage **V** as reference. Generator convention: **Ef** leads **V** by load angle δ, so `**Ef** = Ef∠δ`, `**V** = V∠0°`. Armature current (out of the machine): `**Ia** = (**Ef** − **V**)/(jXs)`. Complex power (three-phase, Section 5.1 convention `**S** = 3**V**·**Ia***`):

`**S** = 3V·j(Ef∠−δ − V)/Xs = (3VEf/Xs)·sinδ + j(3V/Xs)·(Ef·cosδ − V)`

Reading real and imaginary parts:

`P3φ = (3·V·Ef/Xs)·sinδ`,    `Q3φ = (3V/Xs)·(Ef·cosδ − V)`.

Three consequences structure the rest of the chapter. (1) Pull-out: P peaks at δ = 90° where `sinδ = 1`; beyond it `dP/dδ < 0` and synchronism is lost. (2) Stiffness `dP/dδ = Pmax·cosδ` sets hunting frequency and stability margin. (3) Reactive control: at fixed δ (fixed mechanical load), raising Ef (field current) raises Q delivered — the vertical axis of the V-curves (Figure 11.4) — while P stays put. Numeric audit on Example 11.13: `Ef = 316.8912 V`, `δ = 17.6345°`, Xs = 8 Ω gives `P = (3×230×316.8912/8)·sin(17.6345°) = 8280 W`, matching `3·V·Re(**Ia***) = 3 × 230 × 12` directly.

""", '11.2.3 P(delta) derivation', guard='### 11.2.3 Power-angle relation (derivation)')

# ============ CH12 ============
p = ch(12)
ins_before(p, "### 12.1.2 Moving-iron instruments",
"""**Derivation (PMMC deflection torque).** A coil of `N` turns, area `A`, carrying `i` in radial flux density `B` feels conductor force `F = B·N·i·l` per side; the torque about the spindle is `Td = N·B·A·i`. With a control spring of stiffness `ks`, equilibrium `ks·θ = Td` gives `θ = (N·B·A/ks)·i`: deflection proportional to average current, hence DC-correct and linear-scaled — the PMMC signature.

""", '12.1.1 PMMC torque derivation', guard='Derivation (PMMC deflection torque).')
ins_before(p, "### 12.1.3 Resistance burden",
"""**Derivation (moving-iron deflection torque).** Torque from co-energy (Chapter 7, Section 7.6.2): at fixed current, `Td = ∂W'm/∂θ = (1/2)·i²·dL/dθ`. No permanent magnet is involved, so the law follows `i²` for either polarity — true RMS response on AC and DC alike — at the price of a square-law scale (`θ ∝ i²` for shaped vanes) and the `dL/dθ` shaping that vanes provide.

""", '12.1.2 MI torque derivation', guard='Derivation (moving-iron deflection torque).')

# ============ APP A ============
p = app('A')
ins_before(p, "## A.2 Bipolar junction transistor `[Combined BEEE Bridge]`",
"""**Worked Example A.21 — diode load line (graphical solution).**

**Problem:** A silicon diode in series with 1 kΩ across a 5 V source. Find the operating (Q) point graphically from the load line and the diode curve point VD = 0.70 V.

**Solution:**

1. KVL constraint (the load line): `VD + I·1000 = 5`, i.e. `I = (5 − VD)/1000`.

2. Load-line intercepts: `VD = 0` gives `I = 5 mA` (y-intercept); `I = 0` gives `VD = 5 V` (x-intercept). Every operating point must lie on this line.

3. Intersect with the diode characteristic at the silicon knee `VD = 0.70 V`: `I = (5 − 0.70)/1000 = 4.3 mA`. Q-point: `(0.70 V, 4.3 mA)`.

**Engineering check:** KVL audit: `0.70 + 4.3 mA × 1 kΩ = 0.70 + 4.30 = 5.00 V`. ✓

""", 'A.21 diode load line', guard='Worked Example A.21 — diode load line (graphical solution).')
ins_before(p, "## A.5 Deep dives",
"""### A.4.3 MOSFET switch and CMOS inverter `[Combined BEEE Bridge]`

The enhancement MOSFET is a voltage-controlled switch: gate insulated from the channel, so steady gate current is (ideally) zero and drain current is set by gate voltage above threshold. As a switch it drops millivolts when on and blocks the supply when off, dissipating appreciable power only during transitions. Pair a P-channel device (source to +VDD) with an N-channel device (source to ground), gates tied as one input, drains tied as output: the CMOS inverter. Input high turns the N-device on and the P-device off, pulling output low; input low reverses both. Between transitions one device is always off, so static power is leakage-scale — the reason CMOS dominates digital integration. Truth table: Vin 0 → Vout 1; Vin 1 → Vout 0 (logic levels, not volts, in the digital abstraction).

""", 'A.4.3 MOSFET/CMOS', guard='MOSFET switch and CMOS inverter')

print(f'\nPHASE3 applied {len(applied)} inserts')
for a in applied: print(' -', a)
if len(applied) < 20:
    print('NOTE: fewer than 20 applied (expected only on idempotent rerun)')



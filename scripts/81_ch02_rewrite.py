#!/usr/bin/env python3
"""81: CH02 master-rewrite edits (anchors use current numbering)."""
import pathlib

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md")
t = P.read_text()

def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- 1. Rigorous superposition proof via Ax = b (replaces false claim) ---------
OLD_PROOF = "**Structural proof (superposition).** Linearity means two things: scaling (response to `k·x` is `k` times response to `x`) and adding (response to `x1 + x2` is the sum of responses). Every resistor, source and dependent source in a linear network obeys both, and KCL/KVL are linear equations, so the node-voltage vector of the full circuit is the sum of the node-voltage vectors with each independent source acting alone. Deactivating the other independent sources (shorting voltage sources, opening current sources) is exactly \"acting alone\" for those elements. Superposition is therefore not a trick: it is linearity read as a solving strategy."
NEW_PROOF = """**Structural proof (superposition).** Write every nodal equation of the circuit as one matrix equation `A·x = b`, where `x` collects the node voltages. Two facts do all the work. (1) The matrix `A` is built only from passive elements and dependent sources — resistors, and the coefficients that dependent sources contribute — because KCL at a node always has the form \"(conductances)·(voltages)\" for every branch that is not an independent source. (2) The right-hand side `b` is built only from the independent sources: each independent voltage source contributes its `V/R` terms, each independent current source its current. The sources enter `b` additively, so with several independent sources `b = b1 + b2 + ...`, one contribution per source. The solution is `x = A⁻¹·b = A⁻¹·(b1 + b2 + ...) = A⁻¹b1 + A⁻¹b2 + ...`. Each term `A⁻¹bk` is exactly the solution with only source `k` active and the others deactivated (a shorted voltage source contributes nothing to `b`; an opened current source likewise). That is the whole proof, and it explains the method's rules in plain words: *independent sources take turns acting alone because they are the only things in `b`; dependent sources stay in every sub-circuit forever because they live inside `A`, never in `b`.* Note the subtlety the matrix makes obvious: an independent voltage source `v = Vs` is not itself a linear element (its graph is a vertical line that does not pass through the origin) — superposition works anyway, because the source only shifts the right-hand side of a linear system."""
rep(OLD_PROOF, NEW_PROOF)

# --- 2. True Tellegen statement --------------------------------------------------
OLD_TEL = """**Tellegen's theorem.** In any circuit, sum over branches of `v_k i_k` = 0 with consistent reference directions.
It is power balance generalised to every branch.
Chapter 4 presents ordinary power balance directly from the phasor product, without invoking the theorem."""
NEW_TEL = """**Tellegen's theorem (the topological form).** Take any graph. Take *any* set of branch voltages `{v_k}` that satisfies KVL on that graph, and *any* set of branch currents `{i_k}` that satisfies KCL on the *same* graph. Then `Σ v_k·i_k = 0` — identically, whatever elements sit in the branches, and even if the voltages come from one circuit at time `t1` and the currents from a completely different circuit at time `t2`. Only the two laws, never the element laws, are used. **Corollary (power conservation):** set `t1 = t2` on the real circuit, so every `v_k·i_k` is a genuine branch absorbed power, and the theorem becomes ordinary instantaneous power balance: total absorbed power is zero at every instant. Three-line audit that catches sign errors faster than any other check: (1) list every branch absorbed power with passive signs; (2) sum them; (3) if the sum is not zero, a sign is wrong somewhere — find it before doing anything else. Section 2.10.2 audits the Section 2.1 circuit this way numerically."""
rep(OLD_TEL, NEW_TEL)

# --- 3. Move dependent-source Thevenin block into Section 2.6 --------------------
s = t.index("### 2.10.1 Thevenin with a dependent source")
e = t.index("### 2.10.2 Tellegen balance numerically")
block = t[s:e].rstrip() + "\n"
t = t[:s] + t[e:]
rep_dead = "The worked test-source example in Section 2.6 applies this directly."
assert block.count(rep_dead) == 1
block = block.replace(rep_dead, "The two worked examples immediately below apply this directly: first with an independent source present (cross-checked against direct nodal analysis), then with none at all, where `Voc/Isc` is `0/0` and only the test source survives.")
# append second test-source example (source-free port, negative Rth)
EXTRA = """
**Worked Example 2.13 — Thevenin resistance with no independent source at all.**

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

**Common trap:** deactivating the dependent source \"to find Rth\" gives `+10 Ω` — the resistance of a different, passive circuit that does not exist here."""
block = block.rstrip() + "\n" + EXTRA + "\n"
rep("No new law is needed.\n\n## 2.7 Delta-star transformation",
    "No new law is needed.\n\n" + block + "\n## 2.7 Delta-star transformation")

# --- 4. Two-port: promote, table of four sets, full terminated example ----------
s = t.index("### 2.10.10 Two-port networks")
e = t.index("## 2.11 Chapter summary")
block = t[s:e].rstrip() + "\n"
t = t[:s] + t[e:]
NEWTWO = """### 2.10.10 Two-port networks `[Advanced Extension]`

A two-port (quadripole) describes any network by its port voltages and currents without opening the box: `V1, I1` at the input pair, `V2, I2` at the output pair (both currents defined *entering* the top terminal of their port). Four parameter sets characterise it; choose by which pair of variables is easiest to impose in the lab:

| Set | Equations | Measure by | Does not exist when |
|---|---|---|---|
| Z (impedance) | `V1 = Z11·I1 + Z12·I2`, `V2 = Z21·I1 + Z22·I2` | open-circuit tests (`I2 = 0`, then `I1 = 0`) | the two port currents cannot be chosen independently (single series element: always `I1 = −I2`) |
| Y (admittance) | `I1 = Y11·V1 + Y12·V2`, `I2 = Y21·V1 + Y22·V2` | short-circuit tests | the two port voltages cannot be chosen independently (single shunt element forces `V1 = V2`) |
| h (hybrid) | `V1 = h11·I1 + h12·V2`, `I2 = h21·I1 + h22·V2` | input shorted, output open | one test is impractical (impedance too high/low) |
| ABCD (chain) | `V1 = A·V2 − B·I2`, `I1 = C·V2 − D·I2` | cascading sections | rarely; preferred for cascaded stages |

The existence column is the insight beginners miss: a single series resistor `R` between the ports has **no Z matrix** (you cannot impose `I1` and `I2` independently, since KCL forces `I2 = −I1`), but it has Y (`Y11 = Y22 = 1/R`, `Y12 = Y21 = −1/R`) and ABCD. A single shunt resistor has the mirror problem: **no Y matrix**, but Z and ABCD exist. Always ask which tests the network physically allows before choosing parameters. Reciprocity (linear bilateral elements) appears as `Z12 = Z21` and `Y12 = Y21` simultaneously whenever both sets exist.

**Worked Example 2.12 — Z and Y of a T-network, terminated.**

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
3. `det(Z) = 5×8 − 3×3 = 31`. `Y = Z⁻¹ = (1/31)·[[8, −3], [−3, 5]]`: `Y11 = 0.258 S`, `Y12 = Y21 = −0.0968 S`, `Y22 = 0.161 S`. Reciprocity in Y: `Y12 = Y21` ✓ (the same physical symmetry, inverted).
4. Terminated (`RL = 6 Ω`): `Zin = Z11 − Z12²/(Z22 + RL) = 5 − 9/14 = 4.36 Ω`. Input current `I1 = 24/4.357 = 5.51 A`.
5. Shunt-node voltage: `24 − 2×5.508 = 12.98 V`. Output loop current (5 Ω + 6 Ω): `12.98/11 = 1.18 A`, so `V2 = 1.180×6 = 7.08 V`. Loaded gain `V2/V1 = 7.08/24 = 0.295`, versus the open-circuit gain `Z21/Z11 = 3/5 = 0.6`: the load drags the gain down by more than half.

**Engineering check:** power in: `24 × 5.508 = 132.2 W`. Absorbed: `2×5.508² + 3×(12.98/3)² + 5×1.180² + 6×1.180² = 60.7 + 56.2 + 6.97 + 8.36 = 132.2 W` ✓.

**Common trap:** quoting `Z21/Z11 = 0.6` as \"the gain\" without naming the termination. A two-port gain is meaningless until the load is stated."""
rep("## 2.11 Chapter summary", NEWTWO + "\n## 2.11 Chapter summary")

P.write_text(t)
print("81 DONE")

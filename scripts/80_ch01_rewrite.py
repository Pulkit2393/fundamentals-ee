#!/usr/bin/env python3
"""80: CH01 master-rewrite edits (pre-renumber anchors use current numbering)."""
import pathlib

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md")
t = P.read_text()

def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

def ins_after(anchor, block, n=1):
    rep(anchor, anchor + "\n\n" + block, n)

# --- 1. Element definitions before the first worked example -------------------
ELEMENTS = """### 1.1.4 The circuit elements and their `v-i` pictures

Every circuit in this book is built from six ideal elements.
Picture each element by its `v-i` graph: voltage `v` vertical, current `i` horizontal, current arrow entering the `+` terminal (passive sign convention).

```
ideal resistor          ideal voltage source      ideal current source
v ^      /  slope = R   v ^   |  v = Vs at any i    v ^ ───────  i = Is at any v
  |     /                 |Vs |                      |
  |    /                  +---+--                 +---+--+
  +---------> i             |  (vertical line)       |      (horizontal line)
                          +-------> i             +-------> i
```

- **Resistor:** `v = iR`, a straight line through the origin. It absorbs power.
- **Ideal voltage source:** `v = Vs` no matter what current flows. The graph is a vertical line. It can absorb a negative power (deliver) when current leaves its `+` terminal.
- **Ideal current source:** `i = Is` no matter what voltage appears across it. The graph is a horizontal line.
- **Open circuit:** `i = 0` at any `v` (infinite resistance; the vertical axis itself).
- **Short circuit:** `v = 0` at any `i` (zero resistance; the horizontal axis itself).
- **Dependent source:** like an independent source, but its value is set by another voltage or current in the circuit, e.g. `v = mu x v_control`. Its graph is the same shape, but the line moves when the controlling quantity moves.

Read any `v-i` picture with one question: *what stays constant as the other quantity is free to change?* Constant voltage means a vertical source line; constant current means a horizontal source line. This one picture prevents most beginner sign errors, because the passive sign convention is already drawn into every graph."""
ins_after("One kilowatt-hour equals `1000 W × 3600 s = 3.6 × 10^6 J`.", ELEMENTS)

# --- 2. KVL/inductor paradox paragraph ----------------------------------------
PARADOX = """**Student question:** if an inductor's flux is changing, how can KVL still sum to zero round a loop containing it? **Answer:** the changing flux is confined inside the inductor's own core and winding — a small, local region that the lumped element replaces by its two terminals. Along the external wires, which enclose no changing flux, `E` is conservative and drops are path-independent. The inductor's terminal voltage `v_L = L·di/dt` is exactly the lumped bookkeeping entry that accounts for the confined flux change, so KVL round the external loop (source, wires, inductor terminals) balances. KVL fails only when changing flux threads the *external* wiring loop itself — for example a measuring loop wrapped round a transformer core. That is a measurement-loop error, not a circuit-law failure."""
ins_after("Chapter 3 relies on that fact when voltages change with time.", PARADOX)

# --- 3. Move nonlinear load-line block into main flow after Section 1.2 -------
s = t.index("### 1.6.5 When Ohm's law bends")
e = t.index("### 1.6.6 Three power forms, one answer")
block = t[s:e].rstrip() + "\n"
t = t[:s] + t[e:]
ADD = """

Two resistances must never be confused on a bent curve. **Static (chord) resistance** is `v/i` at the operating point: the slope of the straight chord from the origin to the point. **Dynamic (incremental) resistance** is `dv/di` at that same point: the slope of the tangent there. Linear circuit theory is nothing more than zooming into a sufficiently small neighbourhood of an operating point `Q` and replacing the curve by its tangent. The chord answers \"what resistance would draw this current at this voltage?\"; the tangent answers \"how will voltage respond to a small extra current?\". Both are legitimate — for different questions."""
block = block.replace("Plot first. Theorise second.", "Plot first. Theorise second." + ADD)
ins_after("## 1.3 Series and parallel combinations", "", 1)  # anchor presence check
t = t.replace("## 1.3 Series and parallel combinations", block + "\n## 1.3 Series and parallel combinations", 1)

# --- 4. Full two-node example after Example 1.20 -------------------------------
TWONODE = """**Worked Example 1.23 — two essential nodes, solved by elimination.**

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

**Engineering check:** KCL at A: `2.68 = 1.22 + 1.46` ✓. KCL at B: `1.46` in from A, `1.46` out to ground ✓. Power: source delivers `20 × 2.68 = 53.7 W`; the four resistors absorb `2×2.68² + 12×1.22² + 4×1.46² + 6×1.46² = 14.4 + 17.9 + 8.56 + 12.8 = 53.7 W` ✓ balanced.

**Common trap:** the 20 V does not appear across the 12 Ω resistor. Only `VA = 14.6 V` does — the 2 Ω feed resistor takes the remaining `5.37 V`."""
ins_after("**Engineering check:** A negative branch current is information, not an error: the current source is strong enough to reverse-feed the voltage source. ✓", TWONODE)

# --- 5. P1.21 guideline note ----------------------------------------------------
rep("state loop resistance, drop percent and heating for the choice. `[C]`",
    "state loop resistance, drop percent and heating for the choice. (Design practice: lighting feeders are usually held to about 3% drop and power feeders to about 5%; this problem imposes the tighter 1%.) `[C]`")

# --- 6. Cut two trivial drills (P1.8 energy billing, P1.9 loop subtraction) -----
for pid in ("1.8", "1.9"):
    lines = t.splitlines(keepends=True)
    idx = [i for i, l in enumerate(lines) if l.startswith(f"- **P{pid}**")]
    assert len(idx) == 1, pid
    del lines[idx[0]]
    t = "".join(lines)

# --- 7. Fix stale forward reference in Example 1.1 ------------------------------
rep("1. By Ohm's law (next section), current is `12/4 = 3 A`.",
    "1. By Ohm's law `v = iR` (Section 1.1.4 picture, slope `R = 4 Ω`): current is `12/4 = 3 A`.")

P.write_text(t)
print("80 DONE")

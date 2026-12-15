#!/usr/bin/env python3
"""85: CH06 master-rewrite edits (anchors use current numbering)."""
import pathlib

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md")
t = P.read_text()

def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- 1. Constant instantaneous power proof in Section 6.3 ------------------------
PROOF = """**Proof that instantaneous total power is constant (balanced load).** Let each phase voltage and current share the same power-factor angle `φ` (current lagging its own phase voltage). One phase's instantaneous power pulsates:

```
p_R(t) = Vph·Iph·[cos φ + cos(2ωt − φ)]
p_Y(t) = Vph·Iph·[cos φ + cos(2ωt − φ − 240°)]
p_B(t) = Vph·Iph·[cos φ + cos(2ωt − φ + 240°)]
```

The three pulsating terms are the same cosine sampled at 120° intervals in its `2ωt` argument. They cancel identically because `cos(α − 120°) + cos(α + 120°) = −cos α` for every `α` (expand with the cosine addition law, or note that three unit vectors at 120° sum to zero). Hence at every instant

```
p_3φ(t) = p_R + p_Y + p_B = 3·Vph·Iph·cos φ = constant
```

Plain picture: while each phase throbs between delivering and absorbing twice per cycle, the three phases take turns handing energy to the shaft — total torque never pulses. That is the deepest reason three-phase won the grid (Section 6.0), and it is also why a single-phase motor needs a starting trick while a three-phase motor self-starts.

"""
rep("## 6.3 Balanced three-phase power\n\nTotal power is three times per-phase power:",
    "## 6.3 Balanced three-phase power\n\n" + PROOF + "Total power is three times per-phase power:")

# --- 2. Blondel general proof before the balanced specialisation -----------------
BLONDEL = """**General proof first (Blondel's theorem, any 3-wire load).** The two-wattmeter result is far more general than the balanced formulas below. Take *any* three-wire load — balanced or unbalanced, linear or nonlinear — with no neutral conductor. KCL at the load star point forces `i_Y = −(i_R + i_B)` at every instant. Instantaneous power absorbed is

```
p(t) = v_R·i_R + v_Y·i_Y + v_B·i_B
     = v_R·i_R − v_Y·(i_R + i_B) + v_B·i_B
     = (v_R − v_Y)·i_R + (v_B − v_Y)·i_B
     = v_RY·i_R + v_BY·i_B
```

Exactly two wattmeters — current coil in R with pressure coil across R–Y, current coil in B with pressure coil across B–Y — measure those two products, and cycle-averaging preserves the sum. Therefore `W1 + W2 = P_total` **unconditionally for any 3-wire load**. Contrast the domains, because they differ:

- `W1 + W2 = P_total` — valid for any 3-wire load (balanced or unbalanced, sinusoidal or distorted).
- `tan φ = √3·(W2 − W1)/(W1 + W2)` — valid **only** for balanced sinusoidal loads, with the meter roles of Section 6.4 and R–Y–B sequence, because the derivation below assumes one `φ` shared by all phases.

Believing the second formula on an unbalanced load is a classic examination and commissioning error.

"""
rep("### Core Derivation — two-wattmeter proof for a balanced load",
    BLONDEL + "### Core Derivation — two-wattmeter proof for a balanced load")

# --- 3. Promote per-unit and Fortescue into main flow ----------------------------
for start, end, title in [
    ("### 6.7.13 Per-unit quantities", "### 6.7.14 Delta-star conversion caution", "## Per-unit quantities"),
    ("### 6.7.17 Sequence components (Fortescue)", "## 6.8 Chapter summary", "## Sequence components (Fortescue)"),
]:
    s = t.index(start); e = t.index(end)
    block = t[s:e].rstrip() + "\n"
    t = t[:s] + t[e:]
    block = block.replace(start, title, 1)
    rep("## 6.8 Chapter summary", block + "\n## 6.8 Chapter summary")

# --- 4. Problem cuts + two new problems -------------------------------------------
lines = t.splitlines(keepends=True)
for pid in ("6.4", "6.10"):
    idx = [i for i, l in enumerate(lines) if l.startswith(f"- **P{pid}**")]
    assert len(idx) == 1, pid
    del lines[idx[0]]
t = "".join(lines)
NEWPROBS = """- **P6.22** Per-unit fault level: a 5 MVA transformer (132/11 kV) has 10% impedance on its own base. On a 100 MVA base (11 kV), find the per-unit impedance, the three-phase fault MVA at the 11 kV bus, and the fault current in amperes. `[C]`
- **P6.23** Symmetrical components: a sagged set reads `Van = 230∠0°`, `Vbn = 230∠−120°`, `Vcn = 170∠120°` V. Find `V0`, `V1`, `V2` with `a = e^(j120°)`, and state which sequence a phase-to-earth fault primarily excites. `[C]`"""
rep("- **P6.21**", NEWPROBS.splitlines()[0] + "\n" + NEWPROBS.splitlines()[1] + "\n- **P6.21**")

P.write_text(t)
print("85 DONE")

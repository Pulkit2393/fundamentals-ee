#!/usr/bin/env python3
"""105: repair misplaced AppA schematics (A.2/A.3, A.9/A.10, A.14/A.15/A.16); add 7.7 + 10.6 fences."""
import pathlib, re

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
P = D / "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md"
t = P.read_text()

def remove_block(fence_head):
    global t
    s = t.index("```\n" + fence_head)
    e = t.index("\n\n", t.index("```", s + 3))
    # block = fence + plan line(s) until blank blank
    end = t.index("\n\n\n", s)
    t = t[:s] + t[end + 2:]

def ins_after(anchor, block, n=1):
    global t
    assert t.count(anchor) == n, anchor[:60]
    t = t.replace(anchor, anchor + "\n\n" + block, n)

# remove 4 misplaced blocks (fence + Plan)
remove_block("diode biased ID=1.00mA; AC 100mV via 475Ω")
remove_block("MOSFET: Vth=2V, k=2mA/V², VDD=10V, RD=2kΩ")
remove_block("bridge rectifier, no filter: 110V rms − 1.4V diode drop")
remove_block("summing amp: RF=10kΩ; V1=1V via 10kΩ, V2=2V via 20kΩ to virtual earth")

# A.2 diode-ss: insert after heading line (inline problem format)
m = re.search(r"(?m)^\*\*Worked Example A\.2 — diode small-signal resistance does real work\.\*\*.*$", t)
assert m
ins_after(m.group(0),
"""```
diode biased ID=1.00mA; AC 100mV via 475Ω
small-signal: rd=VT/ID=25Ω in AC divider (DC bias separate)
```

Plan: tangent resistance at the bias point prices the AC increment.""")
# A.3 LED own schematic
ins_after("**Problem:** 5 V supply, LED drop 2.0 V, target current 20 mA. Find the series resistor value and check its dissipation rating.",
"""```
5V --- R --- LED (2.0V drop) --- return
R drops (5 − 2.0) V at 20 mA; check P = I²R rating with margin
```

Plan: resistor absorbs the leftover voltage at target current.""")
# A.9 MOSFET after heading line
m = re.search(r"(?m)^\*\*Worked Example A\.9 — enhancement MOSFET as switch and as amplifier\.\*\*.*$", t)
assert m
ins_after(m.group(0),
"""```
MOSFET: Vth=2V, k=2mA/V², VDD=10V, RD=2kΩ
(a) VGS=10V switch: rDS(on)=1/[k(VGS−Vth)] triode
(b) VGS=3V: saturation ID=(k/2)(VGS−Vth)², gm, Av=−gmRD
```

Plan: (a) on-resistance; (b) assume saturation then verify inequality.""")
# A.10 divider own
ins_after("**Problem:** 12 V, divider 47k/10k, `RE = 1 kΩ`, β = 100, VBE = 0.7 V. Loaded VB, IB, IC.",
"""```
12V --- 47k ---+--- base B
               | 10k      (Thevenin: VB,th, Rth at base)
  gnd ---------+   E via RE=1k to gnd; C via RC
```

Plan: Thevenin the divider, then base loop with VBE drop.""")
# A.14 base Rin own
ins_after("**Problem:** β = 100, `re' = 25 Ω`, RC = 2.2 kΩ, divider 47k/10k, source 10 kΩ, RE = 470 Ω. Rin(base) and gain bypassed vs unbypassed; stage Rin and delivered fractions.",
"""```
base <- Rin(base) = (β+1)(re' + RE)   re'=25Ω, RE=470Ω or bypassed (0Ω)
stage input = divider (47k∥10k) ∥ Rin(base); source 10k sees the fraction
```

Plan: emitter resistance reflected ×(β+1); compare stage input fractions.""")
# A.15 ripple quality own
ins_after("**Problem:** Bridge (no filter) on 110 V rms, 1.4 V total diode drop. Vdc and ripple factor (conduction-angle integral).",
"""```
bridge rectifier, no filter: 110V rms − 1.4V diode drop
Vdc=(2Vm/π)−drop correction; ripple factor from conduction-angle integral
```

Plan: average of rectified sine with drop-corrected peak.""")
# A.16 summer own
ins_after("**Problem:** Summer: `RF = 10 kΩ`; V1 = 1 V via 10 kΩ, V2 = 2 V via 20 kΩ. Output voltage.",
"""```
summing amp: RF=10kΩ; V1=1V via 10kΩ, V2=2V via 20kΩ to virtual earth
Vout = −RF(V1/R1 + V2/R2)
```

Plan: currents sum at the virtual-earth node into Rf.""")
P.write_text(t)

# CH07 7.7 fence after Problem
P7 = D / "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md"; t7 = P7.read_text()
a7 = "**Problem:** A plunger solenoid has position-dependent inductance `L(x) = 0.05 + 2x H` (x in metres, 0 ≤ x ≤ 0.05). The coil current is held at 3 A. Find the pull force and the co-energy stored at x = 20 mm."
assert t7.count(a7) == 1
t7 = t7.replace(a7, a7 + """

```
plunger -> coil L(x) = 0.05 + 2x H, current held i = 3 A
F = ∂W'm/∂x|i = ½·i²·dL/dx (constant in this linear-gradient model)
```
""")
P7.write_text(t7)

# CH10 10.6 fence after Problem line
P10 = D / "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md"; t10 = P10.read_text()
anchor = "**Worked Example 10.6 — single-phase motor at running slip and at standstill.**"
assert t10.count(anchor) == 1
m = re.search(r"(?m)^\*\*Worked Example 10\.6 — single-phase motor at running slip and at standstill\.\*\*.*$", t10)
ins10 = m.group(0) + """

```
R1+jX1 in series with Zf = jXm/2 ∥ (R2'/(2s)+jX2'/2) and Zb = jXm/2 ∥ (R2'/(2(2−s))+jX2'/2)
Tnet = (Pgf − Pgb)/ωs; at s = 1 branches identical -> Tnet = 0
```
"""
t10 = t10[:m.start()] + ins10 + t10[m.end():]
P10.write_text(t10)
print("105 DONE")

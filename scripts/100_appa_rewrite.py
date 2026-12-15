#!/usr/bin/env python3
"""100: AppA Pass-2 edits — hybrid-pi/T ASCII, diode rd example, MOSFET worked example, PA.7 headroom, 2 new problems."""
import pathlib

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md")
t = P.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- verify MOSFET numbers --------------------------------------------------------------------------------
k, Vth, VDD, RD = 2e-3, 2.0, 10.0, 2000.0
rds = 1/(k*(10-Vth)); ID_on = VDD/(RD+rds); VDS_on = ID_on*rds
ID_sat = k/2*(3-Vth)**2; VDS_sat = VDD-ID_sat*RD; gm = k*(3-Vth); Av = -gm*RD
print(f"rDSon={rds:.1f} ID={ID_on*1000:.3f}mA VDS={VDS_on:.3f}V IDsat={ID_sat*1000:.2f}mA VDS={VDS_sat:.2f}V gm={gm*1000:.1f}mS Av={Av:.1f}")
assert abs(rds-62.5)<1e-9 and VDS_sat>=3-Vth and abs(Av+4.0)<1e-9

# --- 1. hybrid-pi + T-model ASCII in A.2.2 -------------------------------------------------------------------
MODELS = """
**The two small-signal models (drawn, so the formulas stop being memorised).** Both linearise the same junction at the bias point; they differ only in which current is the independent variable.

```
HYBRID-pi model (input: v_be)                T-model (input: i_e)
      i_b                                     i_e
  B o---+---+--+ C                            B o---+---v_be---+---+
        |   |  |                              |   re' = VT/IE  |
       r_pi gm*v_be  ro                       +---+---+        |
        |   v          (dependent current    ie flows through re'
  E o---+---+--+ E     gm*v_be, C to E;       E o---+---+--------+
        r_pi = beta/gm                        alpha*ie dependent source C->E
        ro = VA/IC (Early, often neglected)
```

- **Hybrid-π:** base current develops `v_be` across `r_π = β/g_m`; collector responds with dependent source `g_m·v_be`. Voltage gain (emitter bypassed): `A_v = −g_m·R_C` — read straight off the diagram (v_be × g_m = i_c, × R_C). Output resistance `r_o = V_A/I_C` models Early effect; neglect unless `R_C` rivals it.
- **T-model:** emitter current flows through `r_e' = V_T/I_E`; collector current is `α·i_e`. Same gain: `A_v = −α·R_C/r_e'` (and `g_m = α/r_e'` — no extra α anywhere). Input resistance at the base: `R_in(base) = (β+1)·(r_e' + R_E)` with extrinsic `R_E` unbypassed — the emitter resistance reflected to the base by the current ratio `(β+1)`. Worked Example A.17 prices exactly this reflection.
"""
rep("As switch, the transistor drives between cutoff (off) and saturation (on).",
    MODELS + "\nAs switch, the transistor drives between cutoff (off) and saturation (on).")

# --- 2. citation form fix (full Worked Example forms so renumbering remaps them) --------------------------------
rep("— Examples A.7 and A.17 price the α correction on the r_e' form)",
    "— Worked Example A.7 and Worked Example A.17 price the α correction on the r_e' form)")

# --- 3. diode small-signal worked example after A.1.1 -------------------------------------------------------------
DIODE = """
**Worked Example A.22 — diode small-signal resistance does real work.** A diode is biased at `I_D = 1.00 mA` (DC). A small AC source `100 mV rms` drives it through `475 Ω`. Find the small-signal (incremental) resistance and the AC voltage appearing across the diode.

**Plan:** DC bias sets the operating point; the AC signal is small enough that the exponential only needs its tangent — superposition of DC bias point + linear AC model.

**Solution:**

1. `r_d = V_T/I_D = 25 mV/1.00 mA = 25.0 Ω`.
2. AC divider: `v_d = 100 mV × r_d/(475 + r_d) = 100 × 25/500 = 5.00 mV rms`.

**Engineering check:** reversing roles — the same 25 Ω with a 475 Ω load would pass almost all AC voltage to the load. The diode here is a *bias-set* attenuator: change `I_D` and `r_d` (hence attenuation) changes inversely. **Common trap:** using `r_d` for DC voltage drop (`V_D ≈ 0.7 V` is the DC exponential, not `I_D·r_d = 25 mV`). Small-signal resistance prices increments only.
"""
rep("\n### A.1.2 LED and seven-segment display", DIODE + "\n### A.1.2 LED and seven-segment display")

# --- 4. MOSFET worked example after A.4.3 equations ---------------------------------------------------------------------
MOS = """
**Worked Example A.23 — enhancement MOSFET as switch and as amplifier.** `V_th = 2.00 V`, `k = 2.00 mA/V²` (λ ≈ 0), `V_DD = 10.0 V`, `R_D = 2.00 kΩ`. (a) Switch ON: `V_GS = 10.0 V` — find `r_DS(on)` and `V_DS`. (b) Amplifier bias: `V_GS = 3.00 V` — verify the region, then find `I_D`, `V_DS`, `g_m` and gain.

**Plan:** (a) deep triode → on-resistance formula. (b) assume saturation, compute, then *verify* the saturation inequality.

**Solution:**

(a) `r_DS(on) ≈ 1/[k(V_GS − V_th)] = 1/[2.00 mA/V² × 8.00 V] = 62.5 Ω`. Current `I_D ≈ V_DD/(R_D + r_DS(on)) = 10.0/2062 = 4.85 mA`; `V_DS = I_D × 62.5 = 0.303 V` — millivolts-scale drop, as a switch should (check triode: `0.303 < V_GS − V_th = 8` ✓).

(b) Saturation guess: `I_D = (k/2)(V_GS − V_th)² = 1.00 mA/V² × (1.00 V)² = 1.00 mA`. Then `V_DS = 10.0 − 1.00 mA × 2.00 kΩ = 8.00 V ≥ V_GS − V_th = 1.00 V` ✓ saturation confirmed. `g_m = k(V_GS − V_th)(1 + λV_DS) ≈ 2.00 mA/V`; gain `A_v = −g_m·R_D = −4.00`.

**Engineering check:** (a) dissipation while ON: `V_DS·I_D ≈ 1.47 mW` vs (b) bias dissipation `V_DS·I_D = 8.00 mW` — switches burn least when fully on or fully off. **Common trap:** computing (b) gain without verifying saturation first; if `V_DS` came out below `V_GS − V_th`, the formula `A_v = −g_m R_D` would be fiction (triode gain is far lower).
"""
rep("\n## A.5 Deep dives", MOS + "\n## A.5 Deep dives")

# --- 5. PA.7 headroom stem -----------------------------------------------------------------------------------------------
rep("- **PA.7** Inverting op-amp: `R_f = 47 kΩ`, `R_in = 4.7 kΩ`, input 1.2 V. Find output. `[B]`",
    "- **PA.7** Inverting op-amp on ±12 V rails: `R_f = 47 kΩ`, `R_in = 4.7 kΩ`, input 1.2 V. (a) Find the ideal output. (b) Can a standard non-rail-to-rail op-amp on ±12 V rails actually deliver it? State the required headroom and the approximately saturated output. `[B]`")

# --- 6. two new problems appended after PA.18 ------------------------------------------------------------------------------
i = t.index("- **PA.18**")
e = t.index("\n", i)
newprobs = ("\n- **PA.19** MOSFET region check: `V_th = 1.50 V`, `k = 1.00 mA/V²` (λ ≈ 0), `V_DD = 12.0 V`, `R_D = 3.00 kΩ`, `V_GS = 4.00 V`. Find `I_D`, `V_DS`, state the operating region with the inequality checked, and give `g_m` and small-signal gain. `[C]`"
            "\n- **PA.20** Diode small-signal check: a diode biased at `I_D = 2.00 mA` carries a `200 mV` rms AC signal through `487.5 Ω` series resistance. Find `r_d` and the AC voltage across the diode. `[C]`")
t = t[:e] + newprobs + t[e:]
P.write_text(t)
print("100 DONE")

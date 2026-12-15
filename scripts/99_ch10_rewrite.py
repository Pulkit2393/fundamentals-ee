#!/usr/bin/env python3
"""99: CH10 Pass-2 edits — unified torque derivation, slip ladder, single-phase example+schematic, P10.21 rebuild."""
import pathlib, math, cmath

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md")
t = P.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- P10.21 consistent parameters (verify) ---------------------------------------------------
Vbr, Ibr, Pbr, R1v, Xm = 100.0, 50.0, 2000.0, 0.4, 30.0
Req = Pbr / Ibr**2; Xeq = math.sqrt((Vbr/Ibr)**2 - Req**2)
R2p = Req - R1v; X1v = X2p = Xeq / 2
Vph = 400 / math.sqrt(3); ws = 2 * math.pi * 50 / 2
Vth = Vph * (1j * Xm) / (R1v + 1j * (X1v + Xm))
Zth = 1j * Xm * (R1v + 1j * X1v) / (R1v + 1j * (X1v + Xm))
den = math.sqrt(Zth.real**2 + (Zth.imag + X2p)**2)
sm = R2p / den
Tmax = 3 * abs(Vth)**2 / (2 * ws * (Zth.real + den))
print(f"Req={Req:.3f} Xeq={Xeq:.3f} R2'={R2p:.3f} X1=X2'={X1v:.3f} |Vth|={abs(Vth):.1f} Zth={Zth.real:.3f}+j{Zth.imag:.3f} sm={sm:.4f} Tmax={Tmax:.1f}")
assert abs(Req - 0.8) < 1e-9 and abs(Xeq - 1.8326) < 1e-3 and abs(R2p - 0.4) < 1e-9

# --- single-phase example numbers --------------------------------------------------------------
def sp_motor(s):
    Zf = 1/(1/(30j) + 1/(2/s + 3j)); Zb = 1/(1/(30j) + 1/(2/(2-s) + 3j))
    Zin = 4 + 6j + Zf + Zb; I1 = 230 / Zin
    Pgf = abs(I1)**2 * Zf.real; Pgb = abs(I1)**2 * Zb.real
    return Zf, Zb, I1, Pgf, Pgb, (Pgf - Pgb) / (2 * math.pi * 25)
Zf, Zb, I1, Pgf, Pgb, Tn = sp_motor(0.05)
print(f"Zf={Zf:.2f} Zb={Zb:.2f} I1={I1:.3f} |I1|={abs(I1):.3f} Pgf={Pgf:.0f} Pgb={Pgb:.1f} Tnet={Tn:.3f}")
Zf1, Zb1, I11, Pgf1, Pgb1, Tn1 = sp_motor(1.0)
assert abs(Tn1) < 1e-9
assert abs(abs(I1) - abs(230/(4+6j+Zf+Zb))) < 1e-9

# --- 1. Steinmetz derivation: add Tmax + R2'-independence; delete redundant Core Derivation ---
rep("Setting `dT/ds = 0` yields the exact breakdown slip `sm = R2'/√(Rth² + (Xth + X2')²)`. Letting stator impedance vanish (`Rth, Xth → 0`, the rotor-only textbook limit) collapses this to `sm = R2'/X2'` — a limit, not the general result.",
    """Setting `dT/ds = 0` yields the exact breakdown slip `sm = R2'/√(Rth² + (Xth + X2')²)`, and substituting back gives exact breakdown torque

`T_max = 3·|Vth|² / (2·ωs·[Rth + √(Rth² + (Xth + X2')²)])`.

Two facts follow immediately. (1) **`T_max` is independent of `R2'`** — rotor resistance appears in `T(s)` only through the combination that the differentiation eliminates; changing `R2'` (deep bars, wound-rotor rheostat) moves *where* the peak sits, never its height. (2) Letting stator impedance vanish (`Rth, Xth → 0`, the rotor-only textbook limit) collapses `sm` to `R2'/X2'` — a limit, not the general result. The older rotor-only derivation of the same limit is folded into this one paragraph; there is a single torque derivation in this chapter.""")
s = t.index("### Core Derivation — induction motor torque and maximum-torque slip")
e = t.index("**Worked Example 10.15 — no-load and blocked-rotor parameter extraction.**")
t = t[:s] + t[e:]

# --- 2. Slip ladder table after Ex10.3 (replaces 10.8.17 stub) ---------------------------------
LADDER = """
**Slip ladder at fixed gap power (one table replaces the per-slip drills).** At fixed `Pg = 10 kW`, `ns = 1500 rpm` (`ωs = 157.08 rad/s`): rotor copper loss `s·Pg`, mechanical power `(1−s)·Pg`, torque `T = Pg/ωs = 63.7 N·m` — constant, because torque divides gap power by *synchronous* speed at every slip:

| slip `s` | `P_cu,r = s·Pg` (W) | `P_m = (1−s)Pg` (W) | rotor efficiency `1−s` | `T = Pg/ωs` (N·m) |
|---|---|---|---|---|
| 0.02 | 200 | 9800 | 0.98 | 63.7 |
| 0.04 | 400 | 9600 | 0.96 | 63.7 |
| 0.08 | 800 | 9200 | 0.92 | 63.7 |
| 0.20 | 2000 | 8000 | 0.80 | 63.7 |
| 1.00 | 10000 | 0 | 0.00 | 63.7 |

At standstill every watt of gap power heats the rotor (`P_m = 0`) yet torque is full — starting-duty heating in one row. Past breakdown (`s > sm`) the same table at fixed `Pg` is hypothetical (the machine cannot deliver that `Pg` there); the ladder's job is the running region and the `s = 1` heating extreme.
"""
rep("**Derivation (Steinmetz circuit, torque, breakdown slip).**", LADDER + "\n**Derivation (Steinmetz circuit, torque, breakdown slip).**")
s = t.index("### 10.8.17 Slip ladder at fixed gap power")
e = t.index("### 10.8.18 Breakaway and pull-up torque")
t = t[:s] + t[e:]

# --- 3. Single-phase double-revolving example in 10.6 -------------------------------------------
SP = """
**Double-revolving-field equivalent circuit.** A pulsating MMF of amplitude `F` equals two rotating MMFs of amplitude `F/2` travelling in opposite directions. Referred to the stator, each half-field sees the rotor at its own slip (`s` forward, `2−s` backward), giving two series branches between the stator impedance and the return; the magnetising reactance `Xm` splits in half because each rotating field carries half the pulsating mmf:

```
        R1 + jX1          Zf (forward, slip s)        Zb (backward, slip 2-s)
  o---^^^^---+---+-----------------+-----------------+
             |  jXm/2 ∥ (R2'/(2s) + jX2'/2)   jXm/2 ∥ (R2'/(2(2-s)) + jX2'/2)
  o----------+---+-----------------+-----------------+
  Stator current I1 flows through R1+jX1 into (Zf + Zb) in series.
  Pgf = |I1|²·Re(Zf)   Pgb = |I1|²·Re(Zb)   Tnet = (Pgf − Pgb)/ωs
```

**Worked Example 10.16 — single-phase motor at running slip and at standstill.** `V = 230 V`, `R1 = 4 Ω`, `X1 = 6 Ω`, `Xm = 60 Ω` (halves of 30 Ω), `X2' = 6 Ω` (halves of 3 Ω), `R2' = 4 Ω` (halves of 2 Ω), 4-pole 50 Hz (`ωs = 157.08 rad/s`). Find `Zf`, `Zb`, `I1`, `Pgf`, `Pgb`, `Tnet` at `s = 0.05`, and the net torque at `s = 1`.

**Plan:** Each half-field branch is `jXm/2` in parallel with its slip-scaled rotor branch; the two branches and stator impedance are in series. At standstill symmetry must give zero net torque — use it as the check.

**Solution (s = 0.05):**

1. Forward: `R2'/(2s) = 2/0.05 = 40 Ω`; `Zf = j30 ∥ (40 + j3) = {Zf.real:.1f} + j{Zf.imag:.1f} Ω`.
2. Backward: `R2'/(2(2−s)) = 2/1.95 = 1.03 Ω`; `Zb = j30 ∥ (1.03 + j3) = {Zb.real:.2f} + j{Zb.imag:.1f} Ω`.
3. `Zin = 4 + j6 + Zf + Zb`; `I1 = 230/Zin = {abs(I1):.2f} A` (magnitude).
4. `Pgf = |I1|²·Re(Zf) = {Pgf/1000:.2f} kW`; `Pgb = |I1|²·Re(Zb) = {Pgb:.0f} W`. Net torque `Tnet = (Pgf − Pgb)/ωs = {Tn:.2f} N·m`.

**Standstill check (s = 1):** forward and backward branches are identical (`R2'/2 = 2 Ω` each), so `Pgf = Pgb` exactly and `Tnet = 0` — a single-winding single-phase motor cannot start itself, however large the current. **Common trap:** quoting `Pgf` as shaft power. Shaft (developed) power is `Pgf − Pgb` minus rotational losses; the backward field always subtracts, which is why single-phase motors run hotter and weaker than their three-phase cousins at the same frame size.
"""
rep("\n## 10.7 Speed control awareness", SP + "\n## 10.7 Speed control awareness")

# --- 4. P10.21 consistent rebuild ------------------------------------------------------------------
import re
m = re.search(r"(?m)^- \*\*P10\.21\*\*.*$", t)
assert m
new21 = (f"- **P10.21** Blocked-rotor test (per phase): `V_br = 100 V`, `I_br = 50 A`, `P_br = 2.00 kW` per phase at standstill. "
         f"Stator resistance `R1 = 0.4 Ω`, magnetising reactance `Xm = 30 Ω`; assume `X1 = X2'` (half each of total leakage). "
         f"Supply 400 V star, 50 Hz, 4-pole. Find `R2'`, `X1`, `X2'`, the exact Thevenin equivalent (`Vth`, `Rth`, `Xth`) at the rotor branch, "
         f"exact breakdown slip `s_m = R2'/√(Rth² + (Xth + X2')²)` and exact breakdown torque `T_max = 3|Vth|²/(2ω_s[Rth + √(Rth² + (Xth + X2')²)])`. `[C]`")
t = t[:m.start()] + new21 + t[m.end():]

P.write_text(t)
print("99 DONE", f"Vth={abs(Vth):.1f} Zth={Zth.real:.3f}+j{Zth.imag:.3f} sm={sm:.3f} Tmax={Tmax:.0f}")

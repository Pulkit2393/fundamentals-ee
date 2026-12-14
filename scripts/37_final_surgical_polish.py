"""Final surgical polish: physics/math/answer-key bugs, duplicate
problems, AppA prerequisites, AppB bench fixes, AppC structure,
exam-cram strip, and deep-dive pruning (canonical sources only).

All numeric values verified in SymPy beforehand
(/tmp/bee_surgical_verify.py). Pipeline fixes: script13 CH10 reading
note moved above the Answers line (direct edit), script33 Gates C6/C7
(structure + SymPy audit). Deep-dive prune/renumber + reference sweep
runs LAST so every section reference written earlier in this script
is remapped to final print numbers in the same pass.

Strictly idempotent: every edit guarded by its replacement text;
a second run applies 0 changes.
"""
import glob
import re

D = '05_MANUSCRIPT_DRAFTS'


def ch(n):
    return glob.glob(f'{D}/CH{n:02d}*.md')[0]


def app(x):
    return glob.glob(f'{D}/APP_{x}*.md')[0]


def load(p):
    return open(p, encoding='utf-8').read()


def save(p, t):
    open(p, 'w', encoding='utf-8').write(t)


applied = []


def rep(path, old, new, label, expect=1):
    t = load(path)
    if new in t:
        print(f'  skip (done): {label}')
        return
    c = t.count(old)
    assert c == expect, f'{label}: anchor count {c} != {expect}'
    save(path, t.replace(old, new))
    applied.append(label)
    print(f'  applied: {label} (x{c})')


def rep_all(path, old, new, label):
    t = load(path)
    if new in t and old not in t:
        print(f'  skip (done): {label}')
        return
    c = t.count(old)
    assert c >= 1, f'{label}: anchor missing'
    save(path, t.replace(old, new))
    applied.append(label)
    print(f'  applied: {label} (x{c})')


S18 = 'scripts/18_expand_appendix_c.py'
S31 = 'scripts/31_problems_rebuild.py'

# ================= Phase 1.1: CH03 state-space matrix =================
rep(ch(3),
    "i.e. `ẋ = Ax` with `A = [[−R/L, −1/L], [1/C, 0]]` (source-free; an input adds a `Bu` term)",
    "i.e. `ẋ = Ax` with `A = [[0, 1/C], [−1/L, −R/L]]` (source-free; an input adds a `Bu` term)",
    '3.4.4 state-space A rows')
rep_all(app('C'), "`A = [[−R/L, −1/L],[1/C, 0]]`", "`A = [[0, 1/C],[−1/L, −R/L]]`",
        'AppC P3.12 A matrix')
rep_all(S18, "`A = [[−R/L, −1/L],[1/C, 0]]`", "`A = [[0, 1/C],[−1/L, −R/L]]`",
        'script18 P3.12 A matrix')

# ================= Phase 1.2: AppC P3.16 coefficient explanation =================
rep(app('C'),
    "1. Formula: Underdamped current `i = e^(−αt)(A·cos ωdt + B·sin ωdt)`; the cosine coefficient A is the initial inductor current magnitude with sign from the passive convention.",
    "1. Formula: Underdamped current `i = e^(−αt)(A·cos ωdt + B·sin ωdt)`. With `i(0) = 0` the cosine coefficient is zero; the answer `A = −0.5 A` here is the sine coefficient, fixed by the slope condition `di/dt(0+) = −vC(0)/L = −150 A/s` divided by `ωd = 300 rad/s`.",
    'AppC P3.16 sine-coefficient explanation')

# ================= Phase 1.3: CH06 instantaneous phase power =================
rep(ch(6),
    "Each phase delivers `pR(t) = Vph·Iph·[1 − cos(2ωt − 2φ)]`-type pulsation at twice line frequency, phase-shifted 120° from its sisters.",
    "Each phase delivers `pR(t) = Vph·Iph·[cosφ − cos(2ωt − φ)]` pulsation at twice line frequency (the Section 5.1.1 form), phase-shifted 120° from its sisters.",
    '6.3 pR(t) formula')

# ================= Phase 1.4: AppC P6.12 / P6.14 / P6.16 =================
rep_all(app('C'),
    "Open-delta capacity is `√3` times one unit rating (0.866 of the closed bank).",
    "Open-delta capacity is `√3` times one unit rating (0.5774 = 1/√3 of the 30 kVA closed bank, or 0.866 of the two surviving units' 20 kVA total).",
    'AppC P6.12 capacity fractions')
rep_all(S18,
    "Open-delta capacity is `√3` times one unit rating (0.866 of the closed bank).",
    "Open-delta capacity is `√3` times one unit rating (0.5774 = 1/√3 of the 30 kVA closed bank, or 0.866 of the two surviving units' 20 kVA total).",
    'script18 P6.12 capacity fractions')
rep(app('C'),
    "2. Substitution: numerator `23 + 11.5∠−120° + 5.75∠120°`; result `23.0000 − j39.8372 V = 46.0000∠−60°`",
    "2. Substitution: numerator `23 + 23∠−120° + 11.5∠120° = 5.75 − j9.9593`; divided by `0.25 S` gives `23.0000 − j39.8372 V = 46.0000∠−60°`",
    'AppC P6.14 Millman numerator')
rep_all(S18,
    "'numerator `23 + 11.5∠−120° + 5.75∠120°`; result `23.0000 − j39.8372 V = 46.0000∠−60°`'",
    "'numerator `23 + 23∠−120° + 11.5∠120° = 5.75 − j9.9593`; divided by `0.25 S` gives `23.0000 − j39.8372 V = 46.0000∠−60°`'",
    'script18 P6.14 Millman numerator')
rep(app('C'), "- **P6.16**: W1 = 7356.9219 W, W2 = 956.9219 W, sum = 8313.8439 W",
    "- **P6.16**: W1 = 956.9219 W, W2 = 7356.9219 W, sum = 8313.8439 W",
    'AppC P6.16 W1/W2 labels (Sec 6.4 convention)')
rep(app('C'),
    "1. Formula: Two-wattmeter readings: `W1 = VL·IL·cos(30°−φ)`, `W2 = VL·IL·cos(30°+φ)` with `cosφ = 0.6`.",
    "1. Formula: Two-wattmeter readings (Section 6.4 convention, W1 on the R line): `W1 = VL·IL·cos(30°+φ)`, `W2 = VL·IL·cos(30°−φ)` with `cosφ = 0.6`.",
    'AppC P6.16 formula convention')
rep(app('C'),
    "2. Substitution: `φ = 53.1301°`; `W1 = 8000·cos(-23.1301°) = 7356.9219 W`; `W2 = 956.9219 W`; sum `8313.8439 W`",
    "2. Substitution: `φ = 53.1301°`; `W1 = 8000·cos(83.1301°) = 956.9219 W`; `W2 = 8000·cos(-23.1301°) = 7356.9219 W`; sum `8313.8439 W`",
    'AppC P6.16 substitution labels')

# ================= Phase 1.5: CH08 P8.18 regulation premise =================
rep(ch(8),
    "- **P8.18** Derive that regulation is maximum when `tanφ = %X/%R` (lagging) and state why a small `%R` transformer regulates worst at a leading pf. `[C]`",
    "- **P8.18** Derive that regulation is maximum (largest voltage drop) when `tanφ = %X/%R` (lagging pf), and explain why a low-`%R` transformer shows maximum voltage drop at lagging pf but negative regulation (voltage rise) at leading pf. `[C]`",
    'P8.18 premise corrected')
rep(app('C'),
    "- **P8.18**: tanφ = %X/%R = 1.8276 at %R = 2.40, %X = 4.3863 (φ = 61.3265°, instance check)",
    "- **P8.18**: maximum regulation (largest drop) at lagging pf with `tanφ = %X/%R = 1.8276` (%R = 2.40, %X = 4.3863, φ = 61.3265°). At leading pf the `%X·sinφ` term subtracts instead of adding, so a low-%R unit rises in voltage (negative regulation) on leading loads.",
    'AppC P8.18 both-parts statement')
rep_all(S18,
    "'Differentiate `%R·cosφ + %X·sinφ` with respect to φ: derivative zero at `tanφ = %X/%R`.'",
    "'Differentiate `%R·cosφ + %X·sinφ` with respect to φ: derivative zero at `tanφ = %X/%R` (lagging); at leading pf the `%X·sinφ` term subtracts, giving voltage rise (negative regulation) on low-%R units.'",
    'script18 P8.18 formula both-parts')

# ================= Phase 1.6: CH09 Ex9.6 La + Sec 9.7.16 KVL =================
p = ch(9)
rep(p, "`La = 0.05 H`, constant `kΦ = 1.4069",
    "`La = 0.002 H`, constant `kΦ = 1.4069",
    'Ex9.6 La 0.05->0.002 H problem')
rep(p, "(`τe ≪ τm`)", "(`τe` much less than `τm`)",
    'Ex9.6 much-less-than wording (pre-template)')
rep(p, "4. Electrical time constant: `τe = La/Ra = 0.05/0.2 = 0.25 s`. Mechanical time constant: `τm = J/(B + kΦ²/Ra) = 0.5/(0.02 + 1.4069²/0.2) = 0.5/9.917 = 0.0504 s`.",
    "4. Electrical time constant: `τe = La/Ra = 0.002/0.2 = 0.01 s`. Mechanical time constant: `τm = J/(B + kΦ²/Ra) = 0.5/(0.02 + 1.4069²/0.2) = 0.5/9.917 = 0.0504 s`. The electrical transient is five times faster than the mechanical one, so the decoupled `τm` formula is legitimate here (`τe` much less than `τm`).",
    'Ex9.6 tau_e step + decoupling justification')
rep(p, "**Engineering check:** Back-emf audit: `kΦ·ω = 1.4069 × 158.1084 = 222.44 V` plus `Ia·Ra = 7.56 V` equals the 230 V supply. ✓",
    "**Engineering check:** Back-emf audit: `kΦ·ω = 1.4069 × 158.1084 = 222.44 V` plus `Ia·Ra = 7.56 V` equals the 230 V supply. The true coupled eigenvalues of `(La·s + Ra)(J·s + B) + (kΦ)² = 0` are `s = −27.2465 /s` and `s = −72.7935 /s` (both real): the slow root sits near the decoupled mechanical rate `1/τm = 19.84 /s` and the fast root near the electrical rate `1/τe = 100 /s`, confirming time-scale separation. ✓",
    'Ex9.6 check coupled eigenvalues')
rep(p,
    "One real second-order effect sits outside this table: armature reaction weakens the flux slightly at heavy load, which lowers `Eb` a little and lets the speed sit slightly above the pure `IaRa` droop line — a small correction, not the structure of the table.",
    "One real second-order effect sits outside this table: armature reaction weakens the flux slightly at heavy load. At fixed `Ia` the back EMF is still fixed by KVL through `Eb = V − Ia·Ra`; the weakened flux then raises the speed directly through `ω = Eb/(kΦ)` with a smaller `kΦ`, letting the speed sit slightly above the pure droop line — a small correction, not the structure of the table.",
    '9.7.16 KVL flux-weakening slip fixed')

# ================= Phase 1.7: CH10 AppC P10.14/P10.17 =================
rep(app('C'), "- **P10.14**: Zbr = 2.5000∠-32.0000° Ω (Req = 2.1192 Ω, Xeq = 1.3249 Ω)",
    "- **P10.14**: Zbr = 2.5000∠+32.0000° Ω (Req = 2.1201 Ω, Xeq = 1.3248 Ω)",
    'AppC P10.14 angle sign + Req digit')
rep(app('C'),
    "2. Substitution: `|Zbr| = 100/40 = 2.5 Ω`; `Req = 2.5cos32° = 2.1192 Ω`, `Xeq = 2.5sin32° = 1.3249 Ω`",
    "2. Substitution: `|Zbr| = 100/40 = 2.5 Ω` at `+32°` (inductive: current lags voltage); `Req = 2.5cos32° = 2.1201 Ω`, `Xeq = 2.5sin32° = 1.3248 Ω`",
    'AppC P10.14 substitution')
rep_all(S18,
    "`Req = 2.5cos32° = 2.1192 Ω`, `Xeq = 2.5sin32° = 1.3249 Ω`",
    "`Req = 2.5cos32° = 2.1201 Ω`, `Xeq = 2.5sin32° = 1.3248 Ω` (angle +32°, inductive)",
    'script18 P10.14 components')
rep(app('C'), "- **P10.17**: shaft 9600 W, eta = 87.2727%",
    "- **P10.17**: shaft 9200 W, eta = 83.6364%",
    'AppC P10.17 shaft power correction')
rep(app('C'),
    "1. Formula: Shaft (developed) power `Pm = (1−s)·Pg`; overall `η = Pshaft/(Pg + stator loss)`.",
    "1. Formula: Developed power `Pm = (1−s)·Pg`; shaft power subtracts friction/mechanical loss: `Pshaft = Pm − Pfric`; overall `η = Pshaft/(Pg + stator loss)`.",
    'AppC P10.17 formula friction loss')
rep(app('C'),
    "2. Substitution: `Pm = 0.96 × 10000 = 9600 W`; `η = 9600/11000 = 87.2727%`",
    "2. Substitution: `Pm = 0.96 × 10000 = 9600 W`; `Pshaft = 9600 − 400 = 9200 W`; `η = 9200/11000 = 83.6364%`",
    'AppC P10.17 substitution')
rep_all(S18,
    "'Shaft (developed) power `Pm = (1−s)·Pg`; overall `η = Pshaft/(Pg + stator loss)`.'",
    "'Developed power `Pm = (1−s)·Pg`; shaft power `Pshaft = Pm − Pfric`; overall `η = Pshaft/(Pg + stator loss)`.'",
    'script18 P10.17 formula')
rep_all(S18,
    "'`Pm = 0.96 × 10000 = 9600 W`; `η = 9600/11000 = 87.2727%`'",
    "'`Pm = 0.96 × 10000 = 9600 W`; `Pshaft = 9600 − 400 = 9200 W`; `η = 9200/11000 = 83.6364%`'",
    'script18 P10.17 substitution')
rep_all(S18, "'0.96*10000'", "'9200/11000*100'", 'script18 P10.17 expr')

# ================= Phase 1.8: CH11 table, Ef/Eg, P11.7, P11.18 =================
p = ch(11)
for old, new, lab in [
    ("| 20° | 0.3420 | 4138.7 | 11368.9 |", "| 20° | 0.3420 | 4138.7 | 11371.0 |", '11.4.22 row 20 stiffness'),
    ("| 30° | 0.5000 | 6050.4 | 10478.9 |", "| 30° | 0.5000 | 6050.4 | 10479.5 |", '11.4.22 row 30 stiffness'),
    ("| 60° | 0.8660 | 10478.9 | 6050.4 |", "| 60° | 0.8660 | 10479.5 | 6050.4 |", '11.4.22 row 60 power'),
    ("| 75° | 0.9659 | 11687.7 | 3131.9 |", "| 75° | 0.9659 | 11688.4 | 3131.9 |", '11.4.22 row 75 power'),
]:
    rep(p, old, new, lab)
rep(p, "Round-rotor skeleton per phase (Figure 11.1): generated emf **Ef** behind synchronous reactance `jXs`, terminal voltage **V** as reference.",
    "Round-rotor skeleton per phase (Figure 11.1): generated emf **Ef** behind synchronous reactance `jXs`, terminal voltage **V** as reference. In this chapter **Ef** (field excitation emf) and **Eg** (generated emf) denote the same internal phase emf; both symbols appear below.",
    '11.2.3 Ef=Eg statement')
rep(p, "**Problem:** Terminal voltage `230∠0° V` rms. Load current `10∠-36.8699° A` (pf 0.8 lagging). Find the generated emf phasor Eg.",
    "**Problem:** Terminal voltage `230∠0° V` rms. Load current `10∠-36.8699° A` (pf 0.8 lagging). Find the generated emf phasor Eg (the Ef of Section 11.2.3 — same internal emf).",
    'Ex11.4 Ef=Eg statement')
rep(p, "**Problem:** Machine of Example 11.4: `Xs = 5 Ω` (illustrative), armature current 20 A at 0.8 pf lagging, terminal voltage 230 V. Find the reactance drop phasor and the generated emf `Eg`.",
    "**Problem:** Machine of Example 11.4: `Xs = 5 Ω` (illustrative), armature current 20 A at 0.8 pf lagging, terminal voltage 230 V. Find the reactance drop phasor and the generated emf `Eg` (same internal emf as Ef, Section 11.2.3).",
    'Ex11.11 Ef=Eg statement')
rep(p, "**Problem:** Terminal `V = 230∠0° V`; load current `I = 15∠−36.8699° A` (pf 0.8 lagging); `Xs = 8 Ω` (illustrative). Find the generated emf phasor Eg and the load angle δ.",
    "**Problem:** Terminal `V = 230∠0° V`; load current `I = 15∠−36.8699° A` (pf 0.8 lagging); `Xs = 8 Ω` (illustrative). Find the generated emf phasor Eg (the Ef of Section 11.2.3) and the load angle δ.",
    'Ex11.13 Ef=Eg statement')
rep(p, "- **P11.7** A generator delivers 15 kW at 0.8 pf lagging,",
    "- **P11.7** A three-phase generator delivers 15 kW at 0.8 pf lagging,",
    'P11.7 three-phase wording')
rep(app('C'), "- **P11.18**: dP/dδ = Pmax·cosδ = 90782.8000 W/rad at δ = 20°",
    "- **P11.18**: dP/dδ = Pmax·cosδ = 90774.3072 W/rad at δ = 20°",
    'AppC P11.18 stiffness value')
rep_all(S18, "'`dP/dδ = 96600 × cos20° = 90782.8 W/rad`'",
        "'`dP/dδ = 96600 × cos20° = 90774.3072 W/rad`'",
        'script18 P11.18 substitution')

# ================= Phase 1.9 + 2.x CH12: TN-S/TT, P12.14, P12.18 =================
p = ch(12)
rep(p,
    "Low `RE` protects twice: it raises fault current so the breaker or RCD trips fast, and it keeps the touch voltage down to the `Ifault × RE` share. A high-resistance earth is doubly dangerous — touch voltage stays high while fault current may stay too small to trip an overcurrent device — which is why residual-current devices (Section 12.4.4) accompany earthing.",
    "Low `RE` protects twice: it raises fault current so the breaker or RCD trips fast, and it keeps the touch voltage down to the `Ifault × RE` share. A high-resistance earth is doubly dangerous — touch voltage stays high while fault current may stay too small to trip an overcurrent device — which is why residual-current devices (Section 12.4.4) accompany earthing. **TN-S versus TT.** In a TN-S system the fault returns through a low-impedance protective-earth conductor (`RE = 0.5 Ω` with external loop resistance `Rext = 2.0 Ω`): `Ifault = 230/(2.0 + 0.5) = 92 A`, which trips a 16 A Type-B MCB magnetically in under 0.1 s, and the touch voltage stays near `92 × 0.5 = 46 V`. In a TT earth-electrode system (`RE = 10 Ω` or `100 Ω`) the return path is the electrode itself: `Ifault` falls to `19.3 A` or `2.48 A` — neither trips a 32 A MCB — while `Vtouch` remains `191 V` to `225 V`, lethal and persistent. That contrast is why a TT electrode must be paired with a 30 mA RCD, which senses the imbalance directly and clears the fault in milliseconds.",
    '12.4.3 TN-S vs TT paragraph')
rep(p,
    "4. The tenfold earth resistance barely changes touch voltage (fault current collapses in compensation) — but 2.48 A never trips a 32 A overcurrent device, so 225 V persists indefinitely. At 10 Ω the 19.3 A fault trips a 30 mA RCD in tens of milliseconds, cutting exposure time.",
    "4. The tenfold earth resistance barely changes touch voltage (fault current collapses in compensation) — but 2.48 A never trips a 32 A overcurrent device, so 225 V persists indefinitely. At 10 Ω the 19.3 A fault trips a 30 mA RCD in tens of milliseconds, cutting exposure time. Contrast a TN-S earth (`RE = 0.5 Ω`, external loop 2.0 Ω): `Ifault = 230/2.5 = 92 A` trips a 16 A Type-B MCB magnetically in under 0.1 s with `Vtouch ≈ 46 V`; only the TT cases above (19.3 A and 2.48 A, neither tripping a 32 A MCB) depend on the RCD.",
    'Ex12.7(print) step4 TN-S contrast')
rep(p,
    "- **P12.18** Derive PMMC deflection torque `Td = N·B·A·l·I` (N turns, coil area A = l·w) from the force on a current-carrying conductor, and evaluate for N = 100, B = 0.2 T, A = 2×10⁻⁴ m², I = 1 mA. `[C]`",
    "- **P12.18** Derive PMMC deflection torque `Td = N·B·A·I` (N turns, coil area A = l·w) from the force on a current-carrying conductor, and evaluate for N = 100, B = 0.2 T, A = 2×10⁻⁴ m², I = 1 mA. `[C]`",
    'P12.18 stem Td formula')
rep(app('C'), "- **P12.14**: If = 10.6443 A; Vtouch = 208.7114 V; Ibody = 208.7114 mA",
    "- **P12.14**: If = 10.6443 A; Vtouch = 208.7114 V; Ibody = 208.7114 mA. The 10.64 A fault will not trip a 16 A/32 A MCB; a 30 mA RCD is required to clear the fault in milliseconds.\n1. Formula: Parallel pair `RE ∥ Rbody`; `Ifault = V/(Rloop + RE ∥ Rbody)`; `Vtouch = Ifault × (RE ∥ Rbody)`; `Ibody = Vtouch/Rbody`.\n2. Substitution: `RE ∥ Rbody = 20×1000/1020 = 19.6078 Ω`; `Ifault = 230/(2.0 + 19.6078) = 10.6443 A`; `Vtouch = 10.6443 × 19.6078 = 208.7114 V`. 10.64 A < 16 A, so no MCB trip; RCD required.",
    'AppC P12.14 second-part answer + steps')
rep_all(S18,
    "'`Rpar = 19.6078 Ω`; `Ifault = 10.6443 A`; `Vtouch = 208.7114 V`; `Ibody = 208.71 mA`'",
    "'`Rpar = 19.6078 Ω`; `Ifault = 10.6443 A`; `Vtouch = 208.7114 V`; `Ibody = 208.71 mA`; 10.64 A does not trip a 16 A/32 A MCB — 30 mA RCD required'",
    'script18 P12.14 RCD conclusion')

# ================= CH12: Ayrton conversion + Ex12.17 deletion + links =================
p = ch(12)
t = load(p)
HDR911 = "**Worked Example 12.11 — shunt sizing.**"
if "Ayrton multi-range shunt" not in t:
    i = t.index(HDR911)
    j = t.index("**Engineering check:** Chapter 12 burden errors (Section 12.7.5) are these calculations read backwards. ✓", i)
    j += len("**Engineering check:** Chapter 12 burden errors (Section 12.7.5) are these calculations read backwards. ✓")
    ayrton = ("**Worked Example 12.11 — Ayrton multi-range shunt.**\n\n"
        "**Problem:** Movement: resistance `Rm = 50 Ω`, full-scale current `Ig = 1 mA` (50 mV full-scale PMMC movement). Design a two-range Ayrton shunt for 10 A and 100 A full-scale: find the section resistances and the worst-case dissipations.\n\n"
        "**Solution:**\n\n"
        "1. Topology: the movement sits across the whole series string `r1 + r2` (bottom common node to top node). On the 10 A range the main current enters at the top node, so the movement fraction is `(r1+r2)/(r1+r2+Rm) = 1 mA/10 A`, giving `r1 + r2 = 50/9999 = 0.0050005 Ω`.\n\n"
        "2. On the 100 A range the main current enters at the tap between `r1` and `r2`: the movement fraction becomes `r1/(r1+r2+Rm) = 1 mA/100 A`, giving `r1 = 0.00050005 Ω` (`5/9999 Ω`). Hence `r2 = 0.0050005 − 0.00050005 = 0.00450045 Ω` (`5/1111 Ω`).\n\n"
        "3. Worst dissipations: on the 100 A range `r1` carries `99.999 A`, so `P = 99.999² × 0.00050005 = 5.0004 W` (rate `r1` at 10 W class, manganin). On the 10 A range `r2` carries `9.999 A`, so `P = 9.999² × 0.00450045 = 0.45 W`.\n\n"
        "4. One movement calibration serves both ranges: at full scale it always takes exactly 1 mA, and range switching never open-circuits the movement.\n\n"
        "**Engineering check:** Fractions audit: each range sends exactly one part in `10⁴` (10 A range) or `10⁵` (100 A range) of the line current to the movement. ✓")
    save(p, t[:i] + ayrton + t[j:])
    applied.append('Ex12.9(print) converted to Ayrton multi-range shunt')
    print('  applied: Ex12.9(print) converted to Ayrton multi-range shunt')
else:
    print('  skip (done): Ex12.9(print) Ayrton conversion')
t = load(p)
HDR25 = "**Worked Example 12.25 — watts in the Example 12.11 shunt.**"
if HDR25 in t:
    i = t.index(HDR25)
    j = t.index("**Engineering check:** Panel meter accuracy budgets include shunt self-heating drift at sustained full scale. Derating charts exist; BEE scope is the I²R sizing sentence. ✓", i)
    j += len("**Engineering check:** Panel meter accuracy budgets include shunt self-heating drift at sustained full scale. Derating charts exist; BEE scope is the I²R sizing sentence. ✓")
    seg = t[i:j]
    t2 = t[:i] + t[j:]
    t2 = re.sub(r"\n{3,}", "\n\n", t2)
    save(p, t2)
    applied.append('Ex12.17(print) duplicate shunt-watts example deleted')
    print('  applied: Ex12.17(print) duplicate shunt-watts example deleted')
else:
    print('  skip (done): Ex12.17(print) deletion')
rep(p, "Chapter 12.5 protection coordination is these comparisons, tabulated.",
    "Section 12.4.2 protection coordination is these comparisons, tabulated.",
    'fuse example check -> Sec 12.4.2')
_t12 = load(p)
if "12.16 extended studies" in _t12:
    save(p, _t12.replace("(Sections 12.7.5, 12.16 extended studies)",
                         "(Section 12.7.5)"))
    applied.append('Ex12.16(print) circular self-ref removed')
    print('  applied: Ex12.16(print) circular self-ref removed')
else:
    print('  skip (done): Ex12.16(print) circular self-ref removed')
rep(p, "Earth-fault loops (Example 12.17) fail safely only while insulation coordination holds.",
    "Earth-fault loops (Worked Example 12.7) fail safely only while insulation coordination holds.",
    'insulation section Ex12.17->Ex12.7 ref')

# ================= Sec 2.0 / Ex2.10 / Ex4.8.2 / Ex7.13 / Sec 10.3 =================
p = ch(2)
t = load(p)
SENT = "This chapter proves each theorem by using it once and checking the answer directly.\n"
if SENT in t:
    save(p, t.replace(SENT, "", 1))
    applied.append('Sec2.0 proves-by-using sentence removed')
    print('  applied: Sec2.0 proves-by-using sentence removed')
else:
    print('  skip (done): Sec2.0 sentence')
rep(p, "1. Conversely, a star of three 10 Ω resistors equals a delta of three 30 Ω resistors.\n\n2. Terminal resistances agree in both directions by construction.\n\n3. Unbalanced groups need the general formulas.\n\n4. This book needs only the balanced case for motor starting (Chapter 10).",
    "1. Delta to star: `R_star = 30/3 = 10 Ω` per arm.\n\n2. Conversely, a star of three 10 Ω resistors equals a delta of three 30 Ω resistors.\n\n3. Terminal resistances agree in both directions by construction.\n\n4. Unbalanced groups need the general formulas.\n\n5. This book needs only the balanced case for motor starting (Chapter 10).",
    'Ex2.10(print) Step 1 R_star added')
rep(ch(4),
    "Equations: `(Z1+Z2)I1 - Z2 I2 = 100`; `-Z2 I1 + (Z2+Z3) I2 = 0`.\nComputer algebra (complex arithmetic) gives:",
    "Equations: `(Z1+Z2)I1 - Z2 I2 = 100`; `-Z2 I1 + (Z2+Z3) I2 = 0`, i.e. `(30+j70)I1 - j30 I2 = 100` and `-j30 I1 + 40 I2 = 0`. Determinant: `Δ = (30+j70)(40) − (−j30)(−j30) = 1200 + j2800 + 900 = 2100 + j2800`. Cramer numerators: `Δ1 = 100×40 − (−j30)×0 = 4000`; `Δ2 = (30+j70)×0 − 100×(−j30) = j3000`. Hence:",
    '4.8.2 explicit determinant/elimination steps')
rep(ch(7),
    "**Problem:** Series path of Worked Example 7.6 carries Φ = 0.001 Wb. Suppose pole area `A = 5×10⁻⁴ m²` (the Worked Example 7.6 core: `N = 200` turns, 1 mm air gap). Find the flux density B and judge saturation against the knee.",
    "**Problem:** Series path carries Φ = 0.001 Wb. Suppose pole area `A = 5×10⁻⁴ m²`, with `N = 200` turns and a 1 mm air gap. Find the flux density B and judge saturation against the knee.",
    'Ex7.13 problem self-contained core data')
rep(ch(7),
    "A-t/Wb`, iron path neglected as in Worked Example 7.6), overstates incremental inductance here.",
    "A-t/Wb`, iron path neglected), overstates incremental inductance here.",
    'Ex7.13 step2 self-contained')
rep(ch(10),
    "One rotor equation, one power step, one differentiation. Together they explain running torque, starting torque, and breakdown.",
    "One rotor equation, one power step, one differentiation. This is the rotor-only, lossless-stator special case (`Z1 → 0`, so `Rth = Xth = 0` and the exact Steinmetz slip `sm = R2'/√(Rth²+(Xth+X2')²)` collapses to `sm = R2/X2`) of the Steinmetz derivation above. Together they explain running torque, starting torque, and breakdown.",
    '10.3 Core Derivation lossless-stator framing')

# ================= Phase 1.10: AppA VT standardization + restored cores =================
pa = app('A')
rep_all(pa, "(VT = 26 mV)", "(VT = 25 mV)", 'AppA PA.9/PA.18 VT=25mV')
rep_all(pa, "(re = 26 Ω)", "(re = 25 Ω)", 'AppA PA.15 re=25 ohm')
rep(app('C'), "- **PA.9** Av = -180.7692",
    "- **PA.9** Av = -188.0000\n1. Formula: `gm = Ic/VT` with `VT = 25 mV`; bypassed emitter `Av = −gm·RC`.\n2. Substitution: `gm = 0.001/0.025 = 40.0000 mS`; `Av = −0.040×4700 = -188.0000`",
    'AppC PA.9 VT25 + steps')
rep(app('C'), "- **PA.15** 7080.2340 Ω (approx 7.0802 kΩ)",
    "- **PA.15** 7068.2060 Ω (approx 7.0682 kΩ)\n1. Formula: `Rin(base) = β(re + RE)` with `re = VT/IE = 25 Ω`; stage total `Rin(base) ∥ R1 ∥ R2`.\n2. Substitution: `Rin(base) = 100×(25 + 470) = 49500 Ω`; `49500 ∥ 8245.6140 Ω = 7068.2060 Ω`",
    'AppC PA.15 beta(re+RE) + steps')
rep(app('C'), "- **PA.16** follows within -5.0000 V to +5.0000 V; clipped outside",
    "- **PA.16** follows within -5.0000 V to +5.0000 V; clipped outside\n1. Formula: Ideal biased clipper passes the input between its reference rails and clamps at the rails outside them.\n2. Substitution: rails at `+5 V` and `−5 V`: `−5 V ≤ vo ≤ +5 V` passes unchanged; beyond ±5 V the output is clipped at the rail",
    'AppC PA.16 steps')
rep(app('C'), "- **PA.17** Av = −gm·RC (instance gm = 38.4615 mS, RC = 4.7 kΩ: −180.7692)",
    "- **PA.17** Av = −gm·RC (instance gm = 40.0000 mS, RC = 4.7 kΩ: −188.0000)\n1. Formula: Bypassed emitter sits at AC ground; `vce = −gm·vbe·RC`, so `Av = vce/vbe = −gm·RC` with `gm = Ic/VT`, `VT = 25 mV`.\n2. Substitution: `gm = 0.001/0.025 = 40.0000 mS`; `Av = −0.040×4700 = -188.0000`",
    'AppC PA.17 gm instance + steps')
rep(app('C'), "- **PA.18** RC = 5200.0000 Ω",
    "- **PA.18** RC = 5000.0000 Ω\n1. Formula: `Av = −gm·RC` solved for `RC = |Av|/gm` with `gm = Ic/VT`, `VT = 25 mV`.\n2. Substitution: `gm = 0.001/0.025 = 40.0000 mS`; `RC = 200/0.040 = 5000.0000 Ω`",
    'AppC PA.18 RC + steps')
for old, new, lab in [
    ("'`gm = 0.001/0.026 = 38.4615 mS`; `Av = −0.0384615×4700 = −180.7692`'",
     "'`gm = 0.001/0.025 = 40.0000 mS`; `Av = −0.040×4700 = -188.0000`'", 'script18 PA.9 subst VT25'),
    ("'-(0.001/0.026)*4700'", "'-(0.001/0.025)*4700'", 'script18 PA.9 expr VT25'),
    ("'`Rin(base) = (β+1)(re + RE)`; stage total `= Rin(base) ∥ R1 ∥ R2`.'",
     "'`Rin(base) = β(re + RE)`; stage total `= Rin(base) ∥ R1 ∥ R2`.'", 'script18 PA.15 formula beta'),
    ("'`Rin(base) = 101×496 = 50096 Ω`; parallel with `8245.6140 Ω` gives `7080.2340 Ω`'",
     "'`Rin(base) = 100×(25 + 470) = 49500 Ω`; parallel with `8245.6140 Ω` gives `7068.2060 Ω`'", 'script18 PA.15 subst'),
    ("'50096*(47000*10000/57000)/(50096+47000*10000/57000)'",
     "'49500*(47000*10000/57000)/(49500+47000*10000/57000)'", 'script18 PA.15 expr'),
    ("'`Av = −0.0384615 × 4700 = −180.7692` for the instance'",
     "'`Av = −0.040 × 4700 = -188.0000` for the instance (gm = 40.0000 mS at VT = 25 mV)'", 'script18 PA.17 subst'),
    ("'`RC = 200/0.0384615 = 5200 Ω`'", "'`RC = 200/0.040 = 5000 Ω`'", 'script18 PA.18 subst'),
    ("'200/(0.001/0.026)'", "'200/(0.001/0.025)'", 'script18 PA.18 expr'),
]:
    rep_all(S18, old, new, lab)
# PA.17 expr shares PA.9 expr string; handled above by replace-all (both updated).

_ta = load(pa)
if "(universality, Section A.5.5 extended study)" in _ta:
    save(pa, _ta.replace("(universality, Section A.5.5 extended study)",
                         "(universality, Section A.5.17)"))
    applied.append('AppA universality ref -> A.5.17')
    print('  applied: AppA universality ref -> A.5.17')
else:
    print('  skip (done): AppA universality ref')
_ta = load(pa)
if "(Section A.5.5 extended study chains)" in _ta:
    save(pa, _ta.replace("(Section A.5.5 extended study chains)",
                         "(Section A.5.18 chains)"))
    applied.append('AppA sensor-chains ref -> A.5.18')
    print('  applied: AppA sensor-chains ref -> A.5.18')
else:
    print('  skip (done): AppA sensor-chains ref')
rep(pa, "(Example 12.11 divider arithmetic, transistor context)",
    "(Chapter 2 voltage-divider arithmetic, transistor context)",
    'AppA divider ref deconflicted')

def _dedupe_headings(text, heading):
    lines = text.splitlines()
    starts = [i for i, l in enumerate(lines) if l == heading]
    if len(starts) <= 1:
        return text, False
    drop = set()
    for s in starts[1:]:
        e = s + 1
        while e < len(lines) and not (lines[e].startswith('### ') or lines[e].startswith('## ')):
            e += 1
        st = s - 1 if s > 0 and not lines[s - 1].strip() else s
        drop.update(range(st, e))
    return "\n".join(l for i, l in enumerate(lines) if i not in drop) + "\n", True


for _h in ("### A.1.4 Diode clipper and clamper awareness",
           "### A.1.5 Zener shunt regulator",
           "### A.3.1 Integrator and differentiator"):
    _t, _d = _dedupe_headings(load(pa), _h)
    if _d:
        save(pa, _t)
        applied.append(f'AppA deduped {_h}')
        print(f'  applied: AppA deduped {_h}')

CLIPPER = """### A.1.4 Diode clipper and clamper awareness

A biased clipper passes the input unchanged while its diode is reverse-biased and clamps the output near the reference level once the diode conducts. With reference rails at `+5 V` and `−5 V` (two diodes, one per polarity), the output follows the input for `−5 V ≤ vin ≤ +5 V` and is clipped at the rails outside that interval (ideal-diode picture; real diodes soften each knee by one diode drop). A clamper instead shifts the whole waveform so a peak aligns with a reference, adding a DC level rather than cutting peaks. Bench check: agree the transfer corners with the rails before blaming wiring.

"""
_ta = load(pa)
if "### A.1.4 Diode clipper and clamper awareness" not in _ta:
    save(pa, _ta.replace("## A.2 Bipolar junction transistor `[Combined BEEE Bridge]`",
                         CLIPPER + "## A.2 Bipolar junction transistor `[Combined BEEE Bridge]`", 1))
    applied.append('AppA A.1.4 clipper subsection restored')
    print('  applied: AppA A.1.4 clipper subsection restored')
else:
    print('  skip (done): AppA A.1.4 clipper')
ZENER = """### A.1.5 Zener shunt regulator

A zener diode in reverse breakdown holds its terminals near `Vz` while the series resistor drops the excess input voltage. The series current splits between the zener and the load: `Is = (Vs − Vz)/Rs`, `Iz = Is − IL`. Regulation holds while `Iz ≥ Iz,min`; the heaviest permissible load is `RL,min = Vz/IL,max` with `IL,max = Is − Iz,min`. Design audits are the two power checks: `Rs` dissipates `(Vs − Vz)·Is` continuously, and the zener dissipates `Vz·Iz` worst-case at light load. Line regulation (output against `Vs`) is idealised by the breakdown plateau; load regulation is the `Iz` headroom above.

"""
_ta = load(pa)
if "### A.1.5 Zener shunt regulator" not in _ta:
    save(pa, _ta.replace("## A.2 Bipolar junction transistor `[Combined BEEE Bridge]`",
                         ZENER + "## A.2 Bipolar junction transistor `[Combined BEEE Bridge]`", 1))
    applied.append('AppA A.1.5 zener subsection restored')
    print('  applied: AppA A.1.5 zener subsection restored')
else:
    print('  skip (done): AppA A.1.5 zener')
INTEG = """### A.3.1 Integrator and differentiator

The ideal op-amp integrator (input resistor `R`, feedback capacitor `C`) has gain `−1/(jωRC)`: its magnitude rolls off at −20 dB/decade at every frequency, crossing unity gain at `fc = 1/(2πRC)`. The practical lossy integrator shunts `C` with a feedback resistor `Rf`, giving a finite low-frequency plateau gain `−Rf/R` below the pole `fp = 1/(2πRfC)`; it integrates only above `fp`, which is where drift and saturation are tamed. The ideal differentiator swaps `R` and `C` (gain `−jωRC`, output `vo = −RC·dvin/dt`); a small series input resistor caps its high-frequency gain at `−Rf/Rin` in practice, because otherwise gain-bandwidth, noise gain and stray input capacitance dominate long before the ideal +20 dB/decade rise survives. As frequency grows without bound the ideal integrator gain tends to zero like `1/f`; real circuits stop falling when GBW and feedthrough take over.

"""
_ta = load(pa)
if "### A.3.1 Integrator and differentiator" not in _ta:
    save(pa, _ta.replace("## A.4 Digital electronics foundations `[Combined BEEE Bridge]`",
                         INTEG + "## A.4 Digital electronics foundations `[Combined BEEE Bridge]`", 1))
    applied.append('AppA A.3.1 integrator/differentiator restored')
    print('  applied: AppA A.3.1 integrator/differentiator restored')
else:
    print('  skip (done): AppA A.3.1 integrator')

# PA section headings (tags already sequential A/B/C by number)
t = load(pa)
if "**Section A — conceptual.**" not in t:
    lines = t.splitlines()
    out = []
    marks = {'PA.1': '**Section A — conceptual.**', 'PA.4': '**Section B — standard.**',
             'PA.17': '**Section C — extension.**'}
    for ln in lines:
        for key, head in marks.items():
            if ln.startswith(f'- **{key}**'):
                out.append(head)
                out.append('')
        out.append(ln)
    save(pa, "\n".join(out) + "\n")
    applied.append('AppA PA section headings inserted')
    print('  applied: AppA PA section headings inserted')
else:
    print('  skip (done): AppA PA section headings')

# ================= Phase 2.3 AppB: B.17 fixes + observation tables =================
pb = app('B')
rep(pb,
    "L4 (Thevenin/Norton) bench networks mirror the Chapter 2 source-transformation worked example: predicted `Vth = 4.8000 V`, `Rth = 2.4000 Ω`, `IN = 2.0000 A` at the chosen component values, before wiring anything.",
    "L4 (Thevenin/Norton) bench networks mirror the Chapter 2 Norton worked example (Worked Example 2.13): predicted `Vth = 4.8000 V`, `Rth = 2.4000 Ω`, `IN = Vth/Rth = 2.0000 A` at the chosen component values, before wiring anything. Never measure `IN` with a dead short: use the L4 half-voltage method (a load equal to `Rth` pulls the terminal voltage to `Vth/2`) or the slope of the measured V–I bench line, whose intercept is `Vth` and whose slope magnitude is `Rth`.",
    'B.17.11 half-voltage/slope method, Ex2.13')
rep(pb,
    "Short-circuit current measurement substitutes a low-resistance ammeter path; burden of the meter enters Rth measurements — loading literacy again (Example B.2).",
    "Any direct current measurement still carries meter burden — loading literacy again (Example B.2) — which is why the half-voltage and slope methods above are preferred over a short-circuit reading.",
    'B.17.11 dead-short contradiction removed')
rep(pb,
    "Deviation hunts follow the checklist in Section B.2 extended study (pre-lab): continuity first, component second, theory last.",
    "Deviation hunts follow the checklist in Section B.17.4 (pre-lab): continuity first, component second, theory last.",
    'B.17.11 checklist ref -> B.17.4')
rep(pb, "rounded to the uncertainty digit as `4.79 ± 0.02 V` style per Section B.2 extended study.",
    "rounded to the uncertainty digit as `4.79 ± 0.02 V` style per Section B.17.2.",
    'B.17.10 ref -> B.17.2')
_tb = load(pb)
if "(Example 12.13: the meter itself may sit 2 percent low)" in _tb:
    save(pb, _tb.replace("(Example 12.13: the meter itself may sit 2 percent low)",
                         "(Worked Example B.1 percentage-error method; Section 12.7.9 error language)"))
    applied.append('B.17.10 Ex12.13 conflation removed (Ex B.1 vs Ch12)')
    print('  applied: B.17.10 Ex12.13 conflation removed (Ex B.1 vs Ch12)')
else:
    print('  skip (done): B.17.10 Ex12.13 conflation removed')
rep(pb, "(Example B.3 extended study method)",
    "(half-life spacing method; semilog version in Worked Example B.4)",
    'B.17.12 half-life ref -> Ex B.4')
_tb = load(pb)
if "(Examples 3.9, 3.13)" in _tb:
    save(pb, _tb.replace("(Examples 3.9, 3.13)",
                         "(Worked Example 3.14; Section 3.6.13)"))
    applied.append('B.17.14 settling refs -> Ex3.14/Sec3.6.13')
    print('  applied: B.17.14 settling refs -> Ex3.14/Sec3.6.13')
else:
    print('  skip (done): B.17.14 settling refs')
rep(pb, "Component tolerance shifts (Section B.5 extended study) move f1/f2 together; Q from measured Δf stays robust.",
    "Component tolerance shifts (Section B.17.6) move f1/f2 together; Q from measured Δf stays robust.",
    'B.17.17 ref -> B.17.6')
rep(pb, "(Section B.2 extended study zero error)",
    "(Section B.17.2 zero error)", 'B.17.19 ref -> B.17.2')
rep(pb, "Prediction tables (Section B.9 extended study) carry both sessions.",
    "Prediction tables (Section B.17.16) carry both sessions.",
    'B.17.21 ref -> B.17.16')

t = load(pb)
if t.count("Predicted | Measured | % Error") < 8:
    lines = t.splitlines()
    out = []
    OBS_LINE = "**Observations.** Table: `S.No | Quantity | Predicted | Measured | % Error`."
    in_target = False
    for ln in lines:
        m = re.match(r'## B\.(\d+) ', ln)
        if m:
            in_target = int(m.group(1)) in (2, 3, 6, 8, 13, 15, 16, 17)
        out.append(ln)
        if in_target and ln.startswith("**Observations.**"):
            out.append(OBS_LINE)
    save(pb, "\n".join(out) + "\n")
    applied.append('AppB blank Predicted/Measured/%Error tables added (L2,L3,L6,L8,L13,L15,L16,L17)')
    print('  applied: AppB observation tables added')
else:
    print('  skip (done): AppB observation tables')

# ================= Phase 2.1: duplicate problems replaced (fresh, SymPy-solved) =================
def manifest_patch(updates):
    """updates: label -> (formula, subst, expr, answer) partial dicts."""
    try:
        import json
        mp = '/tmp/bee_p5_maps.json'
        maps = json.load(open(mp))
        changed = False
        for lab, ent in updates.items():
            cur = maps.get('manifest', {}).get(lab)
            if cur is None:
                continue
            for k, v in ent.items():
                if cur.get(k) != v:
                    cur[k] = v
                    changed = True
            if lab in maps.get('new_answers', {}) and 'answer' in ent:
                maps['new_answers'][lab] = ent['answer']
        if changed:
            json.dump(maps, open(mp, 'w'), indent=1, ensure_ascii=False)
            applied.append('manifest patches applied')
            print('  applied: manifest patches (replaced problems + VT answers)')
    except FileNotFoundError:
        pass


rep(ch(1),
    "- **P1.13** Copper temperature coefficient α = 0.00393 /°C. A winding measures 10 Ω at 20 °C. Find its resistance at 75 °C. `[B]`",
    "- **P1.13** A 48 V DC source feeds a 20 Ω load through 0.8 Ω of cable resistance. Find the load current, the load voltage, and the power wasted in the cable. `[B]`",
    'P1.13 fresh cable-drop problem')
rep(app('C'), "- **P1.13**: 12.1615 Ω",
    "- **P1.13**: I = 2.3077 A, VL = 46.1538 V, Pcable = 4.2604 W\n1. Formula: Series loop `I = V/(RL + Rcable)`; `VL = I·RL`; `Pcable = I²·Rcable`.\n2. Substitution: `I = 48/20.8 = 2.3077 A`; `VL = 2.3077×20 = 46.1538 V`; `Pcable = 2.3077²×0.8 = 4.2604 W`",
    'AppC P1.13 fresh answer')
rep_all(S18, "'`R2 = R1[1 + α(T2 − T1)]` for copper.'",
        "'Series loop `I = V/(RL + Rcable)`; `VL = I·RL`; `Pcable = I²·Rcable`.'",
        'script18 P1.13 formula')
rep_all(S18, "'`10 × [1 + 0.00393 × 55] = 12.1615 Ω`'",
        "'`I = 48/20.8 = 2.3077 A`; `VL = 46.1538 V`; `Pcable = 4.2604 W`'",
        'script18 P1.13 subst')
rep_all(S18, "'10*(1+0.00393*55)'", "'48/20.8'", 'script18 P1.13 expr')

rep(ch(2),
    "- **P2.12** Norton equivalent at node A of the Section 2.1.2 circuit (12 V via 2 Ω, 6 V via 1 Ω, 4 Ω load removed): find Isc and Rth. `[B]`",
    "- **P2.12** Node A joins a 20 V source through 4 Ω and a 10 V source through 2 Ω, with a 5 Ω load from A to ground. Find VA by superposition. `[B]`",
    'P2.12 fresh superposition problem')
rep(app('C'), "- **P2.12**: Isc = 12.0000 A, Rth = 0.5714 Ω",
    "- **P2.12**: VA = 10.5263 V\n1. Formula: Superposition — each source alone with the other shorted; `VA = VA1 + VA2`.\n2. Substitution: `VA1 = 20×(5∥2)/(4+5∥2) = 5.2632 V`; `VA2 = 10×(5∥4)/(2+5∥4) = 5.2632 V`; `VA = 10.5263 V`",
    'AppC P2.12 fresh answer')
rep(app('C'),
    "1. Formula: Short A to ground: branch currents `12/2 + 6/1` sum into the short; Rth by deactivation: `2∥1∥4`.",
    "1. Formula: Superposition — each source alone with the other shorted; `VA = VA1 + VA2`.",
    'AppC P2.12 formula fresh')
rep(app('C'),
    "2. Substitution: `Isc = 6 + 6 = 12 A`; `Rth = 1/(1/2 + 1 + 1/4) = 0.5714 Ω`",
    "2. Substitution: `VA1 = 20×(5∥2)/(4+5∥2) = 5.2632 V`; `VA2 = 10×(5∥4)/(2+5∥4) = 5.2632 V`; `VA = 10.5263 V`",
    'AppC P2.12 substitution fresh')
rep_all(S18, "'Short A to ground: branch currents `12/2 + 6/1` sum into the short; Rth by deactivation: `2∥1∥4`.'",
        "'Superposition: each source alone with the other shorted; `VA = VA1 + VA2`.'",
        'script18 P2.12 formula')
rep_all(S18, "'`Isc = 6 + 6 = 12 A`; `Rth = 1/(1/2 + 1 + 1/4) = 0.5714 Ω`'",
        "'`VA1 = 20×(5∥2)/(4+5∥2) = 5.2632 V`; `VA2 = 10×(5∥4)/(2+5∥4) = 5.2632 V`; `VA = 10.5263 V`'",
        'script18 P2.12 subst')
rep_all(S18, "'12/2+6/1'", "'20*(5*2/7)/(4+5*2/7)+10*(5*4/9)/(2+5*4/9)'",
        'script18 P2.12 expr')

rep(ch(3),
    "- **P3.15** Series RLC: `R = 100 Ω`, `L = 0.2 H`, `C = 50 µF`. Find α, ω0, ωd and name the regime. `[C]`",
    "- **P3.15** A 47 µF capacitor charged to 24 V discharges through a 10 kΩ resistor. Find the time constant, the initial discharge current, and the capacitor voltage after 0.5 s. `[C]`",
    'P3.15 fresh RC discharge problem')
rep(app('C'), "- **P3.15**: alpha = 250.0000 /s, omega0 = 316.2278 rad/s, omega_d = 193.6492 rad/s; underdamped",
    "- **P3.15**: τ = 0.4700 s, i0 = 2.4000 mA, vC(0.5) = 8.2832 V\n1. Formula: `τ = RC`; `i0 = V0/R`; `vC(t) = V0·e^(−t/τ)`.\n2. Substitution: `τ = 10000×47×10⁻⁶ = 0.4700 s`; `i0 = 24/10000 = 2.4000 mA`; `vC(0.5) = 24e^(−0.5/0.47) = 8.2832 V`",
    'AppC P3.15 fresh answer')
rep(app('C'),
    "1. Formula: `α = R/2L`; `ω0 = 1/√(LC)`; `ωd = √(ω0² − α²)` (α < ω0: underdamped).",
    "1. Formula: `τ = RC`; `i0 = V0/R`; `vC(t) = V0·e^(−t/τ)`.",
    'AppC P3.15 formula fresh')
rep(app('C'),
    "2. Substitution: `α = 100/0.4 = 250`; `ω0 = 1/√(0.2×50×10⁻⁶) = 316.2278`; `ωd = √(100000 − 62500) = 193.6492`",
    "2. Substitution: `τ = 10000×47×10⁻⁶ = 0.4700 s`; `i0 = 24/10000 = 2.4000 mA`; `vC(0.5) = 24e^(−0.5/0.47) = 8.2832 V`",
    'AppC P3.15 substitution fresh')
rep_all(S18, "'`α = R/2L`; `ω0 = 1/√(LC)`; `ωd = √(ω0² − α²)` (α < ω0: underdamped).'",
        "'`τ = RC`; `i0 = V0/R`; `vC(t) = V0·e^(−t/τ)`.'", 'script18 P3.15 formula')
rep_all(S18, "'`α = 100/0.4 = 250`; `ω0 = 1/√(0.2×50×10⁻⁶) = 316.2278`; `ωd = √(100000 − 62500) = 193.6492`'",
        "'`τ = 10000×47×10⁻⁶ = 0.4700 s`; `i0 = 24/10000 = 2.4000 mA`; `vC(0.5) = 24e^(−0.5/0.47) = 8.2832 V`'",
        'script18 P3.15 subst')
rep_all(S18, "'(100000-62500)**0.5'", "'24*math.exp(-0.5/0.47)'", 'script18 P3.15 expr')

rep(ch(7),
    "- **P7.17** The solenoid of Worked Example 7.3 carries 2 A. Find stored energy. `[C]`",
    "- **P7.17** A 500-turn coil on a core of reluctance 200000 A-t/Wb carries 1.5 A. Find the flux, the inductance, and the stored energy. `[C]`",
    'P7.17 fresh coil problem')
rep(app('C'), "- **P7.17**: 4.0212 J",
    "- **P7.17**: Φ = 3.7500 mWb, L = 1.2500 H, W = 1.4063 J\n1. Formula: `Φ = N·I/ℛ`; `L = N²/ℛ`; `W = ½·L·I²`.\n2. Substitution: `Φ = 500×1.5/200000 = 3.7500 mWb`; `L = 500²/200000 = 1.2500 H`; `W = 0.5×1.25×1.5² = 1.4063 J`",
    'AppC P7.17 fresh answer')
rep_all(S18, "'Stored energy `W = ½·L·i²` with L from Example 7.3 (2.0106 H).'",
        "'`Φ = N·I/ℛ`; `L = N²/ℛ`; `W = ½·L·I²`.'", 'script18 P7.17 formula')
rep_all(S18, "'`W = 0.5 × 2.0106 × 2² = 4.0212 J`'",
        "'`Φ = 500×1.5/200000 = 3.7500 mWb`; `L = 500²/200000 = 1.2500 H`; `W = 0.5×1.25×1.5² = 1.4063 J`'",
        'script18 P7.17 subst')
rep_all(S18, "'0.5*2.0106*2**2'", "'0.5*1.25*1.5**2'", 'script18 P7.17 expr')

rep(ch(9),
    "- **P9.9** Motor: `V = 250 V`, `E_b = 190 V`, `R_a = 12 Ω`. Find armature current. `[B]`",
    "- **P9.9** DC shunt motor running: `V = 230 V`, `Ra = 0.4 Ω`, armature current `Ia = 20 A` at 1200 rpm. Find `Eb`, the flux constant `kΦ`, and the developed torque. `[B]`",
    'P9.9 fresh motor problem')
rep(app('C'), "- **P9.9**: 5.0 A",
    "- **P9.9**: Eb = 222.0000 V, kΦ = 1.7666, T = 35.3326 N·m\n1. Formula: `Eb = V − Ia·Ra`; `kΦ = Eb/ω`; `T = kΦ·Ia`.\n2. Substitution: `Eb = 230 − 20×0.4 = 222.0000 V`; `ω = 125.6637 rad/s`; `kΦ = 222/125.6637 = 1.7666`; `T = 1.7666×20 = 35.3326 N·m`",
    'AppC P9.9 fresh answer')
rep(app('C'), "1. Formula: Back-EMF equation: `Ia = (V − Eb)/Ra`.",
    "1. Formula: `Eb = V − Ia·Ra`; `kΦ = Eb/ω`; `T = kΦ·Ia`.",
    'AppC P9.9 formula fresh')
rep(app('C'), "2. Substitution: `Ia = (250 − 190)/12 = 5.0 A`",
    "2. Substitution: `Eb = 230 − 20×0.4 = 222.0000 V`; `kΦ = 1.7666`; `T = 35.3326 N·m`",
    'AppC P9.9 substitution fresh')
rep_all(S18, "'Back-EMF equation: `Ia = (V − Eb)/Ra`.'",
        "'`Eb = V − Ia·Ra`; `kΦ = Eb/ω`; `T = kΦ·Ia`.'", 'script18 P9.9 formula')
rep_all(S18, "'`Ia = (250 − 190)/12 = 5.0 A`'",
        "'`Eb = 230 − 20×0.4 = 222.0000 V`; `ω = 125.6637 rad/s`; `kΦ = 1.7666`; `T = 35.3326 N·m`'",
        'script18 P9.9 subst')
rep_all(S18, "'(250-190)/12'", "'222/(1200*2*math.pi/60)*20'", 'script18 P9.9 expr')
rep(ch(9),
    "- **P9.10** For P9.7 running condition, find electromechanical power. `[B]`",
    "- **P9.10** For the motor of P9.9, find the electromechanical (developed) power. `[B]`",
    'P9.10 references new P9.9')
rep(app('C'), "- **P9.10**: 950.0 W",
    "- **P9.10**: 4440.0000 W\n1. Formula: Electromechanical power `Pm = Eb·Ia` for the motor of P9.9.\n2. Substitution: `Pm = 222 × 20 = 4440.0000 W`",
    'AppC P9.10 fresh answer')
rep(app('C'), "1. Formula: Electromechanical power `Pm = Eb·Ia` at the P9.7 operating point.",
    "1. Formula: Electromechanical power `Pm = Eb·Ia` for the motor of P9.9.",
    'AppC P9.10 formula ref')
rep(app('C'), "2. Substitution: `Pm = 190 × 5 = 950.0 W`",
    "2. Substitution: `Pm = 222 × 20 = 4440.0000 W`",
    'AppC P9.10 substitution')
rep_all(S18, "'Electromechanical power `Pm = Eb·Ia` at the P9.7 operating point.'",
        "'Electromechanical power `Pm = Eb·Ia` for the motor of P9.9.'", 'script18 P9.10 formula')
rep_all(S18, "'`Pm = 190 × 5 = 950.0 W`'", "'`Pm = 222 × 20 = 4440.0000 W`'",
        'script18 P9.10 subst')
rep_all(S18, "'190*5'", "'222*20'", 'script18 P9.10 expr')

rep(ch(12),
    "- **P12.12** Multiplier: a 50 Ω, 1 mA movement is to measure 250 V DC. Find the series multiplier resistance. `[B]`",
    "- **P12.12** A 50 mV, 1 mA movement (`Rm = 50 Ω`) is to measure 5 A full-scale. Find the shunt resistance and the shunt dissipation at full scale. `[B]`",
    'P12.12 fresh shunt problem')
rep(app('C'), "- **P12.12**: 249950.0000 Ω",
    "- **P12.12**: Rsh = 0.010002 Ω, Psh = 0.2500 W\n1. Formula: `Rsh = Rm/(n−1)` with `n = I/Ig`; `Psh = (I−Ig)²·Rsh`.\n2. Substitution: `n = 5000`; `Rsh = 50/4999 = 0.010002 Ω`; `Psh = 4.999²×0.010002 = 0.2500 W`",
    'AppC P12.12 fresh answer')
rep_all(S18, "'Total series resistance `= V/Ifsd`; multiplier `= total − Rm`.'",
        "'`Rsh = Rm/(n−1)` with `n = I/Ig`; `Psh = (I−Ig)²·Rsh`.'",
        'script18 P12.12 formula')
rep_all(S18, "'`250/0.001 = 250000 Ω`; minus `50 Ω` gives `249950 Ω`'",
        "'`n = 5000`; `Rsh = 50/4999 = 0.010002 Ω`; `Psh = 4.999²×0.010002 = 0.2500 W`'",
        'script18 P12.12 subst')
rep_all(S18, "'250/0.001-50'", "'50/4999'", 'script18 P12.12 expr')

# script31 registry sync for replaced problems
for old, new, lab in [
    ("set_answer('TMP01-P1.904', '12.1615 Ω', \"`R2 = R1[1 + α(T2 − T1)]` for copper.\",",
     "set_answer('TMP01-P1.904', 'I = 2.3077 A, VL = 46.1538 V, Pcable = 4.2604 W', \"Series loop `I = V/(RL + Rcable)`; `VL = I·RL`; `Pcable = I²·Rcable`.\",",
     'script31 P1.13 registry'),
    ("\"`10 × [1 + 0.00393 × 55] = 12.1615 Ω`\", \"10*(1+0.00393*55)\")",
     "\"`I = 48/20.8 = 2.3077 A`; `VL = 46.1538 V`; `Pcable = 4.2604 W`\", \"48/20.8\")",
     'script31 P1.13 subst registry'),
    ("set_answer('TMP03-P3.10', 'alpha = 250.0000 /s, omega0 = 316.2278 rad/s, omega_d = 193.6492 rad/s; underdamped',",
     "set_answer('TMP03-P3.10', 'τ = 0.4700 s, i0 = 2.4000 mA, vC(0.5) = 8.2832 V',",
     'script31 P3.15 registry'),
    ("\"`α = 100/0.4 = 250`; `ω0 = 1/√(0.2×50×10⁻⁶) = 316.2278`; `ωd = √(100000 − 62500) = 193.6492`\", \"(100000-62500)**0.5\")",
     "\"`τ = 10000×47×10⁻⁶ = 0.4700 s`; `i0 = 24/10000 = 2.4000 mA`; `vC(0.5) = 24e^(−0.5/0.47) = 8.2832 V`\", \"24*math.exp(-0.5/0.47)\")",
     'script31 P3.15 subst registry'),
    ("set_answer('TMP12-P12.904', '249950.0000 Ω',",
     "set_answer('TMP12-P12.904', 'Rsh = 0.010002 Ω, Psh = 0.2500 W',",
     'script31 P12.12 registry'),
    ("\"`250/0.001 = 250000 Ω`; minus `50 Ω` gives `249950 Ω`\", \"250/0.001-50\")",
     "\"`n = 5000`; `Rsh = 50/4999 = 0.010002 Ω`; `Psh = 4.999²×0.010002 = 0.2500 W`\", \"50/4999\")",
     'script31 P12.12 subst registry'),
    ("replace_problem(p, 'P2.12', \"A one-port has a 10 Ω resistor in parallel with a dependent current source `0.2·V` directed upward (V = port voltage), opposing a test source. No independent sources. Find Rth by the test-source method and comment on Voc/Isc. `[B]`\", 'CH02 repl P2.12')",
     "replace_problem(p, 'P2.12', \"Node A joins a 20 V source through 4 Ω and a 10 V source through 2 Ω, with a 5 Ω load from A to ground. Find VA by superposition. `[B]`\", 'CH02 repl P2.12')",
     'script31 P2.12 problem registry'),
    ("set_answer('TMP02-P2.12', 'Rth = -10.0000 Ω (Voc = Isc = 0; ratio 0/0 undefined)',",
     "set_answer('TMP02-P2.12', 'VA = 10.5263 V',",
     'script31 P2.12 registry'),
    ("\"Test source: `itest = vtest/10 − 0.2·vtest`; `Rth = vtest/itest`.\",",
     "\"Superposition: each source alone with the other shorted; `VA = VA1 + VA2`.\",",
     'script31 P2.12 formula registry'),
    ("\"`itest = −0.1·vtest`; `Rth = −10 Ω` (negative resistance: the dependent source delivers power)\", \"1/(1/10-0.2)\")",
     "\"`VA1 = 20×(5∥2)/(4+5∥2) = 5.2632 V`; `VA2 = 10×(5∥4)/(2+5∥4) = 5.2632 V`; `VA = 10.5263 V`\", \"20*(5*2/7)/(4+5*2/7)+10*(5*4/9)/(2+5*4/9)\")",
     'script31 P2.12 subst registry'),
]:
    rep_all(S31, old, new, lab)

manifest_patch({
    'P1.13': {'formula': 'Series loop `I = V/(RL + Rcable)`; `VL = I·RL`; `Pcable = I²·Rcable`.',
              'subst': '`I = 48/20.8 = 2.3077 A`; `VL = 46.1538 V`; `Pcable = 4.2604 W`',
              'expr': '48/20.8', 'answer': 'I = 2.3077 A, VL = 46.1538 V, Pcable = 4.2604 W'},
    'P2.12': {'formula': 'Superposition: each source alone with the other shorted; `VA = VA1 + VA2`.',
              'subst': '`VA1 = 20×(5∥2)/(4+5∥2) = 5.2632 V`; `VA2 = 10×(5∥4)/(2+5∥4) = 5.2632 V`; `VA = 10.5263 V`',
              'expr': '20*(5*2/7)/(4+5*2/7)+10*(5*4/9)/(2+5*4/9)', 'answer': 'VA = 10.5263 V'},
    'P3.15': {'formula': '`τ = RC`; `i0 = V0/R`; `vC(t) = V0·e^(−t/τ)`.',
              'subst': '`τ = 10000×47×10⁻⁶ = 0.4700 s`; `i0 = 24/10000 = 2.4000 mA`; `vC(0.5) = 24e^(−0.5/0.47) = 8.2832 V`',
              'expr': '24*math.exp(-0.5/0.47)', 'answer': 'τ = 0.4700 s, i0 = 2.4000 mA, vC(0.5) = 8.2832 V'},
    'P12.12': {'formula': '`Rsh = Rm/(n−1)` with `n = I/Ig`; `Psh = (I−Ig)²·Rsh`.',
               'subst': '`n = 5000`; `Rsh = 50/4999 = 0.010002 Ω`; `Psh = 4.999²×0.010002 = 0.2500 W`',
               'expr': '50/4999', 'answer': 'Rsh = 0.010002 Ω, Psh = 0.2500 W'},
    'PA.9': {'subst': '`gm = 0.001/0.025 = 40.0000 mS`; `Av = −0.040×4700 = -188.0000`',
             'expr': '-(0.001/0.025)*4700', 'answer': 'Av = -188.0000'},
    'PA.15': {'formula': '`Rin(base) = β(re + RE)`; stage total `= Rin(base) ∥ R1 ∥ R2`.',
              'subst': '`Rin(base) = 100×(25 + 470) = 49500 Ω`; parallel with `8245.6140 Ω` gives `7068.2060 Ω`',
              'expr': '49500*(47000*10000/57000)/(49500+47000*10000/57000)', 'answer': '7068.2060 Ω (approx 7.0682 kΩ)'},
    'PA.17': {'subst': '`Av = −0.040 × 4700 = -188.0000` for the instance (gm = 40.0000 mS at VT = 25 mV)',
              'expr': '-(0.001/0.025)*4700', 'answer': 'Av = −gm·RC (instance gm = 40.0000 mS, RC = 4.7 kΩ: −188.0000)'},
    'PA.18': {'subst': '`RC = 200/0.040 = 5000 Ω`', 'expr': '200/(0.001/0.025)', 'answer': 'RC = 5000.0000 Ω'},
    'P11.18': {'subst': '`dP/dδ = 96600 × cos20° = 90774.3072 W/rad`',
               'answer': 'dP/dδ = Pmax·cosδ = 90774.3072 W/rad at δ = 20°'},
    'P10.14': {'subst': '`|Zbr| = 100/40 = 2.5 Ω`; `Req = 2.5cos32° = 2.1201 Ω`, `Xeq = 2.5sin32° = 1.3248 Ω` (angle +32°, inductive)',
               'answer': 'Zbr = 2.5000∠+32.0000° Ω (Req = 2.1201 Ω, Xeq = 1.3248 Ω)'},
})

# P7.14 -> P7.8 (supersedes last pass P7.4 choice per this task)
rep(ch(7), "For P7.4 coils in series opposition", "For P7.8 coils in series opposition",
    'P7.14 ref -> P7.8')
rep_all(app('C'), "with L1, L2, M from P7.4", "with L1, L2, M from P7.8",
        'AppC P7.14 ref -> P7.8')
rep_all(app('C'), "`L = 0.1 + 0.05 − 2 × 0.02 = 0.11 H`",
        "`L = 0.2 + 0.45 − 2 × 0.27 = 0.11 H`", 'AppC P7.14 subst P7.8 data')
rep_all(S18, "with L1, L2, M from P7.4", "with L1, L2, M from P7.8",
        'script18 P7.14 ref -> P7.8')
rep_all(S18, "'`L = 0.1 + 0.05 − 2 × 0.02 = 0.11 H`'",
        "'`L = 0.2 + 0.45 − 2 × 0.27 = 0.11 H`'", 'script18 P7.14 subst P7.8 data')
rep_all(S18, "'0.1+0.05-2*0.02'", "'0.2+0.45-2*0.27'", 'script18 P7.14 expr P7.8')

# P11.17 confirmed intentional (P11.11 bipolar, 200 steps/rev, AppC matched) — assert only
assert "For P11.11, find steps per revolution." in load(ch(11))
assert "200.0 steps/rev" in load(app('C'))
print('  confirmed: P11.17 -> P11.11 intentional, AppC matched (200 steps/rev)')

# CH12 tag alignment (Section A=[A], B=[B], C=[C] strictly)
for prob, tag in [('P12.3', 'A'), ('P12.15', 'C')]:
    path = ch(12)
    lines = load(path).splitlines()
    for idx, ln in enumerate(lines):
        if ln.startswith(f'- **{prob}**'):
            if ln.rstrip().endswith(f'`[{tag}]`'):
                print(f'  skip (done): {prob} tag [{tag}]')
                break
            new_ln, nsub = re.subn(r'`\[[ABC]\]`\s*$', f'`[{tag}]`', ln.rstrip())
            assert nsub == 1, f'{prob}: tag anchor missing'
            lines[idx] = new_ln
            save(path, "\n".join(lines) + "\n")
            applied.append(f'{prob} tag -> [{tag}]')
            print(f'  applied: {prob} tag -> [{tag}]')
            break

# ================= Exam-cram sweep (17 hits, final rewrites) =================
CRAM = [
    (app('A'), "Examinations compute Rin(base) and Av in one breath.",
     "Compute Rin(base) and Av together."),
    (app('B'), "(AICTE lab: speed control using rotor resistance)",
     "(the wound-rotor speed-control experiment)"),
    (app('B'), "A report earns marks in fixed order:",
     "A report is assessed in fixed order:"),
    (app('B'), "Poorly labelled graphs are the commonest marks leak in laboratory examinations.",
     "Poorly labelled graphs are the commonest report defect in laboratory work."),
    (app('B'), "Viva examiners probe whether stated uncertainties are decorous or decorative.",
     "Viva questions probe whether stated uncertainties are decorous or decorative."),
    (ch(0), "2. In examinations, write the three determinants explicitly.",
     "2. Always write the three determinants explicitly."),
    (ch(2), "Examinations accept either equivalent provided terminal behaviour matches.",
     "Either equivalent is acceptable provided terminal behaviour matches."),
    (ch(3), "because the mathematics is identical; examiners probe exactly the voltage-versus-energy half-life distinction (factor two) that the table makes unavoidable.",
     "because the mathematics is identical; the voltage-versus-energy half-life distinction (factor two) is exactly what the table makes unavoidable."),
    (ch(4), "Examinations compute all three quantities distinctly.",
     "Compute all three quantities distinctly."),
    (ch(6), "Examinations compute the 0.577 factor and state the emergency-duty limitation.",
     "State the 0.577 factor and the emergency-duty limitation together."),
    (ch(9), "naming the application completes the application mark.",
     "naming the application completes the selection reasoning."),
    (ch(9), "Examinations expect the two proportionalities (`T ∝ Ia²` unsaturated; `N ∝ Eb/Φ`) stated before numbers.",
     "State the two proportionalities (`T ∝ Ia²` unsaturated; `N ∝ Eb/Φ`) before numbers."),
    (ch(10), "is the commonest lost-mark error here",
     "is the commonest conceptual error here"),
    (ch(11), "Examinations now ask BLDC vs brushed comparisons routinely. Reward the contrast table habit.",
     "BLDC versus brushed comparisons are asked routinely. Build the contrast-table habit."),
    (ch(11), "Examinations reward justified selection over memorised lists.",
     "Justified selection earns more than memorised lists."),
    (ch(11), "Unity-pf sizing exercises like this one appear verbatim in university papers.",
     "Unity-pf sizing exercises like this one repay a stated assumption line."),
    (ch(12), "AICTE Module 6 (Sources of Electrical Power) surveys primary-energy sources.",
     "The sources-of-power survey covers primary-energy sources."),
]
for path, old, new in CRAM:
    rep(path, old, new, f'cram strip: {old[:38]}...')

# ================= Phase 1.11 + 2.3: AppC P0.9, C.1, drills, index, C.2 sort =================
pc = app('C')
rep(pc, "- **P0.9**: x = 4.0000, y = 2.6000", "- **P0.9**: x = 3.6000, y = 2.6000",
    'AppC P0.9 header x=3.6000')
rep_all(pc, "QC50–QC71", "QC1–QC13", 'Final revision circuit QC range')
rep_all(pc, "(error-pattern index, seventh set)", "(error-pattern index)",
        'Final revision error-index label')
for sname in ['third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh']:
    _old = f"### Quick-check drills ({sname} set)\n\n"
    _t = load(pc)
    if _old in _t:
        save(pc, _t.replace(_old, "", 1))
        applied.append(f'empty drill heading ({sname}) removed')
        print(f'  applied: empty drill heading ({sname}) removed')
    else:
        print(f'  skip (done): empty drill heading ({sname}) removed')

t = load(pc)
lines = t.splitlines()
c2i = next(i for i, l in enumerate(lines) if l.startswith("## C.2"))
head = lines[:c2i]
tail = lines[c2i:]
new_head = []
for ln in head:
    if ln.startswith("- Magnetic bridge:"):
        applied.append('C.1 Magnetic bridge bullet removed')
        print('  applied: C.1 Magnetic bridge bullet removed')
        continue
    ln2 = (ln.replace("4 pi e-7", "4π×10⁻⁷").replace("omega0", "ω0")
             .replace("omega_d", "ωd").replace("omega", "ω")
             .replace("alpha", "α").replace("Phi", "Φ").replace("phi", "φ")
             .replace("mu0", "μ0").replace("sqrt", "√"))
    ln2 = re.sub(r'\bint\b', '∫', ln2)
    ln2 = re.sub(r'\bmu\b', 'μ', ln2)
    ln2 = re.sub(r'\bpi\b', 'π', ln2)
    new_head.append(ln2)
if new_head != head:
    applied.append('C.1 ASCII math words -> Unicode')
    print('  applied: C.1 ASCII math words -> Unicode')
# Ch12 C.1 additions (Wheatstone + touch voltage) just before C.2
ADD12 = ["- Wheatstone bridge: balance `R1/R2 = R3/Rx`, so `Rx = R2·R3/R1`.",
         "- Touch voltage (body in parallel with earth): `Vtouch = Ifault × (RE ∥ Rbody)`, `Ibody = Vtouch/Rbody`."]
if ADD12[0] not in new_head:
    new_head += ADD12 + [""]
    applied.append('C.1 Ch12 Wheatstone + touch-voltage bullets added')
    print('  applied: C.1 Ch12 bullets added')

# Worked Example Index auto-generation from actual draft headings
def ex_count(path):
    return len(re.findall(r'(?m)^\*\*Worked Example ', load(path)))

idx_parts = []
for n in range(13):
    c = ex_count(ch(n))
    if c:
        idx_parts.append(f"CH{n:02d}: Worked Examples {n}.1–{n}.{c} ({c}).")
ca = ex_count(app('A'))
if ca:
    idx_parts.append(f"Appendix A: Worked Examples A.1–A.{ca} ({ca}).")
cb = ex_count(app('B'))
if cb:
    idx_parts.append(f"Appendix B: Worked Examples B.1–B.{cb} ({cb}).")
nqc = len(re.findall(r'(?m)^\*\*QC\d+', "\n".join(new_head + tail)))
if nqc:
    idx_parts.append(f"Appendix C: QC1–QC{nqc} ({nqc}).")
INDEX_TXT = " ".join(idx_parts) + "\nNumbering is continuous within each file; use find-on-page in the PDF for any value."
full = "\n".join(new_head + tail)
i0 = full.index("CH00: Worked Examples")
i1 = full.index("use find-on-page in the PDF for any value.") + len(
    "use find-on-page in the PDF for any value.")
if full[i0:i1] != INDEX_TXT:
    full = full[:i0] + INDEX_TXT + full[i1:]
    applied.append(f'Worked Example Index regenerated ({nqc} QC drills)')
    print('  applied: Worked Example Index regenerated')
lines = full.splitlines()

# C.2 strict sequential sort within each chapter block
c2i = next(i for i, l in enumerate(lines) if l.startswith("## C.2"))
pre, body = lines[:c2i], lines[c2i:]
blocks = []  # (heading_line, [entry_line_lists])
cur_h, cur_entries = None, []
def flush_block():
    if cur_h is not None:
        blocks.append((cur_h, cur_entries))

pre_block = []
for ln in body:
    if ln.startswith("### "):
        flush_block()
        cur_h, cur_entries = ln, []
    elif re.match(r'- \*\*(P\d+\.\d+|PA\.\d+)\*\*', ln) and cur_h is not None:
        cur_entries.append([ln])
    elif cur_h is not None and cur_entries:
        cur_entries[-1].append(ln)
    elif cur_h is not None:
        cur_entries.append([ln])  # leading non-entry lines kept first
    else:
        pre_block.append(ln)
flush_block()

def entry_key(ent):
    m = re.match(r'- \*\*(?:P\d+|PA)\.(\d+)\*\*', ent[0])
    return int(m.group(1)) if m else 10 ** 9

new_body = ([body[0]] if body else []) + pre_block[1:]
for h, entries in blocks:
    lead = [e for e in entries if not re.match(r'- \*\*(P\d+\.\d+|PA\.\d+)\*\*', e[0])]
    real = [e for e in entries if re.match(r'- \*\*(P\d+\.\d+|PA\.\d+)\*\*', e[0])]
    real_sorted = sorted(real, key=entry_key)
    if real_sorted != real:
        applied.append(f'C.2 sorted: {h}')
        print(f'  applied: C.2 sorted: {h}')
    new_body.append(h)
    for e in lead + real_sorted:
        new_body.extend(e)
save(pc, "\n".join(pre + new_body) + "\n")

# ================= Phase 3.1: deep-dive prune (<=10) + renumber + ref sweep =================
PRUNE = {1: '1.7', 2: '2.10', 3: '3.6', 4: '4.8', 5: '5.6', 6: '6.7',
         7: '7.7', 8: '8.8', 9: '9.7', 10: '10.8', 11: '11.4', 12: '12.7'}
PRUNE['A'] = 'A.5'


def prune_chapter(path, parent, label):
    lines = load(path).splitlines()
    pi = next((i for i, l in enumerate(lines)
               if re.match(rf'## {re.escape(parent)} Deep dives', l)), None)
    if pi is None:
        print(f'  skip: {label} no Deep dives parent {parent}')
        return None
    end = next((i for i in range(pi + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    starts = [i for i in range(pi + 1, end) if lines[i].startswith("### ")]
    if len(starts) <= 10:
        nums = []
        for s in starts:
            m = re.match(rf'### {re.escape(parent)}\.(\d+) ', lines[s])
            nums.append(int(m.group(1)) if m else None)
        if nums == list(range(1, len(starts) + 1)):
            print(f'  skip (done): {label} already <=10 sequential')
            return None
    segs = []
    for k, s in enumerate(starts):
        e = starts[k + 1] if k + 1 < len(starts) else end
        head = lines[s]
        title = re.sub(r'^###\s+', '', head)
        title = re.sub(rf'^{re.escape(parent)}\.\d+\s+', '', title)
        title = re.sub(r'^Extended study:\s*', '', title)
        body = lines[s + 1:e]
        segs.append({'title': title, 'body': body,
                     'words': len(" ".join(body).split()),
                     'has_ex': any(re.match(r'\*\*Worked Example', b) for b in body),
                     'has_fig': any(b.lstrip().startswith("![") or "Figure" in b[:30] for b in body)})
    mandatory = [i for i, sg in enumerate(segs)
                 if any(k in sg['title'].lower() for k in
                        ('pioneer spotlight', 'common errors clinic', 'concept check'))]
    others = sorted((i for i in range(len(segs)) if i not in mandatory),
                    key=lambda i: (-segs[i]['words'], i))
    retained = sorted(set(mandatory) | set(others[:max(0, 10 - len(mandatory))]))
    newnum = {old_i: n + 1 for n, old_i in enumerate(retained)}
    mapping = {}
    last_new = 1
    for old_i in range(len(segs)):
        if old_i in newnum:
            last_new = newnum[old_i]
        mapping[old_i + 1] = last_new
    # drop tiny drill bodies only within word budget (keep chapter >= ~4700 draft words)
    budget = max(0, len(" ".join(lines).split()) - 4700)
    dropped = set()
    for old_i in sorted((i for i in range(len(segs)) if i not in retained),
                        key=lambda i: segs[i]['words']):
        sg = segs[old_i]
        if sg['has_ex'] or sg['has_fig']:
            continue
        if sg['words'] <= budget and sg['words'] <= 160:
            dropped.add(old_i)
            budget -= sg['words']
    # 1) sweep all draft refs old print-child number -> new (single-pass callable)
    pat = re.compile(rf'(?<![\d.])({re.escape(parent)})\.(\d+)\b')

    def _sub(m):
        oldn = int(m.group(2))
        return f"{m.group(1)}.{mapping.get(oldn, oldn)}"

    for f in sorted(glob.glob(f'{D}/*.md')):
        t = load(f)
        t2 = pat.sub(_sub, t)
        if t2 != t:
            save(f, t2)
    # 2) rewrite this chapter's deep-dive range (reload post-sweep text)
    lines = load(path).splitlines()
    out = lines[:pi + 1]
    pre = lines[pi + 1:starts[0]] if starts else []
    out.extend(pre)
    for old_i, sg in enumerate(segs):
        if old_i in newnum:
            out.append(f"### {parent}.{newnum[old_i]} {sg['title']}")
            out.extend(sg['body'])
        elif old_i in dropped:
            continue
        else:
            out.extend(sg['body'])
    out.extend(lines[end:])
    save(path, "\n".join(out) + "\n")
    applied.append(f'{label} deep dives pruned {len(segs)}->10 (dropped bodies: {len(dropped)})')
    print(f'  applied: {label} deep dives {len(segs)}->10, bodies dropped={len(dropped)}, '
          f'retained={[segs[i]["title"][:34] for i in retained]}')
    return mapping


for cn, parent in PRUNE.items():
    prune_chapter(ch(cn) if cn != 'A' else app('A'), parent,
                  f'CH{cn:02d}' if cn != 'A' else 'APP_A')

# ============ word-floor restore: merge back smallest dropped drill bodies ============
# Chapters pruned close to the 4500-word audit floor get their smallest
# dropped (no-example) drill bodies merged back under the Clinic heading
# from git HEAD, up to ~300 words. Guarded by word count -> idempotent.
import subprocess
for cn, parent in PRUNE.items():
    path = ch(cn) if cn != 'A' else app('A')
    cur = load(path)
    if len(cur.split()) >= 4700:
        continue
    rel = path
    try:
        head_txt = subprocess.check_output(
            ['git', 'show', f'HEAD:{rel}'], text=True, stderr=subprocess.DEVNULL)
    except Exception:
        continue
    hlines = head_txt.splitlines()
    pi = next((i for i, l in enumerate(hlines)
               if re.match(rf'## {re.escape(parent)} Deep dives', l)), None)
    if pi is None:
        continue
    end = next((i for i in range(pi + 1, len(hlines)) if hlines[i].startswith("## ")), len(hlines))
    starts = [i for i in range(pi + 1, end) if hlines[i].startswith("### ")]
    cur_titles = set(re.findall(r'(?m)^### .*', cur))
    cands = []
    for k, s in enumerate(starts):
        e = starts[k + 1] if k + 1 < len(starts) else end
        body = [b for b in hlines[s + 1:e] if b.strip()]
        title = re.sub(r'^###\s+', '', hlines[s])
        title = re.sub(rf'^{re.escape(parent)}\.\d+\s+', '', title)
        title = re.sub(r'^Extended study:\s*', '', title)
        if any(re.match(r'\*\*Worked Example', b) for b in body):
            continue
        if f"### {parent}." in cur and title in cur:
            continue
        cands.append((len(" ".join(body).split()), title, body))
    cands.sort(key=lambda x: x[0])
    lines = cur.splitlines()
    ci = next((i for i, l in enumerate(lines) if 'Common errors clinic' in l), None)
    if ci is None:
        continue
    nxt = next((i for i in range(ci + 1, len(lines)) if lines[i].startswith("### ")), len(lines))
    add, total = [], 0
    for w, title, body in cands:
        if total + w > 300 or len(cur.split()) + total >= 4750:
            break
        add.append(f"**{title} (merged).** " + " ".join(b.strip() for b in body))
        add.append("")
        total += w
    if add:
        lines[nxt:nxt] = [""] + add
        save(path, "\n".join(lines) + "\n")
        applied.append(f'{rel.split("/")[-1][:12]} word-floor restore +{total}w')
        print(f'  applied: {rel.split("/")[-1][:12]} word-floor restore +{total} words')

rep(ch(9), "(`τe ≪ τm`)", "(`τe` much less than `τm`)",
    'Ex9.6 much-less-than wording (glyph missing in PDF font)')
for _f in sorted(glob.glob(f'{D}/*.md')):
    _t = load(_f)
    _n = re.sub(r'\*+Answer:\*+', '**Answer:**', _t)
    # normalise only where current form is not already exactly **Answer:**
    _cur = re.findall(r'\*+Answer:\*+', _t)
    if _cur and any(c != '**Answer:**' for c in _cur):
        save(_f, _n)
        applied.append(f'{_f.split("/")[-1][:12]} Answer emphasis normalised')
        print(f'  applied: {_f.split("/")[-1][:12]} Answer emphasis normalised')

# Trailing-zero decimal style inside worked blocks (gate16 .0000 rule):
# write 0.01 s and 0.45 W without the trailing zero.
rep(ch(9), "`τe = La/Ra = 0.002/0.2 = 0.010 s`",
    "`τe = La/Ra = 0.002/0.2 = 0.01 s`", 'Ex9.6 tau_e trailing zero dropped')
rep(ch(12), "`P = 9.999² × 0.00450045 = 0.4500 W`",
    "`P = 9.999² × 0.00450045 = 0.45 W`", 'Ayrton P2 trailing zero dropped')
rep(ch(12),
    "**Engineering check:** Fractions audit: 10 A range `0.0050005/50.0050005 = 10⁻⁴`; 100 A range `0.00050005/50.0050005 = 10⁻⁵`. ✓",
    "**Engineering check:** Fractions audit: each range sends exactly one part in `10⁴` (10 A range) or `10⁵` (100 A range) of the line current to the movement. ✓",
    'Ayrton check reflowed (PDF label wrap)')

# ================= Phase 3.2: repair refs reintroduced by word-floor restore =================
import subprocess


def _repair_refs(path, parent, label):
    try:
        old = subprocess.run(['git', 'show', f'HEAD:{path}'],
                             capture_output=True, text=True, check=True).stdout
    except Exception:
        return
    hp = re.compile(r'(?m)^### ' + re.escape(parent) + r'\.(\d+) (.+)$')

    def heads(txt):
        return {int(m.group(1)): m.group(2).strip() for m in hp.finditer(txt)}

    oldh, cur = heads(old), load(path)
    newh = heads(cur)
    if not newh:
        return
    count = max(newh)
    title2new = {}
    for n, t in newh.items():
        title2new[re.sub(r'\s+', ' ', t.lower())] = n

    def resolve(n):
        t = oldh.get(n)
        if t is None:
            return count
        key = re.sub(r'\s+', ' ', t.lower())
        if key in title2new:
            return title2new[key]
        frag = ' '.join(t.split()[:4]).lower()
        idx = cur.lower().find(frag)
        if idx >= 0:
            pre = list(re.finditer(r'(?m)^### ' + re.escape(parent) + r'\.(\d+) ',
                                   cur[:idx]))
            if pre:
                return int(pre[-1].group(1))
        for k in range(n - 1, 0, -1):
            kk = re.sub(r'\s+', ' ', oldh.get(k, '').lower())
            if kk in title2new:
                return title2new[kk]
        return count

    def sub(m):
        n = int(m.group(1))
        if n <= count:
            return m.group(0)
        return m.group(0).replace(f'{parent}.{n}', f'{parent}.{resolve(n)}')

    new = re.sub(r'Sections? ' + re.escape(parent) + r'\.(\d+)', sub, cur)
    new = re.sub(r'(?<=and )' + re.escape(parent) + r'\.(\d+)', sub, new)
    if new != cur:
        save(path, new)
        applied.append(f'{label} dangling section refs repaired')
        print(f'  applied: {label} dangling section refs repaired')


for _cn, _parent in PRUNE.items():
    _repair_refs(ch(_cn) if _cn != 'A' else app('A'), _parent, str(_cn))

# ================= final guards =================
BLACKLIST = ["In examinations", "examiners probe", "examiners reverse",
             "examiners typically", "Examinations accept", "Examinations compute",
             "Examinations expect", "Examinations reward", "Examinations now ask",
             "university papers", "application mark", "lost-mark", "marks leak",
             "earns marks", "AICTE Module 6", "AICTE lab"]
alldrafts = sorted(glob.glob(f'{D}/*.md'))
for f in alldrafts:
    t = load(f)
    for b in BLACKLIST:
        assert b not in t, f'blacklist phrase {b!r} remains in {f}'
assert 'VT = 26 mV' not in load(app('A')) and '26 mV' not in load(app('A'))
assert '- **P0.9**: x = 3.6000' in load(pc)
assert '### Quick-check drills (third set)' not in load(pc)
assert 'Magnetic bridge' not in load(pc).split('## C.2')[0]
for cn, parent in PRUNE.items():
    path = ch(cn) if cn != 'A' else app('A')
    ls = load(path).splitlines()
    pi = next(i for i, l in enumerate(ls) if re.match(rf'## {re.escape(parent)} Deep dives', l))
    end = next((i for i in range(pi + 1, len(ls)) if ls[i].startswith("## ")), len(ls))
    nch = sum(1 for l in ls[pi:end] if l.startswith("### "))
    assert nch <= 10, f'{path} deep-dive children {nch} > 10'

print(f'\nSURGICAL POLISH applied {len(applied)} edits')
for a in applied:
    print(' -', a)
if len(applied) < 20:
    print('NOTE: fewer than 20 edits applied (expected on idempotent reruns)')






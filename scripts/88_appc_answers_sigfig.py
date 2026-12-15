#!/usr/bin/env python3
"""88: rebuild AppC C.2 entries for CH01-06 in new numbering; sig-fig sweeps."""
import pathlib, re, math
from decimal import Decimal

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
APPC = D / "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"
FILES = {1: "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md", 2: "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md",
         3: "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md", 4: "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md",
         5: "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md", 6: "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"}
OLDORDER = {1: [i for i in range(1, 22) if i not in (8, 9)],
            2: list(range(1, 23)), 3: list(range(1, 22)), 4: list(range(1, 22)),
            5: [1,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,"BODE","RLC",21],
            6: [1,2,3,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,"PU","FORT",21]}

# --- independently computed answers for the four new problems + P4.21 -------------
import cmath
wb = 2 * math.pi * 1000; x = 10000 / 1000
H = 1 / (1 + 1j * x)
ANS = {"BODE": f"exact |H| = 0.0995 (−20.0 dB), phase −84.3°; asymptote −20 dB (one decade past fc)",
       "RLC": None, "PU": None, "FORT": "V0 = 20∠−60° V, V1 = 210∠0° V, V2 = 20∠60° V; the earth-fault event is the zero-sequence (earth-return) component, with negative sequence braking induction rotors"}
assert abs(abs(H) - 0.0995037) < 1e-6 and abs(math.degrees(cmath.phase(H)) + 84.2894) < 1e-3
w0 = 1 / math.sqrt(0.01 * 1e-5); zeta = 6.32 / (2 * math.sqrt(0.01 / 1e-5))
wpk = w0 * math.sqrt(1 - 2 * zeta ** 2); hpk = 1 / (2 * zeta * math.sqrt(1 - zeta ** 2))
assert abs(w0 - 3162.28) < 0.01 and abs(hpk - 5.0288) < 0.002
ANS["RLC"] = f"ω0 = 3160 rad/s, ζ = 0.0999, Q0 = 5.00; peaks (ζ < 1/√2): ω_peak = 3130 rad/s, |H|max = 5.03 (+14.0 dB)"
zpu = 0.10 * 100 / 5; ib = 100e6 / (math.sqrt(3) * 11000); iff = (1 / zpu) * ib
assert abs(zpu - 2.0) < 1e-12 and abs(iff - 2624.3) < 0.5
ANS["PU"] = "Z = 2.00 pu on the 100 MVA base; fault level 50.0 MVA; I_fault = 2.62 kA"
# P4.21 recompute (grid-verified peak)
R, L = 20.0, 0.2; w = 2 * math.pi * 50
Z = R + 1j * w * L; mag = 230 / abs(Z) * math.sqrt(2); phi = math.degrees(cmath.phase(Z))
K = -mag * math.cos(math.radians(-90 - phi))
best = (0, 0)
for n in range(200001):
    tt = n * 1e-7
    val = mag * math.cos(w * tt + math.radians(-90 - phi)) + K * math.exp(-tt * R / L)
    if val > best[0]: best = (val, tt)
assert abs(best[0] - 6.8794) < 0.002 and abs(best[1] * 1000 - 8.61) < 0.02, best
P421 = f"peak asymmetric current 6.88 A at 8.61 ms (steady-state peak {mag:.2f} A); source 230∠−90° V cosine-reference switched at voltage zero, τ = 10.0 ms"

# --- rebuild C.2 blocks --------------------------------------------------------------
t = APPC.read_text()
for chap in range(1, 7):
    heads = list(re.finditer(rf"(?m)^### Chapter {chap} problems$", t))
    assert len(heads) == 1
    s = heads[0].end()
    e = t.index("\n### ", s)
    block = t[s:e]
    entries = dict()
    for m in re.finditer(r"(?m)^- \*\*P\d+\.(\d+)\*\*: ?(.*)$", block):
        entries[int(m.group(1))] = m.group(2).strip()
    olds = OLDORDER[chap]
    assert len(olds) == (19 if chap == 1 else 22 if chap == 2 else 21), (chap, len(olds))
    new_lines = [""]
    for rank, old in enumerate(olds, 1):
        if isinstance(old, int):
            assert old in entries, (chap, old)
            ans = P421 if (chap, old) == (4, 21) else entries[old]
        else:
            ans = ANS[old]
        new_lines.append(f"- **P{chap}.{rank}**: {ans}")
    new_lines.append("")
    t = t[:s] + "\n" + "\n".join(new_lines) + t[e + 1:]
APPC.write_text(t)
print("AppC C.2 rebuilt")

# --- significant-figure sweeps ---------------------------------------------------------
def whitelist(v):
    for k in range(1, 2001):
        if abs(v - k * math.pi) < 6e-5 or abs(v - k * math.sqrt(2)) < 6e-5:
            return True
    r = v / (math.pi / math.sqrt(2))
    return abs(r - round(r)) < 2e-3 and round(r) >= 1

def fmt3(v):
    s = format(v, ".3g")
    return format(Decimal(s), "f")

TOK = re.compile(r"(?<![\d.])(\d+\.\d+)(?![\d])")
def sig(tok):
    return len(tok.replace(".", "").lstrip("0"))

def sweep(text, min_sig):
    def rep(m):
        tok = m.group(1); v = float(tok)
        if whitelist(v):
            return tok
        if sig(tok) >= min_sig or len(tok.split(".")[1]) >= 6:
            return fmt3(v)
        return tok
    return TOK.sub(rep, text)

for chap, fname in FILES.items():
    p = D / fname; p.write_text(sweep(p.read_text(), 6))
t = APPC.read_text()
s = t.index("### Chapter 1 problems"); e = t.index("### Chapter 7 problems")
APPC.write_text(t[:s] + sweep(t[s:e], 5) + t[e:])
print("88 DONE")

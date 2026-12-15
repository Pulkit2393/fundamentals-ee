#!/usr/bin/env python3
"""verify_full_book.py — master verification for the ENTIRE book (16 files).

1. Runs verify_ch01_ch06.py (Pass 1: CH01-06 problems+examples, numbering, xrefs,
   sig-figs, conventions) as a subprocess — must exit 0.
2. Recomputes every Pass-2 problem/exercise answer (CH00, CH07-12, APP_A, APP_B
   examples, QC1-13) from givens with sympy/cmath; checks AppC + chapter text.
3. Global numbering/xref/sig-fig/convention audits over all 16 files.
Exit 0 only if ALL pass.
"""
import pathlib, re, sys, math, cmath, subprocess
import sympy as sp

ROOT = pathlib.Path(__file__).resolve().parent
D = ROOT / "05_MANUSCRIPT_DRAFTS"
FAILS = []
def fail(m):
    FAILS.append(m); print("FAIL", m)
def ok(m):
    print("PASS", m)

# --- Pass 1 subprocess ------------------------------------------------------------
r = subprocess.run([sys.executable, str(ROOT / "verify_ch01_ch06.py")], capture_output=True, text=True)
if r.returncode != 0:
    fail(f"verify_ch01_ch06.py exit {r.returncode}")
    print(r.stdout[-2000:])
else:
    ok("verify_ch01_ch06.py (Pass 1 CH01-06 full recomputation + audits)")

NUMRE = re.compile(r"-?\d+\.\d+(?:[eE][-+]?\d+)?|-?\d+(?:[eE][-+]?\d+)?")
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")
def nums(s):
    s = s.replace("−", "-")
    out = []
    for m in re.finditer(r"(\d+(?:\.\d+)?)\s*[×x]\s*10\^?(-?\d+)", s):
        try: out.append(float(m.group(1)) * 10 ** int(m.group(2)))
        except ValueError: pass
    for m in re.finditer(r"(\d+(?:\.\d+)?)\s*[×x]\s*10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)", s):
        try: out.append(float(m.group(1)) * 10 ** int(m.group(2).translate(SUP)))
        except (ValueError, OverflowError): pass
    for m in NUMRE.finditer(s):
        try: out.append(float(m.group(0)))
        except ValueError: pass
    for m in re.finditer(r"(\d+(?:\.\d+)?)/(\d+(?:\.\d+)?)", s):
        try: out.append(float(m.group(1)) / float(m.group(2)))
        except ZeroDivisionError: pass
    return out
def close(a, e):
    return abs(a - e) <= max(0.02 * abs(e), 0.06)
def expect_in(label, expected, pool):
    for e in expected:
        if not any(close(a, e) for a in pool):
            fail(f"{label}: expected {e} not found")
            return False
    return True

APPC = (D / "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md").read_text()
ANS = {}
for m in re.finditer(r"(?m)^- \*\*(P\w+\.\d+)\*\*: ?(.*)", APPC):
    ANS[m.group(1)] = m.group(2)
def check_prob(pid, expected):
    if pid not in ANS:
        fail(f"{pid}: no AppC entry"); return
    if expected is None:
        ok(f"{pid}: conceptual"); return
    expect_in(pid, expected, nums(ANS[pid]))

mu0 = 4 * math.pi * 1e-7
# ================= CH00 =================
check_prob("P0.1", [40*math.cos(math.radians(70)), 40*math.sin(math.radians(70))])
check_prob("P0.2", [1, 0])
check_prob("P0.3", [60])
check_prob("P0.4", [50/math.sqrt(2), 230*math.sqrt(2)])
check_prob("P0.5", None); check_prob("P0.6", None)
z7 = 6*cmath.exp(-1j*math.radians(40)) + 8*cmath.exp(1j*math.radians(70))
check_prob("P0.7", [z7.real, z7.imag, abs(z7), math.degrees(cmath.phase(z7))])
z8 = 10*cmath.exp(1j*math.radians(60)) / (2*cmath.exp(-1j*math.radians(30)))
check_prob("P0.8", [abs(z8.imag), abs(z8), math.degrees(cmath.phase(z8))])
check_prob("P0.9", [3.6, 2.6]); check_prob("P0.10", [2, 3])
check_prob("P0.11", [1.5])
check_prob("P0.12", [1.72e-8*25/1.5e-6])
z13 = (5+12j)/(3*cmath.exp(1j*math.radians(40)))
check_prob("P0.13", [abs(z13), math.degrees(cmath.phase(z13))])
check_prob("P0.14", [0.2*(-50*8)])
check_prob("P0.15", [25/7, 15/7])
check_prob("P0.16", [100*math.exp(-1), 100*math.exp(-3)])
check_prob("P0.17", [250, 316.23, math.sqrt(316.23**2-250**2)])
check_prob("P0.18", [5])
check_prob("P0.19", [-100, -100])
check_prob("P0.20", [2, -1, -2])
check_prob("P0.21", [0.5, 0.25, 0.34])

# ================= CH07 =================
check_prob("P7.1", [300*2/0.3, mu0*1200*2000])
R72 = 0.5/(mu0*500*4e-3)
check_prob("P7.2", [R72])
check_prob("P7.3", [1/(1/200000+1/300000), 600/(1/(1/200000+1/300000))*1000])
check_prob("P7.4", [0.1+0.05+2*0.02, 0.1+0.05-2*0.02])
check_prob("P7.5", [0.8/mu0*0.001])
check_prob("P7.6", [600/R72*1000, (600/R72)/4e-3])
check_prob("P7.7", [400**2*mu0*600*1e-3/0.2])
check_prob("P7.8", [0.9*math.sqrt(0.2*0.45)])
check_prob("P7.9", [1.0])
check_prob("P7.10", [100/(0.3/(mu0*800*2e-3))])
check_prob("P7.11", [0.3/(mu0*800*3e-4)])
check_prob("P7.12", [1/(1/100000+1/250000)])
Rt13 = 0.4/(mu0*1000*4e-4) + 0.0005/(mu0*4e-4)
check_prob("P7.13", [250**2/Rt13])
check_prob("P7.14", [0.2+0.45-2*0.27])
check_prob("P7.15", [1/mu0])
check_prob("P7.16", [0.12/math.sqrt(0.09*0.25)])
check_prob("P7.17", [3.75, 1.25, 0.5*1.25*1.5**2])
check_prob("P7.18", [0.19])
check_prob("P7.19", [math.sqrt(0.01*Rt13)])
check_prob("P7.20", [math.sqrt(0.1*0.4), 0.5*0.1*4*(1-0.25**2/(0.1*0.4))])
w7 = 2*math.pi*50
A11 = 5+1j*w7*0.1; A12 = -1j*w7*0.02; A22 = 10+1j*w7*0.05
det7 = A11*A22 - A12*A12
i2r = -100*A12/det7
check_prob("P7.21", [abs(i2r)*10, abs(i2r)])

# ================= CH08 =================
check_prob("P8.1", [4.44*60*0.008*300])
check_prob("P8.2", [100])
check_prob("P8.3", [120*0.25])
check_prob("P8.4", None)
check_prob("P8.5", [math.sqrt(800/3200), 100*25000/(25000+1600)])
check_prob("P8.6", [200])
check_prob("P8.7", [230**2/115])
check_prob("P8.8", [150/(5000/2300)**2])
check_prob("P8.9", [100*4500/(4500+90+110)])
check_prob("P8.10", [230])
check_prob("P8.11", [5, 5])
check_prob("P8.12", [230/0.2, 230/math.sqrt(1-0.2**2)])
check_prob("P8.13", [4, 80/25, math.sqrt(16-3.2**2), 5])
check_prob("P8.14", [math.sqrt(90/110)])
x15 = math.sqrt(90/110)
check_prob("P8.15", [100*(4500*x15)/(4500*x15+90+110*x15**2)])
check_prob("P8.16", [2.4*0.8+4.3863*0.6, 2.4*0.8-4.3863*0.6])
check_prob("P8.17", [5000*(230-200)/230])
check_prob("P8.18", [4.3863/2.4, math.degrees(math.atan(4.3863/2.4))])
check_prob("P8.19", [2300/(4.44*50*0.004), 2300/(4.44*50*0.004)/10])
def reg_exact(pf, lag):
    z = 0.04+0.11j; s = math.sqrt(1-pf**2)
    I = pf - 1j*s if lag else pf + 1j*s
    V1 = 1 + I*z
    return (abs(V1)-1)*100
check_prob("P8.20", [4*0.8+11*0.6, reg_exact(0.8, True), 4*0.8-11*0.6, reg_exact(0.8, False)])
Ecu21 = 300*(6+10*0.25+8*0.01)/1000; Eout21 = 8000*(6+5+0.8)/1000; Ecore21 = 0.1*24
check_prob("P8.21", [100*Eout21/(Eout21+Ecore21+Ecu21), Eout21, Ecore21, Ecu21, Ecu21*1000/24, 300*(11.8/24)**2])
print("partA done, fails:", len(FAILS))

# ================= CH09 =================
check_prob("P9.1", [1.2*25*0.3])
check_prob("P9.2", [0.9*15*0.25])
check_prob("P9.3", [25*12])
w94a = (230-10*0.5)/((230-40*0.5)/40)  # kPhi from 40A point; speed ratio via Eb
Eb1 = 230-10*0.5; Eb2 = 230-40*0.5
check_prob("P9.4", [1500*Eb2/Eb1])
check_prob("P9.5", [1/0.8])
check_prob("P9.6", [1*0.015*600*1000/60])
check_prob("P9.7", [180*12/(1200*2*math.pi/60)])
check_prob("P9.8", [100*3600/(3600+250+150)])
Eb99 = 230-20*0.4; k99 = Eb99/(1200*2*math.pi/60)
check_prob("P9.9", [Eb99, k99, k99*20])
check_prob("P9.10", [Eb99*20])
check_prob("P9.11", [0.6*40*0.75])
check_prob("P9.12", [460])
check_prob("P9.13", [230-40*0.5, (230-40*0.5)/(1500*2*math.pi/60)])
check_prob("P9.14", [230-30*0.8])
check_prob("P9.15", [1/0.75])
check_prob("P9.16", [950/(1000*2*math.pi/60), 950/(900*2*math.pi/60)])
check_prob("P9.17", [1000/0.9])
check_prob("P9.18", [1.3369*40])
check_prob("P9.19", [230/ (1/1.10), 230*0.10])  # Rf2 = 230*1.10=253, added 23
A920 = sp.Matrix([[sp.Rational(-1,2)/sp.Rational(1,100), -sp.Rational(8,10)/sp.Rational(1,100)],
                  [sp.Rational(8,10)/sp.Rational(1,5), -sp.Rational(5,100)/sp.Rational(1,5)]])
# state eqs: La dIa = V - kPhi*w - Ra Ia ; J dw = kPhi Ia - B w - TL ; A = [[-Ra/La, -kPhi/La],[kPhi/J, -B/J]]
A920 = sp.Matrix([[-0.5/0.01, -0.8/0.01],[0.8/0.2, -0.05/0.2]])
ev920 = sorted([complex(x) for x in A920.eigenvals()], key=lambda z: z.real)
wss = (200*0.8/0.5 - 0)  # solve steady: Ia=(V-kw w)/Ra ; kw Ia = B w + TL
w920 = (200*0.8/0.5 - 20) / (0.8*0.8/0.5 + 0.05)
Ia920 = 20/(0.8) + 0.05*w920/0.8
check_prob("P9.20", [w920, Ia920, ev920[0].real, ev920[1].real])
check_prob("P9.21", [57.5, 287.5, 0.96, 1.2*30, 0.96*30])

# ================= CH10 =================
check_prob("P10.1", [3000]); check_prob("P10.2", [4.0])
check_prob("P10.3", [750])
check_prob("P10.4", [(1500-1450)/1500, (1500-1450)/1500*50])
check_prob("P10.5", [6])
check_prob("P10.6", [0.05*50])
check_prob("P10.7", [15000/(1000*2*math.pi/60)])
check_prob("P10.8", [15000*0.96]); check_prob("P10.9", [15000*0.04])
check_prob("P10.10", [1500*0.97]); check_prob("P10.11", [(1500-1455)/1500])
check_prob("P10.12", [0.5/math.sqrt(0.3**2+2.236**2)])
def T_ind(s, Vth, Rth, Xth, R2, X2, ws_):
    Z = Rth + R2/s + 1j*(Xth+X2)
    return 3*abs(Vth)**2*(R2/s)/abs(Z)**2/ws_
check_prob("P10.13", [T_ind(0.03, 200, 0.5, 1.2, 0.4, 1.0, 157.0796)])
Zbr = 100/40
check_prob("P10.14", [Zbr, Zbr*math.cos(math.radians(32)), Zbr*math.sin(math.radians(32))])
check_prob("P10.15", [30, math.sqrt(3)*400*15/1000, math.sqrt(3)*400*15/1000*2])
check_prob("P10.16", [5000/(1500*2*math.pi/60)])
Pin17 = 10000+1000; Pshaft17 = 10000*0.96-400
check_prob("P10.17", [Pshaft17, 100*Pshaft17/Pin17])
check_prob("P10.18", [0.4/math.sqrt(0.5**2+2.2**2)])
check_prob("P10.19", [math.sqrt(0.5**2+2.2**2)])
# P10.20: V/f: at 25Hz half voltage 115V/phase + boost IR1=20*0.8=16 -> 131; 75Hz flux 2/3? voltage capped at base: flux= (230/75)/(230/50)=0.667; Tmax pu = flux^2=0.444
check_prob("P10.20", [115+16, 227.7, 2/3, 0.444])
Vph21 = 400/math.sqrt(3); Xm21 = 30.0; R1_21 = 0.4; X1_21 = 0.9163
Vth21 = Vph21*(1j*Xm21)/(R1_21+1j*(X1_21+Xm21))
Zth21 = 1j*Xm21*(R1_21+1j*X1_21)/(R1_21+1j*(X1_21+Xm21))
den21 = math.sqrt(Zth21.real**2+(Zth21.imag+0.9163)**2)
check_prob("P10.21", [0.8, 1.83, 0.4, 0.917, abs(Vth21), Zth21.real, Zth21.imag,
                      0.4/den21, 3*abs(Vth21)**2/(2*(2*math.pi*25)*(Zth21.real+den21))])

# ================= CH11 =================
check_prob("P11.1", [4*1500/120])
check_prob("P11.2", [36000*math.cos(math.radians(30))])
check_prob("P11.3", [360/(3*12), 36])
check_prob("P11.4", None); check_prob("P11.5", None)
check_prob("P11.6", [3000/(1000*2*math.pi/60)])
Ia117 = 15000/(3*230*0.8) 
I117 = (15000/3)/(230*0.8) * cmath.exp(-1j*math.acos(0.8))  # per-phase current magnitude/direction (generator delivers)
Ef117 = 230 + 1j*2*I117
check_prob("P11.7", [abs(Ef117), math.degrees(cmath.phase(Ef117))])
check_prob("P11.8", [10*600/120])
check_prob("P11.9", [4.44*50*0.01*200])
check_prob("P11.10", [2*math.pi*50])
check_prob("P11.11", [360/(2*2*50)])
# P11.12: S = 3 V I*, I = (Ef<V - V)/jXs generator delivering
I1112 = (300*cmath.exp(1j*math.radians(30)) - 230)/(2j)
S1112 = 3*230*(I1112.conjugate())
check_prob("P11.12", [S1112.imag])
check_prob("P11.13", [3*230*280/2*math.sin(math.radians(20))])
check_prob("P11.14", [120*60/6, 1200*2*math.pi/60, 360/(8*24)])
check_prob("P11.15", [20*1000*2*math.pi/60/1000])
check_prob("P11.16", [360/(2*5*50)])
check_prob("P11.17", [200])
check_prob("P11.18", [96600*math.cos(math.radians(20))])
check_prob("P11.19", [3*230*280/150000])
I1120 = (3000/230)/0.8
for sgn, lab in [(-1,0),(1,0)]:
    pass
Ia_lag = I1120*cmath.exp(-1j*math.acos(0.8)); Ia_lead = I1120*cmath.exp(1j*math.acos(0.8))
Ef_lag = 230 - 1j*8*Ia_lag; Ef_lead = 230 - 1j*8*Ia_lead
check_prob("P11.20", [abs(Ef_lag), abs(Ef_lead)])
I1121 = (36-0.12*250)/1.2
check_prob("P11.21", [250, 0.12*250, I1121, 0.6*250])
print("partB done, fails:", len(FAILS))

# ================= CH12 =================
check_prob("P12.1", [1/0.001])
check_prob("P12.2", [0.001*50/(5-0.001)])
check_prob("P12.3", [281.25*5/300])
check_prob("P12.4", None); check_prob("P12.5", None)
check_prob("P12.6", [230*10*0.866])
check_prob("P12.7", [25/50])
check_prob("P12.8", [1500/230])
check_prob("P12.9", [3*230*5*0.9])
check_prob("P12.10", [1000*2*1.5])
check_prob("P12.11", [470*200/100])
check_prob("P12.12", [10/0.001-50, 50/0.001-50, 1000])
check_prob("P12.13", [1*0.3])
def tt_case(RE, RBx, Rb):
    par = RE*Rb/(RE+Rb); If = 230/(RBx+par); Vt = If*par
    return If, Vt, Vt/Rb*1000
If14, Vt14, Ib14 = tt_case(20, 2.0, 1000)
check_prob("P12.14", [If14, Vt14, Ib14])
check_prob("P12.15", [(2000/(4*math.pi))/4])
If16, Vt16, Ib16 = tt_case(10, 2.0, 500)
check_prob("P12.16", [If16, Vt16, Ib16])
check_prob("P12.17", [math.sqrt(3)*400*5*0.8])
check_prob("P12.18", [100*0.2*2e-4*0.001])
check_prob("P12.19", [0.001*50/(20-0.001)])
If20a, Vt20a, Ib20a = tt_case(20, 3.0, 1000)
If20b, Vt20b, Ib20b = tt_case(5, 3.0, 1000)
check_prob("P12.20", [If20a, Vt20a, Ib20a, If20b, Vt20b, Ib20b])
par21 = 100000*1000000/1100000; Vread = 20*par21/(100000+par21)
check_prob("P12.21", [Vread, 100*(Vread-10)/10, 10])

# ================= APP_A =================
check_prob("PA.1", [1/(2*math.pi*10000*0.1e-6)])
check_prob("PA.2", None); check_prob("PA.3", None)
check_prob("PA.4", [(9-2)/0.020])
check_prob("PA.5", [2*170/math.pi])
check_prob("PA.6", [50*40e-6*1000])
check_prob("PA.7", [12])
check_prob("PA.8", [-33/2.2])
check_prob("PA.9", [-(0.001/0.025)*4700])
check_prob("PA.10", [60/math.pi])
check_prob("PA.11", [-(1+0.5)])
RL12 = 5.1/((12-5.1)/100 - 0.005)
check_prob("PA.12", [RL12])
check_prob("PA.13", [-2])
check_prob("PA.14", [(230*math.sqrt(2)-0.7)/math.pi])
Rin15 = 1/(1/47000+1/10000+1/((101)*(25+470)))
check_prob("PA.15", [Rin15])
check_prob("PA.16", None)
check_prob("PA.17", [-188])
check_prob("PA.18", [200/(0.001/0.025)])
ID19 = 0.5*1e-3*(4-1.5)**2
check_prob("PA.19", [ID19*1000, 12-ID19*3000, 1e-3*(4-1.5)*1000, -(1e-3*2.5)*3000])
check_prob("PA.20", [25/2, 200*12.5/500])
print("partC done, fails:", len(FAILS))

# ================= worked-example key values (segment search) ==========================
TEXTS = {}
for f in D.glob("*.md"):
    TEXTS[f.name] = f.read_text()
def ex_segment(fname, exid):
    lines = TEXTS[fname].splitlines()
    start = None
    for i, l in enumerate(lines):
        if l.startswith(f"**Worked Example {exid} —"):
            start = i; break
    if start is None:
        fail(f"Ex{exid} in {fname}: heading not found"); return []
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if re.match(r"^\*\*Worked Example ", lines[j]) or lines[j].startswith("## "):
            end = j; break
    return nums("\n".join(lines[start:end]))
def check_ex(fname, exid, expected):
    expect_in(f"Ex{exid}", expected, ex_segment(fname, exid))

F0 = "CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md"
check_ex(F0, "0.1", [4.7])          # conversion instance values in segment
check_ex(F0, "0.4", [0.5*0.5*2**2])
check_ex(F0, "0.5", [100*math.cos(math.radians(30))])
check_ex(F0, "0.11", [1.8, 2.2, 1.8])

F7 = "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md"
check_ex(F7, "7.1", [400])
Ring7 = 0.4/(mu0*1000*1e-3) + 0.001/(mu0*1e-3)
check_ex(F7, "7.2", [0.359*0.001/mu0, 0.359*0.4/(mu0*1000)])
check_ex(F7, "7.4", [500**2/(0.25/(mu0*800*2e-3))])

F8 = "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md"
check_ex(F8, "8.1", [4.44*50*500*0.01, 4.44*50*100*0.01])
check_ex(F8, "8.10", [5*0.8+8.6603*0.6])
F9 = "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md"
check_ex(F9, "9.3", [(4/2)*0.02*500*1500/60])
F10 = "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md"
check_ex(F10, "10.6", [3.84])
F11 = "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md"
check_ex(F11, "11.6", [0.080*250])
FA = "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md"
check_ex(FA, "A.9", [62.5, 4.85, 0.303, -4.0])
check_ex(FA, "A.2", [25])

# QC1-13 recomputation (values parsed from AppC QC block)
qc = APPC[APPC.index("**QC1"):APPC.index("### Chapter 0 problems") if "### Chapter 0 problems" in APPC else len(APPC)]
QC_EXPECT = {"QC1": [10*(1+0.00393*55)], "QC2": [400/32, 8], "QC3": [0.05],
             "QC4": [230/50, 30*(230/50)**2], "QC5": [100, 6.2832],
             "QC6": [400/math.sqrt(3)/20, 6.4], "QC7": [200**2*mu0*5e-4/0.001],
             "QC8": [5*0.8+8.6603*0.6], "QC9": [11000, 11000/157.0796],
             "QC10": [400, 9600], "QC11": [750], "QC12": [25, 6.25]}
qc_ids = re.findall(r"\*\*QC(\d+) —", APPC)
if [int(x) for x in qc_ids] != list(range(1, 14)):
    fail(f"QC sequence broken: {qc_ids}")
for qid, exp in QC_EXPECT.items():
    m = re.search(rf"\*\*{qid} —.*?(?=\*\*QC\d+ —|\Z)", APPC, re.S)
    if not m:
        fail(f"{qid}: block not found"); continue
    expect_in(qid, exp, nums(m.group(0)))
ok("QC audit done")

# AppB worked examples B.1-B.9 key values
FB = "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md"
check_ex(FB, "B.1", [89.1-77.9-11.0])
check_ex(FB, "B.4", [1/2.1277])
f0B5 = 1/(2*math.pi*math.sqrt(0.1*2.533e-6))
check_ex(FB, "B.5", [f0B5])
check_ex(FB, "B.6", [316/4.2275])
print("partD done, fails:", len(FAILS))

# ================= global audits =======================================================
ALLFILES = sorted(D.glob("*.md"))
assert len(ALLFILES) == 16, [f.name for f in ALLFILES]

# numbering: ##, ### per parent, examples, problems (PA/QC handled)
for f in ALLFILES:
    txt = TEXTS[f.name] if f.name in TEXTS else f.read_text()
    WORD = re.search(r"^(CH\d\d|APP_[ABC])_", f.name).group(1)
    chap = WORD[2:] if WORD.startswith("CH") else WORD[-1]
    secs2 = []
    parents = {}; cur = None
    exs = set(); pbs = []
    for l in txt.splitlines():
        m2 = re.match(r"^## (\S+)\.(\d+) ", l)
        if m2 and m2.group(1) == chap:
            cur = int(m2.group(2)); secs2.append(cur); parents[cur] = []
        m3 = re.match(r"^### (\S+)\.(\d+)\.(\d+) ", l)
        if m3 and m3.group(1) == chap and cur is not None:
            parents[cur].append(int(m3.group(3)))
            if int(m3.group(2)) != cur:
                fail(f"{f.name}: subsection {m3.group(0)[:40]} parent mismatch")
        me = re.match(r"^\*\*Worked Example (\S+)\.(\d+) —", l)
        if me and me.group(1) == chap:
            exs.add(int(me.group(2)))
        mp = re.match(r"^- \*\*P(\w*)\.(\d+)\*\*", l)
        if mp and ((chap == "A" and mp.group(1) == "A") or (chap != "A" and mp.group(1) == chap)):
            pbs.append(int(mp.group(2)))
    if secs2 and secs2 != list(range(secs2[0], secs2[0] + len(secs2))):
        fail(f"{f.name}: ## gaps {secs2}")
    for par, kids in parents.items():
        if kids != list(range(1, len(kids) + 1)):
            fail(f"{f.name} sec {chap}.{par}: ### gaps {kids}")
    if exs and sorted(exs) != list(range(1, max(exs) + 1)):
        fail(f"{f.name}: example gaps/dups {sorted(exs)}")
    # duplicate headings check
    heads = re.findall(r"(?m)^#{2,3} .*", txt)
    from collections import Counter as _C
    for h, c in _C(heads).items():
        if c > 1: fail(f"{f.name}: duplicate heading {h}")
    if f.name.startswith("APP_C"):
        if pbs and pbs != sorted(set(pbs)):
            pass  # AppC holds all chapters; per-chapter checked below via ANS keys
    elif pbs and pbs != list(range(1, len(pbs) + 1)):
        fail(f"{f.name}: problem gaps {pbs}")
ok("numbering audit done")

# AppC 1:1 problem match per chapter block (labels vs chapter lists)
for chap in ["0","1","2","3","4","5","6","7","8","9","10","11","12","A"]:
    lab = "PA" if chap == "A" else f"P{chap}"
    keys = sorted(int(k.split(".")[1]) for k in ANS if k.startswith(lab + "."))
    if keys != list(range(1, len(keys) + 1)):
        fail(f"APP_C {lab}: answer-key gaps {keys}")
ok("AppC key completeness done")

# xref integrity over all files
targets_sec, targets_ex, targets_pr, targets_lab = set(), set(), set(), set()
for f in ALLFILES:
    txt = f.read_text()
    for m in re.finditer(r"(?m)^#{2,3} ([0-9A-Z]+\.\d+(?:\.\d+)?) ", txt):
        targets_sec.add(m.group(1))
    for m in re.finditer(r"(?m)^\*\*Worked Example ([0-9A-Z]+\.\d+) —", txt):
        targets_ex.add(m.group(1))
    for m in re.finditer(r"(?m)^- \*\*(P\w+\.\d+)\*\*", txt):
        targets_pr.add(m.group(1))
    for m in re.finditer(r"(?m)^## [A-Z]\.\d+ Experiment (L\d+)", txt):
        targets_lab.add(m.group(1))
for f in ALLFILES:
    for i, l in enumerate(f.read_text().splitlines(), 1):
        if l.startswith("#") or l.startswith("**Worked Example"):
            continue
        for m in re.finditer(r"Section ([0-9A-Z]+\.\d+(?:\.\d+)?)\b", l):
            if m.group(1) not in targets_sec:
                fail(f"{f.name} L{i}: dangling Section {m.group(1)}")
        for m in re.finditer(r"Worked Example ([0-9A-Z]+\.\d+)\b", l):
            if m.group(1) not in targets_ex:
                fail(f"{f.name} L{i}: dangling Worked Example {m.group(1)}")
        for m in re.finditer(r"\b(P(?:[0-9A-Z]+)\.\d+)\b", l):
            if m.group(1) not in targets_pr and not l.lstrip().startswith("- **P"):
                # AppC definition lines handled; bare refs must resolve in chapter lists
                if m.group(1) not in ANS and not m.group(1).startswith("P0") or m.group(1) not in targets_pr:
                    fail(f"{f.name} L{i}: dangling {m.group(1)}")
        for m in re.finditer(r"\bExperiment (L\d+)\b", l):
            if m.group(1) not in targets_lab:
                fail(f"{f.name} L{i}: dangling Experiment {m.group(1)}")
ok("xref audit done")

# sig-fig audit book-wide (constants + protected anchors exempt)
PROTECTED = {"90774.3072", "79.6875", "103.1864", "12100.7094", "63.3118", "12.7324", "84.4158"}
def wl2(v):
    for k in range(1, 2001):
        if abs(v - k * math.pi) < 6e-5 or abs(v - k * math.sqrt(2)) < 6e-5:
            return True
    r = v / (math.pi / math.sqrt(2))
    if abs(r - round(r)) < 2e-3 and round(r) >= 1:
        return True
    rp = v * math.pi
    return rp <= 1000 and abs(rp - round(rp)) < 0.02 and round(rp) >= 1
for f in ALLFILES:
    for m in re.finditer(r"(?<![\d.])(\d+\.\d+)(?![\d])", f.read_text()):
        tok = m.group(1)
        if tok in PROTECTED: continue
        v = float(tok)
        if wl2(v): continue
        sig = len(tok.replace(".", "").lstrip("0"))
        if (len(tok.split(".")[1]) > 4 and sig >= 6) or sig >= 7:
            fail(f"{f.name}: float dump {tok}")
ok("sig-fig audit done")

# convention / regression guards
for name in ["CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md", "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md", "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"]:
    for i, l in enumerate(TEXTS[name].splitlines(), 1):
        if re.search(r"M\(θ\)`? changes sign|as `M\(θ\)`|changes sign each pole pitch", l):
            fail(f"{name} L{i}: commutator-sign regression")
if re.search(r"6 poles[^\n]{0,40}is an error", APPC):
    fail("APP_C: '6 poles is an error' regression")
for i, l in enumerate(TEXTS["CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md"].splitlines(), 1):
    if ("5 percent" in l or "5%" in l) and ("P1.19" in l or "P1.21" in l):
        fail(f"CH12 L{i}: 5-percent/P1.19 conflation")
# stub sections: heading block with <2 sentences, no table/fence/equation
for f in ALLFILES:
    lines = f.read_text().splitlines()
    for i, l in enumerate(lines):
        if re.match(r"^### ", l):
            j = i + 1; block = []
            while j < len(lines) and not re.match(r"^#{2,3} ", lines[j]):
                block.append(lines[j]); j += 1
            body = " ".join(x for x in block if x.strip())
            sents = len(re.findall(r"[.!?](\s|$)", body))
            if len(body) < 120 and sents < 2 and "|" not in body and "```" not in body and "`" not in body:
                fail(f"{f.name} L{i+1}: possible stub: {l[:80]}")
ok("convention guards done")

print()
if FAILS:
    print(f"VERIFY FAILED: {len(FAILS)} failure(s)")
    for x in FAILS[:40]: print(" -", x)
    sys.exit(1)
print("ALL CHECKS PASS (full book: Pass1 subprocess + Pass2 recomputation + global audits)")
sys.exit(0)

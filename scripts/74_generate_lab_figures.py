"""74 — Lab schematic figures L1-L17 for Appendix B (06_BOOK_ASSETS/figures/labNN_*.png).
Simple line diagrams drawn to each lab's stated Circuit/Parts values.
Inserted into the print book by script 13 (APP_B figure placement)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
import pathlib

OUT = pathlib.Path("06_BOOK_ASSETS/figures")

def newfig(title):
    fig, ax = plt.subplots(figsize=(8.2, 4.0))
    ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
    ax.set_title(title, fontsize=11, weight="bold", pad=10)
    return fig, ax

def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / (name + ".png"), dpi=200, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name + ".png")

def wire(ax, pts):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    ax.plot(xs, ys, "k-", lw=1.6, solid_capstyle="round")

def node(ax, x, y):
    ax.add_patch(Circle((x, y), 0.07, fc="k", ec="k", zorder=5))

def ground(ax, x, y):
    wire(ax, [(x, y), (x, y - 0.25)])
    for i, w in enumerate([0.45, 0.3, 0.15]):
        wire(ax, [(x - w, y - 0.25 - 0.12 * i), (x + w, y - 0.25 - 0.12 * i)])

def txt(ax, x, y, s, ha="center", va="center", fs=10, weight=None, rotation=0):
    ax.text(x, y, s, ha=ha, va=va, fontsize=fs, weight=weight, rotation=rotation)

def rlabel(ax, vlabel, x, y, above=True):
    txt(ax, x, y + (0.32 if above else -0.32), vlabel)

def resistor_h(ax, x1, x2, y, label):
    # zigzag between (x1,y)-(x2,y)
    n = 6; seg = (x2 - x1) / (n + 1)
    pts = [(x1, y)]
    for i in range(1, n + 1):
        pts.append((x1 + seg * i, y + (0.22 if i % 2 else -0.22)))
    pts.append((x2, y))
    ax.plot([p[0] for p in pts], [p[1] for p in pts], "k-", lw=1.6)
    txt(ax, (x1 + x2) / 2, y + 0.45, label)

def resistor_v(ax, x, y1, y2, label, side=1):
    n = 6; seg = (y2 - y1) / (n + 1)
    pts = [(x, y1)]
    for i in range(1, n + 1):
        pts.append((x + side * (0.22 if i % 2 else -0.22), y1 + seg * i))
    pts.append((x, y2))
    ax.plot([p[0] for p in pts], [p[1] for p in pts], "k-", lw=1.6)
    txt(ax, x + side * 0.55, (y1 + y2) / 2, label, ha="left" if side > 0 else "right")

def meter(ax, x, y, letter, label=None):
    ax.add_patch(Circle((x, y), 0.42, fc="white", ec="k", lw=1.6, zorder=4))
    ax.text(x, y, letter, ha="center", va="center", fontsize=13, weight="bold", zorder=6)
    if label:
        txt(ax, x, y - 0.68, label, fs=9)

def supply(ax, x, y, label):
    ax.add_patch(Circle((x, y), 0.5, fc="white", ec="k", lw=1.6))
    ax.plot([x - 0.28, x + 0.28], [y, y], "k-", lw=1.2)
    txt(ax, x, y + 0.18, "~" if "~" in label else "+")
    txt(ax, x, y - 0.18, "−" if "DC" in label or "V" in label else "")
    txt(ax, x, y - 0.78, label, fs=9)

def box(ax, x, y, w, h, label, fs=9):
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc="white", ec="k", lw=1.4))
    txt(ax, x, y, label, fs=fs)

def panel(ax, x, y, w, h, title):
    ax.add_patch(Rectangle((x, y), w, h, fill=False, ec="0.55", lw=1.0, ls="--"))
    txt(ax, x + w / 2, y + h + 0.22, title, fs=10, weight="bold")

# L1: supply -> rheostat -> ammeter -> R -> back; voltmeter across R
def lab01():
    fig, ax = newfig("L1 — Ohm's law: rheostat, unknown R, voltmeter across R only")
    supply(ax, 1.2, 2.5, "DC supply")
    wire(ax, [(1.2, 3.0), (1.2, 4.3), (3.0, 4.3)])
    resistor_h(ax, 3.0, 4.6, 4.3, "rheostat")
    wire(ax, [(4.6, 4.3), (5.6, 4.3)])
    meter(ax, 6.05, 4.3, "A", "ammeter")
    wire(ax, [(6.47, 4.3), (8.8, 4.3), (8.8, 2.5)])
    resistor_v(ax, 8.8, 2.5, 4.3, "R unknown", side=-1)
    wire(ax, [(8.8, 2.5), (1.2, 2.5), (1.2, 2.0)])
    meter(ax, 8.8, 1.1, "V", "voltmeter")
    wire(ax, [(8.8, 1.52), (8.8, 0.9)])
    txt(ax, 9.85, 1.1, "across R\nonly", ha="left", fs=9)
    save(fig, "lab01_l1_ohms_law")

# L2: 12V -> 47 -> node A; A-gnd 100; A->220->B->470->gnd
def lab02():
    fig, ax = newfig("L2 — KCL/KVL board (single 12 V supply, passive two-mesh)")
    supply(ax, 1.2, 1.2, "12 V")
    wire(ax, [(1.2, 1.7), (1.2, 4.3), (2.8, 4.3)])
    resistor_h(ax, 2.8, 4.2, 4.3, "47 ohm")
    wire(ax, [(4.2, 4.3), (5.2, 4.3)])
    node(ax, 5.2, 4.3); txt(ax, 5.2, 4.75, "A", fs=12, weight="bold")
    meter(ax, 3.5, 3.55, "A", "89.3 mA in")
    wire(ax, [(3.5, 3.97), (3.5, 4.3), (3.5, 3.13), (1.2, 3.13), (1.2, 1.7)])
    wire(ax, [(5.2, 4.3), (6.8, 4.3)])
    resistor_h(ax, 6.8, 8.2, 4.3, "220 ohm")
    wire(ax, [(8.2, 4.3), (8.8, 4.3)])
    node(ax, 8.8, 4.3); txt(ax, 8.8, 4.75, "B", fs=12, weight="bold")
    resistor_v(ax, 5.2, 2.2, 4.3, "100 ohm", side=1)
    ground(ax, 5.2, 2.2)
    resistor_v(ax, 8.8, 2.2, 4.3, "470 ohm", side=1)
    ground(ax, 8.8, 2.2)
    meter(ax, 7.5, 3.55, "A", "11.3 mA")
    wire(ax, [(7.5, 3.97), (7.5, 4.3), (7.5, 3.13), (5.2, 3.13)])
    txt(ax, 5.2, 1.15, "78.0 mA down", fs=9)
    save(fig, "lab02_l2_kcl_kvl")

# L3: (a) series divider, (b) parallel branches
def lab03():
    fig, ax = newfig("L3 — voltage division (a) and current division (b)")
    panel(ax, 0.3, 1.2, 4.3, 3.0, "(a) Series R1 + R2")
    supply(ax, 1.0, 2.2, "supply")
    wire(ax, [(1.0, 2.7), (1.0, 3.7), (1.8, 3.7)])
    resistor_h(ax, 1.8, 3.0, 3.7, "R1")
    node(ax, 3.0, 3.7)
    resistor_h(ax, 3.0, 4.2, 3.7, "R2")
    wire(ax, [(4.2, 3.7), (4.2, 2.2), (1.5, 2.2)])
    meter(ax, 3.0, 1.85, "V", "across R1, then R2")
    wire(ax, [(3.0, 2.27), (3.0, 3.7), (3.0, 1.43)])
    panel(ax, 5.3, 1.2, 4.4, 3.0, "(b) Parallel R1 || R2")
    supply(ax, 6.0, 2.2, "supply")
    wire(ax, [(6.0, 2.7), (6.0, 3.7), (9.2, 3.7)])
    node(ax, 7.2, 3.7); node(ax, 8.4, 3.7)
    wire(ax, [(7.2, 3.7), (7.2, 2.2)]); resistor_v(ax, 7.2, 2.7, 3.2, "", side=1)
    txt(ax, 7.55, 2.95, "R1 + A1", fs=9)
    wire(ax, [(8.4, 3.7), (8.4, 2.2)]); resistor_v(ax, 8.4, 2.7, 3.2, "", side=1)
    txt(ax, 8.75, 2.95, "R2 + A2", fs=9)
    wire(ax, [(9.2, 3.7), (9.2, 2.2), (6.5, 2.2)])
    save(fig, "lab03_l3_division")

# L4: two sources with bleeder, decade load at node A
def lab04():
    fig, ax = newfig("L4 — Thevenin/Norton: two sources, 100 ohm bleeder across 6 V")
    supply(ax, 1.3, 4.0, "12 V")
    wire(ax, [(1.3, 4.5), (1.3, 4.55), (2.6, 4.55)])
    resistor_h(ax, 2.6, 4.2, 4.55, "200 ohm")
    wire(ax, [(4.2, 4.55), (5.6, 4.55)])
    node(ax, 5.6, 4.55); txt(ax, 5.6, 4.95, "A", fs=12, weight="bold")
    supply(ax, 1.3, 1.6, "6 V")
    wire(ax, [(1.3, 2.1), (1.3, 2.75), (2.8, 2.75)])
    resistor_h(ax, 2.8, 4.2, 2.75, "100 ohm")
    wire(ax, [(4.2, 2.75), (4.2, 4.55), (5.6, 4.55)])
    wire(ax, [(1.3, 1.1), (5.6, 1.1)])
    wire(ax, [(1.3, 2.1), (2.3, 2.1)])
    resistor_v(ax, 2.3, 1.1, 2.1, "", side=1)
    txt(ax, 2.3, 0.72, "bleeder 100 ohm", fs=9)
    wire(ax, [(0.8, 2.1), (0.8, 1.1), (1.3, 1.1)])
    txt(ax, 0.8, 2.42, "across\n6 V", fs=9)
    box(ax, 7.6, 3.4, 2.2, 0.8, "decade load\nRL (A to gnd)")
    wire(ax, [(5.6, 4.55), (7.6, 4.55), (7.6, 3.8)])
    wire(ax, [(7.6, 3.0), (7.6, 1.1), (5.6, 1.1)])
    meter(ax, 8.9, 2.2, "V", "Vth / load V")
    wire(ax, [(8.9, 2.62), (8.9, 4.55), (5.6, 4.55)])
    wire(ax, [(8.9, 1.78), (8.9, 1.1), (5.6, 1.1)])
    txt(ax, 5.6, 0.55, "Vth = 8 V, Rth = 66.7 ohm, IN = 0.12 A", fs=10)
    save(fig, "lab04_l4_thevenin")

# L5: SPDT switch, R, C, DSO across C
def lab05():
    fig, ax = newfig("L5 — RC charging via SPDT switch, DSO across C")
    supply(ax, 1.2, 4.2, "DC supply")
    wire(ax, [(1.2, 3.7), (1.2, 3.3), (3.2, 3.3)])
    box(ax, 3.2, 3.3, 1.1, 0.6, "SPDT pole")
    wire(ax, [(3.75, 3.3), (4.6, 3.3)])
    resistor_h(ax, 4.6, 6.2, 3.3, "R")
    wire(ax, [(6.2, 3.3), (7.6, 3.3), (7.6, 2.9)])
    txt(ax, 7.6, 2.3, "C", fs=12, weight="bold")
    wire(ax, [(7.35, 2.55), (7.85, 2.55)]); wire(ax, [(7.35, 2.15), (7.85, 2.15)])
    wire(ax, [(7.6, 2.15), (7.6, 1.2)])
    ground(ax, 7.6, 1.2)
    wire(ax, [(3.2, 3.0), (1.2, 3.0), (1.2, 1.2), (7.6, 1.2)])
    txt(ax, 2.2, 3.58, "charge", fs=9)
    txt(ax, 2.2, 2.72, "discharge to gnd", fs=9)
    meter(ax, 5.4, 1.7, "scope", "DSO across C")
    wire(ax, [(5.4, 2.12), (5.4, 3.3), (6.2, 3.3)])
    wire(ax, [(5.4, 1.28), (5.4, 1.2), (7.6, 1.2)])
    save(fig, "lab05_l5_rc_transient")

# L6: AC source -> ammeter -> series RL or RC; voltmeters; wattmeter
def lab06():
    fig, ax = newfig("L6 — AC series circuit: power factor run")
    supply(ax, 1.2, 2.5, "AC source")
    wire(ax, [(1.2, 3.0), (1.2, 4.3), (2.8, 4.3)])
    meter(ax, 3.25, 4.3, "A")
    wire(ax, [(3.67, 4.3), (4.6, 4.3)])
    resistor_h(ax, 4.6, 5.8, 4.3, "R")
    wire(ax, [(5.8, 4.3), (6.6, 4.3)])
    box(ax, 7.3, 4.3, 1.3, 0.7, "L or C")
    wire(ax, [(7.95, 4.3), (8.8, 4.3), (8.8, 2.5), (1.7, 2.5)])
    node(ax, 4.6, 4.3); node(ax, 5.8, 4.3)
    meter(ax, 4.6, 3.3, "V", "across R")
    wire(ax, [(4.6, 3.72), (4.6, 4.3), (4.6, 2.88)])
    meter(ax, 7.3, 3.3, "V", "across L/C")
    wire(ax, [(7.3, 3.72), (7.3, 4.3), (7.3, 2.88)])
    box(ax, 6.2, 1.35, 2.0, 0.65, "wattmeter (pair)")
    txt(ax, 6.2, 0.85, "whole pair", fs=9)
    wire(ax, [(5.2, 1.67), (5.2, 2.5), (4.6, 2.5)])
    wire(ax, [(7.2, 1.67), (7.2, 2.5), (8.8, 2.5)])
    save(fig, "lab06_l6_ac_series_pf")

# L7: function generator -> ammeter -> series RLC; V_L magnification
def lab07():
    fig, ax = newfig("L7 — Series resonance: sweep to VL peak")
    supply(ax, 1.3, 2.5, "function\ngenerator")
    wire(ax, [(1.3, 3.0), (1.3, 4.3), (2.9, 4.3)])
    meter(ax, 3.35, 4.3, "A")
    wire(ax, [(3.77, 4.3), (4.6, 4.3)])
    resistor_h(ax, 4.6, 5.7, 4.3, "R")
    node(ax, 5.7, 4.3)
    box(ax, 6.4, 4.3, 1.2, 0.7, "L")
    wire(ax, [(7.0, 4.3), (7.8, 4.3)])
    node(ax, 7.8, 4.3)
    txt(ax, 8.55, 4.3, "C", fs=12, weight="bold")
    wire(ax, [(8.3, 4.3), (8.8, 4.3), (8.8, 2.5), (1.8, 2.5)])
    meter(ax, 5.7, 3.25, "V", "across R (= supply)")
    wire(ax, [(5.7, 3.67), (5.7, 3.9), (4.6, 3.9), (4.6, 4.3)])
    meter(ax, 6.4, 1.85, "V", "across L: VL")
    wire(ax, [(6.4, 2.27), (6.4, 3.62), (5.7, 3.62)])
    wire(ax, [(6.4, 1.43), (6.4, 2.5), (7.8, 2.5)])
    txt(ax, 5.0, 1.05, "sweep f through resonance; VL peaks, VR = supply", fs=10)
    save(fig, "lab07_l7_series_resonance")

# L8: OC and SC tests (two panels)
def lab08():
    fig, ax = newfig("L8 — Transformer OC test (a) and SC test (b)")
    panel(ax, 0.3, 1.3, 4.5, 2.9, "(a) Open-circuit (LV energised)")
    supply(ax, 1.3, 3.0, "variac")
    wire(ax, [(1.3, 3.5), (1.3, 3.8), (2.2, 3.8)])
    meter(ax, 2.65, 3.8, "V")
    wire(ax, [(3.07, 3.8), (3.8, 3.8)])
    box(ax, 4.35, 3.3, 0.9, 1.3, "T/R")
    txt(ax, 4.35, 2.55, "HV open", fs=9)
    wire(ax, [(3.8, 3.8), (4.0, 3.8), (4.0, 3.3)])
    wire(ax, [(3.8, 2.8), (4.0, 2.8), (4.0, 3.0)])
    wire(ax, [(1.3, 2.5), (1.3, 2.8), (3.8, 2.8)])
    meter(ax, 2.65, 2.15, "W+A", "wattmeter + ammeter")
    wire(ax, [(2.2, 2.15), (1.3, 2.15), (1.3, 2.5)])
    wire(ax, [(3.07, 2.15), (3.8, 2.8)])
    panel(ax, 5.2, 1.3, 4.5, 2.9, "(b) Short-circuit (LV shorted)")
    supply(ax, 6.2, 3.0, "variac")
    wire(ax, [(6.2, 3.5), (6.2, 3.8), (7.1, 3.8)])
    meter(ax, 7.55, 3.8, "V")
    wire(ax, [(7.97, 3.8), (8.7, 3.8)])
    box(ax, 9.25, 3.3, 0.9, 1.3, "T/R")
    wire(ax, [(9.25, 3.95), (9.25, 2.65)])
    txt(ax, 9.25, 2.35, "LV short via A", fs=9)
    meter(ax, 9.25, 1.95, "A")
    wire(ax, [(9.25, 3.8), (9.25, 3.95)])
    wire(ax, [(9.25, 2.65), (9.25, 2.37)])
    meter(ax, 7.55, 2.15, "W", "start near 5% volts")
    wire(ax, [(7.1, 2.15), (6.2, 2.15), (6.2, 2.5)])
    wire(ax, [(7.97, 2.15), (8.7, 2.15), (8.7, 2.8), (8.8, 2.8)])
    save(fig, "lab08_l8_transformer_tests")

# L9: two wattmeters on three-phase load
def lab09():
    fig, ax = newfig("L9 — Three-phase power by two wattmeters")
    txt(ax, 1.6, 4.55, "R line", fs=11, weight="bold")
    txt(ax, 4.2, 4.55, "Y line (common)", fs=11, weight="bold")
    txt(ax, 6.8, 4.55, "B line", fs=11, weight="bold")
    for x in (1.6, 4.2, 6.8):
        wire(ax, [(x, 4.3), (x, 2.6)])
        node(ax, x, 3.0)
    meter(ax, 1.6, 3.65, "W1", "CC in R")
    meter(ax, 6.8, 3.65, "W2", "CC in B")
    wire(ax, [(1.6, 4.07), (1.6, 4.3), (1.6, 3.23), (1.6, 3.0)])
    wire(ax, [(6.8, 4.07), (6.8, 4.3), (6.8, 3.23), (6.8, 3.0)])
    txt(ax, 2.8, 3.9, "PC: R to Y", fs=9); txt(ax, 5.4, 3.9, "PC: B to Y", fs=9)
    box(ax, 4.2, 2.0, 4.6, 1.0, "balanced load (star or delta)")
    box(ax, 8.6, 2.0, 1.6, 1.0, "3-phase\nsupply")
    wire(ax, [(4.2, 2.5), (4.2, 2.6)])
    wire(ax, [(1.6, 2.5), (1.6, 2.6), (6.8, 2.6)])
    wire(ax, [(6.5, 2.0), (7.8, 2.0)])
    txt(ax, 4.2, 0.95, "P = W1 + W2 (swap one PC to verify sign discipline)", fs=10)
    save(fig, "lab09_l9_two_wattmeter")

# L10: DC shunt motor with starter and prony brake
def lab10():
    fig, ax = newfig("L10 — DC shunt motor characteristics")
    supply(ax, 1.3, 1.6, "DC supply")
    wire(ax, [(1.3, 2.1), (1.3, 4.3), (3.0, 4.3)])
    resistor_h(ax, 3.0, 4.4, 4.3, "starter")
    wire(ax, [(4.4, 4.3), (5.6, 4.3)])
    meter(ax, 5.6, 3.55, "A", "Ia")
    wire(ax, [(5.6, 3.97), (5.6, 4.3), (5.6, 3.13), (4.4, 3.13)])
    box(ax, 6.8, 4.3, 1.6, 0.8, "armature")
    wire(ax, [(7.6, 4.3), (8.8, 4.3), (8.8, 1.6), (1.8, 1.6)])
    wire(ax, [(5.0, 4.3), (5.0, 2.9)])
    box(ax, 5.0, 2.45, 1.6, 0.8, "field (shunt)")
    wire(ax, [(5.0, 2.05), (5.0, 1.6)])
    txt(ax, 5.0, 3.35, "field direct across supply", fs=9)
    meter(ax, 2.2, 2.9, "V", "terminal V")
    wire(ax, [(2.2, 3.32), (2.2, 4.3), (3.0, 4.3)])
    wire(ax, [(2.2, 2.48), (2.2, 1.6)])
    box(ax, 8.8, 2.7, 1.7, 0.9, "prony brake\n+ spring balances")
    wire(ax, [(8.8, 3.15), (8.8, 4.3)])
    txt(ax, 8.8, 1.95, "record V, Ia, N, force", fs=9)
    save(fig, "lab10_l10_dc_shunt_motor")

# L11: induction motor, star-delta starter, brake, tacho, clamp meter
def lab11():
    fig, ax = newfig("L11 — Induction motor slip and starting")
    supply(ax, 1.3, 2.5, "3-phase\nsupply")
    wire(ax, [(1.3, 3.0), (1.3, 4.3), (2.6, 4.3)])
    box(ax, 3.1, 4.3, 1.2, 0.8, "isolator")
    wire(ax, [(3.7, 4.3), (4.6, 4.3)])
    box(ax, 5.4, 4.3, 1.7, 0.8, "star-delta\nstarter")
    wire(ax, [(6.25, 4.3), (7.2, 4.3)])
    meter(ax, 7.2, 3.5, "A", "clamp meter")
    wire(ax, [(7.2, 3.92), (7.2, 4.3), (7.2, 3.08), (7.0, 3.08)])
    box(ax, 8.3, 4.3, 1.5, 0.9, "induction\nmotor")
    wire(ax, [(9.05, 4.3), (9.5, 4.3), (9.5, 2.5), (1.8, 2.5)])
    box(ax, 8.3, 2.5, 1.7, 0.9, "brake load\n+ tachometer")
    wire(ax, [(8.3, 3.85), (8.3, 2.95)])
    txt(ax, 4.9, 1.5, "ns from pole count; s = (ns - nr)/ns; capture inrush peak-hold", fs=10)
    save(fig, "lab11_l11_induction_motor")

# L12: energy meter circuit
def lab12():
    fig, ax = newfig("L12 — Energy-meter constant (kWh per revolution)")
    supply(ax, 1.3, 1.6, "AC supply")
    wire(ax, [(1.3, 2.1), (1.3, 4.3), (3.0, 4.3)])
    box(ax, 4.0, 4.3, 1.8, 0.9, "energy\nmeter")
    meter(ax, 4.0, 3.35, "kWh", "disc revolutions")
    wire(ax, [(4.0, 3.77), (4.0, 3.85), (4.0, 4.0)])
    wire(ax, [(4.9, 4.3), (6.4, 4.3)])
    box(ax, 7.3, 4.3, 1.8, 0.9, "resistive load\n(heaters)")
    wire(ax, [(8.2, 4.3), (8.6, 4.3), (8.6, 1.6), (1.8, 1.6)])
    meter(ax, 7.3, 2.9, "W", "independent power")
    wire(ax, [(7.3, 3.32), (7.3, 4.3), (7.3, 2.48), (7.3, 1.6)])
    txt(ax, 4.3, 0.85, "count revolutions over timed window; kWh = P x t", fs=10)
    save(fig, "lab12_l12_energy_meter")

# L13: three bench sub-circuits
def lab13():
    fig, ax = newfig("L13 — Bridge devices: rectifier, CE amplifier, op-amp")
    panel(ax, 0.2, 2.2, 3.1, 2.2, "(a) Bridge rectifier")
    supply(ax, 0.9, 3.3, "12 V AC")
    wire(ax, [(0.9, 3.8), (1.8, 3.8)])
    box(ax, 2.2, 3.55, 1.3, 1.1, "1N4007\nbridge")
    wire(ax, [(2.2, 4.1), (2.2, 4.2)])
    txt(ax, 2.2, 4.32, "+", fs=12, weight="bold")
    box(ax, 2.2, 2.65, 1.5, 0.6, "220 ohm load")
    wire(ax, [(2.85, 3.55), (3.05, 3.55), (3.05, 2.65)])
    wire(ax, [(1.55, 3.55), (1.55, 2.65), (2.2, 2.65)])
    txt(ax, 2.2, 2.15, "470 uF reservoir\n(switched)", fs=9)
    panel(ax, 3.5, 2.2, 3.1, 2.2, "(b) CE amplifier")
    supply(ax, 4.05, 3.25, "+12 V")
    wire(ax, [(4.05, 3.75), (4.05, 4.3), (5.8, 4.3)])
    wire(ax, [(4.05, 2.75), (4.05, 2.2), (5.8, 2.2)])
    resistor_v(ax, 5.8, 3.62, 4.3, "", side=1)
    txt(ax, 6.15, 3.95, "RC", fs=9)
    wire(ax, [(5.8, 3.62), (5.8, 3.45)])
    box(ax, 5.8, 3.1, 0.95, 0.7, "NPN")
    wire(ax, [(5.8, 2.75), (5.8, 2.2)])
    resistor_v(ax, 5.8, 2.45, 2.75, "", side=1)
    txt(ax, 6.05, 2.6, "RE bypassed", fs=9, ha="left")
    resistor_v(ax, 4.85, 3.55, 4.3, "", side=1)
    resistor_v(ax, 4.85, 2.2, 3.55, "", side=1)
    node(ax, 4.85, 3.55)
    wire(ax, [(4.85, 3.55), (5.32, 3.55), (5.32, 3.1)])
    txt(ax, 4.85, 1.95, "divider bias", fs=9)
    panel(ax, 6.8, 2.2, 3.0, 2.2, "(c) Op-amp inverting")
    box(ax, 7.9, 3.4, 1.2, 1.0, "op-amp")
    txt(ax, 7.9, 3.75, "- +", fs=10)
    wire(ax, [(7.3, 3.6), (6.95, 3.6)])
    txt(ax, 7.05, 3.28, "in via Rin", fs=9)
    wire(ax, [(7.3, 3.6), (7.3, 3.98), (7.45, 3.98)])
    resistor_h(ax, 7.45, 8.5, 3.92, "")
    txt(ax, 7.95, 4.32, "RF", fs=9)
    wire(ax, [(8.5, 3.98), (8.5, 3.4)])
    txt(ax, 8.85, 3.72, "vo (x-10)", fs=9)
    wire(ax, [(8.5, 3.4), (9.0, 3.4)])
    ground(ax, 8.2, 2.9)
    wire(ax, [(8.2, 3.29), (8.2, 2.9)])
    txt(ax, 5.0, 1.55, "RF/Rin = 10; TL071/LM358 preferred (L13 Parts)", fs=10)
    save(fig, "lab13_l13_bridge_devices")

# L14: movement + shunt / multiplier panels
def lab14():
    fig, ax = newfig("L14 — Range extension: shunt (a) and multiplier (b)")
    panel(ax, 0.3, 1.6, 4.5, 2.6, "(a) Ammeter: parallel shunt")
    meter(ax, 1.6, 3.4, "G", "50 ohm, 1 mA")
    wire(ax, [(1.6, 3.82), (1.6, 4.0), (3.9, 4.0)])
    wire(ax, [(1.6, 2.98), (1.6, 2.6), (3.9, 2.6)])
    resistor_v(ax, 2.7, 2.6, 4.0, "", side=1)
    txt(ax, 3.15, 3.3, "shunt\n(interchangeable)", fs=9)
    node(ax, 1.6, 4.0); node(ax, 1.6, 2.6)
    txt(ax, 1.6, 2.05, "I_line in/out", fs=9)
    wire(ax, [(1.6, 4.25), (1.6, 4.35)]); wire(ax, [(1.6, 2.35), (1.6, 2.6)])
    panel(ax, 5.2, 1.6, 4.5, 2.6, "(b) Voltmeter: series multiplier")
    meter(ax, 6.4, 3.3, "G", "50 ohm, 1 mA")
    wire(ax, [(6.4, 3.72), (6.4, 4.0), (6.4, 2.6), (8.6, 2.6)])
    resistor_h(ax, 6.9, 8.6, 4.0, "multiplier Rv")
    wire(ax, [(8.6, 4.0), (8.6, 2.6)])
    wire(ax, [(6.4, 2.88), (6.4, 2.6)])
    txt(ax, 6.4, 2.05, "V in/out (series chain)", fs=9)
    txt(ax, 5.0, 0.95, "reference meter in series for calibration runs", fs=10)
    save(fig, "lab14_l14_range_extension")

# L15: DMM/DSO loading comparison on decade chain + function generator
def lab15():
    fig, ax = newfig("L15 — Instruments familiarisation: loading comparison")
    panel(ax, 0.3, 2.0, 4.6, 2.2, "(a) DC decade chain 0-10 V")
    supply(ax, 1.2, 2.6, "DC 0-10 V")
    wire(ax, [(1.2, 3.1), (1.2, 3.8), (2.4, 3.8)])
    resistor_h(ax, 2.4, 3.6, 3.8, "decade R")
    wire(ax, [(3.6, 3.8), (4.3, 3.8), (4.3, 2.6), (1.7, 2.6)])
    meter(ax, 3.6, 2.95, "V", "DMM then DSO")
    wire(ax, [(3.6, 3.37), (3.6, 3.8), (3.6, 2.53), (3.6, 2.6)])
    txt(ax, 3.6, 1.55, "same nodes, two instruments", fs=9)
    panel(ax, 5.2, 2.0, 4.5, 2.2, "(b) Sine 1 kHz - 1 MHz")
    supply(ax, 6.2, 2.6, "function\ngenerator")
    wire(ax, [(6.2, 3.1), (6.2, 3.8), (7.2, 3.8)])
    box(ax, 8.0, 3.8, 1.7, 0.8, "decade load")
    wire(ax, [(8.85, 3.8), (9.2, 3.8), (9.2, 2.6), (6.7, 2.6)])
    meter(ax, 8.0, 2.95, "scope", "probe x10")
    wire(ax, [(8.0, 3.37), (8.0, 3.8), (8.0, 2.53), (8.0, 2.6)])
    txt(ax, 7.5, 1.55, "probe loading + bandwidth check", fs=9)
    txt(ax, 5.0, 1.05, "component tests: R, L, C, diode continuity on DMM", fs=10)
    save(fig, "lab15_l15_familiarisation")

# L16: domestic board radial circuits (dead training supply)
def lab16():
    fig, ax = newfig("L16 — Domestic board: meter, main switch, MCB circuits (dead board)")
    box(ax, 1.5, 3.6, 1.8, 1.0, "isolated\nservice main")
    wire(ax, [(2.4, 3.6), (3.2, 3.6)])
    box(ax, 4.1, 3.6, 1.6, 1.0, "energy\nmeter")
    wire(ax, [(4.9, 3.6), (5.7, 3.6)])
    box(ax, 6.6, 3.6, 1.7, 1.0, "main\nswitch")
    wire(ax, [(7.45, 3.6), (8.3, 3.6)])
    box(ax, 9.1, 3.6, 1.5, 1.0, "earth bar +\nelectrode")
    wire(ax, [(9.1, 3.1), (9.1, 2.7)])
    ground(ax, 9.1, 2.7)
    txt(ax, 9.1, 1.9, "earth tester leads", fs=9)
    for i, (yy, lab) in enumerate([(2.5, "lighting circuit\n1-way + 2-way switch"), (1.55, "power circuit\nradial, MCB")]):
        wire(ax, [(8.3, 3.6), (8.3, yy), (7.6, yy)])
        box(ax, 6.8, yy, 1.5, 0.65, "MCB")
        wire(ax, [(6.05, yy), (5.2, yy)])
        box(ax, 4.3, yy, 1.6, 0.7, lab, fs=8)
        wire(ax, [(3.5, yy), (2.6, yy), (2.6, 1.55)])
    txt(ax, 5.0, 0.75, "dead or isolated training supply only — no live mains work", fs=10)
    save(fig, "lab16_l16_domestic_wiring")

# L17: ratio test both sides + polarity kick test
def lab17():
    fig, ax = newfig("L17 — Transformer ratio and polarity tests")
    panel(ax, 0.3, 2.0, 4.6, 2.3, "(a) Ratio test (both sides metered)")
    supply(ax, 1.2, 3.4, "variac")
    wire(ax, [(1.2, 3.9), (1.2, 4.05), (2.2, 4.05)])
    meter(ax, 2.65, 4.05, "V1")
    wire(ax, [(3.07, 4.05), (3.7, 4.05)])
    box(ax, 4.25, 3.6, 1.0, 1.2, "T/R")
    txt(ax, 4.25, 4.35, "dot", fs=9)
    wire(ax, [(3.7, 4.05), (3.85, 4.05), (3.85, 3.6)])
    wire(ax, [(1.2, 2.9), (1.2, 3.15), (3.85, 3.15)])
    meter(ax, 2.65, 2.75, "V2", "secondary open")
    wire(ax, [(3.07, 2.75), (3.85, 3.15)])
    panel(ax, 5.2, 2.0, 4.5, 2.3, "(b) Polarity: battery pulse + galvanometer")
    box(ax, 6.1, 3.9, 1.3, 0.7, "battery\npulse")
    wire(ax, [(6.75, 3.9), (7.5, 3.9)])
    box(ax, 8.1, 3.6, 1.0, 1.2, "T/R")
    txt(ax, 8.1, 4.35, "dot", fs=9)
    wire(ax, [(7.5, 3.9), (7.6, 3.9), (7.6, 3.6)])
    wire(ax, [(6.1, 3.55), (6.1, 3.15), (7.6, 3.15)])
    meter(ax, 8.9, 2.75, "G", "centre-zero")
    wire(ax, [(8.6, 3.15), (8.9, 3.17)])
    wire(ax, [(8.9, 2.33), (8.9, 3.15)])
    txt(ax, 7.45, 1.55, "kick direction = dot correspondence", fs=10)
    save(fig, "lab17_l17_polarity_ratio")

for fn in [lab01, lab02, lab03, lab04, lab05, lab06, lab07, lab08, lab09,
           lab10, lab11, lab12, lab13, lab14, lab15, lab16, lab17]:
    fn()
print("74 DONE")



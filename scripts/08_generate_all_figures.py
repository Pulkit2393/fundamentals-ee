#!/usr/bin/env python3
"""Generate all book figures deterministically with Matplotlib (SVG + 300-DPI PNG).

Every curve uses the same formulas/numbers as the manuscript chapters.
Schematics are original line drawings (boxes, wires, labels) -- no copied art.
Outputs: 06_BOOK_ASSETS/figures/figNN_*.{svg,png}
         06_BOOK_ASSETS/portraits_and_icons/icon_*.svg
"""
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, Rectangle

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
FIG = BASE / "06_BOOK_ASSETS" / "figures"
ICO = BASE / "06_BOOK_ASSETS" / "portraits_and_icons"
plt.rcParams.update({"font.size": 10, "axes.grid": True, "grid.alpha": 0.3})

# 2026 type system: Inter for figure text, STIX Two Math for math (offline OFL files).
from matplotlib import font_manager as _fm

for _fn in ("Inter-Regular.ttf", "Inter-Bold.ttf", "Inter-Italic.ttf", "STIXTwoMath-Regular.ttf"):
    _p = BASE / "assets" / "fonts" / "static" / _fn
    if _p.exists():
        _fm.fontManager.addfont(str(_p))
plt.rcParams["font.family"] = "Inter"
plt.rcParams["mathtext.fontset"] = "custom"
for _k in ("rm", "it", "bf", "cal", "sf", "tt"):
    plt.rcParams[f"mathtext.{_k}"] = "STIX Two Math"


def save(fig, name: str):
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / f"{name}.svg", bbox_inches="tight", pad_inches=0.12)
    fig.savefig(FIG / f"{name}.png", dpi=300, bbox_inches="tight", pad_inches=0.12)
    plt.close(fig)
    print("figure", name, flush=True)


NAVY = "#0F172A"; COPPER = "#D97706"; CYAN = "#0EA5E9"


def fig01_complex_plane():
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.axhline(0, color="k", lw=1); ax.axvline(0, color="k", lw=1)
    def arrow(z, label, color):
        ax.annotate("", xy=(z.real, z.imag), xytext=(0, 0),
                    arrowprops=dict(arrowstyle="->", color=color, lw=2))
        ax.text(z.real * 1.12, z.imag + 0.18, label, color=color, fontsize=11)
    z1 = 3 * np.exp(1j * np.radians(50)); z2 = 4 * np.exp(1j * np.radians(-30))
    arrow(z1, "$3\\angle50°$", "tab:blue"); arrow(z2, "$4\\angle-30°$", "tab:orange")
    arrow(z1 + z2, "sum $5.40\\angle3.16°$", "tab:green")
    ax.set_xlabel("real part"); ax.set_ylabel("imaginary part (j)")
    ax.set_aspect("equal"); ax.set_xlim(-1, 9.2); ax.set_ylim(-3.5, 4.5)
    save(fig, "fig01_complex_plane")


def fig02_sinusoid_phasor():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.4))
    t = np.linspace(0, 2 * np.pi, 400)
    a1.plot(np.degrees(t), 50 * np.sin(t + np.radians(30)), color="tab:blue")
    a1.axhline(0, color="k", lw=0.8)
    a1.set_xlabel("angle (deg)"); a1.set_ylabel("v(t) (V)")
    a1.set_title("$v = 50\\,\\sin(\\omega t + 30°)$")
    th = np.radians(30)
    a2.add_patch(Circle((0, 0), 50, fill=False, color="gray"))
    a2.annotate("", xy=(50 * np.cos(th), 50 * np.sin(th)), xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", lw=2, color="tab:blue"))
    a2.set_xlabel("cos reference"); a2.set_ylabel("sin reference")
    a2.set_title("Phasor $50\\angle30°$ (sine ref.)")
    a2.set_aspect("equal"); a2.set_xlim(-58, 58); a2.set_ylim(-58, 58)
    save(fig, "fig02_sinusoid_phasor")


def wire(ax, pts, color="k"):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=1.6)


def resistor(ax, x, y, horizontal=True, label=""):
    if horizontal:
        wire(ax, [(x, y), (x + 0.3, y)])
        ax.add_patch(Rectangle((x + 0.3, y - 0.12), 0.6, 0.24, fc="white", ec="k", lw=1.4, zorder=4))
        wire(ax, [(x + 0.9, y), (x + 1.2, y)])
        ax.text(x + 0.6, y + 0.28, label, ha="center", fontsize=10)
    else:
        wire(ax, [(x, y), (x, y + 0.3)])
        ax.add_patch(Rectangle((x - 0.12, y + 0.3), 0.24, 0.6, fc="white", ec="k", lw=1.4, zorder=4))
        wire(ax, [(x, y + 0.9), (x, y + 1.2)])
        ax.text(x + 0.3, y + 0.6, label, va="center", fontsize=10)


def source_v(ax, x, y, label="", vertical=False):
    if vertical:
        wire(ax, [(x, y), (x, y + 0.45)])
        ax.plot([x - 0.3, x + 0.3], [y + 0.45] * 2, color="k", lw=2)
        ax.plot([x - 0.18, x + 0.18], [y + 0.62] * 2, color="k", lw=1.2)
        wire(ax, [(x, y + 0.62), (x, y + 1.2)])
        ax.text(x + 0.38, y + 0.55, label, va="center", fontsize=10)
    else:
        wire(ax, [(x, y), (x + 0.45, y)])
        ax.plot([x + 0.45] * 2, [y - 0.3, y + 0.3], color="k", lw=2)
        ax.plot([x + 0.62] * 2, [y - 0.18, y + 0.18], color="k", lw=1.2)
        wire(ax, [(x + 0.62, y), (x + 1.2, y)])
        ax.text(x + 0.55, y + 0.38, label, ha="center", fontsize=10)


def fig03_two_mesh():
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    # Two-mesh ladder: left branch 12 V + 3 ohm, centre 2 ohm, right 6 ohm + 4 V.
    wire(ax, [(0, 3), (6, 3)]); wire(ax, [(0, 0), (6, 0)])
    # left branch: source low, resistor high (+ plate = long plate, lower)
    wire(ax, [(0, 0), (0, 0.6)])
    source_v(ax, 0, 0.6, "12 V", vertical=True)
    ax.text(-0.66, 1.05, "+", fontsize=13, va="center")
    resistor(ax, 0, 1.8, horizontal=False, label="3 Ω")
    # centre branch: 2 ohm
    resistor(ax, 2.4, 0, horizontal=False, label="2 Ω")
    wire(ax, [(2.4, 1.2), (2.4, 3)])
    # right branch: 6 ohm high, 4 V low
    resistor(ax, 6.0, 1.8, horizontal=False, label="6 Ω")
    wire(ax, [(6, 1.6), (6, 1.8)])
    source_v(ax, 6, 0.4, "4 V", vertical=True)
    ax.text(5.52, 0.85, "+", fontsize=13, va="center")
    wire(ax, [(6, 0), (6, 0.4)])
    # node dots at every junction
    for (nx, ny) in [(0, 3), (2.4, 3), (6, 3), (0, 0), (2.4, 0), (6, 0)]:
        ax.plot([nx], [ny], "o", color="k", ms=6, zorder=5)
    # clockwise mesh-current arrows (curved, inside each window)
    for (cx, cy, col, lab) in [(1.2, 1.5, "tab:blue", "mesh 1: $i_1$"),
                               (4.2, 1.5, "tab:orange", "mesh 2: $i_2$")]:
        a0, a1 = np.radians(115), np.radians(15)
        p0 = (cx + 0.5 * np.cos(a0), cy + 0.42 * np.sin(a0))
        p1 = (cx + 0.5 * np.cos(a1), cy + 0.42 * np.sin(a1))
        ax.annotate("", xy=p1, xytext=p0,
                    arrowprops=dict(arrowstyle="->", color=col, lw=1.9,
                                    connectionstyle="arc3,rad=-0.45"))
        ax.text(cx, cy - 0.12, lab, fontsize=11, color=col, ha="center", va="center")
    ax.set_xlim(-1, 7); ax.set_ylim(-0.6, 3.8); ax.axis("off"); ax.set_aspect("equal")
    save(fig, "fig03_two_mesh_circuit")


def fig04_rc_charging():
    t = np.linspace(0, 1.2, 400)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(t, 10 * (1 - np.exp(-t / 0.2)), label="$v_C(t)=10(1-e^{-t/0.2})$ V")
    ax.axhline(10, color="gray", ls="--", lw=1)
    ax.axvline(0.2, color="gray", ls=":", lw=1)
    ax.plot([0.2], [10 * (1 - math.exp(-1))], "o", color="tab:red")
    ax.annotate("one time constant: 6.3212 V", xy=(0.2, 6.3212), xytext=(0.35, 4.5),
                arrowprops=dict(arrowstyle="->", color="tab:red"))
    ax.set_xlabel("t (s)"); ax.set_ylabel("capacitor voltage (V)")
    ax.legend()
    save(fig, "fig04_rc_charging")


def fig05_rl_rise():
    t = np.linspace(0, 0.5, 400)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(t, 4 * (1 - np.exp(-t / 0.1)), label="$i_L(t)=4(1-e^{-10t})$ A")
    ax.axhline(4, color="gray", ls="--", lw=1); ax.axvline(0.1, color="gray", ls=":", lw=1)
    ax.plot([0.1], [4 * (1 - math.exp(-1))], "o", color="tab:red")
    ax.annotate("τ=0.1 s: 2.5285 A", xy=(0.1, 2.5285), xytext=(0.2, 1.2),
                arrowprops=dict(arrowstyle="->", color="tab:red"))
    ax.set_xlabel("t (s)"); ax.set_ylabel("inductor current (A)")
    ax.legend()
    save(fig, "fig05_rl_rise")


def fig06_rlc_ringdown():
    t = np.linspace(0, 0.03, 1200)
    i = -0.3333 * np.exp(-100 * t) * np.sin(300 * t)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(t * 1000, i)
    ax.axhline(0, color="k", lw=0.8)
    ax.set_xlabel("t (ms)"); ax.set_ylabel("loop current i(t) (A)")
    save(fig, "fig06_series_rlc_ringdown")


def fig07_phasor_series():
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
    for axd, (name, ang) in zip(axes, [("series RL", 53.1301), ("series RC", -53.1301)]):
        ax = axd
        ax.axhline(0, color="k", lw=0.8); ax.axvline(0, color="k", lw=0.8)
        ax.annotate("", xy=(138, 0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", lw=2, color="tab:red"))
        ax.text(60, 12, "$V_R=138$ V", color="tab:red")
        if name.endswith("RL"):
            ax.annotate("", xy=(138, 184), xytext=(138, 0), arrowprops=dict(arrowstyle="->", lw=2, color="tab:blue"))
            ax.text(100, 90, "$V_L=184$ V", color="tab:blue")
            ax.annotate("", xy=(138, 184), xytext=(0, 0), arrowprops=dict(arrowstyle="->", lw=2, color="k"))
        else:
            ax.annotate("", xy=(138, -184), xytext=(138, 0), arrowprops=dict(arrowstyle="->", lw=2, color="tab:blue"))
            ax.text(100, -110, "$V_C=184$ V", color="tab:blue")
            ax.annotate("", xy=(138, -184), xytext=(0, 0), arrowprops=dict(arrowstyle="->", lw=2, color="k"))
        ax.set_title(name + ": $|V|=230$ V"); ax.set_aspect("equal")
        ax.set_xlim(-30, 230); ax.set_ylim(-230, 230)
    save(fig, "fig07_phasor_series_RL_RC")


def fig08_resonance():
    R, Lv, C, V = 20, 0.1, 10e-6, 10
    f = np.linspace(80, 260, 600); w = 2 * np.pi * f
    Z = np.sqrt(R**2 + (w * Lv - 1 / (w * C))**2)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(f, V / Z, label="current magnitude")
    ax.axvline(159.1549, color="tab:red", ls="--", lw=1.2)
    ax.plot([159.1549], [0.5], "o", color="tab:red")
    ax.annotate("$f_0$=159.15 Hz, I=0.5 A", xy=(159.15, 0.5), xytext=(175, 0.38),
                arrowprops=dict(arrowstyle="->", color="tab:red"))
    ax.set_xlabel("frequency (Hz)"); ax.set_ylabel("I (A), 10 V rms source")
    ax.legend()
    save(fig, "fig08_series_resonance")


def fig09_three_phase():
    t = np.linspace(0, 360, 600)
    fig, ax = plt.subplots(figsize=(7, 4))
    for ph, lab, col in [(0, "R", "tab:red"), (-120, "Y", "tab:green"), (120, "B", "tab:blue")]:
        ax.plot(t, np.sin(np.radians(t + ph)), label=lab, color=col)
    ax.axhline(0, color="k", lw=0.8)
    ax.set_xlabel("angle (deg)"); ax.set_ylabel("phase voltage (pu)")
    ax.legend(); ax.set_xlim(0, 360)
    save(fig, "fig09_three_phase_waves")


def fig10_bh_and_gap():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8))
    H = np.linspace(0, 6000, 400)
    B = 1.8 * np.tanh(H / 900)  # schematic saturation shape (original drawing)
    a1.plot(H, B); a1.set_xlabel("H (A/m)"); a1.set_ylabel("B (T)")
    a1.set_title("B-H curve")
    a1.annotate("knee ~1.5-2 T", xy=(1500, 1.62), xytext=(2200, 0.9),
                arrowprops=dict(arrowstyle="->"))
    # core with gap schematic
    a2.add_patch(Rectangle((0.5, 1.5), 3, 1.2, fill=False, lw=2))
    a2.add_patch(Rectangle((3.5, 1.5), 0.35, 1.2, fill=True, fc="tab:orange", ec="k"))
    a2.add_patch(Rectangle((3.85, 1.5), 1.65, 1.2, fill=False, lw=2))
    for i in range(5):
        a2.plot([0.9 + i * 0.35] * 2, [1.5, 2.7], color="tab:blue", lw=2)
    a2.text(1.9, 2.9, "core (1 mm gap shaded)", ha="center", fontsize=10)
    a2.text(1.9, 1.05, "coil N turns", ha="center", fontsize=10)
    a2.set_title("Gapped core")
    a2.set_xlim(0, 6); a2.set_ylim(0.6, 3.3); a2.axis("off"); a2.set_aspect("equal")
    save(fig, "fig10_bh_curve_and_gap")


def fig11_transformer():
    fig, ax = plt.subplots(figsize=(6.8, 4.4))
    # Laminated core: two limbs + yokes, thin lamination lines across the iron.
    limbs = [(2.0, 0.8, 0.5, 2.9), (4.5, 0.8, 0.5, 2.9), (2.0, 3.2, 3.0, 0.5), (2.0, 0.8, 3.0, 0.5)]
    for (x, y, w, h) in limbs:
        ax.add_patch(Rectangle((x, y), w, h, fc="#E8EDF2", ec="k", lw=2))
    for (x, y, w, h) in limbs:
        n = max(2, int(h / 0.18))
        for i in range(1, n):
            ly = y + i * (h / n)
            ax.plot([x + 0.03, x + w - 0.03], [ly, ly], color="#7A8699", lw=0.7, alpha=0.8)
    # Windings: concentric loop ellipses embracing each limb.
    from matplotlib.patches import Ellipse
    for i in range(5):
        y = 1.45 + i * 0.42
        ax.add_patch(Ellipse((2.05, y), 0.85, 0.36, fill=False, ec="tab:red", lw=2))
        ax.add_patch(Ellipse((4.95, y), 0.85, 0.36, fill=False, ec="tab:blue", lw=2))
    # Terminals + polarity dots (dotted terminals at the top of both windings)
    wire(ax, [(1.62, 3.3), (0.85, 3.3)]); wire(ax, [(1.62, 1.15), (0.85, 1.15)])
    wire(ax, [(5.38, 3.3), (6.15, 3.3)]); wire(ax, [(5.38, 1.15), (6.15, 1.15)])
    for (dx, dy) in [(1.62, 3.3), (5.38, 3.3)]:
        ax.add_patch(Circle((dx, dy), 0.10, fc="k", ec="k", zorder=6))
    # Circulating flux arrows along the core centreline, clockwise.
    for (p0, p1) in [((3.05, 3.45), (3.95, 3.45)), ((4.75, 2.75), (4.75, 2.05)),
                     ((3.95, 1.05), (3.05, 1.05)), ((2.25, 1.75), (2.25, 2.45))]:
        ax.annotate("", xy=p1, xytext=p0,
                    arrowprops=dict(arrowstyle="->", color="tab:green", lw=1.8))
    ax.text(3.5, 3.82, "$\\Phi(t)$", ha="center", color="tab:green", fontsize=12, bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none", alpha=0.9))
    ax.text(0.30, 3.52, "primary $N_1$", color="tab:red", fontsize=11)
    ax.text(5.55, 3.52, "secondary $N_2$", color="tab:blue", fontsize=11)
    ax.text(0.30, 0.72, "$E_1$", color="tab:red", fontsize=11)
    ax.text(6.15, 0.72, "$E_2$", color="tab:blue", fontsize=11, ha="right")
    ax.text(3.5, 0.42, "laminated core · polarity dots at dotted terminals", ha="center", fontsize=10)
    ax.set_xlim(0, 6.6); ax.set_ylim(0.15, 4.15); ax.axis("off"); ax.set_aspect("equal")
    save(fig, "fig11_transformer_schematic")


def _rot_rect(cx, cy, w, h, ang_deg):
    a = math.radians(ang_deg)
    pts = []
    for (dx, dy) in [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]:
        pts.append((cx + dx * math.cos(a) - dy * math.sin(a),
                    cy + dx * math.sin(a) + dy * math.cos(a)))
    return pts


def fig12_dc_machine():
    fig, ax = plt.subplots(figsize=(6.6, 5.6))
    from matplotlib.patches import Polygon, Wedge, FancyArrowPatch
    lbl = dict(bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.2))
    # stator yoke + four salient poles with shoes (N top/bottom, S at sides)
    ax.add_patch(Circle((0, 0), 1.92, fill=False, lw=2.5))
    for ang, lab in [(90, "N"), (0, "S"), (270, "N"), (180, "S")]:
        a = math.radians(ang)
        for (r0, r1, wid) in [(1.38, 1.92, 0.54), (1.16, 1.42, 0.84)]:
            cx, cy = ((r0 + r1) / 2) * math.cos(a), ((r0 + r1) / 2) * math.sin(a)
            ax.add_patch(Polygon(_rot_rect(cx, cy, r1 - r0, wid, ang), closed=True,
                                 fc="#D7DEE8", ec="k", lw=1.4))
        ax.text(1.66 * math.cos(a), 1.66 * math.sin(a), lab, ha="center", va="center",
                fontsize=12, weight="bold")
    # armature core with slots and conductors
    ax.add_patch(Circle((0, 0), 1.10, fill=False, lw=2))
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        cx, cy = 0.96 * math.cos(a), 0.96 * math.sin(a)
        ax.add_patch(Polygon(_rot_rect(cx, cy, 0.26, 0.18, ang), closed=True,
                             fc="white", ec="k", lw=1.1))
        ax.plot([0.96 * math.cos(a)], [0.96 * math.sin(a)], "o", color="tab:orange", ms=5, zorder=5)
    # commutator: segmented ring around the shaft
    for k in range(12):
        ax.add_patch(Wedge((0, 0), 0.64, k * 30 + 2, k * 30 + 28,
                           width=0.22, fc="#C98A3D" if k % 2 == 0 else "#8A99AD", ec="k", lw=0.7))
    ax.add_patch(Circle((0, 0), 0.30, fc="white", ec="k", lw=1.6))
    # brushes riding the commutator at the horizontal axis, with leads out
    for sgn in (-1, 1):
        bx = sgn * 0.64
        ax.add_patch(Rectangle((bx - 0.13, -0.20), 0.26, 0.40, fc="#3B4656", ec="k", lw=1.2))
        wire(ax, [(bx + sgn * 0.13, 0), (sgn * 1.30, 0)])
        ax.plot([sgn * 1.30], [0], "o", color="k", ms=5)
    # air-gap flux arrows: short dashed arcs hugging the gap at the N poles
    for ang, rad in [(90, 0.55), (270, -0.55)]:
        a = math.radians(ang)
        p0 = (1.13 * math.cos(a - 0.42), 1.13 * math.sin(a - 0.42))
        p1 = (1.13 * math.cos(a + 0.42), 1.13 * math.sin(a + 0.42))
        ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="->", color="tab:green", lw=1.6,
                                     linestyle="dashed", connectionstyle=f"arc3,rad={rad}"))
    ax.text(-2.62, 1.42, "stator pole\nwith shoe", fontsize=10, va="center")
    ax.text(1.62, 1.68, "$\\Phi$ paths\nin gap", fontsize=10, color="tab:green", va="center",
            bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.5))
    ax.text(-2.62, -0.42, "brush +\nlead", fontsize=10, va="center")
    ax.text(2.02, -0.52, "commutator\nsegments", fontsize=10, va="center")
    ax.text(-2.88, -1.35, "armature slots +\nconductors", fontsize=10, va="center")
    ax.plot([0, 0], [1.48, 2.16], color="#5A6B82", lw=0.9, linestyle=(0, (2, 2)), zorder=1)
    ax.text(0, 2.30, "air gap", ha="center", fontsize=10, **lbl)
    ax.text(0.38, 0.22, "shaft", fontsize=10, **lbl)
    ax.set_xlim(-2.85, 2.85); ax.set_ylim(-2.15, 2.55); ax.axis("off"); ax.set_aspect("equal")
    save(fig, "fig12_dc_machine_schematic")


def fig13_induction():
    fig, ax = plt.subplots(figsize=(6.6, 5.2))
    from matplotlib.patches import Polygon
    # stator: outer ring, inner teeth with slots carrying winding dots
    ax.add_patch(Circle((0, 0), 2.05, fill=False, lw=2.5, color="tab:blue"))
    ax.add_patch(Circle((0, 0), 1.52, fill=False, lw=1.6, color="tab:blue"))
    for k, ang in enumerate(range(0, 360, 15)):
        a = math.radians(ang)
        cx, cy = 1.68 * math.cos(a), 1.68 * math.sin(a)
        ax.add_patch(Polygon(_rot_rect(cx, cy, 0.34, 0.22, ang), closed=True,
                             fc="white", ec="tab:blue", lw=1.1))
        col = "tab:red" if k % 2 == 0 else "tab:green"
        ax.plot([1.68 * math.cos(a)], [1.68 * math.sin(a)], "o", color=col, ms=4.5, zorder=5)
    # air gap: leader from top-centre label down to the gap band (82.5 degrees,
    # midway between slots at 75 and 90 degrees)
    _ga = math.radians(82.5)
    ax.plot([0.28 * math.cos(_ga), 0.30 * math.cos(_ga)],
            [2.24, 1.58 * math.sin(_ga)], color="#5A6B82", lw=0.9, linestyle=(0, (2, 2)), zorder=1)
    ax.annotate("", xy=(1.52 * math.cos(_ga), 1.52 * math.sin(_ga)),
                xytext=(1.28 * math.cos(_ga), 1.28 * math.sin(_ga)),
                arrowprops=dict(arrowstyle="<->", color="k", lw=1.3))
    ax.text(0.30 * math.cos(_ga), 2.30, "air gap", ha="center", fontsize=10,
            bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.2))
    # squirrel-cage rotor: core, bars, end ring, shaft
    ax.add_patch(Circle((0, 0), 1.26, fill=False, lw=2, color="tab:orange"))
    for ang in range(0, 360, 24):
        a = math.radians(ang)
        cx, cy = 1.08 * math.cos(a), 1.08 * math.sin(a)
        ax.add_patch(Polygon(_rot_rect(cx, cy, 0.30, 0.15, ang), closed=True,
                             fc="#F3C87E", ec="tab:orange", lw=1.1))
    ax.add_patch(Circle((0, 0), 0.90, fill=False, lw=1.3, color="tab:orange", linestyle=(0, (4, 2))))
    ax.add_patch(Circle((0, 0), 0.32, fc="white", ec="k", lw=1.6))
    ax.annotate("", xy=(0.55, 0.10), xytext=(-0.10, 0.55),
                arrowprops=dict(arrowstyle="->", lw=1.6, color="k",
                                connectionstyle="arc3,rad=0.45"))
    # rotating-field arrow sweeping the gap
    ax.annotate("", xy=(1.62 * math.cos(math.radians(35)), 1.62 * math.sin(math.radians(35))),
                xytext=(1.62 * math.cos(math.radians(80)), 1.62 * math.sin(math.radians(80))),
                arrowprops=dict(arrowstyle="->", lw=2, color="tab:green",
                                connectionstyle="arc3,rad=0.25"))
    ax.text(1.30, 1.95, "rotating field", color="tab:green", fontsize=10)
    ax.text(-2.78, 1.78, "stator core + slots", fontsize=10, va="center")
    ax.text(-2.62, -1.55, "cage bars", fontsize=10)
    ax.text(1.52, -1.22, "end ring (dashed)", fontsize=10, color="tab:orange",
            bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.2))
    ax.text(0.42, -0.28, "shaft", fontsize=10)
    ax.set_xlim(-2.8, 2.8); ax.set_ylim(-2.35, 2.35); ax.axis("off"); ax.set_aspect("equal")
    save(fig, "fig13_induction_rotor")


def fig14_power_triangle():
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot([0, 1200, 1200, 0], [0, 0, 900, 0], color="k", lw=2)
    ax.text(500, -90, "P = 1200 W", fontsize=11)
    ax.text(1250, 420, "Q = 900 var", fontsize=11, color="tab:red")
    ax.text(620, 520, "S = 1500 VA", fontsize=12, rotation=37)
    ax.annotate("", xy=(1200, 900), xytext=(0, 0), arrowprops=dict(arrowstyle="->", lw=2, color="tab:blue"))
    ax.set_xlabel("active power P"); ax.set_ylabel("reactive power Q")
    ax.set_xlim(-150, 1980); ax.set_ylim(-250, 1150); ax.set_aspect("equal")
    save(fig, "fig14_power_triangle")


def _wattmeter(ax, x_line, y_line, y_ref, label, color):
    """One wattmeter: CC (current coil) in series in the line; PC (potential
    coil) external branch bridging the line node ahead of the CC to the
    reference (Y) line, drawn as a vertical zigzag left of the box."""
    bx0, by0, bw, bh = x_line, y_line - 0.42, 1.15, 0.84
    ax.add_patch(Rectangle((bx0, by0), bw, bh, fill=False, ec=color, lw=2))
    # current coil: horizontal zigzag through the box centre
    xs = np.linspace(bx0 + 0.12, bx0 + bw - 0.12, 9)
    ys = y_line + np.where(np.arange(9) % 2 == 0, 0.10, -0.10)
    ax.plot(xs, ys, color=color, lw=1.8)
    ax.text(bx0 + bw / 2, by0 - 0.28, "CC", ha="center", fontsize=9, color=color)
    ax.text(bx0 + bw / 2, by0 + bh + 0.14, label, ha="center", fontsize=11,
            color=color, weight="bold")
    # potential coil: external vertical zigzag between line node and Y
    px = bx0 - 0.55
    lo, hi = min(y_line, y_ref), max(y_line, y_ref)
    ys2 = np.linspace(lo + 0.08, hi - 0.08, 11)
    xs2 = px + np.where(np.arange(11) % 2 == 0, 0.09, -0.09)
    ax.plot(xs2, ys2, color=color, lw=1.8)
    ax.plot([px], [y_line], "o", color=color, ms=5, zorder=5)
    ax.plot([px], [y_ref], "o", color=color, ms=5, zorder=5)
    ax.text(px - 0.22, (lo + hi) / 2, "PC", ha="right", va="center", fontsize=9, color=color)


def fig15_two_wattmeter():
    fig, ax = plt.subplots(figsize=(7.8, 4.6))
    # three-phase lines from the left
    for y, lab in [(3, "R"), (2, "Y"), (1, "B")]:
        wire(ax, [(0, y), (5.2, y)])
        ax.text(-0.4, y, lab, fontsize=13, va="center", weight="bold")
    ax.plot([-0.15], [2], "o", color="k", ms=5)
    # wattmeters: W1 CC in R with PC R-Y; W2 CC in B with PC B-Y (boxes drawn
    # over the lines; CC zigzag carries the line current through each box)
    _wattmeter(ax, 1.3, 3, 2, "W1", "tab:red")
    _wattmeter(ax, 1.3, 1, 2, "W2", "tab:blue")
    # break the R and B rails visually at the meter boxes is unnecessary: the
    # CC zigzag inside each box is the series element; redraw rail segments
    wire(ax, [(0, 3), (1.3, 3)]); wire(ax, [(2.45, 3), (5.2, 3)])
    wire(ax, [(0, 1), (1.3, 1)]); wire(ax, [(2.45, 1), (5.2, 1)])
    # balanced load
    ax.add_patch(Rectangle((5.2, 0.55), 1.5, 2.9, fill=False, ec="k", lw=2))
    ax.text(5.95, 2.0, "balanced\n3-phase\nload", ha="center", va="center", fontsize=10)
    for y in (3, 2, 1):
        ax.plot([5.2], [y], "o", color="k", ms=6, zorder=5)
    ax.set_xlim(-0.9, 7.2); ax.set_ylim(-0.1, 4.1); ax.axis("off")
    save(fig, "fig15_two_wattmeter")


def fig16_diode_iv():
    # schematic silicon p-n junction I-V: leakage, ~0.7 V knee, breakdown inset
    V = np.linspace(-3, 1.2, 800)
    I = np.where(V < 0.55, 0.004 * np.exp((V - 0.55) * 14), 1.0 + (V - 0.55) * 6.5)
    I = np.where(V < 0, -0.004 * (1 - np.exp(V * 2)), I)
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.plot(V, I, color=NAVY, lw=2, label="silicon p-n diode (schematic)")
    ax.axhline(0, color="k", lw=0.8); ax.axvline(0, color="k", lw=0.8)
    ax.plot([0.7, 0.7], [-0.15, 0.55], color=COPPER, lw=1.2, ls="--")
    ax.plot([-0.5, 0.7], [0.0, 0.0], color=COPPER, lw=0)  # anchor
    ax.annotate("forward knee ≈ 0.7 V (Si)", xy=(0.72, 0.5), xytext=(-2.9, 1.5),
                arrowprops=dict(arrowstyle="->", color=COPPER), color=COPPER, fontsize=10)
    ax.annotate("reverse leakage\n(µA scale)", xy=(-1.6, -0.004), xytext=(-2.9, -0.55),
                arrowprops=dict(arrowstyle="->", color=CYAN), color=CYAN, fontsize=10)
    ax.annotate("reverse breakdown ≈ −55 V\n(off-scale left)", xy=(-3.05, -0.02), xytext=(-2.9, -1.15),
                arrowprops=dict(arrowstyle="->", color="#DC2626"), color="#DC2626", fontsize=10)
    ax.set_xlabel("diode voltage $V_D$ (V)"); ax.set_ylabel("diode current $I_D$ (mA)")
    ax.set_ylim(-1.5, 2.2); ax.set_xlim(-3.1, 1.25)
    ax.legend(fontsize=9, loc="lower right")
    save(fig, "fig16_diode_iv")


def fig17_bjt_ce():
    fig, ax = plt.subplots(figsize=(7, 4.2))
    wire(ax, [(0.7, 3), (2.2, 3)]); resistor(ax, 0.7, 3, label="Rc 2.2k")
    wire(ax, [(1.9, 3), (1.9, 0.6)])
    # BJT symbol: vertical bar (collector-base line), slanted emitter with arrow, base lead
    ax.plot([1.9, 1.9], [0.6, 3.0], color="k", lw=3)
    wire(ax, [(0.7, 1.8), (1.9, 1.8)])
    ax.plot([1.9, 2.45], [0.6, 1.15], color="k", lw=2)
    ax.annotate("", xy=(2.32, 1.02), xytext=(2.12, 0.82),
                arrowprops=dict(arrowstyle="->", lw=2, color="tab:red"))
    ax.text(2.55, 0.95, "emitter (NPN)", color="tab:red", fontsize=10)
    ax.text(1.15, 1.9, "base", fontsize=10)
    wire(ax, [(2.45, 1.15), (3.6, 1.15)])
    wire(ax, [(0.7, 0.6), (1.9, 0.6)])
    ax.text(0.05, 3.15, "+Vcc", fontsize=11)
    ax.text(0.05, 0.35, "gnd", fontsize=11)
    ax.text(3.7, 1.15, "output", fontsize=10)
    ax.set_xlim(-0.4, 4.6); ax.set_ylim(0, 3.7); ax.axis("off")
    save(fig, "fig17_bjt_ce_circuit")


def fig18_opamp():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.5, 5.2))
    for ax in (a1, a2):
        ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-0.4, 6.6); ax.set_ylim(0.5, 4.3)
    # inverting (top): Vin -> Rin -> (-) node, Rf feedback, (+) grounded
    a1.add_patch(Rectangle((3.0, 1.3), 1.5, 1.9, fill=False, ec=NAVY, lw=2))
    a1.text(3.75, 2.25, "op-amp", ha="center", fontsize=11, color=NAVY)
    a1.text(3.1, 2.75, "−", fontsize=16, color=NAVY); a1.text(3.1, 1.6, "+", fontsize=14, color=NAVY)
    wire(a1, [(0.6, 2.75), (3.0, 2.75)], NAVY)
    resistor(a1, 1.0, 2.75, label="$R_{in}$ 10k")
    wire(a1, [(2.2, 2.75), (2.2, 3.7)], NAVY)
    resistor(a1, 2.2, 3.7, label="$R_f$ 100k")
    wire(a1, [(3.3, 3.7), (4.5, 3.7)], NAVY); wire(a1, [(4.5, 2.25), (4.5, 3.7)], NAVY)
    wire(a1, [(3.0, 1.6), (0.9, 1.6)], NAVY)
    a1.plot([0.9], [1.6], "o", color=NAVY)
    a1.text(0.1, 1.6, "gnd", fontsize=10, va="center", color=NAVY)
    wire(a1, [(4.5, 2.25), (6.0, 2.25)], NAVY)
    a1.text(4.7, 2.5, "$V_{out} = -10\\,V_{in}$", fontsize=11, color=COPPER)
    a1.text(0.1, 2.95, "$V_{in}$", fontsize=11, color=NAVY)
    a1.set_title("Inverting amplifier: gain $= -R_f/R_{in}$", fontsize=11, color=NAVY)
    # non-inverting (bottom): Vin -> (+), divider Rf/R1 to (-)
    a2.add_patch(Rectangle((3.0, 1.3), 1.5, 1.9, fill=False, ec=NAVY, lw=2))
    a2.text(3.75, 2.25, "op-amp", ha="center", fontsize=11, color=NAVY)
    a2.text(3.1, 2.75, "−", fontsize=16, color=NAVY); a2.text(3.1, 1.6, "+", fontsize=14, color=NAVY)
    wire(a2, [(0.6, 1.6), (3.0, 1.6)], NAVY)
    a2.text(0.1, 1.8, "$V_{in}$", fontsize=11, color=NAVY)
    wire(a2, [(4.5, 2.25), (6.0, 2.25)], NAVY)
    a2.text(4.7, 2.5, "$V_{out} = 11\\,V_{in}$", fontsize=11, color=COPPER)
    wire(a2, [(4.5, 2.25), (4.5, 3.7)], NAVY)
    wire(a2, [(2.2, 3.7), (3.3, 3.7)], NAVY)
    resistor(a2, 3.3, 3.7, label="$R_f$ 100k")
    wire(a2, [(2.2, 3.7), (2.2, 2.75)], NAVY)
    wire(a2, [(3.0, 2.75), (2.2, 2.75)], NAVY)
    resistor(a2, 2.2, 1.6, horizontal=False, label="")
    a2.text(2.0, 2.2, "$R_1$ 10k", fontsize=10, color=NAVY, ha="right", va="center")
    wire(a2, [(2.2, 0.9), (2.2, 1.6)], NAVY)
    a2.plot([2.2], [0.9], "o", color=NAVY, ms=4)
    a2.set_title("Non-inverting amplifier: gain $= 1 + R_f/R_1$", fontsize=11, color=NAVY)
    save(fig, "fig18_opamp_inverting")


def fig19_freq_response():
    f = np.linspace(10, 150, 500); w = 2 * np.pi * f
    Lv = 40 / (2 * np.pi * 50)
    Z = np.sqrt(30**2 + (w * Lv)**2)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(f, Z, label="|Z| series RL (R=30, XL=40 @50Hz)")
    for fv in (25, 50, 100):
        zv = math.hypot(30, 2 * math.pi * fv * Lv)
        ax.plot([fv], [zv], "o", color="tab:red")
        ax.text(fv + 2, zv + 2, f"{zv:.2f} Ω", fontsize=9, color="tab:red")
    ax.set_xlabel("frequency (Hz)"); ax.set_ylabel("|Z| (Ω)")
    ax.legend()
    save(fig, "fig19_frequency_response")


def fig20_vcurve():
    If = np.linspace(0.4, 2.0, 300)
    def Iarm(Ifv, load):
        return np.sqrt((0.5 * load) ** 2 + (0.9 * (Ifv - 1.15)) ** 2) + 0.15 * load
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(If, Iarm(If, 1.0), label="rated load")
    ax.plot(If, Iarm(If, 0.5), label="half load")
    ax.set_xlabel("field current (pu)"); ax.set_ylabel("armature current (pu)")
    ax.legend()
    save(fig, "fig20_synchronous_vcurve")


def fig21_roadmap():
    # Wide banner (~7:1) so Page 3 carries it at a compact ~24 mm print height.
    fig, ax = plt.subplots(figsize=(14, 2.2))
    boxes = ["CH00\nToolkit", "CH01-03\nDC Circuits", "CH04-06\nAC + 3-Ph",
             "CH07-08\nMagnetics", "CH09-11\nMachines", "CH12+Apps\nMeasure+Apps"]
    for i, b in enumerate(boxes):
        x = i * 2.25
        ax.add_patch(Rectangle((x, 0.25), 2.0, 0.5, fill=True, fc="tab:blue", alpha=0.75, ec="k"))
        ax.text(x + 1.0, 0.5, b, ha="center", va="center", color="white", fontsize=13)
        if i < len(boxes) - 1:
            ax.annotate("", xy=(x + 2.22, 0.5), xytext=(x + 2.02, 0.5),
                        arrowprops=dict(arrowstyle="->", lw=2))
    ax.set_xlim(-0.15, 13.45); ax.set_ylim(0.05, 0.95); ax.axis("off")
    save(fig, "fig21_book_roadmap")


def fig28_series_rlc_underdamped():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.4), gridspec_kw={"width_ratios": [1, 1.25]})
    a1.axis("off"); a1.set_aspect("equal")
    a1.set_xlim(-1.75, 4.5); a1.set_ylim(-0.55, 3.55)
    # left branch: capacitor (plate gap), top: R, right: L bumps, bottom rail
    wire(a1, [(0.0, 0.4), (0.0, 1.15)], NAVY); wire(a1, [(0.0, 1.62), (0.0, 3.0)], NAVY)
    a1.plot([-0.38, 0.38], [1.28, 1.28], color=NAVY, lw=2.4)
    a1.plot([-0.38, 0.38], [1.49, 1.49], color=NAVY, lw=2.4)
    a1.text(-1.70, 1.38, "$C$ 100 µF", fontsize=10.5, color=NAVY, va="center")
    wire(a1, [(0.0, 3.0), (1.0, 3.0)], NAVY)
    resistor(a1, 1.0, 3.0, label="$R$ 20 Ω")
    wire(a1, [(2.2, 3.0), (3.6, 3.0)], NAVY)
    ys = np.linspace(1.55, 3.0, 120)
    xs = 3.6 + 0.20 * np.abs(np.sin((ys - 1.55) / (3.0 - 1.55) * 3 * np.pi))
    a1.plot(xs, ys, color=NAVY, lw=1.8)
    a1.text(4.0, 2.28, "$L$ 0.1 H", fontsize=11, color=NAVY, va="center")
    wire(a1, [(3.6, 0.4), (3.6, 1.55)], NAVY)
    wire(a1, [(3.6, 0.4), (0.0, 0.4)], NAVY)
    a1.text(1.8, 0.82, "$v_C(0)$ = 10 V, $i(0)$ = 0 (initial conditions)", fontsize=10.5, color=COPPER, ha="center")
    _arrow(a1, (1.15, 2.42), (1.95, 2.42)); a1.text(1.30, 2.52, "$i(t)$ ring-down", fontsize=10, color=COPPER)
    a1.set_title("Series RLC loop (source removed)", fontsize=11, color=NAVY)
    # right: underdamped current with envelope (Ex 0.15 / Ch.3 values)
    a2.set_title("Underdamped current $i(t) = -0.3333\\,e^{-100t}\\sin(300t)$ A", fontsize=11, color=NAVY)
    tt = np.linspace(0, 0.045, 900)
    env = 0.3333 * np.exp(-100 * tt)
    cur = -env * np.sin(300 * tt)
    a2.plot(tt * 1000, cur, color=COPPER, lw=2)
    a2.plot(tt * 1000, env, color=NAVY, lw=1.2, ls="--")
    a2.plot(tt * 1000, -env, color=NAVY, lw=1.2, ls="--")
    a2.axhline(0, color="0.7", lw=0.8)
    a2.annotate("", xy=(20.94, -0.045), xytext=(0, -0.045),
                arrowprops=dict(arrowstyle="<->", color=CYAN, lw=1.4))
    a2.text(10.4, -0.145, "$T_d = 20.9$ ms", fontsize=10, color=CYAN, ha="center")
    a2.text(24, 0.205, "envelope $e^{-\\alpha t}$, α = 100 s⁻¹", fontsize=10, color=NAVY)
    a2.text(19, -0.30, "$\\omega_d$ = 300 rad/s (light damping)", fontsize=9.5, color=COPPER)
    a2.set_xlabel("t (ms)", fontsize=10); a2.set_ylabel("i (A)", fontsize=10)
    a2.set_xlim(0, 45); a2.set_ylim(-0.42, 0.42)
    a2.grid(alpha=0.25); a2.tick_params(labelsize=9)
    save(fig, "fig28_series_rlc_underdamped")


def fig29_thevenin_equivalent():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.2))
    for ax in (a1, a2):
        ax.axis("off"); ax.set_aspect("equal")
    # left: arbitrary linear network python box with terminals A-B
    a1.set_xlim(-0.4, 4.4); a1.set_ylim(-0.5, 3.2)
    a1.add_patch(Rectangle((0.2, 0.7), 2.2, 1.9, fill=False, ec=NAVY, lw=2))
    a1.text(1.3, 1.65, "any linear\nnetwork", ha="center", va="center", fontsize=11, color=NAVY)
    wire(a1, [(2.4, 2.15), (3.9, 2.15)], NAVY); wire(a1, [(2.4, 1.0), (3.9, 1.0)], NAVY)
    a1.plot([3.9], [2.15], "o", color=NAVY, ms=6); a1.plot([3.9], [1.0], "o", color=NAVY, ms=6)
    a1.text(4.02, 2.15, "A", fontsize=12, color=NAVY, va="center")
    a1.text(4.02, 1.0, "B", fontsize=12, color=NAVY, va="center")
    a1.set_title("Network at terminals A-B", fontsize=11, color=NAVY)
    # right: Thevenin equivalent driving the same terminals
    a2.set_xlim(-0.4, 4.9); a2.set_ylim(-0.5, 3.2)
    wire(a2, [(0.5, 0.45), (0.5, 1.0)], NAVY); wire(a2, [(0.5, 1.75), (0.5, 2.9)], NAVY)
    source_v(a2, 0.5, 1.0, "$V_{th}$", vertical=True)
    wire(a2, [(0.5, 2.9), (1.3, 2.9)], NAVY)
    resistor(a2, 1.3, 2.9, label="")
    a2.text(1.6, 2.52, "$R_{th}$", ha="center", fontsize=11, color=NAVY)
    wire(a2, [(2.5, 2.9), (4.1, 2.9)], NAVY)
    wire(a2, [(4.1, 2.9), (4.1, 2.2)], NAVY)
    resistor(a2, 4.1, 1.0, horizontal=False, label="$R_L$ load")
    wire(a2, [(4.1, 0.45), (4.1, 1.0)], NAVY)
    wire(a2, [(4.1, 0.45), (0.5, 0.45)], NAVY)
    a2.plot([4.1], [2.9], "o", color=NAVY, ms=6); a2.plot([4.1], [0.45], "o", color=NAVY, ms=6)
    a2.text(4.22, 2.9, "A", fontsize=12, color=NAVY, va="center")
    a2.text(4.22, 0.45, "B", fontsize=12, color=NAVY, va="center")
    _arrow(a2, (1.1, 0.85), (1.9, 0.85)); a2.text(1.05, 0.55, "same terminal behaviour", fontsize=10, color=COPPER)
    a2.set_title("Thevenin equivalent", fontsize=11, color=NAVY)
    save(fig, "fig29_thevenin_equivalent")


def _inductor_h(ax, x0, x1, y, color=NAVY, n=3):
    w = (x1 - x0) / n
    th = np.linspace(np.pi, 0, 40)
    for i in range(n):
        cx = x0 + w * (i + 0.5)
        ax.plot(cx + (w / 2) * np.cos(th), y + (w / 2) * np.sin(th), color=color, lw=1.8)


def _inductor_v(ax, x, y0, y1, color=NAVY, n=3):
    h = (y1 - y0) / n
    tt = np.linspace(0, 1, 40)
    for i in range(n):
        cy = y0 + h * (i + 0.5)
        ax.plot(x + (h / 2) * np.sin(np.pi * tt), cy - h / 2 + h * tt, color=color, lw=1.8)


def fig30_ch2_running_circuit():
    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    ax.axis("off"); ax.set_aspect("equal")
    ax.set_xlim(-1.3, 5.5); ax.set_ylim(-1.0, 3.7)
    # Node A top rail, ground bottom rail: three parallel branches
    wire(ax, [(0, 3.1), (4.2, 3.1)], NAVY); wire(ax, [(0, 0.3), (4.2, 0.3)], NAVY)
    for (nx, ny) in [(0, 3.1), (2.1, 3.1), (4.2, 3.1)]:
        ax.plot([nx], [ny], "o", color=NAVY, ms=6, zorder=5)
    ax.text(2.1, 3.38, "node A", fontsize=12, color=NAVY, ha="center", weight="bold")
    # left branch: 12 V source (bottom) + 2 ohm (top)
    source_v(ax, 0, 0.3, "12 V", vertical=True)
    ax.text(-0.48, 0.75, "+", fontsize=13, color=CYAN, va="center")
    wire(ax, [(0, 1.5), (0, 1.85)], NAVY)
    resistor(ax, 0, 1.85, horizontal=False, label="2 Ω")
    wire(ax, [(0, 3.05), (0, 3.1)], NAVY)
    # middle branch: 4 ohm load A to ground
    wire(ax, [(2.1, 0.3), (2.1, 0.95)], NAVY)
    resistor(ax, 2.1, 0.95, horizontal=False, label="4 Ω load")
    wire(ax, [(2.1, 2.15), (2.1, 3.1)], NAVY)
    # right branch: 6 V source (bottom) + 1 ohm (top)
    source_v(ax, 4.2, 0.3, "6 V", vertical=True)
    ax.text(3.72, 0.75, "+", fontsize=13, color=CYAN, va="center")
    wire(ax, [(4.2, 1.5), (4.2, 1.85)], NAVY)
    resistor(ax, 4.2, 1.85, horizontal=False, label="1 Ω")
    wire(ax, [(4.2, 3.05), (4.2, 3.1)], NAVY)
    # ground symbol under middle of bottom rail
    wire(ax, [(2.1, 0.3), (2.1, -0.12)], NAVY)
    for wdt, yy in [(0.7, -0.12), (0.45, -0.26), (0.2, -0.40)]:
        ax.plot([2.1 - wdt / 2, 2.1 + wdt / 2], [yy, yy], color=NAVY, lw=1.8)
    ax.set_title("Running circuit of Section 2.1.2 (reused in Sections 2.1-2.4)", fontsize=11, color=NAVY)
    save(fig, "fig30_ch2_running_circuit")


def fig31_bode_curves():
    f = np.logspace(1, 4, 800)
    w = 2 * np.pi * f
    # RC low-pass: fc = 1 kHz
    wc = 2 * np.pi * 1000.0
    Hrc = 1 / (1 + 1j * w / wc)
    mag_rc = 20 * np.log10(np.abs(Hrc)); ph_rc = np.degrees(np.angle(Hrc))
    asym_rc = np.where(f <= 1000.0, 0.0, -20 * np.log10(f / 1000.0))
    # Series RLC band-pass across R (Chapter 5 values): f0 = 100 Hz, Q = 6.2832
    R, L, C = 10.0, 0.1, 25.3303e-6
    w0 = 1 / math.sqrt(L * C); f0 = w0 / (2 * math.pi); Q = math.sqrt(L / C) / R
    Hrlc = R / (R + 1j * (w * L - 1 / (w * C)))
    mag_rlc = 20 * np.log10(np.abs(Hrlc)); ph_rlc = np.degrees(np.angle(Hrlc))
    asym_rlc = np.where(f <= f0, 20 * np.log10(f / f0), -20 * np.log10(f / f0)) - 20 * np.log10(Q)  # asymptotes meet at 1/Q: -20log10(Q) dB (exact peak 0 dB)
    print(f"Bode check: RC fc=1000 Hz mag@fc={20*math.log10(abs(1/(1+1j))):.4f} dB phase@fc=-45 | "
          f"RLC f0={f0:.2f} Hz Q={Q:.4f} |H(f0)|dB={20*math.log10(abs(Hrlc[np.argmin(abs(f-f0))])):.3f}", flush=True)
    fig, axes = plt.subplots(2, 2, figsize=(9, 6.2))
    a = axes[0][0]
    a.plot(f, mag_rc, color=COPPER, lw=2, label="exact")
    a.plot(f, asym_rc, color=NAVY, lw=1.4, ls="--", label="asymptotic")
    a.axvline(1000, color="gray", ls=":", lw=1); a.axhline(-3.0103, color="gray", ls=":", lw=1)
    a.set_xscale("log"); a.set_title("RC low-pass magnitude", fontsize=11, color=NAVY)
    a.set_ylabel("magnitude (dB)"); a.grid(alpha=0.3); a.legend(fontsize=9)
    a.text(120, -2.0, "fc = 1 kHz, −3.01 dB", fontsize=10, color=NAVY,
           bbox=dict(facecolor="white", alpha=0.9, edgecolor="none", pad=2))
    a = axes[0][1]
    a.plot(f, ph_rc, color=COPPER, lw=2)
    a.axvline(1000, color="gray", ls=":", lw=1); a.axhline(-45, color="gray", ls=":", lw=1)
    a.set_xscale("log"); a.set_title("RC low-pass phase", fontsize=11, color=NAVY)
    a.set_ylabel("phase (degrees)"); a.grid(alpha=0.3)
    a = axes[1][0]
    a.plot(f, mag_rlc, color=COPPER, lw=2, label="exact")
    a.plot(f, asym_rlc, color=NAVY, lw=1.4, ls="--", label="asymptotic")
    a.axvline(f0, color="gray", ls=":", lw=1)
    a.set_xscale("log"); a.set_title("Series RLC band-pass magnitude (across R)", fontsize=11, color=NAVY)
    a.set_ylabel("magnitude (dB)"); a.set_xlabel("frequency (Hz)"); a.grid(alpha=0.3); a.legend(fontsize=9)
    a.text(13, -11.0, f"f0 = {f0:.0f} Hz, Q = {Q:.2f}", fontsize=10, color=NAVY,
           bbox=dict(facecolor="white", alpha=0.9, edgecolor="none", pad=2))
    a = axes[1][1]
    a.plot(f, ph_rlc, color=COPPER, lw=2)
    a.axvline(f0, color="gray", ls=":", lw=1); a.axhline(0, color="gray", ls=":", lw=1)
    a.set_xscale("log"); a.set_title("Series RLC band-pass phase", fontsize=11, color=NAVY)
    a.set_ylabel("phase (degrees)"); a.set_xlabel("frequency (Hz)"); a.grid(alpha=0.3)
    save(fig, "fig31_bode_curves")


def fig32_transformer_equivalents():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.8))
    for ax in (a1, a2):
        ax.axis("off"); ax.set_aspect("equal")
    # --- exact T equivalent (left)
    a1.set_xlim(-0.6, 7.4); a1.set_ylim(-0.4, 3.7)
    source_v(a1, 0.3, 0.5, "$V_1$", vertical=True)
    wire(a1, [(0.3, 1.7), (0.3, 2.8)], NAVY); wire(a1, [(0.3, 2.8), (1.1, 2.8)], NAVY)
    resistor(a1, 1.1, 2.8, label="")
    a1.text(1.4, 2.40, "$R_1$", ha="center", fontsize=11, color=NAVY)
    wire(a1, [(2.3, 2.8), (1.9, 2.8)], NAVY)
    _inductor_h(a1, 1.9, 2.7, 2.8)
    a1.text(2.3, 2.40, "$jX_1$", ha="center", fontsize=11, color=NAVY)
    wire(a1, [(2.7, 2.8), (3.9, 2.8)], NAVY)
    a1.plot([3.1], [2.8], "o", color=NAVY, ms=6, zorder=5)
    # shunt branches Rc (x=2.95) and jXm (x=3.35) from the magnetising node
    wire(a1, [(2.95, 2.8), (2.95, 2.35)], NAVY)
    resistor(a1, 2.95, 1.25, horizontal=False, label="")
    wire(a1, [(2.95, 0.5), (2.95, 1.25)], NAVY)
    a1.text(2.62, 1.65, "$R_c$", ha="right", va="center", fontsize=11, color=NAVY)
    wire(a1, [(3.45, 2.8), (3.45, 2.30)], NAVY)
    _inductor_v(a1, 3.45, 1.15, 2.30)
    wire(a1, [(3.45, 0.5), (3.45, 1.15)], NAVY)
    a1.text(4.02, 1.72, "$jX_m$", ha="left", va="center", fontsize=11, color=NAVY)
    # secondary series arm jX2' + R2'
    _inductor_h(a1, 4.3, 5.1, 2.8)
    a1.text(4.7, 2.40, "$jX'_2$", ha="center", fontsize=11, color=NAVY)
    wire(a1, [(3.9, 2.8), (4.3, 2.8)], NAVY); wire(a1, [(5.1, 2.8), (5.4, 2.8)], NAVY)
    resistor(a1, 5.4, 2.8, label="")
    a1.text(5.7, 2.40, "$R'_2$", ha="center", fontsize=11, color=NAVY)
    wire(a1, [(6.6, 2.8), (6.9, 2.8)], NAVY)
    wire(a1, [(0.3, 0.5), (6.9, 0.5)], NAVY)
    for (nx, ny) in [(6.9, 2.8), (6.9, 0.5)]:
        a1.plot([nx], [ny], "o", color=NAVY, ms=6, zorder=5)
    a1.text(7.05, 1.65, "to load\n(referred)", fontsize=10, color=NAVY, va="center")
    a1.set_title("Exact T equivalent", fontsize=11, color=NAVY)
    # --- cantilever equivalent (right)
    a2.set_xlim(-0.6, 7.4); a2.set_ylim(-0.4, 3.7)
    source_v(a2, 0.3, 0.5, "$V_1$", vertical=True)
    wire(a2, [(0.3, 1.7), (0.3, 2.8)], NAVY); wire(a2, [(0.3, 2.8), (1.1, 2.8)], NAVY)
    resistor(a2, 1.1, 2.8, label="")
    a2.text(1.4, 2.40, "$R_{eq}$", ha="center", fontsize=11, color=NAVY)
    wire(a2, [(2.3, 2.8), (1.9, 2.8)], NAVY)
    _inductor_h(a2, 1.9, 2.7, 2.8)
    a2.text(2.3, 2.40, "$X_{eq}$", ha="center", fontsize=11, color=NAVY)
    wire(a2, [(2.7, 2.8), (4.6, 2.8)], NAVY)
    a2.plot([4.45], [2.8], "o", color=NAVY, ms=6, zorder=5)
    wire(a2, [(4.25, 2.8), (4.25, 2.35)], NAVY)
    resistor(a2, 4.25, 1.25, horizontal=False, label="")
    wire(a2, [(4.25, 0.5), (4.25, 1.25)], NAVY)
    a2.text(3.92, 1.65, "$R_c$", ha="right", va="center", fontsize=11, color=NAVY)
    wire(a2, [(4.75, 2.8), (4.75, 2.30)], NAVY)
    _inductor_v(a2, 4.75, 1.15, 2.30)
    wire(a2, [(4.75, 0.5), (4.75, 1.15)], NAVY)
    a2.text(5.32, 1.72, "$jX_m$", ha="left", va="center", fontsize=11, color=NAVY)
    wire(a2, [(4.6, 2.8), (6.9, 2.8)], NAVY)
    wire(a2, [(0.3, 0.5), (6.9, 0.5)], NAVY)
    for (nx, ny) in [(6.9, 2.8), (6.9, 0.5)]:
        a2.plot([nx], [ny], "o", color=NAVY, ms=6, zorder=5)
    a2.text(7.05, 1.65, "to load", fontsize=10, color=NAVY, va="center")
    a2.set_title("Cantilever (approximate) equivalent", fontsize=11, color=NAVY)
    save(fig, "fig32_transformer_equivalents")


def fig33_transformer_phasor():
    fig, ax = plt.subplots(figsize=(7.6, 4.4))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.2, 10.2); ax.set_ylim(-4.2, 3.4)
    O = np.array([0.0, 0.0]); V2p = np.array([6.0, 0.0])
    phi = math.radians(36.87)
    idir = np.array([math.cos(-phi), math.sin(-phi)])
    perp = np.array([-idir[1], idir[0]])
    P1 = V2p + 0.9 * idir
    P2 = P1 + 2.6 * perp
    def arr(p, q, col, lw=2.2):
        ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="->", color=col, lw=lw, shrinkA=0, shrinkB=0))
    arr(O, V2p, NAVY, 2.6)
    ax.plot([V2p[0], P1[0]], [V2p[1], P1[1]], color=COPPER, lw=2.0, solid_capstyle="round")
    arr(P1, P2, COPPER, 2.0)
    arr(O, P2, NAVY, 2.4)
    arr(O, O + 4.6 * idir, CYAN, 2.0)
    ax.text(3.0, 0.35, "$V_2$ (load voltage)", fontsize=11, color=NAVY)
    ax.text(4.35, -2.35, "$I_2$ lagging by $\\phi$", fontsize=11, color=CYAN)
    ax.text(6.15, -0.75, "$I_2 R_{eq}$", fontsize=11, color=COPPER)
    ax.text(8.42, 1.05, "$jI_2 X_{eq}$", fontsize=11, color=COPPER)
    ax.text(5.2, 2.05, "$E_2 = V_2 + I_2(R_{eq} + jX_{eq})$", fontsize=11, color=NAVY)
    ax.text(1.15, -0.55, "$\\phi$", fontsize=12, color=NAVY)
    ax.set_title("Loaded transformer phasor, lagging pf (illustrative drops)", fontsize=11, color=NAVY)
    save(fig, "fig33_transformer_phasor")


def _dc_armature_loop(ax, series_rf=False):
    """Armature loop: Eb circle left, Ra top, terminals right. Returns nothing."""
    wire(ax, [(0.4, 0.6), (0.4, 1.27)], NAVY); wire(ax, [(0.4, 2.13), (0.4, 2.8)], NAVY)
    ax.add_patch(Circle((0.4, 1.7), 0.43, fill=False, ec=NAVY, lw=1.8))
    ax.text(0.4, 1.7, "$E_b$", ha="center", va="center", fontsize=11, color=NAVY)
    wire(ax, [(0.4, 2.8), (1.0, 2.8)], NAVY)
    resistor(ax, 1.0, 2.8, label="$R_a$")
    if series_rf:
        wire(ax, [(2.2, 2.8), (2.4, 2.8)], NAVY)
        resistor(ax, 2.4, 2.8, label="$R_f$")
        wire(ax, [(3.6, 2.8), (3.7, 2.8)], NAVY)
    else:
        wire(ax, [(2.2, 2.8), (3.7, 2.8)], NAVY)
    wire(ax, [(3.7, 2.8), (3.7, 0.6)], NAVY); wire(ax, [(0.4, 0.6), (3.7, 0.6)], NAVY)
    ax.plot([3.7], [2.8], "o", color=NAVY, ms=6, zorder=5)
    ax.plot([3.7], [0.6], "o", color=NAVY, ms=6, zorder=5)
    ax.text(3.92, 2.8, "+", fontsize=12, color=CYAN, va="center")
    ax.text(3.92, 0.6, "−", fontsize=12, color=CYAN, va="center")


def fig34_dc_equivalents():
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.6))
    for ax in axes:
        ax.axis("off"); ax.set_aspect("equal")
        ax.set_xlim(-0.3, 6.4); ax.set_ylim(-0.2, 3.9)
    # (a) separately excited: armature loop + independent field loop (right)
    a = axes[0]
    _dc_armature_loop(a)
    wire(a, [(4.5, 0.9), (4.5, 1.5)], COPPER); wire(a, [(4.5, 2.3), (4.5, 2.9)], COPPER)
    a.add_patch(Circle((4.5, 1.9), 0.4, fill=False, ec=COPPER, lw=1.8))
    a.text(4.5, 1.9, "$V_f$", ha="center", va="center", fontsize=11, color=COPPER)
    wire(a, [(4.5, 2.9), (4.85, 2.9)], COPPER)
    resistor(a, 4.85, 2.9, label="$R_f$")
    wire(a, [(6.05, 2.9), (6.2, 2.9)], COPPER)
    wire(a, [(6.2, 2.9), (6.2, 0.9)], COPPER); wire(a, [(4.5, 0.9), (6.2, 0.9)], COPPER)
    a.text(5.35, 0.16, "separate\nfield supply", ha="center", fontsize=10, color=COPPER)
    a.set_title("Separately excited", fontsize=11, color=NAVY)
    # (b) shunt: Rf across armature terminals
    a = axes[1]
    _dc_armature_loop(a)
    wire(a, [(4.9, 2.8), (3.7, 2.8)], NAVY)
    wire(a, [(4.9, 2.8), (4.9, 2.4)], NAVY)
    resistor(a, 4.9, 1.2, horizontal=False, label="$R_f$")
    wire(a, [(4.9, 0.6), (4.9, 1.2)], NAVY); wire(a, [(4.9, 0.6), (3.7, 0.6)], NAVY)
    a.plot([4.9], [2.8], "o", color=NAVY, ms=6, zorder=5); a.plot([4.9], [0.6], "o", color=NAVY, ms=6, zorder=5)
    a.set_title("Shunt (field across armature)", fontsize=11, color=NAVY)
    # (c) series: Rf in series with armature
    a = axes[2]
    _dc_armature_loop(a, series_rf=True)
    a.text(4.35, 1.7, "field in\nseries with\narmature", fontsize=10, color=COPPER, va="center")
    a.set_title("Series", fontsize=11, color=NAVY)
    save(fig, "fig34_dc_equivalents")


def fig35_dc_torque_speed():
    # Shunt (Chapter 9 values): V=230, Ra=0.2, kPhi=1.4069
    V, Ra, k = 230.0, 0.2, 1.4069
    w_sh = np.linspace(0, V / k, 200)          # 0 .. ideal no-load speed
    T_sh = k * (V - k * w_sh) / Ra             # Ia = (V - Eb)/Ra, Eb = k*omega
    # Series anchored at (omega=157.0796, Ia=40 A, V=230, Ra=0.3): Eb = c*Ia*omega, T = c*Ia^2
    c = (230 - 40 * 0.3) / (40 * 157.0796)
    wr = np.linspace(8, 185, 400)
    Ia_s = V / (c * wr + 0.3); T_se = c * Ia_s ** 2
    print(f"DC T-w check: series c={c:.6f}, T@157.0796={c*(V/(c*157.0796+0.3))**2:.4f} (anchor Ia=40 -> T={c*1600:.4f})", flush=True)
    fig, ax = plt.subplots(figsize=(7.6, 4.6))
    ax.plot(w_sh, T_sh, color=NAVY, lw=2.4, label="shunt: constant flux, slight droop")
    ax.plot(wr, T_se, color=COPPER, lw=2.4, label="series: flux proportional to Ia (idealised)")
    ax.plot([157.0796], [63.3118], "o", color=NAVY, ms=7)
    ax.annotate("shunt rated point\n(157.08 rad/s, 63.31 N·m)", xy=(157.0796, 63.3118),
                xytext=(118, 82), fontsize=10, color=NAVY,
                bbox=dict(facecolor="white", alpha=0.9, edgecolor="none", pad=2),
                arrowprops=dict(arrowstyle="->", color=NAVY))
    ax.annotate("series torque rises steeply\nat low speed (starting)", xy=(86, 128),
                xytext=(18, 108), fontsize=10, color=COPPER,
                bbox=dict(facecolor="white", alpha=0.9, edgecolor="none", pad=2),
                arrowprops=dict(arrowstyle="->", color=COPPER))
    ax.set_xlim(0, 185); ax.set_ylim(0, 140)
    ax.set_xlabel("angular speed ω (rad/s)"); ax.set_ylabel("torque T (N·m)")
    ax.set_title("DC machine torque-speed characteristics compared", fontsize=11, color=NAVY)
    ax.grid(alpha=0.3); ax.legend(fontsize=9, loc="lower left")
    save(fig, "fig35_dc_torque_speed")


def fig36_induction_steinmetz():
    fig, ax = plt.subplots(figsize=(9.5, 3.8))
    ax.axis("off"); ax.set_aspect("equal")
    ax.set_xlim(-0.9, 8.6); ax.set_ylim(-0.3, 3.7)
    wire(ax, [(0.3, 2.6), (0.9, 2.6)], NAVY); wire(ax, [(0.3, 0.5), (7.5, 0.5)], NAVY)
    ax.plot([0.3], [2.6], "o", color=NAVY, ms=6, zorder=5); ax.plot([0.3], [0.5], "o", color=NAVY, ms=6, zorder=5)
    ax.text(-0.75, 1.55, "per-phase\ninput", fontsize=10, color=NAVY, va="center")
    resistor(ax, 0.9, 2.6, label="")
    ax.text(1.2, 2.20, "$R_1$", ha="center", fontsize=11, color=NAVY)
    wire(ax, [(2.1, 2.6), (2.3, 2.6)], NAVY)
    _inductor_h(ax, 2.3, 3.1, 2.6)
    ax.text(2.7, 2.20, "$jX_1$", ha="center", fontsize=11, color=NAVY)
    wire(ax, [(3.1, 2.6), (4.3, 2.6)], NAVY)
    # shunt Rc and jXm branches
    wire(ax, [(3.35, 2.6), (3.35, 2.2)], NAVY)
    resistor(ax, 3.35, 1.05, horizontal=False, label="")
    wire(ax, [(3.35, 0.5), (3.35, 1.05)], NAVY)
    ax.text(3.02, 1.55, "$R_c$", ha="right", va="center", fontsize=11, color=NAVY)
    wire(ax, [(3.85, 2.6), (3.85, 2.1)], NAVY)
    _inductor_v(ax, 3.85, 1.1, 2.1)
    wire(ax, [(3.85, 0.5), (3.85, 1.1)], NAVY)
    ax.text(4.28, 1.6, "$jX_m$", ha="left", va="center", fontsize=11, color=NAVY)
    ax.plot([3.35], [2.6], "o", color=NAVY, ms=5, zorder=5); ax.plot([3.85], [2.6], "o", color=NAVY, ms=5, zorder=5)
    ax.plot([3.35], [0.5], "o", color=NAVY, ms=5, zorder=5); ax.plot([3.85], [0.5], "o", color=NAVY, ms=5, zorder=5)
    # rotor branch jX2' + R2'/s
    _inductor_h(ax, 4.5, 5.3, 2.6)
    ax.text(4.9, 2.20, "$jX'_2$", ha="center", fontsize=11, color=NAVY)
    wire(ax, [(4.3, 2.6), (4.5, 2.6)], NAVY); wire(ax, [(5.3, 2.6), (5.5, 2.6)], NAVY)
    resistor(ax, 5.5, 2.6, label="")
    ax.text(5.8, 2.20, "$R'_2/s$", ha="center", fontsize=11, color=NAVY)
    wire(ax, [(6.7, 2.6), (7.5, 2.6)], NAVY)
    ax.plot([7.5], [2.6], "o", color=NAVY, ms=6, zorder=5); ax.plot([7.5], [0.5], "o", color=NAVY, ms=6, zorder=5)
    ax.text(7.65, 1.55, "referred\nrotor", fontsize=10, color=NAVY, va="center")
    ax.set_title("Per-phase Steinmetz equivalent circuit (stator-referred)", fontsize=11, color=NAVY)
    save(fig, "fig36_induction_steinmetz")


def fig37_induction_torque_speed():
    ws = 157.0796
    Vth, Rth, Xth, R2, X2 = 200.0, 0.5, 1.2, 0.4, 1.0
    s = np.logspace(-3, 0, 600)
    T = 3 * Vth**2 * (R2 / s) / (ws * ((Rth + R2 / s) ** 2 + (Xth + X2) ** 2))
    wr = ws * (1 - s)
    sm = R2 / math.sqrt(Rth**2 + (Xth + X2) ** 2)
    Tstart = 3 * Vth**2 * R2 / (ws * ((Rth + R2) ** 2 + (Xth + X2) ** 2))
    Tmax = 3 * Vth**2 / (2 * ws * (Rth + math.sqrt(Rth**2 + (Xth + X2) ** 2)))
    srat = 0.03
    Trat = 3 * Vth**2 * (R2 / srat) / (ws * ((Rth + R2 / srat) ** 2 + (Xth + X2) ** 2))
    print(f"Induction T-s check: sm={sm:.4f} Tstart(1)={Tstart:.4f} Tmax={Tmax:.4f} T(s=0.03)={Trat:.4f}", flush=True)
    fig, ax = plt.subplots(figsize=(7.8, 4.8))
    ax.plot(wr, T, color=COPPER, lw=2.4)
    ax.plot([0], [Tstart], "o", color=NAVY, ms=7)
    ax.plot([ws * (1 - sm)], [Tmax], "o", color=NAVY, ms=7)
    ax.axvline(ws, color=NAVY, ls="--", lw=1.4)
    ax.axvspan(ws * (1 - 0.05), ws * (1 - 0.02), color=CYAN, alpha=0.15)
    ax.text(1.5, Tstart * 1.06, f"starting torque T(1) = {Tstart:.1f} N·m (s = 1)", fontsize=10, color=NAVY)
    ax.text(ws * (1 - sm) - 38, Tmax * 1.04, f"breakdown Tmax = {Tmax:.1f} N·m\nat s = sm = {sm:.3f}", fontsize=10, color=NAVY)
    ax.text(ws - 34, Tmax * 0.52, "rated region\n(s ≈ 0.02–0.05)", fontsize=10, color=CYAN)
    ax.text(ws + 1.5, Tmax * 0.30, "synchronous\nspeed (s = 0)", fontsize=10, color=NAVY)
    ax.set_xlim(-4, 168); ax.set_ylim(0, Tmax * 1.22)
    ax.set_xlabel("rotor speed ωr (rad/s)"); ax.set_ylabel("torque T (N·m)")
    ax.set_title("Induction motor torque-speed curve (Thevenin-reduced Steinmetz)", fontsize=11, color=NAVY)
    ax.grid(alpha=0.3)
    save(fig, "fig37_induction_torque_speed")


def fig38_sync_equivalent():
    fig, ax = plt.subplots(figsize=(7.4, 3.8))
    ax.axis("off"); ax.set_aspect("equal")
    ax.set_xlim(-0.8, 5.4); ax.set_ylim(-0.3, 3.8)
    wire(ax, [(0.5, 0.5), (0.5, 1.22)], NAVY); wire(ax, [(0.5, 2.18), (0.5, 2.8)], NAVY)
    ax.add_patch(Circle((0.5, 1.7), 0.48, fill=False, ec=NAVY, lw=1.8))
    ax.text(0.5, 1.7, "$E_f$", ha="center", va="center", fontsize=12, color=NAVY)
    wire(ax, [(0.5, 2.8), (1.3, 2.8)], NAVY)
    _inductor_h(ax, 1.3, 2.5, 2.8)
    ax.text(1.9, 3.18, "$jX_s$", ha="center", fontsize=12, color=NAVY)
    wire(ax, [(2.5, 2.8), (4.4, 2.8)], NAVY); wire(ax, [(0.5, 0.5), (4.4, 0.5)], NAVY)
    _arrow(ax, (2.8, 2.8), (3.6, 2.8)); ax.text(3.2, 3.12, "$I_a$", ha="center", fontsize=12, color=COPPER)
    ax.plot([4.4], [2.8], "o", color=NAVY, ms=6, zorder=5); ax.plot([4.4], [0.5], "o", color=NAVY, ms=6, zorder=5)
    ax.annotate("", xy=(4.05, 2.8), xytext=(4.05, 0.5), arrowprops=dict(arrowstyle="->", color=CYAN, lw=2))
    ax.text(4.55, 1.65, "$V$ (terminal)", fontsize=11, color=CYAN, va="center")
    ax.text(0.5, -0.15, "per-phase, generator convention; $R_a$ neglected in the skeleton", ha="center", fontsize=10, color=NAVY)
    ax.set_title("Round-rotor synchronous equivalent circuit", fontsize=11, color=NAVY)
    save(fig, "fig38_sync_equivalent")


def fig39_sync_phasors():
    import cmath as _cm
    V = 230 + 0j; Xs = 5.0; Ia_mag = 20.0
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.2))
    sc = 1 / 32.0
    for ax, sgn, ttl in [(axes[0], -1, "Over-excited (lagging Ia)"), (axes[1], +1, "Under-excited (leading Ia)")]:
        ax.set_aspect("equal"); ax.axis("off")
        Ia = Ia_mag * _cm.exp(1j * sgn * math.radians(36.8699)) if sgn > 0 else Ia_mag * _cm.exp(-1j * math.radians(36.8699))
        drop = 1j * Xs * Ia
        Ef = V + drop
        def P(z): return (z.real * sc, z.imag * sc)
        O = (0, 0); Vp = P(V); Dp = P(drop); Ep = P(Ef); Ip = (Ia.real * sc * 4.2, Ia.imag * sc * 4.2)
        ax.annotate("", xy=Vp, xytext=O, arrowprops=dict(arrowstyle="->", color=NAVY, lw=2.4))
        ax.annotate("", xy=Ep, xytext=O, arrowprops=dict(arrowstyle="->", color=COPPER, lw=2.4))
        ax.annotate("", xy=(Vp[0] + Dp[0], Vp[1] + Dp[1]), xytext=Vp, arrowprops=dict(arrowstyle="->", color=COPPER, lw=1.8))
        wire(ax, [(Vp[0] + Dp[0], Vp[1] + Dp[1]), Ep], color=COPPER)
        ax.annotate("", xy=Ip, xytext=O, arrowprops=dict(arrowstyle="->", color=CYAN, lw=2.2))
        ax.text(Vp[0] / 2, 0.30, "$V$", fontsize=12, color=NAVY, ha="center")
        ax.text(Ep[0] / 2, Ep[1] + 0.35, f"$E_f$ = {abs(Ef):.1f} V", fontsize=11, color=COPPER, ha="center")
        ax.text(Vp[0] + Dp[0] / 2 + 0.15, Vp[1] + Dp[1] / 2, "$jI_aX_s$", fontsize=11, color=COPPER)
        ax.text(Ip[0] / 2, Ip[1] - 0.55, "$I_a$", fontsize=12, color=CYAN, ha="center")
        nota = "vars delivered" if sgn < 0 else "vars absorbed"
        ax.text(0.1, -4.6, f"|Ef| = {abs(Ef):.1f} V vs V = 230 V — {nota}", fontsize=10, color=NAVY)
        ax.set_xlim(-1.5, 11.5); ax.set_ylim(-5.2, 5.2)
        ax.set_title(ttl, fontsize=11, color=NAVY)
        print(f"sync phasor sgn={sgn}: Ef={Ef:.2f} |Ef|={abs(Ef):.2f}", flush=True)
    save(fig, "fig39_sync_phasors")


def fig40_power_angle():
    Pmax = 3 * 12100.7094
    d = np.linspace(0, 180, 400)
    P = Pmax * np.sin(np.radians(d))
    fig, ax = plt.subplots(figsize=(7.8, 4.6))
    ax.axvspan(0, 90, color=CYAN, alpha=0.08)
    ax.plot(d, P, color=NAVY, lw=2.4)
    ax.axhline(Pmax, color=COPPER, ls="--", lw=1.4)
    ax.axvline(90, color=COPPER, ls="--", lw=1.4)
    ax.plot([30], [Pmax * 0.5], "o", color=NAVY, ms=7)
    ax.plot([90], [Pmax], "o", color=COPPER, ms=7)
    ax.text(31, Pmax * 0.53, "operating point δ = 30°\nP = Pmax/2 ≈ 18.2 kW", fontsize=10, color=NAVY)
    ax.text(93, Pmax * 0.88, "pull-out at δ = 90°\nPmax ≈ 36.3 kW", fontsize=10, color=COPPER)
    ax.text(8, Pmax * 0.10, "stable region", fontsize=10, color=CYAN)
    ax.text(122, Pmax * 0.42, "unstable region", fontsize=10, color=COPPER)
    ax.set_xlim(0, 180); ax.set_ylim(0, Pmax * 1.12)
    ax.set_xlabel("load angle δ (degrees)"); ax.set_ylabel("power P (W)")
    ax.set_title("Power-angle curve  P(δ) = (3EfV/Xs)·sinδ  (3-phase, Ex. 11.9 values)", fontsize=11, color=NAVY)
    ax.grid(alpha=0.3)
    save(fig, "fig40_power_angle")


# ---------------- icons (original simple SVG badges) ----------------
ICONS = {
    "icon_bolt": '<path d="M55 8 L28 58 L48 58 L40 92 L78 40 L58 40 Z" fill="#f4b400"/>',
    "icon_magnet": '<path d="M25 15 v35 a25 25 0 0 0 50 0 V15 h-18 v35 a7 7 0 0 1 -14 0 V15 Z" fill="#c1272d"/><rect x="25" y="15" width="18" height="14" fill="#e8e8e8"/><rect x="57" y="15" width="18" height="14" fill="#e8e8e8"/>',
    "icon_motor": '<circle cx="50" cy="50" r="30" fill="none" stroke="#1565c0" stroke-width="7"/><circle cx="50" cy="50" r="9" fill="#1565c0"/><path d="M50 20 v12 M50 68 v12 M20 50 h12 M68 50 h12 M29 29 l9 9 M62 62 l9 9 M71 29 l-9 9 M38 62 l-9 9" stroke="#1565c0" stroke-width="6"/>',
    "icon_transformer": '<rect x="22" y="22" width="56" height="56" fill="none" stroke="#2e7d32" stroke-width="7"/><path d="M22 38 h-8 M22 62 h-8 M78 38 h8 M78 62 h8" stroke="#2e7d32" stroke-width="6"/>',
    "icon_meter": '<rect x="18" y="28" width="64" height="44" rx="6" fill="none" stroke="#6a1b9a" stroke-width="6"/><path d="M50 64 L66 40" stroke="#6a1b9a" stroke-width="6"/><circle cx="50" cy="64" r="5" fill="#6a1b9a"/>',
    "icon_book": '<path d="M20 18 h28 v64 H20 Z M52 18 h28 v64 H52 Z" fill="#00838f"/><path d="M48 18 v64" stroke="#004d40" stroke-width="4"/>',
}


NAVY = "#0F172A"; COPPER = "#D97706"; CYAN = "#0EA5E9"


def _arrow(ax, p1, p2, color=COPPER):
    ax.annotate("", xy=p2, xytext=p1,
                arrowprops=dict(arrowstyle="->", lw=2, color=color))


def fig22_dividers():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6))
    for ax in (a1, a2):
        ax.axis("off"); ax.set_aspect("equal")
    # --- voltage divider (left): source, R1 top, R2 right branch
    a1.set_xlim(-1.35, 4.6); a1.set_ylim(-0.6, 3.6)
    wire(a1, [(0, 2.75), (0, 3.1)], NAVY); wire(a1, [(0, 2.55), (0, 0.2)], NAVY)
    a1.plot([-0.3, 0.3], [2.75, 2.75], color=NAVY, lw=2.4)
    a1.plot([-0.18, 0.18], [2.55, 2.55], color=NAVY, lw=1.4)
    a1.text(-1.30, 2.15, "$V_s$ 120 V", fontsize=11, color=NAVY)
    wire(a1, [(0, 3.1), (3.4, 3.1)], NAVY)
    resistor(a1, 1.1, 3.1, label="$R_1$ 6 Ω")
    wire(a1, [(3.4, 3.1), (3.4, 2.3)], NAVY)
    resistor(a1, 3.4, 1.1, horizontal=False, label="$R_2$ 4 Ω")
    wire(a1, [(3.4, 0.2), (3.4, 1.1)], NAVY); wire(a1, [(3.4, 0.2), (0, 0.2)], NAVY)
    _arrow(a1, (1.9, 3.45), (2.7, 3.45)); a1.text(2.3, 3.22, "$i$", fontsize=12, color=COPPER)
    a1.text(3.55, 2.15, "+", fontsize=15, color=CYAN); a1.text(3.55, 1.12, "−", fontsize=15, color=CYAN)
    a1.text(1.45, 0.55, "$V_2 = V_s\\,R_2/(R_1+R_2)$", fontsize=11, color=NAVY)
    for (nx, ny) in [(0, 3.1), (3.4, 3.1), (3.4, 0.2), (0, 0.2)]:
        a1.plot([nx], [ny], "o", color=NAVY, ms=5, zorder=5)
    a1.set_title("Voltage divider (passive sign: + at entry)", fontsize=11, color=NAVY)
    # --- current divider (right): circular current source driving R1 and R2 in parallel
    a2.set_xlim(-1.55, 5.0); a2.set_ylim(-0.75, 3.7)
    wire(a2, [(0, 0.2), (0, 1.18)], NAVY); wire(a2, [(0, 2.12), (0, 3.1)], NAVY)
    a2.add_patch(Circle((0, 1.65), 0.47, fill=False, ec=NAVY, lw=1.8))
    _arrow(a2, (0, 1.38), (0, 1.95), color=NAVY)
    a2.text(-1.50, 1.65, "$I_s$ 5 A", fontsize=11, color=NAVY, va="center")
    wire(a2, [(0, 3.1), (3.9, 3.1)], NAVY); wire(a2, [(0, 0.2), (3.9, 0.2)], NAVY)
    wire(a2, [(1.7, 3.1), (1.7, 2.25)], NAVY)
    resistor(a2, 1.7, 1.05, horizontal=False, label="$R_2$ 4 Ω")
    wire(a2, [(1.7, 0.2), (1.7, 1.05)], NAVY)
    wire(a2, [(3.9, 3.1), (3.9, 2.25)], NAVY)
    resistor(a2, 3.9, 1.05, horizontal=False, label="$R_1$ 6 Ω")
    wire(a2, [(3.9, 0.2), (3.9, 1.05)], NAVY)
    for (nx, ny) in [(1.7, 3.1), (3.9, 3.1), (1.7, 0.2), (3.9, 0.2)]:
        a2.plot([nx], [ny], "o", color=NAVY, ms=5, zorder=5)
    _arrow(a2, (3.9, 2.68), (3.9, 2.42)); a2.text(4.04, 2.55, "$I_1$", fontsize=12, color=COPPER, va="center")
    _arrow(a2, (1.7, 2.68), (1.7, 2.42)); a2.text(1.84, 2.55, "$I_2$", fontsize=12, color=CYAN, va="center")
    a2.text(1.95, -0.52, "$I_1 = I_s\\,R_2/(R_1+R_2)$", fontsize=11, color=NAVY, ha="center")
    a2.set_title("Current divider (parallel branches share voltage)", fontsize=11, color=NAVY)
    save(fig, "fig22_voltage_current_dividers")


def fig23_kcl_kvl():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.6))
    for ax in (a1, a2):
        ax.axis("off"); ax.set_aspect("equal")
    # --- KCL node (left)
    a1.set_xlim(-0.6, 4.4); a1.set_ylim(-0.6, 4.2)
    a1.plot([2.0], [2.0], "o", color=NAVY, ms=9)
    wire(a1, [(0.1, 2.0), (2.0, 2.0)], NAVY)
    wire(a1, [(2.0, 2.0), (2.0, 3.7)], NAVY)
    wire(a1, [(2.0, 2.0), (3.9, 2.0)], NAVY)
    wire(a1, [(2.0, 2.0), (2.0, 0.3)], NAVY)
    _arrow(a1, (0.7, 2.3), (1.5, 2.3)); a1.text(0.55, 2.5, "$I_1$ in", fontsize=11, color=COPPER)
    _arrow(a1, (2.3, 3.3), (2.3, 2.5)); a1.text(2.45, 2.85, "$I_2$ in", fontsize=11, color=COPPER)
    _arrow(a1, (2.6, 1.7), (3.4, 1.7)); a1.text(2.75, 1.35, "$I_3$ out", fontsize=11, color=CYAN)
    _arrow(a1, (1.7, 1.1), (1.7, 0.45)); a1.text(0.75, 0.7, "$I_4$ out", fontsize=11, color=CYAN)
    a1.text(0.9, 3.85, "$I_1 + I_2 = I_3 + I_4$", fontsize=12, color=NAVY)
    a1.set_title("KCL: currents at a node sum to zero", fontsize=11, color=NAVY)
    # --- KVL loop (right)
    a2.set_xlim(-0.6, 4.8); a2.set_ylim(-0.6, 3.8)
    wire(a2, [(0.4, 0.3), (0.4, 1.18)], NAVY); wire(a2, [(0.4, 1.4), (0.4, 3.3)], NAVY)
    a2.plot([0.05, 0.75], [1.4, 1.4], color=NAVY, lw=2.4)
    a2.plot([0.18, 0.62], [1.18, 1.18], color=NAVY, lw=1.4)
    a2.text(-0.55, 1.3, "+$V_s$", fontsize=11, color=NAVY)
    wire(a2, [(0.4, 3.3), (4.2, 3.3)], NAVY)
    resistor(a2, 1.6, 3.3, label="$V_1$")
    wire(a2, [(4.2, 3.3), (4.2, 2.55)], NAVY)
    resistor(a2, 4.2, 1.35, horizontal=False, label="$V_2$")
    wire(a2, [(4.2, 1.35), (4.2, 0.3)], NAVY)
    wire(a2, [(4.2, 0.3), (0.4, 0.3)], NAVY)
    a2.text(3.1, 3.45, "−", fontsize=14, color=CYAN); a2.text(1.15, 3.45, "+", fontsize=14, color=CYAN)
    a2.text(4.35, 2.1, "+", fontsize=14, color=CYAN); a2.text(4.35, 1.0, "−", fontsize=14, color=CYAN)
    _arrow(a2, (1.8, 2.95), (2.6, 2.95)); a2.text(1.9, 2.68, "loop direction", fontsize=10, color=COPPER)
    a2.text(1.15, -0.35, "$+V_s - V_1 - V_2 = 0$", fontsize=12, color=NAVY)
    a2.set_title("KVL: voltages around a loop sum to zero", fontsize=11, color=NAVY)
    save(fig, "fig23_kcl_kvl_laws")


def fig24_pmmc_vs_mi():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8))
    for ax in (a1, a2):
        ax.axis("off"); ax.set_aspect("equal")
    # --- PMMC (left): horseshoe magnet, coil, pointer, scale, spring
    a1.set_xlim(-0.5, 4.6); a1.set_ylim(-0.5, 4.0)
    a1.add_patch(Rectangle((0.7, 1.2), 0.55, 1.9, fill=False, ec=NAVY, lw=2.2))
    a1.add_patch(Rectangle((2.75, 1.2), 0.55, 1.9, fill=False, ec=NAVY, lw=2.2))
    a1.add_patch(Rectangle((0.7, 3.1), 2.6, 0.5, fill=False, ec=NAVY, lw=2.2))
    a1.text(0.85, 2.0, "N", fontsize=12, color=NAVY); a1.text(2.9, 2.0, "S", fontsize=12, color=NAVY)
    a1.add_patch(Rectangle((1.7, 1.55), 0.6, 1.15, fill=False, ec=COPPER, lw=2))
    a1.annotate("", xy=(3.3, 3.35), xytext=(2.0, 2.65),
                arrowprops=dict(arrowstyle="->", lw=2, color=COPPER))
    th = np.radians(np.linspace(20, 160, 40))
    a1.plot(2.0 + 1.7*np.cos(th), 3.55 + 0.22*np.sin(th), color=NAVY, lw=1.4)
    a1.plot([2.0], [2.65], "o", color=NAVY, ms=5)
    a1.text(1.1, 0.95, "control spring", fontsize=10, color=NAVY)
    a1.text(0.6, 0.35, "PMMC: torque proportional to average current (DC)\nuniform scale, high sensitivity", fontsize=10, color=NAVY)
    a1.set_title("Permanent-magnet moving-coil", fontsize=11, color=NAVY)
    # --- Moving iron (right): fixed coil, fixed + moving vanes, pointer
    a2.set_xlim(-0.5, 4.6); a2.set_ylim(-0.5, 4.0)
    for k in range(4):
        a2.add_patch(Rectangle((0.8 + 0.55*k, 1.5), 0.45, 1.7, fill=False, ec=NAVY, lw=1.8))
    a2.text(2.1, 3.35, "fixed coil", fontsize=10, color=NAVY)
    a2.add_patch(Rectangle((1.55, 1.75), 0.35, 0.9, fill=False, ec=COPPER, lw=2))
    a2.add_patch(Rectangle((2.05, 2.15), 0.9, 0.35, fill=False, ec=CYAN, lw=2))
    a2.annotate("", xy=(3.7, 3.35), xytext=(2.6, 2.6),
                arrowprops=dict(arrowstyle="->", lw=2, color=COPPER))
    th = np.radians(np.linspace(20, 160, 40))
    a2.plot(2.5 + 1.7*np.cos(th), 3.55 + 0.22*np.sin(th), color=NAVY, lw=1.4)
    a2.plot([2.5], [2.6], "o", color=NAVY, ms=5)
    a2.text(0.6, 0.35, "Moving-iron: torque proportional to i\u00b2 (true RMS)\nAC/DC use, cramped low end of scale", fontsize=10, color=NAVY)
    a2.set_title("Moving-iron (attraction)", fontsize=11, color=NAVY)
    save(fig, "fig24_pmmc_vs_moving_iron")


def _resistor_along(ax, p, q, label, label_dy=0.32, color="k"):
    import numpy as _np
    p, q = _np.array(p, float), _np.array(q, float)
    d = q - p; d = d / _np.linalg.norm(d)
    n = _np.array([-d[1], d[0]])
    c = (p + q) / 2
    a, b = c - 0.34*d, c + 0.34*d
    corners = [a - 0.13*n, a + 0.13*n, b + 0.13*n, b - 0.13*n]
    ax.add_patch(plt.Polygon(corners, closed=True, fc="white", ec=color, lw=1.6))
    wire(ax, [tuple(p), tuple(a)], color); wire(ax, [tuple(b), tuple(q)], color)
    lp = c + label_dy*n + 0.05*d
    ax.text(float(lp[0]), float(lp[1]), label, fontsize=10, color=color, ha="center")


def fig25_wheatstone():
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    ax.axis("off"); ax.set_aspect("equal")
    T, B, L, R = (2.5, 4.0), (2.5, 0.6), (0.4, 2.3), (4.6, 2.3)
    _resistor_along(ax, T, L, "$R_1$ 10 Ω", label_dy=-0.38, color=NAVY)
    _resistor_along(ax, T, R, "$R_2$ 20 Ω", label_dy=0.38, color=NAVY)
    _resistor_along(ax, L, B, "$R_3$ 5 Ω", label_dy=-0.38, color=NAVY)
    _resistor_along(ax, R, B, "$R_x$ ?", label_dy=0.38, color=NAVY)
    wire(ax, [L, (2.05, 2.3)], NAVY); wire(ax, [(2.95, 2.3), R], NAVY)
    # supply top-bottom centre
    wire(ax, [T, (2.5, 3.55)], NAVY)
    ax.plot([2.2, 2.8], [3.45, 3.45], color=NAVY, lw=2.4)
    ax.plot([2.32, 2.68], [3.25, 3.25], color=NAVY, lw=1.4)
    wire(ax, [(2.5, 3.25), (2.5, 2.9)], NAVY)
    ax.text(2.85, 3.32, "supply", fontsize=10, color=NAVY)
    # galvanometer centre
    ax.add_patch(Circle((2.5, 2.3), 0.42, fill=False, ec=COPPER, lw=2))
    ax.text(2.5, 2.3, "G", ha="center", va="center", fontsize=13, color=COPPER)
    ax.annotate("", xy=(2.82, 2.55), xytext=(2.5, 2.3),
                arrowprops=dict(arrowstyle="->", lw=1.6, color=COPPER))
    for p in (T, B, L, R):
        ax.plot([p[0]], [p[1]], "o", color=NAVY, ms=5)
    ax.text(1.15, 4.25, "balance: $R_1/R_2 = R_3/R_x$  →  null deflection", fontsize=12, color=NAVY)
    ax.text(1.15, 0.05, "detector carries no current at balance: supply and galvanometer resistance drop out", fontsize=10, color=CYAN)
    ax.set_xlim(-0.4, 5.6); ax.set_ylim(-0.3, 4.7)
    save(fig, "fig25_wheatstone_bridge")


def fig26_earthing_trip():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.8))
    a1.axis("off"); a1.set_aspect("equal")
    a1.set_xlim(-0.5, 5.2); a1.set_ylim(-0.5, 4.35)
    # source transformer left
    a1.add_patch(Rectangle((0.3, 1.6), 1.0, 1.2, fill=False, ec=NAVY, lw=2))
    a1.text(0.8, 2.2, "TX", ha="center", fontsize=11, color=NAVY)
    wire(a1, [(0.8, 2.8), (0.8, 3.6), (3.4, 3.6)], NAVY)
    wire(a1, [(0.8, 1.6), (0.8, 0.9), (3.4, 0.9)], NAVY)
    a1.text(0.1, 3.75, "L", fontsize=11, color=COPPER)
    a1.text(0.1, 0.75, "N", fontsize=11, color=CYAN)
    resistor(a1, 1.7, 3.6, label="fuse/MCB")
    wire(a1, [(3.4, 3.6), (3.4, 2.2)], NAVY)
    a1.add_patch(Rectangle((3.0, 1.3), 0.8, 0.9, fill=False, ec=NAVY, lw=1.8))
    a1.text(3.4, 1.75, "load", ha="center", fontsize=10, color=NAVY)
    wire(a1, [(3.4, 1.3), (3.4, 0.9)], NAVY)
    # earth bar + electrode + fault path (dashed copper)
    wire(a1, [(1.9, 0.9), (1.9, 0.35)], NAVY)
    ax_l = np.linspace(1.55, 2.25, 3)
    for x0 in ax_l:
        a1.plot([x0, x0 - 0.12], [0.35, 0.12], color=NAVY, lw=1.6)
    a1.plot([1.45, 2.35], [0.35, 0.35], color=NAVY, lw=1.6)
    a1.text(2.45, 0.2, "earth electrode", fontsize=10, color=NAVY)
    a1.plot([3.4, 1.9], [2.2, 0.45], color=COPPER, lw=2, ls="--")
    a1.text(2.6, 1.15, "earth-fault\nreturn path", fontsize=10, color=COPPER)
    a1.text(0.2, 4.05, "TN-S/TT protective earthing", fontsize=11, color=NAVY)
    # trip curves (right)
    x = np.logspace(0, 1.35, 200)
    a2.plot(x, 300 * x**-2.2, color=COPPER, lw=2, label="fuse (inverse time)")
    a2.plot(x, 60 * x**-1.4, color=CYAN, lw=2, label="MCB thermal trip")
    a2.set_xscale("log"); a2.set_yscale("log")
    a2.set_xlabel("fault current / rated current"); a2.set_ylabel("trip time (s)")
    a2.set_title("Inverse time-current characteristics", fontsize=11, color=NAVY)
    a2.legend(fontsize=9)
    a2.annotate("bigger fault\ntrips faster", xy=(8, 2), xytext=(1.7, 0.3),
                arrowprops=dict(arrowstyle="->", color=NAVY), fontsize=10, color=NAVY)
    save(fig, "fig26_earthing_and_trip_curves")


def fig27_bridge_rectifier():
    fig = plt.figure(figsize=(9, 4.0))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.35, 1])
    gsr = gs[1].subgridspec(2, 1, hspace=0.65)
    a1 = fig.add_subplot(gs[0]); a2 = fig.add_subplot(gsr[0]); a3 = fig.add_subplot(gsr[1])
    a1.axis("off"); a1.set_aspect("equal")
    a1.set_xlim(-0.6, 5.2); a1.set_ylim(-0.6, 4.4)
    # AC source left-centre
    a1.add_patch(Circle((0.7, 2.0), 0.5, fill=False, ec=NAVY, lw=2))
    a1.text(0.7, 2.0, "~", ha="center", va="center", fontsize=20, color=NAVY)
    wire(a1, [(1.2, 2.0), (2.2, 2.0)], NAVY)
    # bridge diamond: top node +, bottom -, left AC in, right out +
    Tn, Bn, Ln, Rn = (3.1, 3.6), (3.1, 0.5), (2.2, 2.0), (4.3, 2.0)
    for p, q in [(Ln, Tn), (Tn, Rn), (Ln, Bn), (Bn, Rn)]:
        wire(a1, [p, q], NAVY)
    def diode(p, q, flip=False):
        import numpy as _np
        p, q = _np.array(p, float), _np.array(q, float)
        d = (q - p); d = d / _np.linalg.norm(d)
        n = _np.array([-d[1], d[0]])
        c = (p + q) / 2
        tri = [c - 0.28*d - 0.20*n, c - 0.28*d + 0.20*n, c + 0.12*d]
        a1.add_patch(plt.Polygon(tri, closed=True, fc=COPPER, ec=COPPER))
        b1 = c + 0.12*d
        a1.plot([b1[0] - 0.22*n[0], b1[0] + 0.22*n[0]], [b1[1] - 0.22*n[1], b1[1] + 0.22*n[1]], color=COPPER, lw=2.4)
    diode(Ln, Tn); diode(Bn, Ln); diode(Tn, Rn); diode(Rn, Bn)
    wire(a1, [Tn, (3.1, 4.0), (4.9, 4.0), (4.9, 2.6)], NAVY)
    a1.text(3.3, 3.95, "+", fontsize=15, color=CYAN)
    wire(a1, [Bn, (3.1, 0.1), (4.9, 0.1), (4.9, 1.4)], NAVY)
    a1.text(3.3, 0.05, "−", fontsize=15, color=CYAN)
    resistor(a1, 4.9, 1.4, horizontal=False, label="$R_L$")
    a1.set_title("Four-diode bridge rectifier", fontsize=11, color=NAVY)
    t = np.linspace(0, 2*np.pi, 400)
    a2.plot(np.degrees(t), np.sin(t), color=NAVY, lw=1.8)
    a2.axhline(0, color="k", lw=0.8)
    a2.set_title("input AC", fontsize=10, color=NAVY); a2.set_ylabel("v"); a2.set_xlabel("ωt")
    a3.plot(np.degrees(t), np.abs(np.sin(t)), color=COPPER, lw=1.8)
    a3.set_title("pulsating full-wave DC", fontsize=10, color=COPPER)
    a3.set_ylabel("v"); a3.set_xlabel("ωt")
    save(fig, "fig27_bridge_rectifier")


def write_icons():
    ICO.mkdir(parents=True, exist_ok=True)
    for name, body in ICONS.items():
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
               f'<circle cx="50" cy="50" r="47" fill="#ffffff" stroke="#455a64" stroke-width="3"/>'
               f'{body}</svg>')
        (ICO / f"{name}.svg").write_text(svg, encoding="utf-8")
        print("icon", name, flush=True)


def main():
    fig01_complex_plane(); fig02_sinusoid_phasor(); fig03_two_mesh()
    fig04_rc_charging(); fig05_rl_rise(); fig06_rlc_ringdown()
    fig07_phasor_series(); fig08_resonance(); fig09_three_phase()
    fig10_bh_and_gap(); fig11_transformer(); fig12_dc_machine()
    fig13_induction(); fig14_power_triangle(); fig15_two_wattmeter()
    fig16_diode_iv(); fig17_bjt_ce(); fig18_opamp(); fig19_freq_response()
    fig20_vcurve(); fig21_roadmap()
    fig22_dividers(); fig23_kcl_kvl(); fig24_pmmc_vs_mi(); fig25_wheatstone()
    fig26_earthing_trip(); fig27_bridge_rectifier()
    fig28_series_rlc_underdamped(); fig29_thevenin_equivalent()
    fig30_ch2_running_circuit(); fig31_bode_curves(); fig32_transformer_equivalents()
    fig33_transformer_phasor(); fig34_dc_equivalents(); fig35_dc_torque_speed()
    fig36_induction_steinmetz(); fig37_induction_torque_speed(); fig38_sync_equivalent()
    fig39_sync_phasors(); fig40_power_angle()
    write_icons()
    print("DONE figures + icons ->", FIG, ICO)


if __name__ == "__main__":
    main()


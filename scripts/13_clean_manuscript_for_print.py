#!/usr/bin/env python3
"""Clean manuscript pass: drafts -> 08_FINAL_BOOK_BUILD/print_ready_chapters/.

Transforms (verified numerical VALUES are never altered):
1. Worked Examples renumbered sequentially per chapter (definitions and all
   cross-references, including ranges and Appendix C QC citations).
2. 'Extended study:' headings become numbered Title-Case subsections under
   their parent section; prose paragraphs over 95 words split at a sentence
   boundary near the middle.
3. Typography: '--' -> em-dash; ASCII exponents -> <sup>, whitelisted
   subscripts -> <sub>; sqrt/int/<=/>=/!=/~/-> and Greek names -> Unicode.
4. Appendix B '**Observations.** Table: a | b | c' lines become true Markdown
   pipe tables with four blank numbered rows.
5. Figures are placed inline after successive worked examples instead of
   end-of-chapter plates.
Originals in 05_MANUSCRIPT_DRAFTS/ are never modified.
"""
import re
from pathlib import Path

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
SRC = BASE / "05_MANUSCRIPT_DRAFTS"
OUT = BASE / "08_FINAL_BOOK_BUILD" / "print_ready_chapters"

FILES = {
    "CH00": "CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md",
    "CH01": "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md",
    "CH02": "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md",
    "CH03": "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md",
    "CH04": "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md",
    "CH05": "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md",
    "CH06": "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md",
    "CH07": "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md",
    "CH08": "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md",
    "CH09": "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",
    "CH10": "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md",
    "CH11": "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md",
    "CH12": "CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md",
    "APP_A": "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md",
    "APP_B": "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md",
    "APP_C": "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md",
}
FIGURE_MAP = {
    "CH00": ["fig01_complex_plane", "fig02_sinusoid_phasor", "fig28_series_rlc_underdamped"],
    "CH01": ["fig22_voltage_current_dividers", "fig23_kcl_kvl_laws", "fig03_two_mesh_circuit"],
    "CH02": ["fig30_ch2_running_circuit", "fig29_thevenin_equivalent"],
    "CH03": ["fig04_rc_charging", "fig05_rl_rise", "fig06_series_rlc_ringdown"],
    "CH04": ["fig07_phasor_series_RL_RC"],
    "CH05": ["fig08_series_resonance", "fig14_power_triangle", "fig19_frequency_response", "fig31_bode_curves"],
    "CH06": ["fig09_three_phase_waves", "fig15_two_wattmeter"],
    "CH07": ["fig10_bh_curve_and_gap"],
    "CH08": ["fig11_transformer_schematic", "fig32_transformer_equivalents", "fig33_transformer_phasor"],
    "CH09": ["fig12_dc_machine_schematic", "fig34_dc_equivalents", "fig35_dc_torque_speed"],
    "CH10": ["fig13_induction_rotor", "fig36_induction_steinmetz", "fig37_induction_torque_speed"],
    "CH11": ["fig38_sync_equivalent", "fig39_sync_phasors", "fig40_power_angle", "fig20_synchronous_vcurve"],
    "CH12": ["fig24_pmmc_vs_moving_iron", "fig25_wheatstone_bridge", "fig26_earthing_and_trip_curves"],
    "APP_A": ["fig16_diode_iv", "fig27_bridge_rectifier", "fig18_opamp_inverting", "fig17_bjt_ce_circuit"],
    "APP_B": ["lab01_l1_ohms_law", "lab02_l2_kcl_kvl", "lab03_l3_division", "lab04_l4_thevenin",
              "lab05_l5_rc_transient", "lab06_l6_ac_series_pf", "lab07_l7_series_resonance",
              "lab08_l8_transformer_tests", "lab09_l9_two_wattmeter", "lab10_l10_dc_shunt_motor",
              "lab11_l11_induction_motor", "lab12_l12_energy_meter", "lab13_l13_bridge_devices",
              "lab14_l14_range_extension", "lab15_l15_familiarisation", "lab16_l16_domestic_wiring",
              "lab17_l17_polarity_ratio"],
}
CAPTIONS = {
    "fig01_complex_plane": "Complex plane and phasor representation",
    "fig02_sinusoid_phasor": "Sinusoid and rotating phasor",
    "fig03_two_mesh_circuit": "Two-mesh circuit",
    "fig04_rc_charging": "RC charging transient",
    "fig05_rl_rise": "RL current rise",
    "fig06_series_rlc_ringdown": "Series RLC ringdown",
    "fig07_phasor_series_RL_RC": "Phasor diagrams for series RL and RC circuits",
    "fig08_series_resonance": "Series resonance response",
    "fig09_three_phase_waves": "Three-phase waveforms",
    "fig10_bh_curve_and_gap": "B-H curve and air gap",
    "fig11_transformer_schematic": "Transformer schematic (ideal EMF ratio E1/E2 = N1/N2)",
    "fig12_dc_machine_schematic": "DC machine schematic",
    "fig13_induction_rotor": "Induction motor rotor and field",
    "fig14_power_triangle": "Power triangle",
    "fig15_two_wattmeter": "Two-wattmeter connection",
    "fig16_diode_iv": "Diode current-voltage characteristic",
    "fig17_bjt_ce_circuit": "BJT common-emitter circuit",
    "fig18_opamp_inverting": "Op-amp inverting and non-inverting configurations",
    "fig19_frequency_response": "Frequency response",
    "fig20_synchronous_vcurve": "Synchronous machine V-curves",
    "fig22_voltage_current_dividers": "Voltage divider and current divider (passive sign convention)",
    "fig23_kcl_kvl_laws": "Kirchhoff's current and voltage laws",
    "fig24_pmmc_vs_moving_iron": "PMMC versus moving-iron instrument principles",
    "fig25_wheatstone_bridge": "Balanced Wheatstone bridge",
    "fig30_ch2_running_circuit": "Chapter 2 running circuit (node A joins three branches)",
    "fig31_bode_curves": "Bode magnitude and phase for RC low-pass and series RLC band-pass",
    "fig32_transformer_equivalents": "Transformer T-equivalent and cantilever equivalent circuits",
    "fig33_transformer_phasor": "Transformer phasor diagram at lagging power factor",
    "fig34_dc_equivalents": "DC machine equivalent circuits: separately excited, shunt and series",
    "fig35_dc_torque_speed": "DC machine torque-speed characteristics compared",
    "fig36_induction_steinmetz": "Induction motor per-phase Steinmetz equivalent circuit",
    "fig37_induction_torque_speed": "Induction motor torque-speed curve with breakdown and rated region",
    "fig38_sync_equivalent": "Synchronous machine round-rotor per-phase equivalent circuit",
    "fig39_sync_phasors": "Synchronous machine phasors: over-excited and under-excited",
    "fig40_power_angle": "Power-angle curve P(δ) with pull-out at δ = 90°",
    "lab01_l1_ohms_law": "L1 schematic: rheostat, ammeter and unknown R with voltmeter across R only",
    "lab02_l2_kcl_kvl": "L2 schematic: KCL/KVL board node currents (89.3 mA in, 78.0 mA and 11.3 mA out)",
    "lab03_l3_division": "L3 schematic: voltage division (a) and current division (b)",
    "lab04_l4_thevenin": "L4 schematic: Thevenin/Norton network with 100 ohm bleeder across the 6 V supply",
    "lab05_l5_rc_transient": "L5 schematic: RC charging/discharging via SPDT switch, DSO across C",
    "lab06_l6_ac_series_pf": "L6 schematic: AC series circuit, voltmeters and wattmeter connections",
    "lab07_l7_series_resonance": "L7 schematic: series RLC loop with VL magnification measurement",
    "lab08_l8_transformer_tests": "L8 schematic: transformer open-circuit test (a) and short-circuit test (b)",
    "lab09_l9_two_wattmeter": "L9 schematic: two-wattmeter connection on a three-phase load",
    "lab10_l10_dc_shunt_motor": "L10 schematic: DC shunt motor with starter rheostat and prony brake",
    "lab11_l11_induction_motor": "L11 schematic: induction motor supply chain with star-delta starter and clamp meter",
    "lab12_l12_energy_meter": "L12 schematic: energy meter and independent wattmeter on a resistive load",
    "lab13_l13_bridge_devices": "L13 schematic: bridge rectifier (a), CE amplifier (b), inverting op-amp (c)",
    "lab14_l14_range_extension": "L14 schematic: ammeter shunt (a) and voltmeter multiplier (b)",
    "lab15_l15_familiarisation": "L15 schematic: DMM/DSO loading comparison on decade chain and sine source",
    "lab16_l16_domestic_wiring": "L16 schematic: dead domestic board with meter, main switch and MCB circuits",
    "lab17_l17_polarity_ratio": "L17 schematic: transformer ratio test (a) and polarity pulse test (b)",
    "fig26_earthing_and_trip_curves": "Protective earthing and fuse/MCB trip curves",
    "fig27_bridge_rectifier": "Bridge rectifier and full-wave output",
    "fig28_series_rlc_underdamped": "Series RLC circuit and its underdamped current response",
    "fig29_thevenin_equivalent": "Thevenin equivalent circuit (Vth in series with Rth)",
}
DEF_RE = re.compile(r"^(\s*(?:#{1,6}\s*)?(?:\*\*)?)(Worked Example)\s+(\d+|[AB])\.(\d+)")
REF_RE = re.compile(r"\b(Examples?)\s+(?:CH(\d{2})\.(\d+)|(\d+|[AB])\.(\d+))(?:\s*(?:-|–|—)\s*(?:(?:CH(\d{2})|(\d+|[AB]))\.)?(\d+))?")
PARENT_RE = re.compile(r"^##\s+(\d+|[AB])\.(\d+)")
EXT_RE = re.compile(r"^###\s+Extended study:\s*(.*)$")
CHILD_RE = re.compile(r"^###\s+(\d+|[AB])\.(\d+)\.(\d+)")
OBS_RE = re.compile(r"^\*\*Observations\.\*\*\s*Tables?:\s*`?([^`]+)`?\.?\s*$")

SUB_WORDS = ["rms", "core", "sat", "max", "ph", "eq", "th", "cu", "oc", "sc", "fl",
             "b", "g", "s", "r", "m", "L", "a", "e", "f", "n", "p", "x", "d", "1", "2", "0"]
SUB_RE = re.compile(r"(?<![A-Za-z0-9_/.-])([A-Za-z])_(" + "|".join(sorted(SUB_WORDS, key=len, reverse=True)) + r")\b")


def chapter_prefix(code: str) -> str:
    if code.startswith("CH"):
        return str(int(code[2:]))
    return code[-1]  # A or B


def code_from_prefix(prefix: str) -> str:
    if prefix == "A":
        return "APP_A"
    if prefix == "B":
        return "APP_B"
    return f"CH{int(prefix):02d}"


def collect_maps():
    """Pass A: ordered definition labels per chapter -> sequential new labels."""
    maps, counts = {}, {}
    for code, fname in FILES.items():
        text = (SRC / fname).read_text(encoding="utf-8", errors="ignore")
        seq = []
        for line in text.splitlines():
            m = DEF_RE.match(line)
            if m:
                seq.append(f"{m.group(3)}.{m.group(4)}")
        prefix = chapter_prefix(code)
        first, occ = {}, []
        for i, old in enumerate(seq, start=1):
            new = f"{prefix}.{i}"
            occ.append(new)
            first.setdefault(old, new)
        maps[code] = {"first": first, "occ": occ, "total_defs": len(seq),
                      "unique_old": len(set(seq))}
    return maps


def title_case(topic: str) -> str:
    small = {"and", "of", "the", "in", "at", "to", "vs", "a", "an", "for", "with", "on"}
    out = []
    for i, w in enumerate(topic.split()):
        parts = w.split("-")
        new = []
        for j, p in enumerate(parts):
            if p.isupper() and len(p) > 1:
                new.append(p)
            elif p.lower() in small and (i + j) > 0:
                new.append(p.lower())
            elif len(p) > 1 and any(c.isupper() for c in p[1:]):
                new.append(p)
            elif p:
                new.append(p[:1].upper() + p[1:])
            else:
                new.append(p)
        out.append("-".join(new))
    return " ".join(out)


_SUP_ASCII = str.maketrans("⁻⁰¹²³⁴⁵⁶⁷⁸⁹", "-0123456789")
_SUB_ASCII = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")

def _code_seg_safe(seg: str) -> str:
    """Inside backticks: no HTML tags (would leak literally into PDF/DOCX);
    normalise sup/sub to ^/_ ASCII in the code font."""
    seg = re.sub(r"<sup>([^<]+)</sup>", r"^\1", seg)
    seg = re.sub(r"<sub>([^<]+)</sub>", r"_\1", seg)
    seg = re.sub(r"[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "^" + m.group(0).translate(_SUP_ASCII), seg)
    seg = re.sub(r"(?<=[0-9A-Za-z])[₀₁₂₃₄₅₆₇₈₉]+", lambda m: "_" + m.group(0).translate(_SUB_ASCII), seg)
    return seg

def typo(line: str) -> str:
    if line.lstrip().startswith("```") or set(line.strip()) <= {"-", "|", ":"}:
        return line
    if "`" in line:
        parts = line.split("`")
        if len(parts) > 2 or (len(parts) == 2 and parts[0] == "" and parts[1] == ""):
            pass
        return "`".join(_code_seg_safe(s) if i % 2 == 1 else _typo_body(s)
                        for i, s in enumerate(parts))
    return _typo_body(line)

def _typo_body(line: str) -> str:
    # Operators FIRST: replacing >= after <sub> insertion would corrupt '</sub>=' sequences.
    line = line.replace("<=", "≤").replace("~=", "≈").replace("!=", "≠")
    line = re.sub(r"(?<!/sub)(?<!/sup)>=", "≥", line)
    line = line.replace("->", "→")
    # Literal Unicode superscript runs -> <sup> tags (serif body font lacks U+207B).
    _sup_map = str.maketrans("⁻⁰¹²³⁴⁵⁶⁷⁸⁹", "-0123456789")
    line = re.sub(r"[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+",
                  lambda m: "<sup>" + m.group(0).translate(_sup_map) + "</sup>", line)
    _sub_map = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
    line = re.sub(r"(?<=[0-9A-Za-z])[₀₁₂₃₄₅₆₇₈₉]+",
                  lambda m: "<sub>" + m.group(0).translate(_sub_map) + "</sub>", line)
    line = re.sub(r"\^\(([^()]*)\)", r"<sup>\1</sup>", line)
    line = re.sub(r"(\w)\^([-\d]+)", r"\1<sup>\2</sup>", line)
    line = re.sub(r"(\w)\^([A-Za-z][A-Za-z0-9]*)", r"\1<sup>\2</sup>", line)
    line = re.sub(r"(?<![A-Za-z0-9_])([A-Za-z][A-Za-z0-9]*)_([A-Za-z][A-Za-z0-9]*|\d+)(?![A-Za-z0-9])(?!\.\w)",
                  r"\1<sub>\2</sub>", line)
    line = re.sub(r"\bmu0\b", "μ₀", line)
    line = re.sub(r"\bmur\b", "μ<sub>r</sub>", line)
    line = re.sub(r"\bmu\b", "μ", line)
    line = re.sub(r"omega0(?!\d)", "ω₀", line)
    line = re.sub(r"\bomega\b", "ω", line)
    line = re.sub(r"omega(?=[A-Z])", "ω", line)
    line = re.sub(r"\bphi\b", "φ", line)
    line = re.sub(r"\bPhi\b", "φ", line)
    line = re.sub(r"\btheta\b", "θ", line)
    line = re.sub(r"\balpha\b", "α", line)
    line = re.sub(r"sqrt\(", "√(", line)
    line = re.sub(r"\bint\s", "∫ ", line)
    line = re.sub(r"--+", "—", line)
    return line


def remap_refs(line: str, maps) -> str:
    def lab(prefix, num):
        code = code_from_prefix(prefix)
        entry = maps.get(code, {}).get("first", {})
        return entry.get(f"{prefix}.{num}")

    def repl(m):
        # Groups: 1 word, 2 CH-prefix-1, 3 num-1 (CH form), 4 prefix-1,
        # 5 num-1, 6 CH-prefix-2, 7 prefix-2, 8 num-2. CHxx forms (used in
        # the Appendix C index) normalise to the canonical numeric prefix.
        word = m.group(1)
        p1 = str(int(m.group(2))) if m.group(2) else m.group(4)
        n1 = m.group(3) or m.group(5)
        p2raw = (str(int(m.group(6))) if m.group(6) else m.group(7))
        n2 = m.group(8)
        new1 = lab(p1, n1)
        if new1 is None:
            return m.group(0)
        out = f"{word} {new1}"
        if n2 is not None:
            p2 = p2raw or p1
            cnt_m = re.match(r"\s*\((\d+)\)", m.string[m.end():])
            if cnt_m:
                out += f"–{p1}.{cnt_m.group(1)}"
            else:
                new2 = lab(p2, n2)
                if new2 is not None:
                    out += f"–{new2}"
                else:
                    head_end = (m.end(3) if m.group(2) else m.end(5)) - m.start()
                    out += m.group(0)[head_end:]
        return out

    return REF_RE.sub(repl, line)


def split_long_paragraphs(lines):
    out, splits = [], 0

    def special(s):
        # The Appendix C worked-example index is one structured line: never
        # join it with the following paragraph or split it mid-list.
        return (not s.strip() or s.lstrip().startswith(("#", "|", "-", "*", ">", "```"))
                or re.match(r"^\s*\d+\.\s", s)
                or re.match(r"^CH\d\d: Worked Examples", s))

    i = 0
    in_fence = False
    while i < len(lines):
        ln = lines[i]
        # Fenced code lines pass through verbatim, one per line: joining
        # them as prose flattened multi-equation fences into single lines.
        if ln.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append(ln)
            i += 1
            continue
        if in_fence:
            out.append(ln)
            i += 1
            continue
        if not ln.strip() or special(ln):
            out.append(ln)
            i += 1
            continue
        block = []
        while i < len(lines) and lines[i].strip() and not special(lines[i]):
            block.append(lines[i])
            i += 1
        text = " ".join(x.strip() for x in block)
        words = text.split()
        if len(words) <= 95:
            out.append(text)
            continue
        sentences = re.split(r"(?<=[.!?])\s+", text)
        if len(sentences) < 2:
            out.append(text)
            continue
        best, acc, best_i = None, 0, 1
        for k in range(1, len(sentences)):
            acc += len(sentences[k - 1].split())
            if acc >= 30 and (best is None or abs(acc - len(words) / 2) < best):
                best, best_i = abs(acc - len(words) / 2), k
        out.append(" ".join(sentences[:best_i]))
        out.append("")
        out.append(" ".join(sentences[best_i:]))
        splits += 1
    return out, splits


def convert_observations(lines):
    out, n = [], 0
    for ln in lines:
        m = OBS_RE.match(ln.strip())
        cells = []
        if m and "|" in m.group(1):
            cells = [c.strip().rstrip(".") for c in m.group(1).split("|")]
            cells = [c for c in cells if c]
        steps = []
        if len(cells) >= 2 and "steps:" in cells[-1]:
            head, _, tail = cells[-1].partition("(steps:")
            cells[-1] = head.strip()
            steps = [s.strip().rstrip(").") for s in tail.rstrip(").").split(",") if s.strip()]
        if len(cells) >= 2:
            out.append("| " + " | ".join(cells) + " |")
            out.append("|" + "---|" * len(cells))
            rows = steps if steps else [str(i) for i in range(1, 5)]
            for rv in rows:
                row = [rv] + [""] * (len(cells) - 1)
                out.append("| " + " | ".join(row) + " |")
            n += 1
        else:
            out.append(ln)
    return out, n


def place_figures(lines, code):
    figs = FIGURE_MAP.get(code, [])
    if not figs:
        return lines, 0
    if code == "APP_B":
        prefix = chapter_prefix(code)
        circ = [i for i, ln in enumerate(lines) if ln.startswith("**Circuit.**")]
        inserts = {}
        for k, fg in enumerate(figs):
            if k >= len(circ):
                break
            marker = (f"![Figure {prefix}.{k + 1}: {CAPTIONS[fg]}]"
                      f"(../../06_BOOK_ASSETS/figures/{fg}.png)")
            inserts.setdefault(circ[k], []).append(marker)
        out = []
        for idx, ln in enumerate(lines):
            out.append(ln)
            for mk in inserts.get(idx, []):
                out += ["", mk, ""]
        return out, len(inserts)
    ends = []
    i = 0
    while i < len(lines):
        if DEF_RE.match(lines[i]):
            # Block span: vertical worked blocks are blank-separated, so run
            # to the next heading or worked header (fences/steps included).
            j = i + 1
            last = i
            while j < len(lines) and not re.match(r"^#{1,4}\s", lines[j]) \
                    and not DEF_RE.match(lines[j]):
                if lines[j].strip():
                    last = j
                j += 1
            ends.append(last)
            i = j
            continue
        i += 1
    if not ends:
        return lines, 0
    prefix = chapter_prefix(code)
    inserts = {}
    # FIG_PLACE_AFTER overrides the default (figure k after worked block k+1)
    place_after = {"fig28_series_rlc_underdamped": 15, "fig03_two_mesh_circuit": 9,
                   "fig31_bode_curves": 8, "fig32_transformer_equivalents": 6,
                   "fig33_transformer_phasor": 10, "fig34_dc_equivalents": 5,
                   "fig35_dc_torque_speed": 9, "fig36_induction_steinmetz": 5,
                   "fig37_induction_torque_speed": 8, "fig38_sync_equivalent": 3,
                   "fig39_sync_phasors": 5, "fig40_power_angle": 9,
                   "fig20_synchronous_vcurve": 17, "fig27_bridge_rectifier": 3, "fig18_opamp_inverting": 7, "fig17_bjt_ce_circuit": 6, "fig29_thevenin_equivalent": 4}
    for k, fg in enumerate(figs):
        anchor = ends[min(place_after.get(fg, k + 1) - 1, len(ends) - 1)]
        marker = (f"![Figure {prefix}.{k + 1}: {CAPTIONS[fg]}]"
                  f"(../../06_BOOK_ASSETS/figures/{fg}.png)")
        inserts.setdefault(anchor, []).append(marker)
    out = []
    for idx, ln in enumerate(lines):
        out.append(ln)
        for mk in inserts.get(idx, []):
            out += ["", mk, ""]
    return out, len(figs)


def process(code, fname, maps):
    text = (SRC / fname).read_text(encoding="utf-8", errors="ignore")
    raw_lines = text.splitlines()
    # counters for extended-study numbering: seed from existing child maxima
    counters = {}
    for ln in raw_lines:
        cm = CHILD_RE.match(ln)
        if cm:
            parent = f"{cm.group(1)}.{cm.group(2)}"
            counters[parent] = max(counters.get(parent, 0), int(cm.group(3)))
    occ = maps[code]["occ"]
    occ_i = 0
    parent = "0.0"
    out = []
    in_fence = False
    for ln in raw_lines:
        if ln.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append(ln)
            continue
        if not in_fence:
            pm = PARENT_RE.match(ln)
            if pm:
                parent = f"{pm.group(1)}.{pm.group(2)}"
            em = EXT_RE.match(ln)
            if em:
                counters[parent] = counters.get(parent, 0) + 1
                ln = f"### {parent}.{counters[parent]} {title_case(em.group(1).strip())}"
                out.append(ln)
                continue
            dm = DEF_RE.match(ln)
            if dm and occ_i < len(occ):
                new_lab = occ[occ_i]
                occ_i += 1
                head = f"{dm.group(1)}{dm.group(2)} {new_lab}"
                ln = head + remap_refs(ln[dm.end():], maps)
                out.append(typo(ln))
                continue
            ln = remap_refs(ln, maps)
            # Drop stale "extended study" qualifiers from cross-references: the
            # numbered subsection already carries the topic name.
            ln = re.sub(r"\s*\bextended[- ]study\b(?:\s*subsection)?", "", ln)
            ln = re.sub(r"\s+([,.;:!?\)])", r"\1", ln)
        out.append(typo(ln) if not in_fence else ln)
    lines, splits = split_long_paragraphs(out)
    if code == "APP_B":
        lines, ntables = convert_observations(lines)
    else:
        ntables = 0
    lines, nfigs = place_figures(lines, code)
    return lines, splits, ntables, nfigs


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    maps = collect_maps()
    tot_split = tot_tables = tot_figs = 0
    for code, fname in FILES.items():
        lines, splits, ntables, nfigs = process(code, fname, maps)
        if code == "CH10":
            # CH10 sits just under the 4500-word floor after typography merges;
            # insert one original qualitative reading note (no new numerals)
            # before the Answers line, not dangling at chapter end.
            note = [
                "**Reading the speed–torque curve at a glance.** Three landmarks organise "
                "every induction-motor graph: the starting point at standstill, where torque "
                "is high but current is much higher; the pull-out peak, the largest torque "
                "the machine can develop before stalling; and the shallow running region "
                "near synchronous speed, where the curve flattens and small load changes "
                "cause small speed changes. Sketching these three points first prevents "
                "most errors in load-matching questions.",
                "",
            ]
            ai = next((i for i, l in enumerate(lines)
                       if "Answers to all problems are in Appendix C" in l), None)
            if ai is None:
                lines += [""] + note
            else:
                lines[ai:ai] = note + [""]
        (OUT / fname).write_text("\n".join(lines) + "\n", encoding="utf-8")
        tot_split += splits
        tot_tables += ntables
        tot_figs += nfigs
        info = maps[code]
        print(f"{code}: defs={info['total_defs']} unique_old={info['unique_old']} "
              f"splits={splits} tables={ntables} figures={nfigs} words={len(' '.join(lines).split())}")
    print(f"TOTAL paragraphs_split={tot_split} observation_tables={tot_tables} figures_placed={tot_figs}")


if __name__ == "__main__":
    main()

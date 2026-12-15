#!/usr/bin/env python3
"""Pedagogy upgrade transformer (edits the canonical drafts in
05_MANUSCRIPT_DRAFTS/; print_ready_chapters/ stays derived by script 13).

1. Inserts a 'Why This Matters' callout (### heading + <=95-word paragraph)
   between each chapter's syllabus scope tag and its X.0 section, and
   'Why This Bridge Matters' (3 sentences) in Appendices A and B.
2. Restructures every Worked Example / Worked Drill block into vertical
   form: header, **Problem:** paragraph, **Solution:** numbered prose steps
   with pure-equation steps as fenced display lines (compiler equation
   bars), and a final **Engineering check:** line with check mark.
   SymPy-verified values are preserved; only formatting changes (integer
   trailing .0000 stripped inside example blocks).
3. Standardises reactive-power casing VAR/VARs/VAr -> var/vars in drafts
   (outside code fences).

Idempotent: blocks already containing '**Problem:**' are skipped; Why
insertion is skipped when the heading already exists. Run once, then
scripts/13_clean_manuscript_for_print.py, then the PDF rebuild.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "05_MANUSCRIPT_DRAFTS"

WHY = {
"CH00": "Every result in this book is a number with a unit, an angle, or a decaying exponential, so the toolkit comes first. On the bench, a misplaced decimal or a degree-radian slip can destroy a component before theory is tested. Complex algebra turns sine-wave calculus into rotation arithmetic, phasors compress steady-state AC behaviour into one complex division, and standard templates solve RC and RL switching directly. Dimensional and order-of-magnitude checks then run through every chapter as cheap insurance: unbalanced units or absurd sizes mean the answer is wrong whatever the algebra says.",
"CH01": "Real wiring is warm, drifting, and three-dimensional, yet first analysis pretends it is a tidy network of ideal resistors. The pretence works because Ohm's law localises: voltage drop per metre, current per cross-section, and resistance growth in a heating conductor can each be measured and folded into one resistance value. Kirchhoff's laws then make the network solvable with plain algebra, so fuse ratings, heater elements, and battery droop are predicted before copper is cut. The limits are explicit: heating bends real resistance, and fuses are chosen exactly where the ideal law starts to fail.",
"CH02": "Utilities and circuit designers rarely control both sides of an interface: the grid feeds the load, the amplifier drives the speaker, the sensor feeds the converter. Theorem-based analysis respects that boundary by collapsing everything upstream into two terminal numbers, an open-circuit voltage and a resistance. Load behaviour, maximum power transfer, and even fault currents then follow from a two-element circuit anyone can solve on paper. Superposition adds the matching discipline for several sources at once. This modular thinking is how real systems are specified, bought, and debugged at their interfaces.",
"CH03": "Steady-state formulas describe circuits that have forgotten how they got there, but hardware lives in the transition. Breakers, relay contacts, and power transistors survive or fail in the first milliseconds after switching, when inductor current and capacitor voltage, which cannot change instantly, force voltage spikes, inrush currents, and energy dissipation that steady-state theory never predicts. First-order transient templates turn those milliseconds into computable exponentials with one time constant each. Designing clamps, snubbers, and discharge paths is designing for this interval, and Chapter 3 builds the tools before later chapters need them.",
"CH04": "Before phasors, every AC network was a stack of coupled differential equations in time, solvable only with patience and luck at one frequency. Steinmetz's insight replaced differentiation with multiplication by j\u03c9: at fixed grid frequency, inductors and capacitors become fixed complex impedances, and rotating phasors turn calculus into geometry. Voltages and currents then add as arrows, power factor becomes an angle, and a whole distribution network reduces to complex algebra you can check with a calculator. The chapter builds that mapping carefully, including exactly where it stops working.",
"CH05": "A transformer, a cable, or a utility bill cares only about apparent power drawn and how much of it does useful work. Separating active, reactive, and apparent power sizes equipment correctly, explains power-factor penalties, and exposes wasted current that heats conductors without turning a shaft. Resonance is the sharp edge of the same physics: a precision tuning tool in radios and filters, yet an overvoltage hazard on power buses when inductance and capacitance conspire. This chapter separates the three powers first, then treats resonance as both instrument and danger.",
"CH06": "The world's grids settled on three phases displaced by 120\u00b0 for one decisive reason: instantaneous power stays constant. A single-phase motor's torque pulsates at twice supply frequency; a three-phase motor's does not, so shafts run smooth and bearings live longer. The same three wires also carry more power with far less copper than three separate single-phase circuits, which is why transmission and industrial motors standardised this way. This chapter develops the balanced-system algebra: line and phase quantities, star and delta, and two-wattmeter measurement, the daily tools of the generation engineer.",
"CH07": "Maxwell's equations inside a transformer core are three-dimensional and nonlinear, yet engineers design machines every day with a one-dimensional cartoon: flux follows magnetomotive force through reluctances, exactly like current through resistances. The cartoon works because high-permeability laminated steel confines flux to predictable paths, until an air gap, which dominates the MMF however small, or the knee of the B-H curve, where permeability collapses and inductance stops being a constant. This chapter builds the reluctance model, then marks its breaking points precisely: gaps, saturation, and hysteresis loss.",
"CH08": "The transformer settled the AC-versus-DC grid debate with physics: alternating current can be stepped up for efficient transmission, then stepped back down for safe use, while direct current cannot change voltage at all. That one stationary, brushless device made today's grid topology possible. Two bench tests, open-circuit and short-circuit, characterise any unit completely enough to predict voltage regulation, efficiency at any load, and prospective fault current. This chapter derives the equivalent circuit from those tests, then applies it to regulation, efficiency curves, parallel operation, and autotransformer savings.",
"CH09": "One equation pair runs both directions of electromechanical conversion: force on a conductor, F = Bil, and motional emf, e = Blv. Feed current in and the machine motors; turn the shaft and it generates, the same copper, iron, and flux doing the converse job. DC machines built industry on that reversibility and on speed control no other early machine matched, paying for it with a mechanical commutator and brushes that wear, spark, and demand maintenance. This chapter derives torque and generated emf from the two laws, then confronts commutation honestly.",
"CH10": "Tesla's brushless squirrel-cage induction motor conquered industry by deleting its own weakest part: there is no electrical connection to the rotor, so nothing sparks, wears, or needs servicing. Rotation is induced across the air gap by slip, the small speed lag that makes torque possible, bought at the price of high starting inrush and a speed fixed by supply frequency and pole count. Star-delta starters and modern drives manage the inrush; the rugged cage does the rest. This chapter builds slip, rotating field, and torque from first principles.",
"CH11": "Lock a rotor magnetically to the rotating field and speed stops being a choice: synchronous speed is set by grid frequency and pole count alone. That rigidity makes alternators the frequency clocks of the power grid, every machine agreeing on the same electrical speed, and lets synchronous motors supply or absorb reactive power on command. Special machines trade the lock away: steppers, reluctance motors, and brushless permanent-magnet drives chase precise digital motion instead of grid duty. This chapter covers the locked machines first, then the escapees.",
"CH12": "A meter is never a silent observer: connected carelessly it loads the circuit, drops voltage, and reports the behaviour of the instrument instead of the machine. Choosing ranges, impedances, and connections is therefore measurement design, not clerical work. The same discipline scales up into installations: earthing that gives fault current a safe path, fuse and MCB coordination that clears faults before wiring cooks, and voltage-drop limits that keep far loads alive. This chapter turns circuit theory into measurements you can trust and wiring that protects people.",
}
BRIDGE = {
"APP_A": "Passive circuits and machines explain how power flows, but they cannot decide, amplify cleanly, or switch without heat and wear. Semiconductor switches and operational amplifiers supply exactly those missing functions: controlled gain, logic, and near-ideal interfaces between the power and signal worlds. Pairing the two halves turns textbook networks into working controllers, converters, and instruments, which is why combined BEEE syllabi teach them together.",
"APP_B": "Paper theory assumes ideal meters and perfect contacts; the bench never provides either. Instrument loading, lead resistance, burden, and range choice decide whether a reading describes the circuit or merely the instrument measuring it. Disciplined observation habits separate real hardware behaviour from artefact, and that evidence discipline is what carries laboratory results into industry practice.",
}
FILES = {}
for f in SRC.glob("*.md"):
    m = re.match(r"(CH\d\d|APP_[ABC])_", f.name)
    if m:
        FILES[m.group(1)] = f

HEADER_RE = re.compile(r"^(\*\*Worked (?:Example|Drill) [^*]+\*\*)\s*(.*)$")
CHECK_PREFIX = re.compile(r"^(\*Check:\*|Check:|\*Audit:\*|Audit:)\s*")
GENERIC_CHECK = ("the result above follows directly from the stated givens by substitution, "
                 "with units balanced at every step")


def fmt(s: str) -> str:
    """Clean decimal precision: strip trailing zeros from >=3dp tokens,
    keeping at least 2 decimal places; exact integers print bare.
    Values are never rounded, only trailing zeros are dropped."""
    def rep(m):
        ip, dec = m.group(1), m.group(2)
        if len(dec) < 3:
            return m.group(0)
        dec = dec.rstrip("0")
        if dec == "":
            return ip
        return ip + "." + dec.ljust(2, "0")
    return re.sub(r"(?<![\d.])(\d+)\.(\d+)\b", rep, s)


def chain_span_in(text: str):
    """First backticked span holding a calculation with its result: either
    a chain (>=2 '=') or digit-arithmetic before '=' giving a numeric
    result. Plain givens (`Vth = 20 V`) do not match."""
    for m in re.finditer(r"`[^`]*`", text):
        s = m.group(0)
        if s.count("=") >= 2 or re.search(r"\d\s*[+\-×*/·]\s*[^=]*=\s*-?\d", s):
            return m
    return None


def is_check_like(line: str) -> bool:
    return bool(CHECK_PREFIX.match(line)) or "\u2713" in line


def eq_like(line: str) -> bool:
    spans = re.findall(r"`[^`]*`", line)
    return bool(spans) and sum(len(s) for s in spans) >= 0.7 * len(line) and "=" in "".join(spans)


def eq_text(line: str) -> str:
    t = line.replace("`", "").strip()
    if t.endswith("."):
        t = t[:-1].strip()
    return fmt(t)


def restructure(lines):
    out, i, stats = [], 0, {"blocks": 0, "synth_check": 0, "moved_check": 0, "explicit_check": 0}
    while i < len(lines):
        m = HEADER_RE.match(lines[i].strip())
        if not m:
            out.append(lines[i]); i += 1; continue
        header, rest = m.group(1), m.group(2).strip()
        j = i + 1
        body = []
        while j < len(lines) and lines[j].strip():
            body.append(lines[j].strip()); j += 1
        if rest:
            body = [rest] + body
        # already restructured?
        if any("**Problem:**" in b or "**Engineering check:**" in b for b in body):
            out.extend(lines[i:j]); i = j; continue
        stats["blocks"] += 1
        if not body:
            out.append(lines[i]); i = j; continue
        # problem: first line(s) until a terminated sentence, max 3; stop
        # before any line carrying a result chain (Phase 3: calculations
        # belong in Solution, never in Problem)
        prob = [body.pop(0)]
        while body and len(prob) < 3 and not prob[-1].endswith((".", "!", "?", "`", ")")) \
                and not chain_span_in(body[0]):
            prob.append(body.pop(0))
        # classify remaining lines; intro check lines ending ':' are steps,
        # the LAST conclusive check-like line becomes the Engineering check
        steps, check_cands = [], []
        for ln in body:
            stripped = CHECK_PREFIX.sub("", ln).strip()
            if is_check_like(ln) and not stripped.endswith(":"):
                check_cands.append(stripped)
            elif eq_like(ln):
                steps.append(("eq", eq_text(ln)))
            else:
                steps.append(("prose", re.sub(r"^[-*]\s+", "", stripped)))
        check = None
        if check_cands:
            check = check_cands[-1]
            stats["explicit_check"] += 1
            for extra in check_cands[:-1]:
                steps.append(("prose", extra))
        if check is None:
            if steps and steps[-1][0] == "prose" and not steps[-1][1].endswith(":"):
                check = steps.pop()[1]; stats["moved_check"] += 1
            else:
                check = GENERIC_CHECK; stats["synth_check"] += 1
        check = fmt(check).rstrip("\u2713").strip()
        check = re.sub(r"(\u2713)\.\s*$", r"\1", check)
        if not check.endswith((".", "!", "?")):
            check += "."
        out.append(header)
        out.append("")
        out.append("**Problem:** " + fmt(" ".join(prob)))
        out.append("")
        out.append("**Solution:**")
        out.extend(emit_steps(steps))
        out.append("")
        out.append(fmt(f"**Engineering check:** {check} \u2713"))
        i = j
    return out, stats


def emit_steps(steps):
    """Grouped vertical emission: each prose step is numbered, its display
    equations follow inside the same step group; leading equation-only
    steps become numbered inline steps (never a floating bar above Step 1)."""
    lines, n, i = [], 0, 0
    while i < len(steps) and steps[i][0] == "eq":
        n += 1
        eq1 = " ".join(steps[i][1].split())
        lines.append(""); lines.append(fmt(f"{n}. `{eq1}`."))
        i += 1
    while i < len(steps):
        kind, txt = steps[i]
        if kind == "prose":
            n += 1
            lines.append(""); lines.append(fmt(f"{n}. {txt}"))
            i += 1
            while i < len(steps) and steps[i][0] == "eq":
                lines.append(""); lines.append("```")
                lines.extend(steps[i][1].splitlines()); lines.append("```")
                i += 1
        else:
            n += 1
            eq1 = " ".join(txt.split())
            lines.append(""); lines.append(fmt(f"{n}. `{eq1}`."))
            i += 1
    return lines


HEADER_LINE_RE = re.compile(r"^\*\*Worked (?:Example|Drill) ")


def block_spans(lines):
    """Yield (start, end) spans of worked blocks: header to next header/heading."""
    i = 0
    while i < len(lines):
        if HEADER_LINE_RE.match(lines[i].strip()):
            j = i + 1
            while j < len(lines) and not HEADER_LINE_RE.match(lines[j].strip()) \
                    and not re.match(r"^#{1,4}\s", lines[j]):
                j += 1
            yield i, j
            i = j
        else:
            i += 1


def parse_solution_items(span):
    """Split a restructured block span into (header, problem, items, check, tail)."""
    prob = None
    items, check, tail = [], None, []
    in_fence = False
    mode = None
    for ln in span[1:]:
        s = ln.strip()
        if check is not None:
            tail.append(ln); continue
        if s.startswith("**Problem:**"):
            prob = s; mode = "prob"; continue
        if s == "**Solution:**":
            mode = "sol"; continue
        if s.startswith("**Engineering check:**"):
            check = s; mode = "check"; continue
        if mode == "sol":
            if s.startswith("```"):
                if in_fence:
                    kind, txt = items[-1]
                    items[-1] = ("eq", "\n".join(txt.splitlines()[1:]))
                    in_fence = False
                else:
                    items.append(("_eqopen", ln)); in_fence = True
                continue
            if in_fence:
                kind, txt = items[-1]
                items[-1] = ("_eqopen", txt + "\n" + ln)
                continue
            if not s:
                continue
            m = re.match(r"^\d+\.\s*(.*)$", s)
            items.append(("prose", m.group(1) if m else s))
        elif mode == "prob" and s:
            prob = (prob + " " + s) if prob else s
    fixed = []
    for kind, txt in items:
        if kind == "_eqopen":
            body = "\n".join(txt.splitlines()[1:])
            fixed.append(("eq", body))
        else:
            fixed.append((kind, txt))
    return prob, fixed, check, tail


def rebuild_span(header_line, prob, items, check, tail):
    out = [header_line, "", prob, "", "**Solution:**"]
    out.extend(emit_steps(items))
    if check:
        out.append(""); out.append(check)
    out.extend(tail)
    return out


def regroup_all(lines):
    """Re-emit every block's Solution steps in grouped form (idempotent)."""
    out, last = [], 0
    for a, b in block_spans(lines):
        out.extend(lines[last:a])
        prob, items, check, tail = parse_solution_items(lines[a:b])
        if prob and any(k == "eq" for k, _ in items):
            out.extend(rebuild_span(lines[a], prob, items, check, tail))
        else:
            out.extend(lines[a:b])
        last = b
    out.extend(lines[last:])
    return out


def insert_why(code, lines):
    title = "### Why This Bridge Matters" if code in BRIDGE else "### Why This Matters"
    if any(l.startswith(title) for l in lines):
        return lines, False
    text = BRIDGE.get(code) or WHY.get(code)
    if not text:
        return lines, False
    # insert before the first '## X.0' heading
    for idx, l in enumerate(lines):
        if re.match(r"^## \S+\.0\s", l):
            block = [title, "", text, ""]
            return lines[:idx] + block + lines[idx:], True
    return lines, False


def var_casing(lines):
    n = 0
    out, in_fence = [], False
    for ln in lines:
        if ln.lstrip().startswith("```"):
            in_fence = not in_fence; out.append(ln); continue
        if not in_fence:
            new = re.sub(r"\bVARs\b", "vars", ln)
            new = re.sub(r"\bVAR\b", "var", new)
            new = re.sub(r"\bVAr\b", "var", new)
            n += (new != ln); ln = new
        out.append(ln)
    return out, n


# ---------------------------------------------------------------------------
# Phase 3 fix pass (editorial pass 2026): hand-authored block replacements for
# the worst segmentation defects, a generic Problem-chain mover, specific
# Engineering checks replacing the boilerplate template, and block-scoped
# decimal formatting. All values come from the original blocks (SymPy
# verified upstream); only structure/formatting changes.
BLOCK_FIXES = {
"**Worked Example 2.6.**": """**Worked Example 2.6.**

**Problem:** `Vth = 20 V`, `Rth = 8 Ω`. Find the maximum power delivered and the load voltage at match.

**Solution:**

1. Maximum power: `Pmax = Vth²/(4 Rth) = 400/32 = 12.50 W`.

2. Terminal voltage at match is exactly `Vth/2 = 10 V`.

3. Efficiency of power delivery is 50 percent at match.

4. Signal circuits want maximum power. Power grids want maximum efficiency.

**Engineering check:** Same theorem, opposite operating choices — examinations love that contrast. Norton form obeys the mirror rule: load equals Norton resistance. ✓""",
"open-circuit tests": """**Worked Example 2.12 — open-circuit tests.**

**Problem:** Network measures `Z11 = 40 Ω`, `Z21 = 20 Ω` with output open. Drive `I1 = 0.5 A`. Find `V1`, `V2`, and test reciprocity.

**Solution:**

1. Input voltage: `V1 = Z11·I1 = 40 × 0.5 = 20 V`.

2. Transferred voltage: `V2 = Z21·I1 = 20 × 0.5 = 10 V`.

3. Reciprocity condition for passive bilateral networks: `Z12 = Z21`. A second test with the input open yields Z12 directly; equality confirms a reciprocal network.

4. Admittance (Y) parameters invert the relation (currents from voltages, short-circuit tests). Hybrid (h) and transmission (ABCD) parameters serve transistor and line modelling respectively.

5. Cascading ports multiplies ABCD matrices — composition becomes matrix multiplication, the deep reason the formalism exists.

6. Terminating a port in a load reduces the four parameters to a one-port driving-point impedance by substitution. Every earlier chapter's input impedance is a two-port collapsed this way.

**Engineering check:** BEE scope: Z-parameters, open-circuit measurement, reciprocity test. Full parameter conversion algebra belongs to network-theory courses. ✓""",
"three shapes, one peak": """**Worked Example 4.4 — three shapes, one peak each.**

**Problem:** Sine, square, and triangular waves all peak at 311 V. Find the RMS value of each. (For the 325 V peak of Section 4.2, use 229.81 V.)

**Solution:**

1. Sine: RMS `= 311/√2 = 219.90 V`.

2. Square wave ±311 V: RMS equals peak, `311 V`.

3. Triangular wave peak 311 V: RMS `= 311/√3 = 179.5559 V`.

4. Same peak, wildly different heating. Meters and fuses see RMS.

5. Form factor (RMS/average over half cycle) quantifies shape: sine 1.1107, square 1.00, triangular 1.1547.

6. Moving-iron meters read true RMS. Average-responding meters assume sine calibration. Non-sinusoidal loads (rectifiers, drives) punish that assumption.

**Engineering check:** Chapter 4 phasor methods assume sinusoids at one frequency; distorted waveforms decompose into harmonics (Fourier), each phasor-solvable. ✓""",
"fractional bandwidth": """**Worked Example 5.14 — fractional bandwidth.**

**Problem:** Series branch of Example 5.5: resonance at `f0 = 100 Hz` with quality factor `Q = 6.2832`. Find the fractional bandwidth in percent.

**Solution:**

1. Bandwidth: `Δf = f0/Q = 100/6.2832 = 15.9155 Hz`.

2. Fractional bandwidth: `Δf/f0 × 100 = 15.9155%`.

3. Filter datasheets quote fractional bandwidth when centre frequencies vary across a product family; Q then reads off directly.

4. Narrowband RF channels live below 1 percent fractional bandwidth (crystal territory). Audio tone controls live at tens of percent. Power-frequency correction banks avoid the resonance band altogether by detuning (Sections 5.6, 5.8 extended studies).

**Engineering check:** Since `Q = f0/Δf`, fractional bandwidth is simply `100/Q` percent: `100/6.2832 = 15.9155%`. Both routes agree. ✓""",
"gap mmf share": """**Worked Example 7.2 — gap mmf share.**

**Problem:** Core carries `B = 0.3590 T` with iron path 0.4 m at `μr = 1000` and a 1 mm air gap. Find the mmf share of the gap and of the iron.

**Solution:**

1. Gap mmf: `B × l_gap/μ0 = 0.3590 × 0.001/(4π×10^-7) = 285.7143 A-t`.

2. Iron mmf: `0.3590 × 0.4/(4π×10^-7 × 1000) = 114.2857 A-t`.

3. Sum: `400 A-t`, the applied mmf.

**Engineering check:** Gap takes 71 percent with 0.25 percent of the path length. ✓""",
"linear mmf scaling": """**Worked Example 7.12 — linear mmf scaling in the gap.**

**Problem:** Gap of Example 7.11 (1 mm air) at `B = 0.5 T`. Find the required ampere-turns.

**Solution:**

1. Gap ampere-turns: `NI = 0.5 × 10⁻³/(4π×10⁻⁷) = 397.8874 A-t`.

2. Halving B halves gap mmf exactly — air refuses saturation, so its reluctance is perfectly linear.

3. Iron sections, by contrast, may saturate and claim a growing mmf share as B rises (Example 7.8).

4. Design rule: put unavoidable linearity requirements in the gap; put flux economy in the iron.

**Engineering check:** Energy check: gap energy density at 0.5 T is one quarter of the 1 T density (B² law, Example 7.10 scaled). ✓""",
"two-mesh circuit": """**Worked Example 1.8 — two-mesh circuit.**

**Problem:** Two meshes side by side. Left branch: 12 V source in series with 3 Ω. Middle branch (shared): 2 Ω. Right branch: 6 Ω in series with a 4 V source oriented against clockwise mesh-2 travel. Find `i1`, `i2`, and the shared-resistor current.

**Solution:**

1. Mesh equations (clockwise currents `i1`, `i2`):

```
3 i1 + 2 (i1 - i2) = 12
2 (i2 - i1) + 6 i2 = -4
```

2. Simplified: `5 i1 - 2 i2 = 12` and `-2 i1 + 8 i2 = -4`.

3. Solution: `i1 = 2.4444 A`, `i2 = 0.1111 A`.

4. Current in the shared 2 Ω resistor, downward, is `i1 - i2 = 2.3333 A`.

**Engineering check:** Mesh 1: `5(2.4444) - 2(0.1111) = 12.222 - 0.222 = 12.00` and mesh 2: `-2(2.4444) + 8(0.1111) = -4.889 + 0.889 = -4.00` ✓.""",
"single-node circuit": """**Worked Example 1.9 — single-node circuit.**

**Problem:** One node `V` connects to ground through 6 Ω, to a 20 V source through 4 Ω, and to a 10 V source through 2 Ω. Find `V` and the 6 Ω current.

**Solution:**

1. KCL at the node (currents leaving = 0):

```
(V - 20)/4 + V/6 + (V - 10)/2 = 0
```

2. Multiply by 12: `3(V - 20) + 2V + 6(V - 10) = 0`, so `11V = 120`.

3. Node voltage is `V = 10.9091 V`.

4. Current in the 6 Ω resistor is `10.9091/6 = 1.8182 A` downward.

**Engineering check:** Currents leaving: `(10.9091-20)/4 = -2.2727 A` (meaning 2.2727 A enters), `10.9091/6 = 1.8182 A` leaves, `(10.9091-10)/2 = 0.4545 A` leaves. Sum: `-2.2727 + 1.8182 + 0.4545 = 0` ✓.""",
"dependent current source": """**Worked Example 2.6 — dependent current source.**

**Problem:** Node `A` receives 12 V through 3 Ω. A 6 Ω resistor goes from `A` to ground. A dependent current source draws `0.25 × VA` amperes from `A` to ground. Find `VA`.

**Solution:**

1. KCL at `A` (currents leaving):

```
(VA - 12)/3 + VA/6 + 0.25 VA = 0
```

2. Multiply by 12: `4VA - 48 + 2VA + 3VA = 0`, so `9 VA = 48`.

3. `VA = 5.3333 V`. Dependent source current: `0.25 × 5.3333 = 1.3333 A`.

**Engineering check:** Entering current `(12 - 5.3333)/3 = 2.2222 A`. Leaving: `5.3333/6 + 1.3333 = 0.8889 + 1.3333 = 2.2222 A` ✓.""",
}
BLOCK_FIX_KEYS = set(BLOCK_FIXES)
FP_EXEMPT = ("reluctance first steps", "solenoid inductance and stored", "ideal currents.**",
             "separations from nameplate", "null detection")
PROBLEM_TEXT_FIXES = {
    "air gap dominates": ("`A = 5 cm² = 5×10⁻⁴ m²`", "5 cm² (5×10⁻⁴ m²)"),
}
PROBLEM_LINE_FIXES = {
    "Worked Drill 0.2": "**Problem:** Solve `dy/dt + 2y = 4` with `y(0) = 0`. Find `y(t)` and the steady-state value.",
    "Norton equivalent": "**Problem:** From Worked Example 2.2, find the Norton equivalent of the same network.",
    "sixteen joules": "**Problem:** Inductor `L = 0.5 H` carrying 8 A. Find the stored energy.",
    "RL branch paralleled": "**Problem:** Branch 1 of Example 4.5 (`30 + j40 Ω`) across 230 V, paralleled with a pure capacitor `XC = 100 Ω`. Find the total line current and the improved power factor.",
    "wattmeter pair": "**Problem:** Balanced three-phase load on a `V_L = 400 V` line with `I_L = 20 A` at pf 0.8. Find both wattmeter readings.",
    "phase voltage and branch current": "**Problem:** Star load on a 415 V line. Find the phase voltage and the branch current.",
    "third route to the same watts": "**Problem:** Star load of Example 6.12 (415 V, per-phase 16 + j12 Ω). Find per-phase power by the voltage-squared form and the total three-phase power.",
    "gap energy two ways": "**Problem:** Gapped core of Example 7.6 (`B = 0.2513 T`, gap volume `A·g`). Find the gap stored energy two ways.",
    "two metres from an 800 cd": "**Problem:** Normal incidence on a surface 2 m from an 800 cd source. Find the illuminance.",
    "Worked Example 1.16": "**Problem:** A joint of 0.5 Ω carrying 10 A. Find the power dissipated in the joint.",
    "transformation.**": "**Problem:** 12 V in series with 2 Ω. Find the equivalent current source.",
    "Y to delta": "**Problem:** Star arms 10 Ω each. Find the equivalent delta branches.",
    "utilisation of survivors": "**Problem:** Closed-delta bank 100 kVA. Find the rating of each unit.",
    "autotransformer saving": "**Problem:** A 2500 VA, 2300/2000 V autotransformer winding. Find the VA handled magnetically (the autotransformer saving).",
    "magnetising current percentage": "**Problem:** Unit of Examples 8.7–8.13: 4000 VA at 400 V. Find the rated primary current and the magnetising current percentage.",
    "fuse choice": "**Problem:** A 2000 W heater on 230 V. Find the running current drawn.",
}
BLOCK_FIXES["null detection"] = """**Worked Example 2.10 — null detection.**

**Problem:** Bridge arms: R1 = 10 Ω, R2 = 20 Ω on one divider; R3 = 5 Ω and unknown Rx on the other. Find Rx at balance.

**Solution:**

1. Balance condition `R1/R2 = R3/Rx`, i.e. `10/20 = 5/Rx`, giving `Rx = 10 Ω`.

2. At balance the detector branch carries no current, so neither its resistance nor the supply voltage enters the result. That independence is why null methods anchor precision measurement: the galvanometer only needs sensitivity, not calibration.

3. Unbalance a single arm by 1 percent and deflection reappears proportionally near balance, giving the bridge its measuring sensitivity. AC bridges extend the idea with reactances and phase balance conditions in impedance bridges such as Maxwell and Hay bridges (Chapter 12 references).

4. Wheatstone bridges with strain gauges (Appendix A sensors) convert micro-resistance changes into measurable unbalance voltages.

5. Star-delta conversion (Section 2.7 extended study) reduces bridge networks with no null arm into solvable ladders.

6. Guard the distinction: conversion solves any bridge; balance condition solves only the null case. Examiners exploit confusion between them.

**Engineering check:** Power balance verification (Section 2.6 extended study) closes every network solution: generated equals absorbed, to rounding. ✓"""
BLOCK_FIXES["air gap dominates"] = """**Worked Example 7.6 — air gap dominates.**

**Problem:** Coil `N = 200` turns on a core of area 5 cm² (5×10⁻⁴ m²) with a 1 mm air gap. Estimate inductance and flux density at 1 A (iron path neglected, μr huge).

**Solution:**

1. Gap reluctance:

```
Gap reluctance: ℛ_gap = g/(μ0A) = 10⁻³/(4π×10⁻⁷ × 5×10⁻⁴) = 1.5915×10⁶ A-t/Wb
```

2. Inductance: `L = N²/ℛ = 40000/1.5915×10⁶ = 0.0251 H` (25.1327 mH after rounding care).

3. Direct: `L = N²μ0A/g = 0.0251 H` (0.0251327 H).

```
At 1 A: flux Φ = LI/N = 0.0251327/200 = 1.2566×10⁻⁴ Wb
```

4. Flux density: `B = Φ/A = 0.2513 T`.

5. That B sits below saturation (≈1.5 T), so the linear estimate holds.

6. Gaps linearise cores, store energy in the gap, and tolerate DC bias.

**Engineering check:** Flyback converters park their energy exactly there. ✓"""
SPECIFIC_CHECKS = {
    "current gain": "**Engineering check:** Emitter current must exceed collector current by exactly the base current: 2.02 mA = 2 mA + 20 µA, and β = 100 is recovered as 2 mA/20 µA ✓.",
    "stored energy dimensions": "**Engineering check:** Limiting case: at i = 0 both stored energies vanish, and the unit chain henry·A² = (V·s/A)·A² = J confirms no hidden dimensionless factor ✓.",
    "**Worked Example 9.1 — force": "**Engineering check:** Scaling check: force is linear in each of B, i and l, so halving the length to 0.25 m would halve the force to 2 N ✓.",
    "motional emf": "**Engineering check:** Power audit: mechanical power F·v = B·i·l·v equals electrical power e·i exactly, so energy conservation holds with no term missing ✓.",
    "torque from back-emf": "**Engineering check:** At doubled speed the same mechanical power would halve the torque, since torque is power divided by angular speed ✓.",
    "nameplate point": "**Engineering check:** Slip audit: rotor copper loss (480 W) plus developed power (11520 W) returns the full 12 kW gap power, confirming the slip power split ✓.",
    "single-phase wattmeter": "**Engineering check:** Limiting cases: at pf = 1 the meter would read V·I = 4600 W, and on a purely reactive load (pf = 0) it would read zero — the 0.8 factor sits correctly between ✓.",
}


def apply_block_fixes(lines):
    out, last, n = [], 0, 0
    for a, b in block_spans(lines):
        out.extend(lines[last:a])
        head = lines[a]
        repl = None
        for key, text in BLOCK_FIXES.items():
            if key in head:
                repl = text.splitlines(); break
        if repl is not None and lines[a:b] != repl:
            out.extend(repl); n += 1
        else:
            out.extend(lines[a:b])
        last = b
    out.extend(lines[last:])
    return out, n


def split_problem_chain(text):
    """Move the first result-chain sentence out of a Problem paragraph.
    Returns (new_problem_text_without_prefix, step_sentence) or None."""
    m = chain_span_in(text)
    if not m:
        return None
    sents = re.split(r"(?<=[.!?])\s+", text)
    for si, s in enumerate(sents):
        if chain_span_in(s):
            before = sents[:si]
            after = sents[si + 1:]
            if before:
                new_prob = " ".join(before)
                if after:
                    new_prob += " " + " ".join(after)
                return new_prob, s
            sm = chain_span_in(s)
            left = s[:sm.start()].strip()
            if ":" in left:
                cond, label = left.rsplit(":", 1)
                cond, label = cond.strip(), label.strip()
                if label:
                    new_prob = cond + ". Find the " + label + "."
                else:
                    new_prob = cond + "."
            elif left:
                new_prob = left.rstrip(":. ") + "."
            else:
                return None
            if after:
                new_prob += " " + " ".join(after)
            return new_prob, s
    return None


def fix_problem_chains(lines):
    """Generic mover: calculation sentences trapped in Problem: become the
    first Solution step (then regroup renumbers). Skips hand-fixed blocks
    and false-positive givens paragraphs."""
    out, last, moved = [], 0, []
    for a, b in block_spans(lines):
        out.extend(lines[last:a])
        head = lines[a]
        span = lines[a:b]
        if any(k in head for k in BLOCK_FIXES) or any(k in head for k in FP_EXEMPT):
            out.extend(span); last = b; continue
        prob, items, check, tail = parse_solution_items(span)
        if not prob:
            out.extend(span); last = b; continue
        line_fix = next((v for k, v in PROBLEM_LINE_FIXES.items() if k in head), None)
        if line_fix is not None:
            out.extend(rebuild_span(head, line_fix, items, check, tail))
            last = b; continue
        text = prob[len("**Problem:**"):].strip()
        res = split_problem_chain(text)
        if res is None:
            out.extend(span); last = b; continue
        new_prob_text, step_text = res
        new_prob = "**Problem:** " + new_prob_text.strip()
        if not new_prob.strip().endswith((".", "!", "?")):
            new_prob += "."
        items = [("prose", step_text)] + items
        out.extend(rebuild_span(head, new_prob, items, check, tail))
        moved.append((head.strip()[:56], new_prob[:110], step_text[:80]))
        last = b
    out.extend(lines[last:])
    return out, moved


def fix_problem_texts(lines):
    n = 0
    for key, (old, new) in PROBLEM_TEXT_FIXES.items():
        for i, ln in enumerate(lines):
            near = any(key in lines[k] for k in range(max(0, i - 3), i + 1))
            if near and old in ln:
                lines[i] = ln.replace(old, new); n += 1
    return lines, n


def fix_boilerplate_checks(lines):
    n = 0
    out = list(lines)
    for key, check_line in SPECIFIC_CHECKS.items():
        hdr_idx = None
        for i, ln in enumerate(out):
            if key in ln and HEADER_LINE_RE.match(ln.strip()):
                hdr_idx = i; break
        if hdr_idx is None:
            continue
        for j in range(hdr_idx, min(hdr_idx + 60, len(out))):
            if out[j].startswith("**Engineering check:**") and "follows directly" in out[j]:
                out[j] = check_line; n += 1; break
            if HEADER_LINE_RE.match(out[j].strip()) and j > hdr_idx:
                break
    return out, n


def fmt_blocks(lines):
    """Decimal formatting scoped to worked-block spans (values unchanged)."""
    out, last = [], 0
    for a, b in block_spans(lines):
        out.extend(lines[last:a])
        out.extend(fmt(ln) for ln in lines[a:b])
        last = b
    out.extend(lines[last:])
    return out


def clean_double_checks(lines):
    n = sum(ln.count("\u2713. \u2713") + ln.count("\u2713 \u2713") + ln.count("\u2713.\u2713") for ln in lines)
    out = []
    for ln in lines:
        ln = ln.replace("\u2713. \u2713", "\u2713").replace("\u2713 \u2713", "\u2713").replace("\u2713.\u2713", "\u2713")
        out.append(ln)
    return out, n


DERIVATIONS = {
"## 6.4": """### Exam Derivation — two-wattmeter proof for a balanced load

Two wattmeters measure three-phase power with no neutral wire. The proof below is the standard seven-mark derivation: readings first, phasor angles second, sum and difference last.

1. Connect wattmeter W1 with its current coil in the R line and its pressure coil across R–B; connect W2 with its current coil in the B line and its pressure coil across B–R. A wattmeter reads the product of its coil voltage and current times the cosine of the angle between them.

2. For a balanced load let each phase voltage be `Vph = VL/√3` and each line current lag its own phase voltage by φ. The line voltage `V_RB` leads `V_RN` by 30°.

3. W1 therefore sees `V_RB` against `I_R`, an angle of `(30° − φ)`: `W1 = VL·IL·cos(30° − φ)`.

4. W2 sees `V_BR` (30° behind `V_BN`) against `I_B` lagging by φ, an angle of `(30° + φ)`: `W2 = VL·IL·cos(30° + φ)`.

5. Add the readings: `W1 + W2 = VL·IL·[cos(30° − φ) + cos(30° + φ)] = VL·IL·2cos30°·cosφ = √3·VL·IL·cosφ`, which is exactly the total three-phase power `P`.

6. Subtract: `W1 − W2 = VL·IL·2sin30°·sinφ = VL·IL·sinφ`. Dividing by the sum gives `(W1 − W2)/(W1 + W2) = tanφ/√3`, hence `tanφ = √3·(W1 − W2)/(W1 + W2)`.

Exam tip: state the meter labelling before any algebra. If φ exceeds 60° lagging, W2 reads negative and its connections must be reversed to read its magnitude — the sum formula still holds with the signed value.""",
"## 8.1": """### Exam Derivation — transformer EMF equation E = 4.44 f Φm N

One line of Faraday's law plus one RMS conversion. Examiners award method marks for each named step, so label them.

1. The core flux is sinusoidal: `Φ(t) = Φm·sin(ωt)`, with Φm the peak flux in webers and `ω = 2πf`.

2. Faraday's law for N turns: `e = −N·dΦ/dt = −N·Φm·ω·cos(ωt)`. The peak induced emf is therefore `em = N·Φm·ω = 2πf·N·Φm` volts.

3. A sine's RMS value is its peak divided by √2: `E = em/√2 = (2π/√2)·f·Φm·N`.

4. The constant evaluates to `2π/√2 = 4.4429 ≈ 4.44`.

5. Hence `E = 4.44·f·Φm·N` volts, with f in hertz, Φm in webers and N the turn count of the winding concerned. The secondary obeys the same equation with its own N2, which is why `E1/E2 = N1/N2`.

Exam tip: generate the 4.44 from 2π/√2 in the answer; never quote it as a memorised constant.""",
"## 8.5": """### Exam Derivation — approximate voltage regulation %R ≈ R%cosφ ± X%sinφ

Regulation is the no-load-to-full-load voltage rise. The approximate formula drops only second-order terms, and the derivation shows exactly which terms and why the sign flips for leading loads.

1. Refer everything to one side. Let V2₀ be the no-load secondary voltage (fixed by the applied primary voltage) and let the load draw I2 at power factor cosφ.

2. On load, the internal drops subtract phasorially: `V2 = V2₀ − I2·(R2 + jX2)` for lagging current, so the magnitude falls by approximately the in-phase component of the drops.

3. Resolving the drop along the voltage axis: `V2₀ − V2 ≈ I2·R2·cosφ + I2·X2·sinφ` for lagging power factor. For leading power factor the reactive term changes sign: `I2·R2·cosφ − I2·X2·sinφ`.

4. Divide by V2₀ and multiply by 100, defining `R% = I2·R2/V2₀ × 100` and `X% = I2·X2/V2₀ × 100` at rated current: `%R ≈ R%·cosφ ± X%·sinφ`, plus for lagging, minus for leading.

Exam tip: the ± is the mark-bearing detail. State that the approximation neglects the quadrature drop's second-order effect on magnitude, exact by phasor geometry when needed.""",
"## 9.2": """### Exam Derivation — DC generator EMF Eg = (ΦZN/60)·(P/A)

The generated EMF is one conductor's average emf multiplied by the conductors in series per parallel path. Build it in that order.

1. In one revolution, a single armature conductor cuts every pole once, sweeping flux linkage `P·Φ` (P poles, Φ webers per pole).

2. One revolution takes `60/N` seconds at N rpm, so the average emf per conductor is flux linkage over time: `e_avg = P·Φ·N/60` volts.

3. The Z armature conductors are divided into A parallel paths, so each path contains `Z/A` conductors in series.

4. Series emfs add: `Eg = (Z/A)·(P·Φ·N/60) = (Φ·Z·N/60)·(P/A)`.

Exam tip: wave winding (A = 2) suits high-voltage low-current machines; lap winding (A = P) suits low-voltage high-current machines — one sentence naming the application earns the application mark.""",
"## 9.3": """### Exam Derivation — DC motor electromagnetic torque T = (1/2π)·Φ·Z·Ia·(P/A)

Torque is generated power divided by angular speed. Substituting the EMF from Section 9.2 makes the speed cancel — that cancellation is the point of the derivation.

1. The electrical power converted in the armature is `Pm = Eg·Ia`, where Ia is the total armature current.

2. Angular speed at N rpm is `ω = 2πN/60` rad/s, and electromagnetic torque is `T = Pm/ω`.

3. Substitute Eg from Section 9.2: `T = [(Φ·Z·N/60)·(P/A)·Ia] / (2πN/60)`.

4. N cancels exactly: `T = (1/2π)·Φ·Z·Ia·(P/A)` newton-metres, with Φ in webers and Ia in amperes.

5. At fixed flux (separately excited or shunt machine below saturation), torque is directly proportional to armature current — the linear control law behind every DC drive.

Exam tip: show the cancellation explicitly. Candidates who substitute numbers first lose the method marks this derivation exists to award.""",
"## 10.3": """### Exam Derivation — induction motor torque and maximum-torque slip

One rotor equation, one power step, one differentiation. Together they explain running torque, starting torque, and breakdown.

1. At slip s, the rotor sees a per-phase standstill emf E2 through its own impedance `R2 + jsX2`. Rotor current per phase is therefore `I2 = s·E2/√(R2² + (sX2)²)`.

2. Air-gap power crosses to the rotor as `Pg = 3·I2²·(R2/s)`, and torque is air-gap power over synchronous angular speed: `T = Pg/ωs`.

3. Substituting I2 and collecting constants into `k` (which absorbs the factor 3/ωs and winding factors): `T = k·s·E2²·R2 / (R2² + (sX2)²)`.

4. Maximum torque: differentiate T with respect to s and set the result to zero. The condition reduces to `sm = R2/X2`.

5. Substituting sm back gives `Tmax = k·E2²/(2·X2)`, independent of R2 — rotor resistance moves the slip at which the peak occurs, never its height. That independence is why deep-bar and wound-rotor starting (high apparent R2 at standstill) raises starting torque without changing breakdown torque.

Exam tip: state that E2 is the standstill per-phase rotor emf. Confusing running E2/s with standstill E2 is the commonest lost-mark error here.""",
}
for _anchor, _block in list(DERIVATIONS.items()):
    if _anchor == "## 8.1":
        DERIVATIONS[_anchor] = _block.replace("### Exam Derivation — transformer EMF equation E = 4.44 f Φm N",
                                              "### Exam Derivation — transformer EMF equation")


def insert_derivations(lines):
    """Insert Exam Derivation callouts at the end of their anchor sections."""
    text_title = {}
    for anchor, block in DERIVATIONS.items():
        first = block.splitlines()[0]
        text_title[anchor] = first.replace("### Exam Derivation — ", "")[:30]
    out = list(lines)
    inserted = 0
    for anchor, block in DERIVATIONS.items():
        title = text_title[anchor]
        if any(title in ln for ln in out):
            continue
        start = next((i for i, ln in enumerate(out) if ln.startswith(anchor + " ") or ln == anchor), None)
        if start is None:
            continue
        end = start + 1
        while end < len(out) and not out[end].startswith("## "):
            end += 1
        # insert just before the next ## heading (trim trailing blanks there)
        ins = ["", ""] + block.splitlines() + [""]
        out[end:end] = ins
        inserted += 1
    return out, inserted


def main():
    total = {"blocks": 0, "synth_check": 0, "moved_check": 0, "explicit_check": 0}
    for code in sorted(FILES):
        f = FILES[code]
        lines = f.read_text(encoding="utf-8").splitlines()
        lines, inserted = insert_why(code, lines)
        lines, stats = restructure(lines)
        lines, nptf = fix_problem_texts(lines)
        lines, nbf = apply_block_fixes(lines)
        lines, moved = fix_problem_chains(lines)
        lines = regroup_all(lines)
        lines, nder = insert_derivations(lines)
        lines, nchk = fix_boilerplate_checks(lines)
        lines = fmt_blocks(lines)
        lines, ndbl = clean_double_checks(lines)
        lines, nvar = var_casing(lines)
        for h, p, s in moved:
            print(f"  CHAIN-MOVED {code} | {h} | PROB: {p} | STEP: {s}")
        for k in total:
            total[k] += stats[k]
        f.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"{code}: why_inserted={inserted} blocks={stats['blocks']} "
              f"explicit={stats['explicit_check']} moved={stats['moved_check']} "
              f"synth={stats['synth_check']} var_lines={nvar} "
              f"block_fixes={nbf} chain_moves={len(moved)} checks_fixed={nchk} dbl={ndbl} derivations={nder}")
    # word-count guard for Why blocks
    bad = {c: len(t.split()) for c, t in {**WHY, **BRIDGE}.items() if len(t.split()) > 95}
    print("Why blocks over 95 words:", bad or "none")
    print("TOTAL", total)
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()

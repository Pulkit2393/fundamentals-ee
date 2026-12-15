#!/usr/bin/env python3
"""102: dissolve Deep dives + sequential renumber for CH00, CH07-12, APP_A, APP_B.

Same mechanics as script 86 (Pass 1). Exports maps to /tmp/pass2_maps.json for the
AppC rebuild (script 104). AppC entry labels are protected during global remap.
"""
import pathlib, re, json

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
FILES = {"0": "CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md",
         "7": "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md",
         "8": "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md",
         "9": "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",
         "10": "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md",
         "11": "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md",
         "12": "CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md",
         "A": "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md",
         "B": "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md"}
TIER_C = {"0": 7, "7": 7, "8": 7, "9": 7, "10": 7, "11": 7, "12": 7, "A": 6}
sec_map, ex_map, prob_map, prob_order = {}, {}, {}, {}

CH00_CLINIC = """## Common errors clinic

- **Quadrant blindness.** `tan⁻¹(b/a)` lies by 180° whenever `a < 0`. Catch it: check signs of `a`, `b` against the Argand sketch before trusting any angle.
- **Degrees vs radians.** `e^(jωt)`, calculus and Taylor forms are radian-native. Catch it: state angular units beside every ω; if a derivative looks 57× too small, degrees leaked in.
- **Cramer beyond 2×2.** Determinant expansion explodes and hides rounding. Catch it: three or more unknowns means Gaussian elimination, then substitution check.
- **Template before circuit.** Quoting `x(∞) + (x0 − x∞)e^(−t/τ)` without writing KVL/KCL first. Catch it: equation first, shape second — always.
- **Prefix slips.** `m` (milli) vs `M` (mega), `µ` dropped. Catch it: every substituted number carries its prefix into the arithmetic explicitly."""

for chap, fname in FILES.items():
    lines = (D / fname).read_text().splitlines()
    # --- clinic promotion -------------------------------------------------------
    clinic_idx = [i for i, l in enumerate(lines) if l.startswith("### ") and "Common errors clinic" in l]
    if clinic_idx:
        s = clinic_idx[0]
        e = next(i for i in range(s + 1, len(lines)) if lines[i].startswith("### ") or lines[i].startswith("## "))
        cblock = ["## Common errors clinic"] + lines[s + 1:e]
        del lines[s:e]
        si = next(i for i, l in enumerate(lines) if l.startswith("## ") and ("Chapter summary" in l or "Appendix summary" in l))
        lines[si:si] = cblock + [""]
    elif chap == "0":
        si = next(i for i, l in enumerate(lines) if l.startswith("## ") and "Chapter summary" in l)
        lines[si:si] = CH00_CLINIC.splitlines() + [""]
    # --- remove Deep dives headings ----------------------------------------------
    lines = [l for l in lines if not re.match(r"^## \S+ Deep dives", l)]
    # --- renumber ## / ### ---------------------------------------------------------
    cur2 = None; n2 = None; child = {}
    for i, l in enumerate(lines):
        m = re.match(r"^## (?:(\S+)\.(\d+)\s+)?(.*)$", l)
        if m and not l.startswith("###"):
            if n2 is None:
                n2 = int(m.group(2)) if m.group(2) else 0
            else:
                n2 += 1
            cur2 = n2
            if m.group(1) and m.group(2):
                sec_map[f"{chap}:{m.group(1)}.{m.group(2)}"] = f"{chap}.{n2}"
            lines[i] = f"## {chap}.{n2} {m.group(3)}"
            continue
        m3 = re.match(r"^### (?:(\S+)\.(\d+)\.(\d+)\s+)?(.*)$", l)
        if m3 and cur2 is not None and m3.group(1):
            child[cur2] = child.get(cur2, 0) + 1
            new = f"{chap}.{cur2}.{child[cur2]}"
            sec_map[f"{chap}:{m3.group(1)}.{m3.group(2)}.{m3.group(3)}"] = new
            lines[i] = f"### {new} {m3.group(4)}"
    # --- renumber examples ------------------------------------------------------------
    for i, l in enumerate(lines):
        m = re.match(r"^(\*\*Worked Example )(\S+)\.(\d+)( —.*)$", l)
        if m and m.group(2) == chap:
            key = f"{chap}:{m.group(2)}.{m.group(3)}"
            if key not in ex_map:
                nxt = 1 + sum(1 for k in ex_map if k.startswith(chap + ":"))
                ex_map[key] = f"{chap}.{nxt}"
            lines[i] = f"{m.group(1)}{ex_map[key]}{m.group(4)}"
    # --- renumber problems + tiers ------------------------------------------------------
    if chap in TIER_C:
        plabel = "PA" if chap == "A" else f"P{chap}"
        pidx = [i for i, l in enumerate(lines) if re.match(rf"^- \*\*{plabel}\.\d+\*\*", l)]
        total = len(pidx); csize = TIER_C[chap]; b_end = total - csize
        prob_order[chap] = []
        for rank, i in enumerate(pidx, 1):
            m = re.match(rf"^(- \*\*{plabel}\.)(\d+)(\*\*.*)$", lines[i])
            old = f"{m.group(2)}"
            prob_order[chap].append(old)
            prob_map[f"{chap}:{old}"] = f"{rank}"
            tier = "A" if rank <= 6 else ("C" if rank > b_end else "B")
            tail = re.sub(r"\[(A|B|C)\](\s*)$", rf"[{tier}]\2", m.group(3))
            lines[i] = f"{m.group(1)}{rank}{tail}"
        headers = {pidx[0]: "### Tier A — Foundation and physical intuition `[A]`",
                   pidx[6]: "### Tier B — Standard university mastery `[B]`",
                   pidx[b_end]: "### Tier C — MIT-grade depth, derivations and design `[C]`"}
        out = []
        for i, l in enumerate(lines):
            if i in headers:
                out.append(headers[i]); out.append("")
            out.append(l)
        lines = out
        print(f"{chap}: {total} problems renumbered")
    (D / fname).write_text("\n".join(lines) + "\n")

json.dump({"sec": sec_map, "ex": ex_map, "prob": prob_map, "prob_order": prob_order},
          open("/tmp/pass2_maps.json", "w"), indent=1)

# --- global remap ----------------------------------------------------------------------------
def remap_section(m):
    full = m.group(1); a = full.split(".")[0]
    return "Section " + sec_map.get(f"{a}:{full}", full)
def remap_example(m):
    full = m.group(1); a = full.split(".")[0]
    return "Worked Example " + ex_map.get(f"{a}:{full}", full)
def remap_problem(m):
    chap, num = m.group(1), m.group(2)
    key = f"{chap}:{num}"
    lab = "PA" if chap == "A" else f"P{chap}"
    return f"{lab}." + prob_map.get(key, num)
SEC_RE = re.compile(r"Section ([0-9A-Z]+\.\d+(?:\.\d+)?)\b")
EX_RE = re.compile(r"Worked Example ([0-9A-Z]+\.\d+)\b")
PR_RE = re.compile(r"\bP(A|[0-9])\.(\d+)\b|\bP(10|11|12)\.(\d+)\b")
def pr_sub(m):
    if m.group(1):
        return remap_problem(m)
    return f"P{m.group(3)}." + prob_map.get(f"{m.group(3)}:{m.group(4)}", m.group(4))
DEF_RE = re.compile(r"^(- \*\*P\w+\.\d+\*\*:?)(.*)$")
for f in sorted(D.glob("*.md")):
    out_lines = []
    for line in f.read_text().splitlines():
        if line.startswith("#") or line.startswith("**Worked Example"):
            out_lines.append(line); continue
        m = DEF_RE.match(line)
        head, rest = (m.group(1), m.group(2)) if m else ("", line)
        rest = SEC_RE.sub(remap_section, rest)
        rest = EX_RE.sub(remap_example, rest)
        rest = PR_RE.sub(pr_sub, rest)
        out_lines.append(head + rest)
    t2 = "\n".join(out_lines) + "\n"
    if t2 != f.read_text():
        f.write_text(t2); print("remapped", f.name)
print("102 DONE")

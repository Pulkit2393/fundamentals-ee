#!/usr/bin/env python3
"""86: dissolve Deep dives in CH01-CH06, sequential renumbering, xref remap everywhere.

- Clinic subsection promoted to its own ## immediately before Summary.
- Deep dives ## heading removed; children[b ]stay in flow under preceding ##.
- ##, ###, Worked Example, Problem numbers made strictly sequential per chapter.
- All Section/Worked Example/Problem references (chapters 1-6 targets) remapped
  in every draft and in APP_C; AppC entries for cut problems deleted.
- Tier A/B/C headers inserted in problem sets (A first 6, C last 6-7).
"""
import pathlib, re

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
CHFILES = {1: "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md",
           2: "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md",
           3: "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md",
           4: "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md",
           5: "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md",
           6: "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"}
APPC = "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"
CUTS = {1: {"1.8", "1.9"}, 5: {"5.2", "5.9"}, 6: {"6.4", "6.10"}}
TIER_C = {1: 6, 2: 7, 3: 7, 4: 6, 5: 7, 6: 7}   # Tier C size; A = first 6

sec_map, ex_map, prob_map = {}, {}, {}          # (chap, old) -> new

def extract_block(lines, start_pred, end_pred):
    s = next(i for i, l in enumerate(lines) if start_pred(l))
    e = next(i for i in range(s + 1, len(lines)) if end_pred(lines[i]))
    return s, e, lines[s:e]

for chap, fname in CHFILES.items():
    lines = (D / fname).read_text().splitlines()
    # --- promote clinic to ## before summary -----------------------------------
    cs, ce, cblock = extract_block(lines,
        lambda l: l.startswith("### ") and "Common errors clinic" in l,
        lambda l: l.startswith("### ") or l.startswith("## "))
    del lines[cs:ce]
    cblock = ["## Common errors clinic"] + cblock[1:]
    si = next(i for i, l in enumerate(lines) if l.startswith("## ") and "Chapter summary" in l)
    lines[si:si] = cblock + [""]
    # --- remove Deep dives heading ----------------------------------------------
    lines = [l for l in lines if not re.match(r"^## \d+\.\d+ Deep dives", l)]
    # --- renumber ## then ### ------------------------------------------------------
    text = "\n".join(lines)
    text = text.replace(" (Numbered out of sequence here in the draft; the chapter renumbering pass settles it.)", "")
    lines = text.splitlines()
    cur2 = None; n2 = None; child = {}
    for i, l in enumerate(lines):
        m = re.match(r"^## (?:(\d+)\.(\d+)\s+)?(.*)$", l)
        if m and not l.startswith("###"):
            if n2 is None:
                n2 = int(m.group(2)) if m.group(2) else 0
            else:
                n2 += 1
            cur2 = n2
            if m.group(1) and m.group(2):
                sec_map[(chap, f"{m.group(1)}.{m.group(2)}")] = f"{chap}.{n2}"
            lines[i] = f"## {chap}.{n2} {m.group(3)}"
            continue
        m3 = re.match(r"^### (?:(\d+)\.(\d+)\.(\d+)\s+)?(.*)$", l)
        if m3 and cur2 is not None and m3.group(1):
            child[cur2] = child.get(cur2, 0) + 1
            new = f"{chap}.{cur2}.{child[cur2]}"
            sec_map[(chap, f"{m3.group(1)}.{m3.group(2)}.{m3.group(3)}")] = new
            lines[i] = f"### {new} {m3.group(4)}"
    # --- renumber worked examples ---------------------------------------------------
    for i, l in enumerate(lines):
        m = re.match(r"^(\*\*Worked Example )(\d+)\.(\d+)( —.*)$", l)
        if m and int(m.group(2)) == chap:
            key = (chap, f"{m.group(2)}.{m.group(3)}")
            if key not in ex_map:
                nxt = 1 + sum(1 for (c, _) in ex_map if c == chap)
                ex_map[key] = f"{chap}.{nxt}"
            lines[i] = f"{m.group(1)}{ex_map[key]}{m.group(4)}"
    # --- renumber problems + tier headers --------------------------------------------
    pidx = [i for i, l in enumerate(lines) if re.match(rf"^- \*\*P{chap}\.\d+\*\*", l)]
    total = len(pidx); csize = TIER_C[chap]; b_end = total - csize  # A=6, B=next, C=last csize
    headers = {pidx[0]: "### Tier A — Foundation and physical intuition `[A]`",
               pidx[6]: "### Tier B — Standard university and exam mastery `[B]`",
               pidx[b_end]: "### Tier C — MIT-grade depth, derivations and design `[C]`"}
    for rank, i in enumerate(pidx, 1):
        m = re.match(rf"^(- \*\*P{chap}\.)(\d+)(\*\*.*)$", lines[i])
        old = f"{chap}.{m.group(2)}"
        prob_map[(chap, old)] = f"{chap}.{rank}"
        tier = "A" if rank <= 6 else ("C" if rank > b_end else "B")
        tail = re.sub(r"\[(A|B|C)\](\s*)$", rf"[{tier}]\2", m.group(3))
        lines[i] = f"{m.group(1)}{rank}{tail}"
    out = []
    for i, l in enumerate(lines):
        if i in headers:
            out.append(headers[i]); out.append("")
        out.append(l)
    (D / fname).write_text("\n".join(out) + "\n")
    print(f"CH0{chap}: renumbered, {total} problems")

# --- delete AppC entries for cut problems ------------------------------------------
p = D / APPC; t = p.read_text()
for chap, olds in CUTS.items():
    for old in olds:
        pat = re.compile(rf"^- \*\*P{old}\*\*:.*\n", re.M)
        assert len(pat.findall(t)) == 1, old
        t = pat.sub("", t)
p.write_text(t)

# --- global xref remap --------------------------------------------------------------
def remap_section(m):
    full = m.group(1); a, b = full.split(".")[:2]
    return "Section " + sec_map.get((int(a), full), full)

def remap_example(m):
    full = m.group(1); a = full.split(".")[0]
    return "Worked Example " + ex_map.get((int(a), full), full)

def remap_problem(m):
    key = (int(m.group(1)), f"{m.group(1)}.{m.group(2)}")
    return "P" + prob_map.get(key, f"{m.group(1)}.{m.group(2)}")

SEC_RE = re.compile(r"Section (\d+\.\d+(?:\.\d+)?)\b")
EX_RE = re.compile(r"Worked Example (\d+\.\d+)\b")
PR_RE = re.compile(r"\bP([1-6])\.(\d+)\b")
DEF_RE = re.compile(r"^(- \*\*P\d+\.\d+\*\*:?)(.*)$")
for f in sorted(D.glob("*.md")):
    out_lines = []
    for line in f.read_text().splitlines():
        if line.startswith("#"):
            out_lines.append(line); continue
        if line.startswith("**Worked Example"):
            out_lines.append(line); continue
        m = DEF_RE.match(line)
        head, rest = (m.group(1), m.group(2)) if m else ("", line)
        rest = SEC_RE.sub(remap_section, rest)
        rest = EX_RE.sub(remap_example, rest)
        rest = PR_RE.sub(remap_problem, rest)
        out_lines.append(head + rest)
    t2 = "\n".join(out_lines) + "\n"
    if t2 != f.read_text():
        f.write_text(t2); print("remapped", f.name)
print("86 DONE")

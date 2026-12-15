#!/usr/bin/env python3
"""92: restore multi-line AppC follow-lines (from HEAD) into current Ch1-6 entries."""
import pathlib, re, subprocess

D = pathlib.Path("05_MANUSCRIPT_DRAFTS")
FILES = {1: "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md", 2: "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md",
         3: "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md", 4: "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md",
         5: "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md", 6: "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"}
OLDORDER = {1: [i for i in range(1, 22) if i not in (8, 9)],
            2: list(range(1, 23)), 3: list(range(1, 22)), 4: list(range(1, 22)),
            5: [1,3,4,5,6,7,8,10,11,12,13,14,15,16,17,18,19,20,"BODE","RLC",21],
            6: [1,2,3,5,6,7,8,9,11,12,13,14,15,16,17,18,19,20,"PU","FORT",21]}

def norm(s):
    s = re.sub(r"\[(Advanced Extension|BEE scope[^\]]*)\]", "", s)
    s = s.replace("`", "").replace("*", "")
    return re.sub(r"\s+", " ", s.strip().lower())

def head_map(chap, fname):
    old = subprocess.run(["git", "show", f"HEAD:05_MANUSCRIPT_DRAFTS/{fname}"],
                         capture_output=True, text=True).stdout
    new = (D / fname).read_text()
    def collect(txt, pat):
        out = {}
        for m in re.finditer(pat, txt, re.M):
            out[norm(m.group(2))] = m.group(1)
        return out
    sec_old = collect(old, r"^#{2,3} (\d+\.\d+(?:\.\d+)?) (.+)$")
    sec_new = collect(new, r"^#{2,3} (\d+\.\d+(?:\.\d+)?) (.+)$")
    ex_old = collect(old, r"^\*\*Worked Example (\d+\.\d+) — (.+?)\.\*\*")
    ex_new = collect(new, r"^\*\*Worked Example (\d+\.\d+) — (.+?)\.\*\*")
    sec_map = {o: sec_new[t] for t, o in sec_old.items() if t in sec_new}
    ex_map = {o: ex_new[t] for t, o in ex_old.items() if t in ex_new}
    return sec_map, ex_map, old

SECM, EXM, HEADS = {}, {}, {}
for chap, fname in FILES.items():
    sm, em, old = head_map(chap, fname)
    SECM[chap] = sm; EXM[chap] = em; HEADS[chap] = old
    print(f"CH0{chap}: sec matched {len(sm)}, ex matched {len(em)}")

def remap_line(line, chap):
    def rs(m):
        f = m.group(1)
        return "Section " + SECM.get(int(f.split('.')[0]), {}).get(f, f)
    def rex(m):
        f = m.group(1)
        return "Worked Example " + EXM.get(int(f.split('.')[0]), {}).get(f, f)
    def rexshort(m):
        f = f"{chap}.{m.group(1)}"
        return "Example " + EXM.get(chap, {}).get(f, f)
    line = re.sub(r"Section (\d+\.\d+(?:\.\d+)?)\b", rs, line)
    line = re.sub(r"Worked Example (\d+\.\d+)\b", rex, line)
    line = re.sub(r"(?<!Worked )Example (\d+)\.(\d+)\b", lambda m: "Example " + EXM.get(chap, {}).get(f"{chap}.{m.group(2)}", f"{chap}.{m.group(2)}"), line)
    return line

# HEAD AppC follow lines per (chap, oldnum)
head_appc = subprocess.run(["git", "show", "HEAD:05_MANUSCRIPT_DRAFTS/APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"],
                           capture_output=True, text=True).stdout
FOLLOWS = {}
for m in re.finditer(r"(?m)^- \*\*P([1-6])\.(\d+)\*\*:?.*\n((?:(?!\*\*P\d+\.\d+\*\*|^- \*\*P).*\n)*?)(?=^- \*\*P|^### |\Z)", head_appc):
    chap = int(m.group(1)); old = int(m.group(2))
    follows = [l for l in m.group(3).splitlines() if l.strip()]
    if follows:
        FOLLOWS[(chap, old)] = follows
print("HEAD entries with follows:", len(FOLLOWS))

P = D / "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md"
t = P.read_text()
s0 = t.index("### Chapter 1 problems"); e0 = t.index("### Chapter 7 problems")
seg = t[s0:e0]
out = []
restored = 0
for line in seg.splitlines():
    out.append(line)
    m = re.match(r"^- \*\*P([1-6])\.(\d+)\*\*:", line)
    if m:
        chap, new = int(m.group(1)), int(m.group(2))
        old = OLDORDER[chap][new - 1]
        if isinstance(old, int) and (chap, old) in FOLLOWS:
            for fl in FOLLOWS[(chap, old)]:
                out.append(remap_line(fl, chap))
            restored += 1
t = t[:s0] + "\n".join(out) + "\n" + t[e0:]
# fix error-pattern clinic refs (dangling from dissolution)
for a, b in [("(Section 6.7.4)", "(Section 6.9)"), ("(Section 3.6.5)", "(Section 3.6)")]:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
P.write_text(t)
print("restored follows for", restored, "entries")

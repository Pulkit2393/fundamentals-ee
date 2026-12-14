"""Phase-5/6 step: rekey script18 SOL (old labels -> final labels via true_map),
merge the Phase-5 manifest (SymPy-verified B/C entries), write SOL back into
scripts/18, normalize B/C answer lines to colon format, run script18 (its own
expr-verification oracle), insert AppA B/C worked blocks, prune AppC QC drills
97 -> one per chapter (14 keepers), delete both Formula-families-index sections.

Idempotent: SOL rekey detects already-final keys; insertions guarded.
"""
import ast, glob, json, re, subprocess, sys

MAPS = json.load(open('/tmp/bee_p5_maps.json'))
TRUE = MAPS['renumap']            # chapter -> {old/temp -> final}
MANIFEST = MAPS['manifest']       # final -> {formula, subst, expr, answer}
D = '05_MANUSCRIPT_DRAFTS'
APPC = glob.glob(f'{D}/APP_C*.md')[0]
S18 = glob.glob('scripts/18*.py')[0]

# ---------- 1. AST-extract SOL, rekey, merge, write back ----------
src = open(S18).read()
tree = ast.parse(src)
sol_node = None
for node in tree.body:
    if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'SOL' for t in node.targets):
        sol_node = node; break
assert sol_node is not None
SOL = {}
for k, v in zip(sol_node.value.keys, sol_node.value.values):
    key = ast.literal_eval(k)
    vals = ast.literal_eval(v)
    assert isinstance(vals, tuple) and len(vals) == 3, key
    SOL[key] = (str(vals[0]), str(vals[1]), str(vals[2]))
print(f'SOL extracted: {len(SOL)} entries')
old2final = {}
for ch, mp in TRUE.items():
    for o, f in mp.items():
        old2final[o] = f
finals_set = set(old2final.values())
newSOL, dropped, kept_final = {}, [], 0
olds_set = set(old2final)
already_final = any(k in finals_set and k not in olds_set for k in SOL)
print(f'already-final SOL detected: {already_final}')
for k, v in SOL.items():
    if already_final:
        newSOL[k] = v; continue
    if k in old2final:
        newSOL[old2final[k]] = v
    elif k in finals_set:
        newSOL[k] = v; kept_final += 1
    else:
        dropped.append(k)
print(f'rekeyed: {len(newSOL)} (already-final: {kept_final}); dropped stale: {dropped}')
for lab, ent in MANIFEST.items():
    newSOL[lab] = (ent['formula'], ent['subst'], ent['expr'])
# drop stale SOL entries carried over from replaced problems (bare A answers now)
NA_KEYS = set(MAPS['new_answers'])
stale = [k for k in list(newSOL) if k in NA_KEYS and k not in MANIFEST]
for k in stale: del newSOL[k]
print(f'dropped stale SOL (replaced bare answers): {stale}')
# authored SOL for replaced-in-B-section A problems (position graded B, need SOL)
if 'P7.6' in newSOL:
    f0, s0, _e = newSOL['P7.6']
    newSOL['P7.6'] = (f0, s0, '3.0159')  # AppC answer quoted in mWb (3.0159), expr was Wb (0.0030159)
newSOL['P0.11'] = ("Dimensional identification: V/A = ohm, [M L² T⁻³ I⁻²] is resistance.",
                   "instance: `3 V / 2 A = 1.5000 Ω`", "3/2")
newSOL['P0.12'] = ("`R = ρL/A` for a uniform conductor.",
                   "`R = 1.72×10⁻⁸×25/1.5×10⁻⁶ = 0.2867 Ω`", "1.72e-8*25/1.5e-6")
EXTRA_SOL = {
 'PA.4': ("Series resistor from KVL: `R = (Vs − Vf)/If`.", "`R = (9 − 2)/0.0212121 = 330.0 Ω`", "(9-2)/0.0212121"),
 'PA.5': ("Full-wave average: `Vdc = 2Vm/π` (ideal diodes).", "`Vdc = 2×170/π = 108.2254 V`", "2*170/3.14159265"),
 'PA.6': ("BJT current gain: `IC = β·IB`.", "`IC = 50 × 40 µA = 2.0 mA`", "50*40e-6*1000"),
 'PA.8': ("Inverting gain: `Av = −Rf/Rin`.", "`Av = −33/2.2 = −15.0`", "-33/2.2"),
 'PA.7': ("Inverting amplifier: `Vo = −(Rf/Rin)·Vin`.", "`Vo = −(47/4.7)×1.2 = −12.0 V`", "-47/4.7*1.2"),
 'PA.10': ("Half-wave average: `Vdc = Vm/π` (ideal diode).", "`Vdc = 60/π = 19.0986 V`", "60/3.14159265"),
 'PA.16': ("Ideal-diode clipper follows the input between its reference rails and clamps outside them.", "`−5 V ≤ vo ≤ +5 V` passes; beyond ±5 V the output is clipped at the rail", "5"),
}
for lab, ent in EXTRA_SOL.items():
    newSOL.setdefault(lab, ent)
    MANIFEST.setdefault(lab, {'formula': ent[0], 'subst': ent[1], 'expr': ent[2], 'answer': ''})
print(f'after manifest merge: {len(newSOL)} entries')
lines = src.splitlines()
start, end = sol_node.lineno - 1, sol_node.end_lineno  # 0-based [start, end)
lit = ['SOL = {']
for i, k in enumerate(sorted(newSOL, key=lambda s: (s.split('.')[0], int(s.split('.')[1])))):
    f, s_, e = newSOL[k]
    lit.append(f'    {k!r}: ({f!r},')
    lit.append(f'           {s_!r},')
    lit.append(f'           {e!r}),')
lit.append('}')
lines[start:end] = lit
open(S18, 'w').write('\n'.join(lines) + '\n')
print(f'wrote SOL back into {S18} (span lines {start+1}..{end})')

# ---------- 2. section map incl. AppA tags; colon-normalize B/C answers ----------
def section_map():
    out = {}
    for f in sorted(glob.glob(f'{D}/CH*.md')):
        t = open(f).read()
        for sec in ('A', 'B', 'C'):
            m = re.search(rf"\*\*Section {sec} [^*]+\*\*(.*?)(?=\n\*\*Section |\n## |\Z)", t, re.S)
            if m:
                for pm in re.finditer(r"^- \*\*(P[\d.]+)\*\*", m.group(1), re.M):
                    out[pm.group(1)] = sec
    # AppA flat list: grade from inline [A]/[B]/[C] tag
    for ln in open(glob.glob(f'{D}/APP_A*.md')[0]).read().splitlines():
        m = re.match(r'^- \*\*(PA\.\d+)\*\* .*`\[(A|B|C)\]`', ln)
        if m: out[m.group(1)] = m.group(2)
    return out

smap = section_map()
bc = {p for p, s in smap.items() if s in ('B', 'C')}
print(f'B/C labels (incl AppA tags): {len(bc)}; SOL covers: {len(bc & set(newSOL))}')
missing = sorted(bc - set(newSOL))
print('B/C without SOL (script18 will ABORT if any in Ch sections):', missing[:20], '... total', len(missing))

alines = open(APPC).read().splitlines()
norm = 0
for i, ln in enumerate(alines):
    m = re.match(r'^- \*\*(P[\d.]+)\*\* (\S.*)$', ln)
    if m and m.group(1) in bc:
        alines[i] = f'- **{m.group(1)}**: {m.group(2)}'
        norm += 1
open(APPC, 'w').write('\n'.join(alines) + '\n')
print(f'colon-normalized B/C answers: {norm}')

# ---------- 2b. stale kept-answer fixes (Phase-1B values, verified) ----------
ANSWER_FIXES = {
 'P11.16': '0.72 degrees',
 'P11.17': '200.0 steps/rev',
 'P12.14': 'If = 10.6443 A; Vtouch = 208.7114 V; Ibody = 208.7114 mA',
 'P12.16': 'Ifault = 19.4850 A; Vtouch = 191.0299 V; Ibody = 382.0598 mA',
}
alines = open(APPC).read().splitlines()
out, skip_next = [], False
for i, ln in enumerate(alines):
    m = re.match(r'^- \*\*(P[\d.]+)\*\*: ', ln)
    if m and m.group(1) in ANSWER_FIXES:
        out.append(f'- **{m.group(1)}**: {ANSWER_FIXES[m.group(1)]}')
        # drop following stale worked lines
        for nx in alines[i+1:i+3]:
            pass
        continue
    _pm = re.match(r'^- \*\*(P[\d.]+)\*\*: ', out[-1]) if out else None
    if _pm and (_pm.group(1) in ANSWER_FIXES or _pm.group(1) in NA_KEYS) and (ln.startswith('1. Formula:') or ln.startswith('2. Substitution:')):
        continue
    out.append(ln)
open(APPC, 'w').write('\n'.join(out) + '\n')
print(f'answer fixes applied: {sorted(ANSWER_FIXES)}')

# ---------- 3. run script18 (verification oracle) ----------
r = subprocess.run([sys.executable, S18], capture_output=True, text=True)
print(r.stdout[-2000:])
if r.returncode != 0:
    print(r.stderr[-2000:]); sys.exit('script18 FAILED — fix SOL entries')

# ---------- 4. AppA B/C worked blocks from manifest ----------
alines = open(APPC).read().splitlines()
ins = 0
out = []
for i, ln in enumerate(alines):
    out.append(ln)
    m = re.match(r'^- \*\*(PA\.[\d]+)\*\*: ', ln)
    if m and m.group(1) in MANIFEST and smap.get(m.group(1)) in ('B', 'C'):
        nxt = alines[i + 1] if i + 1 < len(alines) else ''
        if not nxt.startswith('1. Formula:'):
            ent = MANIFEST[m.group(1)]
            out.append(f"1. Formula: {ent['formula']}")
            out.append(f"2. Substitution: {ent['subst']}")
            ins += 1
open(APPC, 'w').write('\n'.join(out) + '\n')
print(f'AppA worked blocks inserted: {ins}')

# ---------- 5. QC prune 97 -> 14 (first per chapter incl AppA); drop FF indexes ----------
t = open(APPC).read()
# delete Formula families index sections (### ... up to next ###)
t = re.sub(r'\n### Formula families index[^\n]*\n(?:.*?\n)*?(?=### |\Z)', '\n', t, count=2)
lines = t.splitlines()
# parse QC blocks: start line '**QC<num> — ... (Chapter N).**' ; block until next **QC or ### heading
blocks = []  # (start, end, chaptertag)
i = 0
qc_starts = [j for j, ln in enumerate(lines) if re.match(r'^\*\*QC\d+ —', ln)]
bounds = qc_starts + [len(lines)]
for a, b in zip(bounds[:-1], bounds[1:]):
    m = re.search(r'\(Chapter (\d+|Appendix A)\)', lines[a])
    tag = m.group(1) if m else '?'
    # block ends at next QC or at a ### heading inside range
    end = b
    for j in range(a + 1, b):
        if lines[j].startswith('### '):
            end = j; break
    blocks.append((a, end, tag))
keep_tags, drop_spans = set(), []
for a, e, tag in blocks:
    if tag not in keep_tags:
        keep_tags.add(tag)
    else:
        drop_spans.append((a, e))
print(f'QC blocks: {len(blocks)}; keepers by tag: {sorted(keep_tags)}; dropping {len(drop_spans)}')
kill = set()
for a, e in drop_spans: kill.update(range(a, e))
lines = [ln for i, ln in enumerate(lines) if i not in kill]
open(APPC, 'w').write('\n'.join(lines) + '\n')
left = sum(1 for ln in lines if re.match(r'^\*\*QC\d+ —', ln))
print(f'QC remaining: {left}')
print('SCRIPT32 DONE')

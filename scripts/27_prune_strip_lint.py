"""Phase-4: (1) strip exam-cram prose, (2) rename Exam Derivation -> Core Derivation,
(3) prune deep dives with 4650-word floor guard, (4) CH11 sin-delta collapse.

Prune is dry-run by default (prints plan); pass --apply to write.
State file scripts/27_state.json makes pruning idempotent per chapter.
"""
import glob, json, re, sys

D = '05_MANUSCRIPT_DRAFTS'
def ch(n): return glob.glob(f'{D}/CH{n:02d}*.md')[0]
def app(x): return glob.glob(f'{D}/APP_{x}*.md')[0]
def load(p): return open(p).read()
def save(p, t): open(p, 'w').write(t)

applied = []
def rep(path, old, new, label, tolerant=False):
    t = load(path)
    if new in t:
        print(f'  skip (done): {label}'); return
    if tolerant and old not in t:
        print(f'  skip (absent, pruned): {label}'); return
    assert t.count(old) == 1, f'{label}: anchor count {t.count(old)}'
    save(path, t.replace(old, new))
    applied.append(label); print(f'  applied: {label}')

APPLY = '--apply' in sys.argv
STATE_PATH = 'scripts/27_state.json'
state = {}
if APPLY:
    try: state = json.load(open(STATE_PATH))
    except Exception: state = {}

# ---------------- 1. exam-cram strip (sentence-level neutral rewrites) ----------------
CRAM = [
 (0, "Markers reward labelled axes; untrained readers misread unlabelled curves.",
     "Labelled axes prevent misreading: unlabelled curves invite wrong values."),
 (1, "Examiners test that sentence relentlessly.",
     "That sentence is the sizing rule; it is never optional."),
 (1, "Examiners accept any form. Verification uses a second form.",
     "Any correct form gives the same value. Verification uses a second form."),
 (2, "Examiners exploit confusion between them.",
     "Confusing the two is the standard error here."),
 (3, "Examiners test continuity relentlessly. It is the cheapest marks in the chapter.",
     "Continuity survives every switching event; violating it is the most common error in this chapter."),
 (3, "Ideal zero-resistance connection is the singular limit examiners love.",
     "Ideal zero-resistance connection is the singular limit of the model."),
 (3, "Examiners exploit duality by asking the mirror question.",
     "Duality pays: every capacitive result mirrors an inductive one."),
 (3, "which is why examiners set them at both scales.",
     "which is why the same equations appear at both scales."),
 (4, "is what examinations test.",
     "is the engineering content that matters."),
 (5, "Examiners reward slope reasoning.",
     "Slope reasoning comes first; points second."),
 (5, "BEE examinations test both forms; write the dual explicitly to avoid mix-ups.",
     "BEE scope includes both forms; write the dual explicitly to avoid mix-ups."),
 (6, "examinations test the distinction.",
     "the distinction is worth stating explicitly."),
 (7, "Examinations ask: why laminated, why gapped, why ferrite at RF?\nAnswers: eddy suppression,",
     "The design questions are why laminated, why gapped, why ferrite at RF.\nAnswers: eddy suppression,"),
 (8, "Examiners test exactly that distinction.",
     "That distinction is exact and worth stating."),
 (8, "nameplate literacy examiners test directly.",
     "nameplate literacy in one line."),
 (8, "Exam tip: generate the 4.44 from 2π/√2 in the answer; never quote it as a memorised constant.",
     "Derive the 4.44 from 2π/√2 in the answer; never quote it as a memorised constant."),
 (8, "Exam tip: the ± is the mark-bearing detail. State that the approximation neglects the quadrature drop's second-order effect on magnitude, exact by phasor geometry when needed.",
     "The ± sign carries the physics. State that the approximation neglects the quadrature drop's second-order effect on magnitude, exact by phasor geometry when needed."),
 (8, "Examiners award method marks for each named step, so label them.",
     "Label each named step; the derivation is short enough to show every move."),
 (9, "Well-designed BEE answers list: distortion, weakening, sparking, remedies. Four nouns, full marks.",
     "A complete answer lists four items: distortion, weakening, sparking, remedies."),
 (9, "**Engineering check:** Examiners accept the Eb-ratio method with flux constancy stated. ✓",
     "**Engineering check:** The Eb-ratio method, with flux constancy stated, is the valid shortcut. ✓"),
 (9, "Exam tip: wave winding (A = 2) suits high-voltage low-current machines; lap winding (A = P) suits low-voltage high-current machines — one sentence naming the application earns the",
     "Wave winding (A = 2) suits high-voltage low-current machines; lap winding (A = P) suits low-voltage high-current machines — naming the application completes the"),
 (9, "Exam tip: show the cancellation explicitly. Candidates who substitute numbers first lose the method marks this derivation exists to award.",
     "Show the cancellation explicitly: substituting numbers first hides the ΦZN/60 structure that proves the law."),
 (9, "name the compounding. Examinations ask precisely this.",
     "name the compounding."),
 (9, "Examiners set voltage-balance questions as one-line substitutions with the trap being Eb sign convention between motor and generator.",
     "Voltage-balance questions collapse to one-line substitutions; the trap is the Eb sign convention between motor and generator."),
 (10, "Examinations ask: why does rotor resistance appear high at starting? Answer: frequency, therefore skin effect.",
     "Why does rotor resistance appear high at starting? Frequency, therefore skin effect."),
 (10, "One sentence carries full marks.",
     "That one sentence is the complete answer."),
 (10, "Exam tip: state that E2 is the standstill per-phase rotor emf.",
     "State that E2 is the standstill per-phase rotor emf."),
 (10, "Reports presenting both routes earn method marks even under rounding drift.",
     "Reports presenting both routes remain correct even under rounding drift."),
 (11, "Examiners reward candidates who name the correct stability variable for the machine family.",
     "Naming the correct stability variable for the machine family is the point."),
 (11, "Examiners reward answers that state both effects in one breath: angle for the mechanical balance, excitation for the reactive balance, and the curve family that couples them.",
     "State both effects together: angle for the mechanical balance, excitation for the reactive balance, and the curve family that couples them."),
 (11, "**Engineering check:** Examiners ask for P at a δ and the pull-out value. Two substitutions; method marks secured. ✓",
     "**Engineering check:** P at a given δ and the pull-out value are two substitutions of the sine law. ✓"),
 (11, "The contrast is a favourite viva trap.",
     "The contrast is worth stating explicitly."),
 (11, "Examinations test the division `360/(steps × microsteps)`. One line, then the caveat sentence.",
     "The division `360/(steps × microsteps)` is one line; the caveat sentence follows it."),
 (12, "Examiners reward signed errors with units. Unsigned magnitudes lose the lesson.",
     "Signed errors with units carry the lesson; unsigned magnitudes lose it."),
 (12, "Examiners reward the three-line format: quantity build-up, rate application, contingency statement.",
     "The three-line format (quantity build-up, rate application, contingency statement) keeps the estimate auditable."),
 (12, "Examiners set UF/MF counting questions with exactly this chain. Show each substitution; rounding direction (always up) earns the final mark.",
     "UF/MF counting uses exactly this chain. Show each substitution; rounding direction is always up."),
]
for n, old, new in CRAM:
    rep(ch(n), old, new, f'cram CH{n:02d} #{len(applied)} {old[:40]}', tolerant=True)
rep(app('A'), "Examinations test both sentences separately.",
    "Both sentences matter separately in design.", 'cram AppA', tolerant=True)
rep(app('B'), "Examiners reward method narration: how you would measure an unknown quantity.",
    "Method narration — how you would measure an unknown quantity — is part of the report.", 'cram AppB 1', tolerant=True)
rep(app('B'), "Examiners reward the distinction explicitly.",
    "State the distinction explicitly in every report.", 'cram AppB 2', tolerant=True)

# ---------------- 2. Exam Derivation -> Core Derivation ----------------
renames = [
 (8, "### Exam Derivation — transformer EMF equation", "### Core Derivation — transformer EMF equation"),
 (9, "### Exam Derivation — DC generator EMF Eg = (ΦZN/60)·(P/A)", "### Core Derivation — DC generator EMF Eg = (ΦZN/60)·(P/A)"),
 (9, "### Exam Derivation — DC motor electromagnetic torque T = (1/2π)·Φ·Z·Ia·(P/A)", "### Core Derivation — DC motor electromagnetic torque T = (1/2π)·Φ·Z·Ia·(P/A)"),
 (10, "### Exam Derivation — induction motor torque and maximum-torque slip", "### Core Derivation — induction motor torque and maximum-torque slip"),
]
for n, old, new in renames:
    rep(ch(n), old, new, f'rename {old[4:44]}')
# compiler: callout head + page-3 legend
pc = 'scripts/11_compile_textbook_pdf.py'
rep(pc, '    ("exam derivation", GOLD, (253, 246, 227)),',
        '    ("exam derivation", GOLD, (253, 246, 227)),\n    ("core derivation", GOLD, (253, 246, 227)),', 'compiler CALLOUTS core')
rep(pc, '        ("Exam Derivation", GOLD, "full-mark University derivations, step by step."),',
        '        ("Core Derivation", GOLD, "first-principles derivations, step by step."),', 'compiler legend core')
print('chunk1 done:', len(applied))

# ---------------- 3. CH11 sin-delta collapse (7 blocks -> 1 table) ----------------
SIN7 = ['load angle for a target power', 'synchronising power coefficient', 'light-load load angle',
        'excitation and stiffness', 'load-angle ladder', 'sixty-degree power point', 'seventy-five-degree rung']
SIN_TABLE = """
### Extended study: power-angle ladder consolidated `[Advanced Extension]`

One table replaces the former ladder drills. With `Pmax = 12100.7094 W` (Worked Example 11.9 single-phase skeleton):

| δ | sinδ = P/Pmax | P (W) | dP/dδ = Pmax·cosδ (W/rad) |
|---|---|---|---|
| 20° | 0.3420 | 4138.7 | 11368.9 |
| 30° | 0.5000 | 6050.4 | 10478.9 |
| 45° | 0.7071 | 8556.5 | 8556.5 |
| 60° | 0.8660 | 10478.9 | 6050.4 |
| 75° | 0.9659 | 11687.7 | 3131.9 |
| 90° | 1.0000 | 12100.7 | 0 |

Stiffness `dP/dδ` falls to zero at pull-out: the machine is stiffest near δ = 0 and marginal near 90°, which is why operating points sit at modest δ with the margin factor of Worked Example 11.12.
"""
def split_blocks(seg):
    """Return (intro, [(titleline, blocktext), ...]) splitting seg on ^### lines."""
    idx = [m.start() for m in re.finditer(r'(?m)^### ', seg)]
    if not idx: return seg, []
    intro = seg[:idx[0]]
    blocks = []
    for k, s in enumerate(idx):
        e = idx[k+1] if k+1 < len(idx) else len(seg)
        first = seg[s:e].split('\n', 1)[0]
        blocks.append((first, seg[s:e]))
    return intro, blocks

def collapse_ch11(path):
    t = load(path)
    if 'power-angle ladder consolidated' in t:
        print('  skip (done): CH11 sin-delta collapse'); return
    print('  CH11 sin-delta collapse: would delete 7 blocks, add 1 table block')
    if not APPLY: return
    m = re.search(r'^## 11\.4 Deep dives', t, re.M)
    m2 = re.search(r'(?m)^## ', t[m.end():])
    seg = t[m.start():m.end() + m2.start()]
    intro, blocks = split_blocks(seg)
    kept, removed = [], 0
    for ttl, btx in blocks:
        if any(s in ttl for s in SIN7):
            removed += 1; continue
        kept.append((ttl, btx))
        if 'power versus load angle' in ttl:
            kept.append(('### Extended study: power-angle ladder consolidated', SIN_TABLE))
    assert removed == 7, f'sin7 removed={removed}'
    newseg = intro + ''.join(b for _, b in kept)
    t = t[:m.start()] + newseg + t[m.end() + m2.start():]
    save(path, t)
    state['CH11_sin'] = 'done'; json.dump(state, open(STATE_PATH, 'w'), indent=1)
    applied.append('CH11 sin-delta collapse'); print('  applied: CH11 sin-delta collapse')

# ---------------- 4. deep-dive prune with 4650-word floor guard ----------------
FLOOR = 4650
STRUCTURAL = ['Pioneer spotlight', 'Common errors clinic', 'Concept check']
PROTECT = ['5.0013', '19.3261', '0.0050005', '191.3478', '208.7114', '300.83 V', '3.0159×10']
KEEPERS = {
 'CH00': ["Cramer's rule", 'Energy decays', 'Decibels without tears', 'Source-free RL decay', 'complex-number drills'],
 'CH01': ['Series-parallel combinations', 'Ladder reduction', 'two-loop Kirchhoff', 'feeder resistance', 'source internal resistance', 'cells, EMF and terminal'],
 'CH02': ['dependent source `[Advanced', 'Tellegen balance', 'Norton equivalent worked', 'balanced bridge', 'two-port networks'],
 'CH03': ['RL discharge and voltage sign', 'RL step response with numbers', 'discharge landmarks unified', 'capacitor charge sharing', 'measuring transients'],
 'CH04': ['Parallel RC worked', 'series RL phasor worked', 'parallel branches phasor sum', 'admittance arithmetic drill'],
 'CH05': ['Instantaneous power pulsates', 'Conjugate matching', 'Reading Bode magnitudes', 'Series Resonance Quantified', 'Parallel Resonance Quantified', 'tank circulation at mains', 'bandwidth arithmetic cross-checks'],
 'CH06': ['Copper comparison', 'Unbalanced neutral current worked', 'balanced star worked', 'open-delta (V-V)', 'two-wattmeter worked', 'two-wattmeter at pf 0.85'],
 'CH07': ['Parallel magnetic paths', 'gapped-core inductance', 'saturation check worked', 'coupled coils in series', 'energy stored in the air gap'],
 'CH08': ['All-day efficiency', 'OC and SC tests', 'three-phase transformer currents', 'autotransformer economics', 'efficiency at three load points'],
 'CH09': ['Shunt generator droop', 'torque from developed power', 'shunt torque-speed ladder unified', 'series motor speed-load shape', 'saturation softens series torque'],
 'CH10': ['Torque-slip shape', 'slip and rotor frequency', 'air-gap power split', 'star-delta starting quantified', 'slip ladder at fixed gap power'],
 'CH11': ['Synchronous impedance drop', 'V-curves with numbers', 'power versus load angle', 'synchronous reactance drop', 'generated emf behind larger reactance', 'power-angle ladder consolidated'],
 'CH12': ['meter extension worked', 'CT secondary readings', 'energy meter constant use', 'voltmeter multiplier worked', 'Illuminance falloff'],
 'APP_A': ['Voltage-divider bias', 'rectifier arithmetic', 'CE amplifier gain worked', 'op-amp worked gains', 'amplifier input resistance', 'half-wave average with diode drop', 'bridge output after diode drops', 'capacitor-input filter ripple'],
}
DUP_FIRST = {
 'CH00': ['Estimation: numbers before precision', 'estimation before precision'],
 'CH01': ['temperature changes resistance'],
 'CH04': ['series RC component voltages'],
 'CH07': ['doubling the gap', 'half-tesla gap pricing', 'mmf to make one tesla'],
 'CH08': ['efficiency at sixty percent load', 'efficiency at unity pf, part load', 'peak efficiency value', 'unity-pf efficiency point'],
}

def prune(path, key):
    t = load(path)
    words0 = len(t.split())
    pat = r'^## A\.5 Deep dives' if key == 'APP_A' else r'^## [\d.]+ Deep dives'
    m = re.search(pat, t, re.M)
    assert m, f'{key}: deep-dive section not found'
    m2 = re.search(r'(?m)^## ', t[m.end():])
    seg_end = m.end() + m2.start()
    seg = t[m.start():seg_end]
    intro, blocks = split_blocks(seg)
    if key == 'APP_A' and not APPLY:
        pass  # plan only
    keepers = KEEPERS[key] + STRUCTURAL
    def is_keeper(ttl, btx):
        if any(k in ttl for k in keepers): return True
        if any(p in btx for p in PROTECT): return True
        return False
    cand = [(ttl, btx) for ttl, btx in blocks if not is_keeper(ttl, btx)]
    budget = words0 - FLOOR
    ordered = []
    for dup in DUP_FIRST.get(key, []):
        for ttl, btx in cand:
            if dup in ttl and (ttl, btx) not in ordered: ordered.append((ttl, btx))
    rest = sorted([(ttl, btx) for ttl, btx in cand if (ttl, btx) not in ordered],
                  key=lambda tb: -len(tb[1].split()))
    ordered += rest
    delete_set, cum = set(), 0
    for ttl, btx in ordered:
        w = len(btx.split())
        if cum + w <= budget:
            delete_set.add(ttl); cum += w
    kept = [(ttl, btx) for ttl, btx in blocks if ttl not in delete_set]
    print(f'  {key}: blocks {len(blocks)}->{len(kept)} words {words0}->{words0-cum} (budget {budget})')
    if not APPLY:
        for ttl in sorted(delete_set): print(f'      del: {ttl[:74]}')
        return
    if state.get(key) == 'done':
        print(f'  skip (done): prune {key}'); return
    newseg = intro + ''.join(b for _, b in kept)
    t2 = t[:m.start()] + newseg + t[seg_end:]
    save(path, t2)
    state[key] = 'done'; json.dump(state, open(STATE_PATH, 'w'), indent=1)
    applied.append(f'prune {key}'); print(f'  applied: prune {key} ({len(delete_set)} blocks, -{cum} words)')

collapse_ch11(ch(11))
for n in range(13):
    prune(ch(n), f'CH{n:02d}')
prune(app('A'), 'APP_A')
print(f'\nPHASE4 {"APPLIED" if APPLY else "DRY-RUN"}: {len(applied)} actions')
for a in applied: print(' -', a)


"""Final polish pass: pipeline newline fix companion + content bugs +
stale deep-dive cross-references (canonical drafts only).

Pipeline fixes live in scripts/13 (fence-aware paragraph splitting),
scripts/11 (per-line fence rendering) and scripts/33 Gate C5 (fence
flattening regression). This script edits 05_MANUSCRIPT_DRAFTS/*.md
plus Appendix-C generator strings in scripts/18*.py.

Section numbers written here are FINAL print numbers. Deep-dive gap
renumbering (Phase 3.11) runs FIRST, so CH04 refs target post-renumber
4.8.8/4.8.11 and CH05 refs target 5.6.13/5.6.14. Example refs use
draft-old labels whose first occurrence maps to the required print
number (script13 remapping), as in script35.

Strictly idempotent: every edit guarded by its replacement text;
a second run applies 0 changes.
"""
import glob
import re

D = '05_MANUSCRIPT_DRAFTS'


def ch(n):
    return glob.glob(f'{D}/CH{n:02d}*.md')[0]


def app(x):
    return glob.glob(f'{D}/APP_{x}*.md')[0]


def load(p):
    return open(p, encoding='utf-8').read()


def save(p, t):
    open(p, 'w', encoding='utf-8').write(t)


applied = []


def rep(path, old, new, label, expect=1):
    t = load(path)
    if new in t:
        print(f'  skip (done): {label}')
        return
    c = t.count(old)
    assert c == expect, f'{label}: anchor count {c} != {expect}'
    save(path, t.replace(old, new))
    applied.append(label)
    print(f'  applied: {label} (x{c})')


def rep_all(path, old, new, label):
    t = load(path)
    if new in t and old not in t:
        print(f'  skip (done): {label}')
        return
    c = t.count(old)
    assert c >= 1, f'{label}: anchor missing'
    save(path, t.replace(old, new))
    applied.append(label)
    print(f'  applied: {label} (x{c})')


# ============ Phase 3.11a: close deep-dive subsection gaps FIRST ============
# No prose reference in any draft points into 0.11.x / 2.10.9+ / 4.8.4+ /
# 5.6.10+ (verified by grep), so renumbering explicit draft headings is
# safe; script13 seeds Extended-study numbering from the new maxima.
for old, new, lab in [
    ("### 0.11.9 Concept check (answers inline)", "### 0.11.7 Concept check (answers inline)", 'gap CH00 0.11.9->0.11.7'),
    ("### 0.11.8 Common errors clinic", "### 0.11.6 Common errors clinic", 'gap CH00 0.11.8->0.11.6'),
    ("### 0.11.6 Pioneer spotlight: Steinmetz and the phasor", "### 0.11.5 Pioneer spotlight: Steinmetz and the phasor", 'gap CH00 0.11.6->0.11.5'),
    ("### 0.11.5 Source-free RL decay worked", "### 0.11.4 Source-free RL decay worked", 'gap CH00 0.11.5->0.11.4'),
    ("### 0.11.4 Decibels without tears", "### 0.11.3 Decibels without tears", 'gap CH00 0.11.4->0.11.3'),
]:
    rep(ch(0), old, new, lab)
rep(ch(2), "### 2.10.9 Lived example: car battery cranking",
    "### 2.10.7 Lived example: car battery cranking", 'gap CH02 2.10.9->2.10.7')
for old, new, lab in [
    ("### 4.8.6 Concept check", "### 4.8.5 Concept check", 'gap CH04 4.8.6->4.8.5'),
    ("### 4.8.5 Common errors clinic", "### 4.8.4 Common errors clinic", 'gap CH04 4.8.5->4.8.4'),
    ("### 4.8.4 Pioneer spotlight: rotating fields", "### 4.8.3 Pioneer spotlight: rotating fields", 'gap CH04 4.8.4->4.8.3'),
]:
    rep(ch(4), old, new, lab)
for old, new, lab in [
    ("### 5.6.13 Parallel Resonance Quantified", "### 5.6.12 Parallel Resonance Quantified", 'gap CH05 5.6.13->5.6.12'),
    ("### 5.6.12 Damping and Transient Resonance Link `[Advanced Extension]`", "### 5.6.11 Damping and Transient Resonance Link `[Advanced Extension]`", 'gap CH05 5.6.12->5.6.11'),
    ("### 5.6.11 Coupled Circuits Preview `[Advanced Extension]`", "### 5.6.10 Coupled Circuits Preview `[Advanced Extension]`", 'gap CH05 5.6.11->5.6.10'),
    ("### 5.6.10 Parallel Resonance Contrast", "### 5.6.9 Parallel Resonance Contrast", 'gap CH05 5.6.10->5.6.9'),
]:
    rep(ch(5), old, new, lab)

# ============ Phase 2.1: CH12 residual-current stale sentence ============
rep(ch(12),
    "The same fault that gives 4.5 V on dry assumptions can give dangerous current when wet.",
    "Wet skin drops `Rbody` sharply, so the same fault touch voltage drives an even higher `Ibody = Vtouch/Rbody` when wet, and rapid 30 mA RCD disconnection becomes essential.",
    '12.4.4 wet-skin RCD sentence')

# ============ Phase 2.2: CH10 Ex10.1 pole counts ============
rep(ch(10),
    "3. 2 poles: `n_s = 3000 rpm`.",
    "3. 8 poles: `n_s = 120 × 50/8 = 750 rpm`.",
    'Ex10.1 8-pole step')

# ============ Phase 2.3: CH02 structure (2.5.2 heading + Ex2.8 under 2.6) ============
p = ch(2)
rep(p, "**Worked Example 2.17 — supernode analysis.**",
    "### 2.5.2 Supernode and supermesh analysis\n\n**Worked Example 2.17 — supernode analysis.**",
    'CH02 2.5.2 heading before supernode')
t = load(p)
HDR19 = "**Worked Example 2.19 — Thevenin resistance by test source (dependent sources only).**"
POS26 = "## 2.6 Dependent sources"
if t.index(HDR19) > t.index(POS26):
    print('  skip (done): CH02 Ex2.8 block already under Sec 2.6')
else:
    i = t.index(HDR19)
    j = t.index(POS26, i)
    block = t[i:j]
    assert block.endswith("\n\n"), 'test-source block trailing blank'
    t2 = t[:i] + t[j:]
    anchor = "**Worked Example 2.6 — dependent current source.**"
    k = t2.index(anchor)
    t2 = t2[:k] + block.rstrip() + "\n\n" + t2[k:]
    save(p, t2)
    applied.append('CH02 Ex2.8 test-source block moved under Sec 2.6')
    print('  applied: CH02 Ex2.8 test-source block moved under Sec 2.6')
rep(p, "worked test-source example in Section 2.2 applies this directly",
    "worked test-source example in Section 2.6 applies this directly",
    '2.10.1 test-source pointer -> Sec 2.6')

# ============ Phase 3.1: CH00 P0.1 raw LaTeX -> code span ============
rep(ch(0),
    "- **P0.1** Convert $40\\angle-70°$ to rectangular form.",
    "- **P0.1** Convert `40∠-70°` to rectangular form.",
    'P0.1 angle code span')

# ============ Phase 3.2: CH03 Section 3.6.9 -> 3.6.8 ============
rep_all(ch(3), "Section 3.6.9", "Section 3.6.8", 'CH03 3.6.9->3.6.8 refs')

# ============ Phase 3.3: CH04 refs ============
p = ch(4)
rep_all(p, "Example 5.6", "Worked Example 5.3",
        'CH04 Example 5.6 -> Worked Ex5.3 (4.8.11/4.8.15/Ex4.13)')
rep(p, "because reactances scale with frequency (Section 4.6 extended study).",
    "because reactances scale with frequency (Section 4.8.11).",
    '4.8.14(→13) frequency ref -> 4.8.11')
rep(p, "average-responding meters misread (Section 4.4 extended study).",
    "average-responding meters misread (Section 4.8.8).",
    '4.8.14(→13) meters ref -> 4.8.8')
t = load(p)
if "(Section 11.6 extended study)" in t:
    save(p, t.replace("(Section 11.6 extended study)", "(Section 11.4.8)"))
    applied.append('4.8.20(→19) var-support ref -> 11.4.8')
    print('  applied: 4.8.20(→19) var-support ref -> 11.4.8')
else:
    print('  skip (done): 4.8.20(→19) var-support ref -> 11.4.8')
rep(p, "Same answer, reciprocal route.",
    "Direct impedance-parallel arithmetic gives the same 3.4500 A.",
    '4.8.22(→21) orphan sentence')

# ============ Phase 3.4: CH05 refs ============
p = ch(5)
rep(p, "(derived in Section 5.2)", "(derived in Section 5.1.1)",
    'Ex5.7 step2 derivation ref')
rep(p, "Appendix B L8 measures the half-power points",
    "Appendix B L7 measures the half-power points",
    '5.6.8 AppB lab L8->L7 (resonance)')
rep(p, "(the Section 5.5 branch values regrouped)",
    "(the Section 5.3 branch values regrouped)",
    'Ex5.9(print) branch-values ref -> Sec 5.3')
rep(p, "Matches `ω0L/R` from Section 5.5.",
    "Matches `ω0L/R` from Section 5.3.",
    'Ex5.10(print) Q check ref -> Sec 5.3')
rep(p, "(ferroresonance family, Section 5.5 extended study hazards)",
    "(ferroresonance family, Section 5.6.14 hazards)",
    '5.6.18 hazards ref -> 5.6.14')
rep(p, "series voltage magnification (Section 5.5 extended study).",
    "series voltage magnification (Section 5.3).",
    'Ex5.11(print) step3 ref -> Sec 5.3')
rep(p, "the selectivity mechanism of Example 5.8.",
    "the selectivity mechanism of Worked Example 5.9.",
    'Ex5.11(print) step5 ref -> Worked Ex5.8')
rep(p,
    "bandwidth ratio `Q = f0/Δf` (Example 5.8); voltage magnification ratio at resonance (Section 5.5); impedance peak width on the tank (Example 5.9).",
    "bandwidth ratio `Q = f0/Δf` (Worked Example 5.9); voltage magnification ratio at resonance (Section 5.3); impedance peak width on the tank (Worked Example 5.11).",
    '5.6.21(→20) measurement-of-Q refs')
rep(p, "(Section 5.5 extended study filter survey)",
    "(Section 5.6.13 filter survey)",
    '5.6.22(→21) filter-survey ref -> 5.6.13')

# ============ Phase 3.5: CH06 refs ============
p = ch(6)
rep(p, "(Section 6.8 extended study rules)", "(Section 6.4 rules)",
    'Ex6.12 step4 wattmeter rules -> Sec 6.4')
rep(p, "(Section 6.6 extended study per-phase reduction)",
    "(Section 6.3 per-phase reduction)",
    '6.7.20 sequence ref -> Sec 6.3')
rep(p, "preserves line quantities only (Section 6.8 extended study).",
    "preserves line quantities only (Section 6.7.17).",
    '6.7.24 conversion ref -> 6.7.17')

# ============ Phase 3.6: CH07 refs ============
p = ch(7)
rep(p, "`B = 1.2566 T`, as found in Chapter 1. ✓",
    "`B = 1.2566 T`. ✓", 'Ex7.1 check Chapter-1 clause removed')
rep(p, "Gapped cores (Section 7.6 extended study) linearise",
    "Gapped cores (Section 7.3) linearise",
    '7.7.13 saturation ref -> Sec 7.3')
rep(p, "air gap reluctance (Section 7.6) sets the working point",
    "air gap reluctance (Section 7.3) sets the working point",
    '7.7.16 PM-circuits ref -> Sec 7.3')
rep(p, "(Section 7.9 extended study note)",
    "(Sections 7.2 and 7.7.18 note)", '7.7.19 fringing ref')
rep(p, "(Section 7.9 extended study leakage management)",
    "(Sections 7.2 and 7.7.18 leakage management)",
    '7.7.21 leakage ref')
rep(p, "per Section 7.8 extended study saturation discipline",
    "per Sections 7.4 and 7.7.13 saturation discipline",
    'Ex7.13 remedies ref -> 7.4/7.7.13')

# ============ Phase 3.7: CH08 refs ============
p = ch(8)
rep(p, "(Examples 8.3-8.6 basis, rescaled here for one consistent unit)",
    "(Worked Examples 8.20-8.8 basis, rescaled here for one consistent unit)",
    '8.8.9 efficiency-curve basis -> Worked Ex8.9-8.10')
rep(p, "percent impedance readout (Section 8.7 extended study).",
    "percent impedance readout (Sections 8.8.7 and 8.8.17).",
    '8.8.19 impedance ref')
rep(p, "fault division (Section 8.7 extended study coupling)",
    "fault division (Sections 8.8.7 and 8.8.17 coupling)",
    '8.8.19 fault-division ref')

# ============ Phase 3.8: CH09 refs ============
p = ch(9)
rep(p, "(Sections 9.3/9.7.21)", "(Sections 9.3 and 9.7.16)",
    'Ex9.6 problem refs')
rep_all(p, "154.9484 rad/s", "154.9473 rad/s",
        '9.7.16 prose speed matches table row')
rep(p, "(Section 9.8 extended study identification)",
    "(Section 9.7.3 identification)", '9.7.17 commutator ref -> 9.7.3')
rep(p, "(Section 9.6 extended study efficiency methods)",
    "(Section 9.7.11 efficiency methods)",
    '9.7.21 symmetry ref -> 9.7.11')
rep(p, "Appendix B L6 efficiency runs follow this exact chain.",
    "Appendix B L10 efficiency runs follow this exact chain.",
    'Ex9.10 AppB lab L6->L10 (DC shunt motor)')

# ============ Phase 3.9: CH10 refs ============
p = ch(10)
rep(p, "(Section 10.5 extended study) concentrates standstill rotor current",
    "(Worked Example 10.5, Section 10.8.7) concentrates standstill rotor current",
    '10.8.13 double-cage ref -> Ex10.6/10.8.7')
rep(p, "rotor reactance collapses with frequency, Section 10.5 extended study).",
    "rotor reactance collapses with frequency, Worked Example 10.5, Section 10.8.7).",
    '10.8.17 starting ref -> Ex10.6/10.8.7')
rep(p, "(Section 10.5 extended study, 25× running reactance)",
    "(Worked Example 10.5, Section 10.8.7, 25× running reactance)",
    '10.8.25 locked-rotor ref -> Ex10.6/10.8.7')
rep(p, "current-relay changeover (Section 10.9 extended study) protects",
    "current-relay changeover (Section 10.8.9) protects",
    '10.8.23 acceleration ref -> 10.8.9')

# ============ Phase 3.10: CH11 stale deep-dive pointers ============
p = ch(11)
for old, new, lab in [
    ("exactly as Section 11.6 extended study reasoned",
     "exactly as Section 11.4.8 reasoned", '11.4.18 -> 11.4.8'),
    ("sharing droop (Section 11.5 extended study)",
     "sharing droop (Section 11.4.7)", '11.4.19 -> 11.4.7'),
    ("invert the matrix in Section 11.5 extended study:",
     "invert the matrix in Section 11.4.15:",
     '11.4.20 -> 11.4.15'),
    ("(Section 11.4.6 clinic) apply at every subdivision",
     "(Section 11.4.5 clinic) apply at every subdivision",
     '11.4.24 -> 11.4.5'),
    ("(Section 11.6 extended study exciter note)",
     "(Section 11.4.23 exciter note)", '11.4.28 -> 11.4.23'),
    ("(wind turbines, Section 11.6 extended study generation mix)",
     "(wind turbines, Section 11.4.17 generation mix)",
     '11.4.30 -> 11.4.17'),
    ("V-curve reading (Section 11.6 extended study):",
     "V-curve reading (Section 11.4.8):", '11.4.31 -> 11.4.8'),
    ("(Section 11.5 extended study BLDC contrast for PM machines;",
     "(Section 11.4.13 BLDC contrast for PM machines;",
     '11.4.32 -> 11.4.13'),
]:
    rep(p, old, new, lab)

# ============ Phase 3.11b: difficulty tags align with enclosing section ====
TAG_FIXES = [
    (0, 'P0.11', 'B'), (0, 'P0.12', 'B'),
    (7, 'P7.3', 'A'),
    (11, 'P11.2', 'A'),
    (2, 'P2.16', 'C'), (2, 'P2.17', 'C'),
    (3, 'P3.15', 'C'), (3, 'P3.17', 'C'),
    (4, 'P4.17', 'C'),
    (8, 'P8.16', 'C'),
]
for cn, prob, tag in TAG_FIXES:
    path = ch(cn)
    lines = load(path).splitlines()
    done = False
    for idx, ln in enumerate(lines):
        if ln.startswith(f'- **{prob}**'):
            if ln.rstrip().endswith(f'`[{tag}]`'):
                print(f'  skip (done): {prob} tag [{tag}]')
                done = True
                break
            new_ln, nsub = re.subn(r'`\[[ABC]\]`\s*$', f'`[{tag}]`', ln.rstrip())
            assert nsub == 1, f'{prob}: tag anchor not found: {ln[:120]}'
            lines[idx] = new_ln
            save(path, "\n".join(lines) + "\n")
            applied.append(f'{prob} tag -> [{tag}]')
            print(f'  applied: {prob} tag -> [{tag}]')
            done = True
            break
    assert done, f'{prob}: problem line not found'

# ============ Phase 3.11c: P11.7 realistic alternator sizing ============
rep(ch(11),
    "- **P11.7** A generator delivers 500 kW at 0.8 pf lagging, `Vph = 230∠0° V`, `Xs = 2 Ω/phase`. Find Ef magnitude and angle. `[B]`",
    "- **P11.7** A generator delivers 15 kW at 0.8 pf lagging, `Vph = 230∠0° V`, `Xs = 2 Ω/phase`. Find Ef magnitude and angle. `[B]`",
    'P11.7 15 kW sizing')
rep_all(app('C'), "- **P11.7**: Ef = 1958.2578∠47.7386° V per phase",
        "- **P11.7**: Ef = 266.1836∠9.4008° V per phase",
        'AppC P11.7 answer recomputed')
rep_all(app('C'), "`I = 905.7971 A`; `Ef = 230 + j2×905.7971∠−36.8699° = 1316.9566 + j1449.2753 V`",
        "`I = 15000/(3×230×0.8) = 27.1739 A`; `Ef = 230 + j2×27.1739∠−36.8699° = 262.6087 + j43.4783 V`",
        'AppC P11.7 substitution recomputed')
rep_all('scripts/18_expand_appendix_c.py',
        "'`I = 905.7971 A`; `Ef = 230 + j2×905.7971∠−36.8699° = 1316.9566 + j1449.2753 V`'",
        "'`I = 15000/(3×230×0.8) = 27.1739 A`; `Ef = 230 + j2×27.1739∠−36.8699° = 262.6087 + j43.4783 V`'",
        'script18 P11.7 subst recomputed')
rep_all('scripts/18_expand_appendix_c.py', "'1958.2578'", "'266.1836'",
        'script18 P11.7 expr recomputed')

# ============ Gate-C5 follow-ups: annotation fence lines + P11.7 manifest ====
rep(ch(3),
    "L d²q/dt² + R dq/dt + q/C = 0        (q = capacitor charge, i = dq/dt)",
    "L d²q/dt² + R dq/dt + q/C = 0\n(q = capacitor charge, i = dq/dt)",
    'CH03 fence annotation split')
rep(ch(10),
    "n_s = 120 f / P        rpm, with P = number of poles",
    "n_s = 120 f / P\nrpm, with P = number of poles",
    'CH10 fence annotation split')
rep('scripts/31_problems_rebuild.py',
    "'Ef = 1958.2578∠47.7386° V per phase'",
    "'Ef = 266.1836∠9.4008° V per phase'",
    'script31 P11.7 answer recomputed')
rep('scripts/31_problems_rebuild.py',
    "\"`I = 905.7971 A`; `Ef = 230 + j2×905.7971∠−36.8699° = 1316.9566 + j1449.2753 V`\", \"1958.2578\")",
    "\"`I = 15000/(3×230×0.8) = 27.1739 A`; `Ef = 230 + j2×27.1739∠−36.8699° = 262.6087 + j43.4783 V`\", \"266.1836\")",
    'script31 P11.7 subst+expr recomputed')
try:
    import json
    mp = '/tmp/bee_p5_maps.json'
    maps = json.load(open(mp))
    ent = maps.get('manifest', {}).get('P11.7')
    if ent and '1958.2578' in str(ent):
        ent['answer'] = 'Ef = 266.1836∠9.4008° V per phase'
        ent['subst'] = ('`I = 15000/(3×230×0.8) = 27.1739 A`; '
                        '`Ef = 230 + j2×27.1739∠−36.8699° = 262.6087 + j43.4783 V`')
        ent['expr'] = '266.1836'
        if 'P11.7' in maps.get('new_answers', {}):
            maps['new_answers']['P11.7'] = ent['answer']
        json.dump(maps, open(mp, 'w'), indent=1, ensure_ascii=False)
        applied.append('P11.7 manifest recomputed')
        print('  applied: P11.7 manifest recomputed')
except FileNotFoundError:
    pass

# ============ final guards ============
for f in sorted(glob.glob(f'{D}/*.md')):
    t = load(f)
    assert 'Section 3.6.9' not in t
    assert '154.9484' not in t
    assert 'L8 measures the half-power' not in t
    assert 'Appendix B L6 efficiency' not in t
    assert '40\\angle' not in t
    assert 'Same answer, reciprocal route' not in t
    assert '500 kW at 0.8 pf lagging' not in t
assert '**Worked Example 2.19' not in load(ch(2)) or \
    load(ch(2)).index('**Worked Example 2.19') > load(ch(2)).index('## 2.6 Dependent sources')
assert '### 2.5.2 Supernode and supermesh analysis' in load(ch(2))

print(f'\nFINAL POLISH applied {len(applied)} edits')
for a in applied:
    print(' -', a)
if len(applied) < 20:
    print('NOTE: fewer than 20 edits applied (expected on idempotent reruns)')



"""Release-candidate polish: undo fake-pruned deep dives (every retained
topic gets its own ### heading; clinic sections hold clinic content only;
genuinely redundant prose units deleted under a word budget), Appendix C
repair, CH12 P12.12 replacement, Ex A.17 self-contained degeneration gain,
Ex 12.7 Step 4 tightening, exam-cram regex sweep, generic section-ref sweep
after renumbering. Semantic (topic) ref repairs are in the Phase 3 section
appended after the post-restructure audit. Strictly idempotent.

All revised numeric values verified in SymPy beforehand
(/tmp/bee_rc_verify.py). Verified equations/derivations/figures untouched.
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
    if old not in t:
        assert new in t, f'{label}: neither old nor new anchor present'
        print(f'  skip (done): {label}')
        return
    c = t.count(old)
    assert c == expect, f'{label}: anchor count {c} != {expect}'
    save(path, t.replace(old, new))
    applied.append(label)
    print(f'  applied: {label}')


PARENTS = {1: '1.7', 3: '3.6', 4: '4.8', 5: '5.6', 6: '6.7', 7: '7.7',
           8: '8.8', 9: '9.7', 10: '10.8', 11: '11.4', 12: '12.7', 'A': 'A.5'}
PRINT_WORDS = {1: 4827, 3: 4798, 4: 4761, 5: 4849, 6: 4761, 7: 4783, 8: 4813,
               9: 4794, 10: 4853, 11: 4808, 12: 4806, 'A': 4833}
BUDGET = {k: v - 4560 for k, v in PRINT_WORDS.items()}  # audit floor 4500 + margin
DELETED = {k: 0 for k in PARENTS}
OLDMAP = {}   # label -> {oldnum: normalized title}
MAPS = {}     # label -> {oldnum: newnum}


def zpath(label):
    return app('A') if label == 'A' else ch(label)


def zone_bounds(lines, parent):
    pi = next(i for i, l in enumerate(lines)
              if re.match(rf'## {re.escape(parent)} Deep dives', l))
    end = next((i for i in range(pi + 1, len(lines)) if lines[i].startswith('## ')),
               len(lines))
    return pi, end


def norm_title(t):
    t = re.sub(r'`\[[^\]]*\]`', '', t)
    t = re.sub(r'\s+', ' ', t.lower()).strip()
    return t.rstrip(' .')


def capture_old(label):
    parent = PARENTS[label]
    import subprocess
    try:
        txt = subprocess.run(['git', 'show', f'HEAD:{zpath(label)}'],
                             capture_output=True, text=True, check=True).stdout
    except Exception:
        txt = load(zpath(label))
    lines = txt.splitlines()
    pi, end = zone_bounds(lines, parent)
    old = {}
    for l in lines[pi:end]:
        m = re.match(rf'### {re.escape(parent)}\.(\d+) (.+)', l)
        if m:
            old[int(m.group(1))] = norm_title(m.group(2))
    OLDMAP[label] = old


def find_in_zone(lines, pi, end, substr):
    hits = [i for i in range(pi, end) if substr in lines[i]]
    return hits


def para_end(lines, i):
    j = i
    while j < len(lines) and lines[j].strip():
        j += 1
    return j


def _words(text):
    return len(text.split())


def insert_heading_before(label, anchor, title, op_label):
    p = zpath(label)
    parent = PARENTS[label]
    lines = load(p).splitlines()
    pi, end = zone_bounds(lines, parent)
    if any(norm_title(re.sub(r'^### \S+ ', '', l)) == norm_title(title)
           for l in lines[pi:end] if l.startswith('### ')):
        print(f'  skip (done): {op_label}')
        return
    hits = find_in_zone(lines, pi, end, anchor)
    assert len(hits) == 1, f'{op_label}: anchor hits {len(hits)}'
    i = hits[0]
    ins = []
    if i > pi + 1 and lines[i - 1].strip():
        ins.append('')
    ins += [f'### NEW {title}', '']
    lines[i:i] = ins
    save(p, "\n".join(lines) + "\n")
    applied.append(op_label)
    print(f'  applied: {op_label}')


def _section_end(lines, pi, end, heading_substr):
    hs = heading_substr.lower()
    hi = next(i for i in range(pi, end)
              if lines[i].startswith('### ') and hs in lines[i].lower())
    se = next((i for i in range(hi + 1, end) if lines[i].startswith('### ')), end)
    return hi, se


def paste_at_section_end(label, heading_substr, body, op_label):
    p = zpath(label)
    parent = PARENTS[label]
    lines = load(p).splitlines()
    pi, end = zone_bounds(lines, parent)
    hi, se = _section_end(lines, pi, end, heading_substr)
    # insert before trailing blank lines of the section
    j = se
    while j > hi + 1 and not lines[j - 1].strip():
        j -= 1
    ins = ([''] if lines[j - 1].strip() else []) + body.splitlines() + ['']
    lines[j:j] = ins
    save(p, "\n".join(lines) + "\n")
    applied.append(op_label)
    print(f'  applied: {op_label}')


def insert_section_at_end(label, anchor_heading, title, body, op_label):
    p = zpath(label)
    parent = PARENTS[label]
    lines = load(p).splitlines()
    pi, end = zone_bounds(lines, parent)
    if any(norm_title(re.sub(r'^### \S+ ', '', l)) == norm_title(title)
           for l in lines[pi:end] if l.startswith('### ')):
        print(f'  skip (done): {op_label}')
        return None
    hi, se = _section_end(lines, pi, end, anchor_heading)
    j = se
    while j > hi + 1 and not lines[j - 1].strip():
        j -= 1
    ins = ([''] if lines[j - 1].strip() else []) + \
        [f'### NEW {title}', ''] + body.splitlines() + ['']
    lines[j:j] = ins
    save(p, "\n".join(lines) + "\n")
    applied.append(op_label)
    print(f'  applied: {op_label}')
    return body


def cut_merged(label, title_frag, op_label):
    """Remove a '**Title (merged).** body' paragraph; return body text."""
    p = zpath(label)
    parent = PARENTS[label]
    lines = load(p).splitlines()
    pi, end = zone_bounds(lines, parent)
    hits = [i for i in range(pi, end)
            if '(merged)' in lines[i] and title_frag.lower() in lines[i].lower()]
    if not hits:
        print(f'  skip (done): {op_label}')
        return None
    assert len(hits) == 1, f'{op_label}: hits {len(hits)}'
    i = hits[0]
    j = para_end(lines, i)
    para = "\n".join(lines[i:j])
    body = re.sub(r'^\*\*.*?\*\*\s*', '', para, flags=re.S).strip()
    del lines[i:j]
    save(p, "\n".join(lines) + "\n")
    applied.append(op_label)
    print(f'  applied: {op_label}')
    return body


def delete_merged(label, title_frag, op_label):
    _body = cut_merged(label, title_frag, op_label)
    if _body:
        DELETED[label] += _words(_body) + 6


def cut_para(label, anchor, op_label, skip_if_in=None):
    """Remove paragraph starting at line containing anchor; return text.
    skip_if_in: heading substring — if the paragraph already sits inside
    that section (fold already applied), skip so reruns are stable."""
    p = zpath(label)
    parent = PARENTS[label]
    lines = load(p).splitlines()
    pi, end = zone_bounds(lines, parent)
    hits = find_in_zone(lines, pi, end, anchor)
    if not hits:
        print(f'  skip (done): {op_label}')
        return None
    assert len(hits) == 1, f'{op_label}: hits {len(hits)}'
    i = hits[0]
    if skip_if_in:
        _hi, _se = _section_end(lines, pi, end, skip_if_in)
        if _hi < i < _se:
            print(f'  skip (done): {op_label}')
            return None
    j = para_end(lines, i)
    text = "\n".join(lines[i:j]).strip()
    # also swallow one following blank separator if present
    del lines[i:j]
    save(p, "\n".join(lines) + "\n")
    applied.append(op_label)
    print(f'  applied: {op_label}')
    return text


def delete_para(label, anchor, op_label):
    text = cut_para(label, anchor, op_label)
    if text:
        DELETED[label] += _words(text)


def extract_merged_to_section(label, title_frag, anchor_heading, title, op_label):
    body = cut_merged(label, title_frag, op_label + ' (extract)')
    if body:
        insert_section_at_end(label, anchor_heading, title, body, op_label)


def renumber_zone(label):
    p = zpath(label)
    parent = PARENTS[label]
    lines = load(p).splitlines()
    pi, end = zone_bounds(lines, parent)
    new_titles = []  # (newnum, normtitle)
    k = 0
    changed = 0
    for i in range(pi, end):
        m = re.match(rf'### (NEW|{re.escape(parent)}\.(\d+)) (.+)', lines[i])
        if m:
            k += 1
            title = m.group(3).strip()
            if title and title[0].islower():
                title = title[0].upper() + title[1:]
            if m.group(1) == 'NEW' or int(m.group(2)) != k:
                changed += 1
            lines[i] = f'### {parent}.{k} {title}'
            new_titles.append((k, norm_title(title)))
    save(p, "\n".join(lines) + "\n")
    title2new = {t: n for n, t in new_titles}
    old = OLDMAP.get(label, {})
    mp = {}
    old_order = sorted(old)
    for oldnum in old_order:
        t = old[oldnum]
        if t in title2new:
            mp[oldnum] = title2new[t]
        else:
            # deleted heading: map to preceding retained heading's new number
            prev = [o for o in old_order if o < oldnum and old[o] in title2new]
            mp[oldnum] = title2new[old[prev[-1]]] if prev else 1
    MAPS[label] = mp
    return k, changed


for _lab in PARENTS:
    capture_old(_lab)

# ================= CH01 (1.7) =================
insert_heading_before(1, 'An aluminium conductor measures',
                      'Temperature coefficient of resistance', 'CH01 tempco heading')
_b = cut_merged(1, 'Three power forms', 'CH01 extract power forms')
if _b:
    insert_section_at_end(1, 'Common errors clinic', 'Three power forms, one answer',
                          _b, 'CH01 power forms heading')
_b = cut_merged(1, "When Ohm's law bends", 'CH01 extract ohm bends')
if _b:
    insert_section_at_end(1, 'Common errors clinic', "When Ohm's law bends",
                          _b, 'CH01 ohm bends heading')
delete_para(1, 'Two cells give 3 V', 'CH01 delete torch paragraph')
insert_heading_before(1, 'Wires of negligible resistance join',
                      'Wires as equipotential nodes', 'CH01 wires heading')

# ================= CH03 (3.6) =================
insert_heading_before(3, '**Worked Example 3.9 — resistor-independent energy.**',
                      'Resistor-independent discharge energy', 'CH03 energy heading')
_b = cut_merged(3, 'Laplace viewpoint', 'CH03 extract laplace')
if _b:
    insert_section_at_end(3, 'Common errors clinic',
                          'Laplace viewpoint (awareness) `[Advanced Extension]`',
                          _b, 'CH03 laplace heading')

# ================= CH04 (4.8) =================
insert_heading_before(4, '**Worked Example 4.8 — parallel branches.**',
                      'Parallel branches worked', 'CH04 parallel heading')
if 'Mesh impedances:' in load(ch(4)):
    insert_heading_before(4, 'Mesh impedances:',
                          'Two-mesh phasor analysis worked', 'CH04 mesh heading')
else:
    # recovery: paragraph was deleted by an earlier budgeted run; restore from HEAD
    import subprocess as _sp4
    _h4 = _sp4.run(['git', 'show', f'HEAD:{ch(4)}'], capture_output=True,
                   text=True, check=True).stdout.splitlines()
    _i4 = next(i for i, _l in enumerate(_h4) if 'Mesh impedances:' in _l)
    _j4 = _i4
    while _j4 < len(_h4) and _h4[_j4].strip():
        _j4 += 1
    insert_section_at_end(4, 'Parallel branches worked',
                          'Two-mesh phasor analysis worked',
                          "\n".join(_h4[_i4:_j4]), 'CH04 mesh heading (restored)')
_b = cut_merged(4, 'average reading instruments', 'CH04 extract avg instruments')
if _b:
    insert_section_at_end(4, 'Common errors clinic', 'Average-reading instruments',
                          _b, 'CH04 avg instruments heading')
insert_heading_before(4, 'Complex power `S = V·I*`',
                      'Complex power packaged', 'CH04 complex power heading')
insert_heading_before(4, 'Reactances scale with frequency',
                      'Frequency scaling of reactances', 'CH04 freq scaling heading')
insert_heading_before(4, 'Plotting impedance as frequency sweeps',
                      'Locus and phasor-addition drills', 'CH04 locus drills heading')
insert_heading_before(4, 'Reactive power sloshes between source',
                      'Reactive power circulation', 'CH04 reactive heading')
delete_para(4, 'Reactance tables at multiple frequencies',
            'CH04 delete reactance tables para')
insert_heading_before(4, 'Sketch-first discipline closes',
                      'Sketch-first discipline', 'CH04 sketch heading')

# ================= CH05 (5.6) =================
_b = cut_merged(5, 'coupling in filters', 'CH05 extract coupling')
if _b:
    insert_section_at_end(5, 'Common errors clinic',
                          'Coupling in filters `[Advanced Extension]`',
                          _b, 'CH05 coupling heading')
delete_merged(5, 'Damping and Transient Resonance Link',
              'CH05 delete damping clinic duplicate')
insert_heading_before(5, 'Radio tuners are variable-capacitor',
                      'Radio tuning by variable capacitance', 'CH05 radio heading')
insert_heading_before(5, 'Two coils sharing flux exchange energy',
                      'Coupled coils and reflected impedance', 'CH05 coupled heading')
insert_heading_before(5, 'Chapter 3 ring frequency and Chapter 5 resonance',
                      'Damping and transient resonance link', 'CH05 damping heading')
delete_para(5, 'Parallel RLC at resonance: impedance peaks',
            'CH05 delete parallel duality para')
insert_heading_before(5, 'Low-pass filters pass DC to a cut-off',
                      'Filter families survey', 'CH05 filter survey heading')
insert_heading_before(5, 'Series resonance magnifies component voltages Q-fold',
                      'Resonance hazards and ratings', 'CH05 hazards heading')
_t = cut_para(5, 'Two tuned circuits coupled at coefficient k',
              'CH05 cut coupled-tuned para', skip_if_in='Coupled coils and reflected impedance')
if _t:
    paste_at_section_end(5, 'Coupled coils and reflected impedance', _t,
                         'CH05 fold coupled-tuned into coupled coils')
delete_para(5, 'Network resonance between cable capacitance',
            'CH05 delete network resonance para')
insert_heading_before(5, '**Worked Example 5.13 — hundred-volt drive.**',
                      'Resonance arithmetic drills', 'CH05 drills heading')
_t = cut_para(5, 'Three bench routes: bandwidth ratio',
              'CH05 cut bench-Q para', skip_if_in='Resonance arithmetic drills')
if _t:
    paste_at_section_end(5, 'Resonance arithmetic drills', _t,
                         'CH05 fold bench-Q into drills')

# ================= CH06 (6.7) =================
insert_heading_before(6, 'Same 10 kW at pf 0.8:',
                      'Single-phase versus three-phase conductor economy',
                      'CH06 economy heading')
insert_heading_before(6, 'Star load, four-wire. Phase currents',
                      'Neutral current by phasor sum', 'CH06 neutral sum heading')
delete_merged(6, 'Sequence and rotation', 'CH06 delete sequence clinic duplicate')
delete_merged(6, 'connection conversion caution',
              'CH06 delete conversion clinic duplicate')
insert_heading_before(6, 'Unbalanced star without neutral:',
                      'Unbalanced star without neutral', 'CH06 unbal star heading')
insert_heading_before(6, '`P = √3·VL·IL·cosφ`',
                      'Three-phase power triangle', 'CH06 triangle heading')
insert_heading_before(6, 'Sequence indicators use miniature',
                      'Phase sequence detection', 'CH06 sequence heading')
insert_heading_before(6, 'Power engineers normalise every quantity',
                      'Per-unit quantities', 'CH06 per-unit heading')
if 'two-wattmeter method assumes' not in load(ch(6)):
    import subprocess as _sp
    _head = _sp.run(['git', 'show', f"HEAD:{ch(6)}"], capture_output=True, text=True, check=True).stdout
    _hl = _head.splitlines()
    _hi = next(i for i, _l in enumerate(_hl) if 'The two-wattmeter method assumes a three-wire' in _l)
    _hj = _hi
    while _hj < len(_hl) and _hl[_hj].strip():
        _hj += 1
    paste_at_section_end(6, 'two-wattmeter worked', '\n'.join(_hl[_hi:_hj]),
                         'CH06 recover wattmeter-errors para')
_t = cut_para(6, 'The two-wattmeter method assumes a three-wire',
              'CH06 cut wattmeter-errors para', skip_if_in='two-wattmeter worked')
if _t:
    paste_at_section_end(6, 'two-wattmeter worked', _t,
                         'CH06 fold wattmeter errors into two-wattmeter')
insert_heading_before(6, 'Load-flow engineers convert delta loads',
                      'Delta-star conversion caution', 'CH06 conversion heading')
insert_heading_before(6, 'Motor starting kVA dips bus voltage',
                      'Voltage dip on motor starting', 'CH06 dip heading')
insert_heading_before(6, 'Any unbalanced three-phase set decomposes',
                      'Sequence components (Fortescue)', 'CH06 seq-comp heading')
_t = cut_para(6, 'Three-phase phasors form a symmetric hexagon',
              'CH06 cut hexagon para', skip_if_in='Sequence components (Fortescue)')
if _t:
    paste_at_section_end(6, 'Sequence components (Fortescue)', _t,
                         'CH06 fold hexagon into seq-comp')

# ================= CH07 (7.7) =================
insert_heading_before(7, '**Worked Example 7.5 — flux division.**',
                      'Parallel magnetic paths worked', 'CH07 parallel paths heading')
insert_heading_before(7, 'Eddy-current loss scales as',
                      'Eddy and hysteresis loss scaling', 'CH07 eddy heading')
delete_merged(7, 'Force between conductors', 'CH07 delete force clinic duplicate')
_b = cut_merged(7, 'leakage paths as parallel reluctances', 'CH07 extract leakage')
if _b:
    insert_section_at_end(7, 'Common errors clinic',
                          'Leakage paths as parallel reluctances', _b,
                          'CH07 leakage heading')
_t = cut_para(7, 'Leakage flux links only its own winding',
              'CH07 cut leakage inductance para', skip_if_in='Leakage paths as parallel reluctances')
if _t:
    paste_at_section_end(7, 'Leakage paths as parallel reluctances', _t,
                         'CH07 fold leakage inductance')
_b = cut_merged(7, 'permeance viewpoint', 'CH07 extract permeance')
if _b:
    insert_section_at_end(7, 'Common errors clinic',
                          'Permeance viewpoint `[Advanced Extension]`', _b,
                          'CH07 permeance heading')
insert_heading_before(7, 'Stored energy: `W = ½L1i1²',
                      'Stored energy in coupled coils', 'CH07 stored energy heading')
insert_heading_before(7, 'Loop area (B vs H axes)',
                      'Hysteresis loop reading', 'CH07 hysteresis heading')
insert_heading_before(7, 'High-μ enclosures shunt stray flux',
                      'Magnetic shielding and core technologies', 'CH07 shielding heading')
insert_heading_before(7, 'Two parallel conductors 0.1 m apart',
                      'Force between conductors', 'CH07 force heading')
insert_heading_before(7, 'Magnet MMF source behaviour differs',
                      'Permanent magnet load lines', 'CH07 magnet heading')
insert_heading_before(7, 'Flux bulges outward at gap edges',
                      'Gap fringing', 'CH07 fringing heading')
delete_para(7, 'Core windows (the empty spaces coils occupy)',
            'CH07 delete core windows para')

# ================= CH08 (8.8) =================
insert_heading_before(8, 'Distribution transformers stay energised 24 hours.',
                      'All-day efficiency', 'CH08 all-day heading')
_b = cut_merged(8, 'Inrush awareness', 'CH08 extract inrush')
if _b:
    insert_section_at_end(8, 'Common errors clinic',
                          'Magnetising inrush awareness `[Advanced Extension]`',
                          _b, 'CH08 inrush heading')
_b = cut_merged(8, 'Parallel operation conditions', 'CH08 extract parallel')
if _b:
    insert_section_at_end(8, 'Common errors clinic',
                          'Parallel operation conditions `[Advanced Extension]`',
                          _b, 'CH08 parallel heading')
_b = cut_merged(8, 'impedance voltage language', 'CH08 extract %Z language')
if _b:
    insert_section_at_end(8, 'Common errors clinic',
                          'Percent impedance as voltage', _b, 'CH08 %Z heading')
_t = cut_para(8, 'Percent impedance is simultaneously a regulation figure',
              'CH08 cut %Z fault para', skip_if_in='Percent impedance as voltage')
if _t:
    paste_at_section_end(8, 'Percent impedance as voltage', _t,
                         'CH08 fold %Z fault into %Z language')
insert_heading_before(8, 'Three-phase units connect windings star',
                      'Three-phase connections and vector groups', 'CH08 connections heading')
insert_heading_before(8, 'Insulation life halves roughly',
                      'Cooling classes and insulation life', 'CH08 cooling heading')
_t = cut_para(8, 'Nameplate kVA assumes declared ambient',
              'CH08 cut overload para', skip_if_in='Cooling classes and insulation life')
if _t:
    paste_at_section_end(8, 'Cooling classes and insulation life', _t,
                         'CH08 fold overload into cooling')
insert_heading_before(8, 'Transformers slightly misset ratio',
                      'Tap changers', 'CH08 taps heading')
delete_para(8, 'Core laminations change dimensions cyclically',
            'CH08 delete magnetostriction para')

# ================= CH09 (9.7) =================
insert_heading_before(9, '**Worked Example 9.8 — terminal droop.**',
                      'Terminal droop worked', 'CH09 droop heading')
_b = cut_merged(9, 'Commutation awareness', 'CH09 extract commutation')
if _b:
    insert_section_at_end(9, 'Common errors clinic',
                          'Commutation and commutator care', _b,
                          'CH09 commutation heading')
_b2 = cut_merged(9, 'commutator maintenance signals', 'CH09 extract commutator care')
if _b2:
    paste_at_section_end(9, 'Commutation and commutator care', _b2,
                         'CH09 fold maintenance into commutation')
insert_heading_before(9, 'Shunt: droop (Section',
                      'Compounding external characteristics', 'CH09 compounding heading')
insert_heading_before(9, 'Dynamic braking: disconnect armature',
                      'Braking methods', 'CH09 braking heading')
insert_heading_before(9, 'Direct loading wastes power in the load bank.',
                      'Efficiency test methods', 'CH09 efficiency tests heading')
insert_heading_before(9, 'Starter steps bound current',
                      'Starter steps and protection', 'CH09 starter heading')
insert_heading_before(9, 'Load current mmf distorts',
                      'Armature reaction', 'CH09 armature reaction heading')

# ================= CH10 (10.8) =================
insert_heading_before(10, 'For a cage rotor with resistance',
                      'Torque-slip shape and breakdown', 'CH10 torque-slip heading')
insert_heading_before(10, '| Method | Line current |',
                      'Starting methods compared', 'CH10 starting compared heading')
_t = cut_para(10, 'DOL inrush of 5–7× full-load current decays',
              'CH10 cut DOL inrush para', skip_if_in='Starting methods compared')
if _t:
    paste_at_section_end(10, 'Starting methods compared', _t,
                         'CH10 fold inrush into starting compared')
_b = cut_merged(10, 'speed reading as diagnostics', 'CH10 extract diagnostics')
if _b:
    insert_section_at_end(10, 'Common errors clinic',
                          'Speed reading as diagnostics', _b, 'CH10 diagnostics heading')
_t = cut_para(10, 'Full-load speed on the plate (1440 rpm class)',
              'CH10 cut nameplate para', skip_if_in='Speed reading as diagnostics')
if _t:
    paste_at_section_end(10, 'Speed reading as diagnostics', _t,
                         'CH10 fold nameplate into diagnostics')
delete_merged(10, 'Single-phase starting methods',
              'CH10 delete single-phase clinic duplicate')
insert_heading_before(10, 'Slip rings bring rotor resistance',
                      'Slip-ring rotor control', 'CH10 slip-ring heading')
insert_heading_before(10, 'Induction single-phase types (Section',
                      'Single-phase starting methods', 'CH10 single-phase heading')
insert_heading_before(10, 'Thermal overload relays emulate',
                      'Motor protection functions', 'CH10 protection heading')
insert_heading_before(10, 'Skin effect (Worked Example 10.5',
                      'Skin effect and deep-bar rotors', 'CH10 skin heading')
delete_para(10, 'Torque-slip curves show a saddle',
            'CH10 delete cogging para')
insert_heading_before(10, 'Induction efficiency peaks near 70–80 percent',
                      'Part-load efficiency and motor sizing', 'CH10 part-load heading')
insert_heading_before(10, 'Starting-to-rated torque ratios',
                      'Breakaway and pull-up torque', 'CH10 breakaway heading')
_t = cut_para(10, 'Run-up time follows inertia times speed change',
              'CH10 cut run-up para', skip_if_in='Starting methods compared')
if _t:
    paste_at_section_end(10, 'Starting methods compared', _t,
                         'CH10 fold run-up into starting compared')
_t = cut_para(10, 'At s = 1 the ladder ends:',
              'CH10 cut locked-rotor para', skip_if_in='slip ladder at fixed gap power')
if _t:
    paste_at_section_end(10, 'slip ladder at fixed gap power', _t,
                         'CH10 fold locked-rotor into slip ladder')

# ================= CH11 (11.4) =================
insert_heading_before(11, '**Worked Example 11.4 — generated emf',
                      'Generated emf worked', 'CH11 generated emf heading')
_b = cut_merged(11, 'Hunting and damping', 'CH11 extract hunting')
if _b:
    insert_section_at_end(11, 'Common errors clinic', 'Hunting and damping',
                          _b, 'CH11 hunting heading')
_t = cut_para(11, 'Synchronous steady state admits zero slip',
              'CH11 cut slip-language para', skip_if_in='Hunting and damping')
if _t:
    paste_at_section_end(11, 'Hunting and damping', _t,
                         'CH11 fold slip language into hunting')
delete_merged(11, 'BLDC and PMSM awareness', 'CH11 delete BLDC clinic duplicate')
delete_merged(11, 'black-start awareness', 'CH11 delete black-start clinic duplicate')
delete_merged(11, 'starting pull-in conditions',
              'CH11 delete pull-in clinic duplicate')
insert_heading_before(11, '**Worked Example 11.5 — poles fix the prime mover.**',
                      'Synchronous speed by pole count', 'CH11 pole count heading')
_t = cut_para(11, 'Synchronous speeds at 50 Hz by pole count:',
              'CH11 cut pole speeds para', skip_if_in='Synchronous speed by pole count')
if _t:
    paste_at_section_end(11, 'Synchronous speed by pole count', _t,
                         'CH11 fold pole speeds')
insert_heading_before(11, '**Worked Example 11.7 — step angle arithmetic.**',
                      'Stepper steps worked', 'CH11 stepper steps heading')
insert_heading_before(11, 'Series-wound commutator motor with laminated',
                      'Universal motor on AC', 'CH11 universal heading')
insert_heading_before(11, 'Servo = motor plus position sensor',
                      'Servo systems', 'CH11 servo heading')
insert_heading_before(11, 'Brushless DC: stator windings energised',
                      'Brushless DC drives', 'CH11 BLDC heading')
insert_heading_before(11, 'Reluctance torque arises from rotor anisotropy',
                      'Reluctance torque', 'CH11 reluctance heading')
insert_heading_before(11, '| Need | Usual choice | Why |',
                      'Motor selection matrix', 'CH11 selection heading')
_t = cut_para(11, 'DC shunt: near-constant, field weakening upward',
              'CH11 cut speed-refs para', skip_if_in='Motor selection matrix')
if _t:
    paste_at_section_end(11, 'Motor selection matrix', _t,
                         'CH11 fold speed refs into selection')
insert_heading_before(11, 'Grid electricity still comes overwhelmingly',
                      'Generation mix and inertia', 'CH11 generation heading')
insert_heading_before(11, 'Synchronising a generator to a live bus demands',
                      'Synchronising conditions', 'CH11 synchronising heading')
_t = cut_para(11, 'Universal motors win handheld tools and appliances',
              'CH11 cut universal-wins para', skip_if_in='Motor selection matrix')
if _t:
    paste_at_section_end(11, 'Motor selection matrix', _t,
                         'CH11 fold universal-wins into selection')
insert_heading_before(11, 'Static exciters rectify AC auxiliary',
                      'Exciters and automatic voltage regulators', 'CH11 exciter heading')
insert_heading_before(11, '**Worked Example 11.12 — margin at thirty degrees.**',
                      'Pull-out margin worked', 'CH11 margin heading')
insert_heading_before(11, 'Grid restoration energises blocks from hydro',
                      'Black-start awareness', 'CH11 black-start heading')
insert_heading_before(11, '**Worked Example 11.14 — pf 0.9 leading duty.**',
                      'Leading-pf motor duty worked', 'CH11 leading-pf heading')
insert_heading_before(11, 'Pull-in to synchronism after damper-cage',
                      'Pull-in to synchronism', 'CH11 pull-in heading')

# ================= CH12 (12.7) =================
insert_heading_before(12, '**Worked Example 12.10 — inverse-square illumination.**',
                      'Inverse-square illuminance worked', 'CH12 inverse-square heading')
delete_para(12, 'Copper loop resistance:', 'CH12 delete copper loop para')
_b = cut_merged(12, 'Earthing resistance awareness', 'CH12 extract earthing')
if _b:
    insert_section_at_end(12, 'Common errors clinic', 'Earthing resistance awareness',
                          _b, 'CH12 earthing heading')
_b = cut_merged(12, 'estimating format recap', 'CH12 extract estimating')
if _b:
    insert_section_at_end(12, 'Common errors clinic', 'Estimating format recap',
                          _b, 'CH12 estimating heading')
insert_heading_before(12, '**Worked Example 12.12 — revolutions to kilowatts.**',
                      'Energy meter revolutions worked', 'CH12 revolutions heading')
insert_heading_before(12, '**Worked Example 12.13 — percentage error.**',
                      'Percentage error worked', 'CH12 pct error heading')
insert_heading_before(12, 'Isolation, locking, proving dead',
                      'Safe isolation sequence', 'CH12 safety heading')
insert_heading_before(12, 'Energy charges bill kWh consumed',
                      'Tariffs and load factor', 'CH12 tariffs heading')
insert_heading_before(12, 'Megohmmeters test insulation resistance',
                      'Insulation resistance testing', 'CH12 insulation heading')
insert_heading_before(12, '**Worked Example 12.22 — burden budget.**',
                      'CT burden budget worked', 'CH12 burden heading')
insert_heading_before(12, '**Worked Example 12.26 — two minutes of revolutions.**',
                      'Two-minute energy count worked', 'CH12 two-minute heading')

# ================= APP A (A.5) =================
insert_heading_before('A', '**Worked Example A.5 — divider bias point.**',
                      'Divider bias worked', 'AppA divider heading')
_b = cut_merged('A', 'Bridge usage guidance', 'AppA extract bridge usage')
if _b:
    insert_section_at_end('A', 'Common errors clinic', 'How to use this appendix',
                          _b, 'AppA how-to heading')
_b = cut_merged('A', 'Temperature sensitivity awareness', 'AppA extract temp sensitivity')
if _b:
    insert_section_at_end('A', 'Common errors clinic',
                          'Temperature sensitivity and diode drift', _b,
                          'AppA temperature heading')
_b2 = cut_merged('A', 'diode temperature drift quantified', 'AppA extract diode drift')
if _b2:
    paste_at_section_end('A', 'Temperature sensitivity and diode drift', _b2,
                         'AppA fold diode drift into temperature')
for _frag, _ttl, _lab in [
        ('comparator versus amplifier', 'Comparator versus amplifier', 'comparator'),
        ('transistor ratings landscape', 'Transistor ratings landscape', 'ratings'),
        ('rail headroom bookkeeping', 'Rail headroom bookkeeping', 'rail headroom'),
        ('differential amplifier idea', 'Differential amplifier idea', 'diff amp'),
        ('gain-bandwidth intuition', 'Gain-bandwidth intuition', 'gain-bandwidth')]:
    _b = cut_merged('A', _frag, f'AppA extract {_lab}')
    if _b:
        insert_section_at_end('A', 'Common errors clinic', _ttl, _b,
                              f'AppA {_lab} heading')
insert_heading_before('A', 'CMOS: complementary MOSFETs',
                      'Logic families: CMOS and TTL', 'AppA logic families heading')
insert_heading_before('A', 'LED forward voltage depends',
                      'LEDs, photodiodes and optoisolators', 'AppA LED heading')
insert_heading_before('A', 'Enumerate all input combinations',
                      'Combinational logic essentials', 'AppA logic essentials heading')
insert_heading_before('A', 'The same BJT serves two masters.',
                      'Transistor as a switch', 'AppA BJT switch heading')
insert_heading_before('A', 'Resistive sensor → divider',
                      'Sensor signal chains', 'AppA sensor chains heading')
insert_heading_before('A', '**Worked Example A.16 — bias stiffness check.**',
                      'Bias stiffness check', 'AppA bias stiffness heading')
insert_heading_before('A', '**Worked Example A.19 — two inputs, one output.**',
                      'Summer and buffer worked', 'AppA summer buffer heading')

# ================= renumber + budgets + sweep =================
SWEEP_LABELS = set()
for _lab in PARENTS:
    _n, _changed = renumber_zone(_lab)
    if _changed:
        SWEEP_LABELS.add(_lab)
    print(f'  zone {_lab}: {_n} subsections; deleted words {DELETED[_lab]} (budget {BUDGET[_lab]})')
    assert DELETED[_lab] <= BUDGET[_lab], \
        f'{_lab} deletion budget exceeded: {DELETED[_lab]} > {BUDGET[_lab]}'

# book-wide heading capitalization (sentence case first letter)
for _f in sorted(glob.glob(f'{D}/*.md')):
    _lines = load(_f).splitlines()
    _changed = False
    for _i, _l in enumerate(_lines):
        _m = re.match(r'^(#{2,4} (?:\S*\d\S*|NEW) )([a-z])(.*)$', _l)
        if _m:
            _lines[_i] = _m.group(1) + _m.group(2).upper() + _m.group(3)
            _changed = True
    if _changed:
        save(_f, "\n".join(_lines) + "\n")
        applied.append(f'{_f.split("/")[-1][:14]} heading capitalization')
        print(f'  applied: {_f.split("/")[-1][:14]} heading capitalization')

# generic section-ref sweep using old->new maps (heading lines excluded).
# Gated to labels whose numbering actually changed this run, so reruns are
# stable (a second sweep would otherwise chain-map new numbers again).
for _f in sorted(glob.glob(f'{D}/*.md')):
    _lines = load(_f).splitlines()
    _changed = False
    for _lab in SWEEP_LABELS:
        _mp = MAPS[_lab]
        _parent = PARENTS[_lab]

        def _sub(m, _mp=_mp):
            _num = int(m.group(3))
            return m.group(1) + m.group(2) + '.' + str(_mp.get(_num, _num))

        def _sub2(m, _mp=_mp):
            _num = int(m.group(2))
            return m.group(1) + '.' + str(_mp.get(_num, _num))

        _pat = re.compile(r'(Sections? )(' + re.escape(_parent) + r')\.(\d+)')
        _pat2 = re.compile(r'(?<=and )(' + re.escape(_parent) + r')\.(\d+)')
        for _i, _l in enumerate(_lines):
            if _l.startswith('#'):
                continue
            _nl = _pat2.sub(_sub2, _pat.sub(_sub, _l))
            if _nl != _l:
                _lines[_i] = _nl
                _changed = True
    if _changed:
        save(_f, "\n".join(_lines) + "\n")
        applied.append(f'{_f.split("/")[-1][:14]} ref sweep')
        print(f'  applied: {_f.split("/")[-1][:14]} ref sweep')

# ================= Phase 2: CH12 P12.12 + Ex12.7 Step 4 + ExA.17 =================
rep(ch(12),
    '- **P12.12** A 50 mV, 1 mA movement (`Rm = 50 Ω`) is to measure 5 A full-scale. Find the shunt resistance and the shunt dissipation at full scale. `[B]`',
    '- **P12.12** A 50 Ω, 1 mA PMMC movement is extended to a dual-range voltmeter covering 10 V and 50 V full-scale. Find the series multiplier resistance for each range and the voltmeter sensitivity in Ω/V. `[B]`',
    'CH12 P12.12 replaced with dual-range voltmeter')
rep(ch(12),
    'but 2.48 A never trips a 32 A overcurrent device, so 225 V persists indefinitely. At 10 Ω the 19.3 A fault trips a 30 mA RCD in tens of milliseconds, cutting exposure time.',
    'but neither 2.48 A nor 19.3 A trips a 32 A overcurrent device, so 191–225 V touch voltage persists indefinitely without an RCD. Both TT fault currents trip a 30 mA RCD in tens of milliseconds, cutting exposure time to a survivable minimum.',
    'Ex12.7 Step 4 tightened (neither trips MCB, both trip RCD)')
if 'Unbypassed degeneration gain:' in load(app('A')):
    print('  skip (done): ExA.17 explicit degeneration gain step')
elif True:
    rep(app('A'),
    '3. Same degeneration resistor that collapsed gain twenty-fold (Example A.14: −88 → −4.4444) raises input resistance twenty-fold. Gain-bandwidth-stability trades are one resistor deep.',
    '3. Unbypassed degeneration gain: `Av = −RC/(re\' + RE) = −2200/(25 + 470) = −4.4444` — the same (re\' + RE) = 495 Ω term that raised Rin(base) to 49500 Ω in step 2 collapses the fully bypassed gain (−RC/re\' = −2200/25 = −88) twenty-fold.\n\n4. Same degeneration resistor that collapsed gain twenty-fold (Example A.14: −88 → −4.4444) raises input resistance twenty-fold. Gain-bandwidth-stability trades are one resistor deep.',
    'ExA.17 explicit degeneration gain step')
rep(app('A'),
    '4. Stage input resistance puts the bias divider',
    '5. Stage input resistance puts the bias divider',
    'ExA.17 step renumber 4->5')
rep(app('A'),
    '5. Design moral: bypass capacitors buy gain with input loading.',
    '6. Design moral: bypass capacitors buy gain with input loading.',
    'ExA.17 step renumber 5->6')

# ================= Phase 2: Appendix C repairs =================
pc = app('C')
rep(pc, '90782.8 W/rad', '90774.3072 W/rad',
    'AppC P11.18 Step 2 value fixed')
rep(pc,
    '1. Formula: Underdamped current `i = e^(−αt)(A·cos ωdt + B·sin ωdt)`. With `i(0) = 0` the cosine coefficient is zero; the answer `A = −0.5 A` here is the sine coefficient, fixed by the slope condition `di/dt(0+) = −vC(0)/L = −150 A/s` divided by `ωd = 300 rad/s`.',
    '1. Formula: Underdamped current `i(t) = e^(−αt)(C1·cos ωdt + A·sin ωdt)`. With `i(0) = 0` the cosine coefficient vanishes (`C1 = 0`); `A = −0.5 A` is the sine coefficient, fixed by the slope condition `di/dt(0+) = −vC(0)/L = −150 A/s` divided by `ωd = 300 rad/s`.',
    'AppC P3.16 C1 naming collision removed')
for _old, _lab in [
    ('1. Formula: `R2 = R1[1 + α(T2 − T1)]` for copper.\n2. Substitution: `10 × [1 + 0.00393 × 55] = 12.1615 Ω`\n',
     'AppC P1.13 stale pair deleted'),
    ('1. Formula: Short A to ground: branch currents `12/2 + 6/1` sum into the short; Rth by deactivation: `2∥1∥4`.\n2. Substitution: `Isc = 6 + 6 = 12 A`; `Rth = 1/(1/2 + 1 + 1/4) = 0.5714 Ω`\n',
     'AppC P2.12 stale pair deleted'),
    ('1. Formula: `α = R/2L`; `ω0 = 1/√(LC)`; `ωd = √(ω0² − α²)` (α < ω0: underdamped).\n2. Substitution: `α = 100/0.4 = 250`; `ω0 = 1/√(0.2×50×10⁻⁶) = 316.2278`; `ωd = √(100000 − 62500) = 193.6492`\n',
     'AppC P3.15 stale pair deleted'),
    ('1. Formula: Stored energy `W = ½·L·i²` with L from Example 7.3 (2.0106 H).\n2. Substitution: `W = 0.5 × 2.0106 × 2² = 4.0212 J`\n',
     'AppC P7.17 stale pair deleted'),
    ('1. Formula: Back-EMF equation: `Ia = (V − Eb)/Ra`.\n2. Substitution: `Eb = 230 − 20×0.4 = 222.0000 V`; `kΦ = 1.7666`; `T = 35.3326 N·m`\n',
     'AppC P9.9 stale pair deleted'),
    ('1. Formula: Electromechanical power `Pm = Eb·Ia` at the P9.7 operating point.\n2. Substitution: `Pm = 190 × 5 = 950.0 W`\n',
     'AppC P9.10 stale pair deleted'),
    ('1. Formula: Fault loop with body in parallel with earth: `Rpar = RE∥Rbody`; `Ifault = V/(2.0 + Rpar)`; `Vtouch = Ifault·Rpar`; `Ibody = Vtouch/Rbody`.\n2. Substitution: `Rpar = 19.6078 Ω`; `Ifault = 10.6443 A`; `Vtouch = 208.7114 V`; `Ibody = 208.71 mA`\n',
     'AppC P12.14 stale pair deleted')]:
    _t = load(pc)
    if _old in _t:
        save(pc, _t.replace(_old, ''))
        applied.append(_lab)
        print(f'  applied: {_lab}')
    else:
        print(f'  skip (done): {_lab}')
# P12.12 AppC entry: replace whole entry (both stale pairs) with new voltmeter solution
_t = load(pc)
_NEW1212 = ('- **P12.12**: Rmult(10 V) = 9950 Ω, Rmult(50 V) = 49950 Ω, sensitivity = 1000 Ω/V\n'
            '1. Formula: Total resistance `Rtot = Vrange/Ig`; multiplier `Rmult = Rtot − Rm`; sensitivity `S = 1/Ig` Ω/V.\n'
            '2. Substitution: `Rtot(10 V) = 10/0.001 = 10000 Ω`, `Rmult = 10000 − 50 = 9950 Ω`; '
            '`Rtot(50 V) = 50/0.001 = 50000 Ω`, `Rmult = 49950 Ω`; `S = 1/0.001 = 1000 Ω/V`')
if _NEW1212 not in _t:
    _m = re.search(r'(?m)^- \*\*P12\.12\*\*: .*?(?=^- \*\*P12\.)', _t, re.S)
    assert _m, 'AppC P12.12 entry not found'
    _t = _t[:_m.start()] + _NEW1212 + '\n' + _t[_m.end():]
    save(pc, _t)
    applied.append('AppC P12.12 entry replaced')
    print('  applied: AppC P12.12 entry replaced')
else:
    print('  skip (done): AppC P12.12 entry')
# PA.11-PA.14 formula blocks
for _old, _new, _lab in [
    ('- **PA.11** -1.5000 V',
     '- **PA.11**: -1.5000 V\n'
     '1. Formula: Summing amplifier `vo = −(RF/R1)V1 − (RF/R2)V2` (virtual earth).\n'
     '2. Substitution: `vo = −(10/10)(1) − (10/10)(0.5) = −1.5000 V`',
     'AppC PA.11 formula block added'),
    ('- **PA.12** RL,min = 79.6875 Ω',
     '- **PA.12**: RL,min = 79.6875 Ω\n'
     '1. Formula: Series current `Is = (Vs − Vz)/Rs`; the zener keeps at least `Iz,min`, so `IL,max = Is − Iz,min` and `RL,min = Vz/IL,max`.\n'
     '2. Substitution: `Is = (12 − 5.1)/100 = 0.069 A`; `IL,max = 0.069 − 0.005 = 0.064 A`; `RL,min = 5.1/0.064 = 79.6875 Ω`',
     'AppC PA.12 formula block added'),
    ('- **PA.13** -2.0000 V',
     '- **PA.13**: -2.0000 V\n'
     '1. Formula: Differentiator `vo = −RC·dvin/dt` (constant input slope).\n'
     '2. Substitution: slope `2 V/ms = 2000 V/s`; `vo = −(10000 × 0.1×10⁻⁶) × 2000 = −2.0000 V`',
     'AppC PA.13 formula block added'),
    ('- **PA.14** 103.1864 V',
     '- **PA.14**: 103.1864 V\n'
     '1. Formula: Half-wave average with diode drop `Vdc ≈ Vm/π − VD/2`.\n'
     '2. Substitution: `Vm = 325.2691 V` (230√2 peak); `Vdc ≈ 325.2691/π − 0.7/2 = 103.5364 − 0.35 = 103.1864 V`',
     'AppC PA.14 formula block added')]:
    rep(pc, _old, _new, _lab)
# colon normalization across C.2
_t = load(pc)
_n_t, _nsub = re.subn(r'(?m)^(- \*\*(?:P\d+\.\d+|PA\.\d+)\*\*)(?!:)\s', r'\1: ', _t)
if _nsub:
    save(pc, _n_t)
    applied.append(f'AppC C.2 colon normalization ({_nsub} entries)')
    print(f'  applied: AppC C.2 colon normalization ({_nsub} entries)')
# C.1 ASCII tokens -> Unicode
for _old, _new, _lab in [
    ('`R=rho l/A`', '`R=ρl/A`', 'C.1 rho -> ρ'),
    ('`μ=μ0 mu_r`', '`μ=μ0μr`', 'C.1 mu_r -> μr'),
    ('`eta=Pout/(Pout+Pcore+x^2 Pcu_FL)`', '`η=Pout/(Pout+Pcore+x^2 Pcu_FL)`', 'C.1 eta -> η'),
    ('`IC=beta IB`', '`IC=βIB`', 'C.1 beta -> β'),
    ('`R_eq=sum R`', '`R_eq=ΣR`', 'C.1 sum R -> ΣR'),
    ('`G_eq=sum G`', '`G_eq=ΣG`', 'C.1 sum G -> ΣG'),
    ('`R% cos(φ) +/- X% sin(φ)`', '`R% cos(φ) ± X% sin(φ)`', 'C.1 +/- -> ±')]:
    rep(pc, _old, _new, _lab)
# move Wheatstone + touch bullets into Chapter 12 C.1 section (line-based)
_t = load(pc)
_BULLETS = ['- Wheatstone bridge: balance `R1/R2 = R3/Rx`, so `Rx = R2·R3/R1`.',
            '- Touch voltage (body in parallel with earth): `Vtouch = Ifault × (RE ∥ Rbody)`, `Ibody = Vtouch/Rbody`.']
_lines = _t.splitlines()
_h12 = next((i for i, _l in enumerate(_lines) if _l.startswith('### Chapter 12')), None)
_hA = next((i for i, _l in enumerate(_lines) if _l.startswith('### Appendix A')), None)
_inside = (_h12 is not None and _hA is not None
           and any(_b in _lines[_h12:_hA] for _b in _BULLETS))
if not _inside:
    _lines = [_l for _l in _lines if _l not in _BULLETS]
    _hA = next(i for i, _l in enumerate(_lines) if _l.startswith('### Appendix A'))
    _ins = _BULLETS + ['']
    _lines[_hA:_hA] = _ins
    save(pc, "\n".join(_lines) + "\n")
    applied.append('AppC Wheatstone/touch bullets moved into Ch12 C.1')
    print('  applied: AppC Wheatstone/touch bullets moved into Ch12 C.1')
else:
    print('  skip (done): AppC bullets already in Ch12')
# script18 P12.12 entry sync
_s18 = 'scripts/18_expand_appendix_c.py'
_t18 = load(_s18)
if "'P12.12': ('`Rsh = Rm/(n−1)`" in _t18:
    _m = re.search(r"    'P12\.12': \(.*?\n.*?\n", _t18, re.S)
    assert _m, 'script18 P12.12 block not found'
    _new18 = ("    'P12.12': ('`Rtot = Vrange/Ig`; `Rmult = Rtot − Rm`; `S = 1/Ig` Ω/V.',\n"
              "               '`Rtot(10 V) = 10/0.001 = 10000 Ω`, `Rmult = 9950 Ω`; `S = 1000 Ω/V`'),\n")
    # keep original trailing structure: replace matched 2-line entry plus its continuation lines if any
    save(_s18, _t18[:_m.start()] + _new18 + _t18[_m.end():])
    applied.append('script18 P12.12 entry replaced')
    print('  applied: script18 P12.12 entry replaced')
else:
    print('  skip (done): script18 P12.12')
# regenerate Worked Example Index from final draft headings
def _ex_count(path):
    return len(re.findall(r'(?m)^\*\*Worked Example ', load(path)))


_idx_parts = []
for _n in range(13):
    _c = _ex_count(ch(_n))
    if _c:
        _idx_parts.append(f'CH{_n:02d}: Worked Examples {_n}.1–{_n}.{_c} ({_c}).')
_ca = _ex_count(app('A'))
if _ca:
    _idx_parts.append(f'Appendix A: Worked Examples A.1–A.{_ca} ({_ca}).')
_cb = _ex_count(app('B'))
if _cb:
    _idx_parts.append(f'Appendix B: Worked Examples B.1–B.{_cb} ({_cb}).')
_tpc = load(pc)
_nqc = len(re.findall(r'(?m)^\*\*QC\d+', _tpc))
if _nqc:
    _idx_parts.append(f'Appendix C: QC1–QC{_nqc} ({_nqc}).')
_INDEX_TXT = ' '.join(_idx_parts) + '\nNumbering is continuous within each file; use find-on-page in the PDF for any value.'
_i0 = _tpc.index('CH00: Worked Examples')
_i1 = _tpc.index('use find-on-page in the PDF for any value.') + \
    len('use find-on-page in the PDF for any value.')
if _tpc[_i0:_i1] != _INDEX_TXT:
    save(pc, _tpc[:_i0] + _INDEX_TXT + _tpc[_i1:])
    applied.append(f'Worked Example Index regenerated ({_nqc} QC drills)')
    print('  applied: Worked Example Index regenerated')
else:
    print('  skip (done): Worked Example Index')

# ================= Phase 4: exam-cram regex sweep =================
EXAM_REPS = [
    (app('A'), 'AICTE pairs Basic Electrical Engineering with Basic Electronics companions.\n',
     '', 'AppA AICTE sentence removed'),
    (app('A'), 'Exam scope still follows their own university tag.',
     'Assessment scope still follows their own university tag.', 'AppA bridge-usage exam rewrite'),
    (pc, 'That order prevents most examination losses.',
     'That order prevents most avoidable errors.', 'AppC examination losses rewrite'),
    (pc, 'This loop converts reading time into examination readiness efficiently.',
     'This loop converts reading time into assessment readiness efficiently.', 'AppC examination readiness rewrite'),
    (pc, 'any examination answer computed by a second route in the margin is nearly error-proof.',
     'any answer computed by a second route in the margin is nearly error-proof.', 'AppC cross-check habit rewrite'),
    (pc, '### Pre-examination checklist', '### Pre-assessment checklist',
     'AppC checklist heading renamed'),
    (ch(0), 'Arithmetic slips, not method slips, cost marks here.',
     'Arithmetic slips, not method slips, dominate errors here.', 'CH00 cost marks rewrite'),
    (ch(2), '### 2.10.7 Solving strategy for examinations',
     '### 2.10.7 Problem-solving strategy', 'CH02 heading renamed'),
    (ch(2), "Power balance is the examiner's favourite trap and the student's best audit.",
     "Power balance is the classic trap and the student's best audit.", 'CH02 examiner trap rewrite'),
    (ch(4), 'State the frequency with every impedance in examinations.',
     'State the frequency with every impedance, every time.', 'CH04 freq examinations rewrite'),
    (ch(4), 'Examination arithmetic mirrors the tariff logic:',
     'Tariff arithmetic mirrors the same logic:', 'CH04 tariff arithmetic rewrite'),
    (ch(4), 'but examinations without calculators reward this manual route.',
     'but the manual route remains worth practising.', 'CH04 calculators rewrite'),
    (ch(4), 'is the classic zero-mark error', 'is the classic error', 'CH04 zero-mark rewrite'),
    (ch(4), 'Examinations rarely require loci, but the picture disciplines every phasor answer.',
     'Locus sketching is rarely required, but the picture disciplines every phasor answer.', 'CH04 loci rewrite'),
    (ch(5), 'causes most AC examination errors.', 'causes most AC errors.', 'CH05 examination errors rewrite'),
    (ch(5), 'the expected examination verification.', 'the expected cross-check.', 'CH05 verification rewrite'),
    (ch(6), 'is the classic examination trap.', 'is the classic trap.', 'CH06 examination trap rewrite'),
    (ch(6), 'remains examination core because', 'remains core material because', 'CH06 examination core rewrite'),
    (ch(6), 'Examination method: convert, solve per-phase,',
     'Working method: convert, solve per-phase,', 'CH06 examination method rewrite'),
    (ch(8), 'Examiners typically demand η at two loads plus xmax. Compute all three; the set cross-validates itself.',
     'Compute η at two loads plus xmax; the set cross-validates itself.', 'CH08 examiners rewrite'),
    (ch(8), 'BEE examinations pair regulation and fault division in single questions.',
     'Regulation and fault division pair naturally in single questions.', 'CH08 BEE examinations rewrite'),
    (ch(9), 'series knowledge remains examination core.',
     'series knowledge remains core material.', 'CH09 examination core rewrite'),
    (ch(9), 'Read the curve shape, name the compounding. Examinations ask precisely this.',
     'Read the curve shape, name the compounding.', 'CH09 examinations ask rewrite'),
    (ch(9), 'Examination answers should name the handle,',
     'A complete answer names the handle,', 'CH09 examination answers rewrite 1'),
    (ch(9), 'Examination answers state the saturation assumption',
     'Complete answers state the saturation assumption', 'CH09 examination answers rewrite 2'),
    (ch(9), 'Examiners swap modes mid-question.',
     'Mode swaps mid-question are common.', 'CH09 examiners swap rewrite'),
    (ch(10), 'Examination expectations: state 1/3 ratios',
     'Standard expectations: state 1/3 ratios', 'CH10 expectations rewrite'),
    (ch(10), 'Selection table examinations expect: application → type → reason.',
     'Selection tables answer directly: application → type → reason.', 'CH10 selection rewrite'),
    (ch(10), 'any disagreement in examination answers signals an arithmetic slip.',
     'any disagreement signals an arithmetic slip.', 'CH10 disagreement rewrite'),
    (ch(10), 'So should every examination candidate.',
     'So should every practitioner.', 'CH10 candidate rewrite'),
    (ch(11), 'examinations end there.', 'the method ends there.', 'CH11 examinations end rewrite'),
    (ch(11), 'Table-reading examinations invert the matrix',
     'Table-reading questions invert the matrix', 'CH11 table-reading rewrite'),
    (ch(11), 'Examiners reverse the formula freely:',
     'The formula reverses freely:', 'CH11 examiners reverse rewrite'),
    (ch(12), 'Examination questions compute E = I/d²',
     'Standard questions compute E = I/d²', 'CH12 examination questions rewrite'),
    (ch(12), 'State the dual explicitly in examinations.',
     'State the dual explicitly in every answer.', 'CH12 dual examinations rewrite'),
]
for _p, _old, _new, _lab in EXAM_REPS:
    if _new == '':
        _t = load(_p)
        if _old in _t:
            save(_p, _t.replace(_old, ''))
            applied.append(_lab)
            print(f'  applied: {_lab}')
        else:
            print(f'  skip (done): {_lab}')
    else:
        rep(_p, _old, _new, _lab)

# ================= Phase 3: semantic cross-reference repair =================
# Draft-space anchors. Section refs use current (new) numbers; Example refs
# use draft labels (script13 renumbers to print order at build).
SEMANTIC_REPS = [
    (app('A'), 'Sensor bridges (Section A.5.24 chains)',
     'Sensor bridges (Section A.5.19 chains)', 'Sem AppA sensor chains -> A.5.19'),
    (app('A'), 'Forward voltage falls about 2 mV/°C (Section A.5.10).',
     'Forward voltage falls about 2 mV/°C (Section A.5.8).', 'Sem AppA diode drift -> A.5.8'),
    (app('A'), 'Bias stability (Section A.5.2) guarantees',
     'Bias stability (Section A.5.1) guarantees', 'Sem AppA bias stability -> A.5.1'),
    (app('A'), 'the stiff-divider rule of Section A.5.2 quantified',
     'the stiff-divider rule of Section A.5.1 quantified', 'Sem AppA stiff divider -> A.5.1'),
    (app('A'), '(Section A.5.2 divider stiffness family)',
     '(Section A.5.22 divider stiffness family)', 'Sem AppA stiffness family -> A.5.22'),
    (app('A'), 'Resistive sensor → divider (Example A.5 arithmetic)',
     'Resistive sensor → divider (Section A.5.1 divider arithmetic)',
     'Sem AppA sensor divider -> Section A.5.1'),
    (app('A'), 'Divider bias of Example A.5: `IE = 1.4053 mA`',
     'Divider bias of Section A.5.1: `IE = 1.4053 mA`', 'Sem AppA bias stiffness -> Section A.5.1'),
    (app('A'), 'Emitter degeneration trades gain for the same conservation (Example A.14 arithmetic).',
     'Emitter degeneration trades gain for the same conservation (Example A.17 arithmetic).',
     'Sem AppA degeneration Ex A.14->A.17'),
    (app('A'), '(Example A.14: −88 → −4.4444)',
     '(−88 → −4.4444, step 3)', 'Sem AppA ExA.17 self-contained cite'),
    (app('A'), 'Regulator stages (Example A.9 zener family, IC regulators beyond bridge scope)',
     'Regulator stages (Section A.1.5 zener family, IC regulators beyond bridge scope)',
     'Sem AppA zener Ex A.9 -> Section A.1.5'),
    (app('A'), 'Follower of Example A.21 (`Vin = 3.30 V`)',
     'Follower of Section A.3 (`Vin = 3.30 V`)', 'Sem AppA follower Ex -> Section A.3'),
    (app('A'),
     "Every Example A.8–A.21 output must fit inside rails minus headroom (typically 1–2 V for non-rail-to-rail devices). Summer Example A.19: −2.0000 V output on ±12 V rails leaves 10 V headroom — comfortable. Inverter Example A.20 clipping case (−15.0000 V demanded) violates headroom on both polarities' peaks.",
     "Every op-amp example output must fit inside rails minus headroom (typically 1–2 V for non-rail-to-rail devices). Summer Example A.19: −2.0000 V output on ±12 V rails leaves 10 V headroom — comfortable. The inverting-amplifier clipping cases (Section A.3) demanding −15.0000 V violate headroom on both polarities' peaks.",
     'Sem AppA rail headroom range/inverter cite'),
    (app('B'), 'sequence verification before first run (Section 6.7.3)',
     'sequence verification before first run (Section 6.7.11)', 'Sem AppB B.17.7 sequence -> 6.7.11'),
    (app('B'), 'Section 12.7.7 error language',
     'Section 12.7.9 error language', 'Sem AppB error language -> 12.7.9 (x5)'),
    (pc, 'Continuity violations at t = 0+ → Chapter 3 (Section 3.6 extended study).',
     'Continuity violations at t = 0+ → Chapter 3 clinic (Section 3.6.5).',
     'Sem AppC error index Ch3 clinic'),
    (ch(1),
     '**Engineering check:** Section 12.7.2 computed a shorter run; this longer one shows drop, not heat, becoming the binding limit.',
     '**Engineering check:** Chapter 12 wiring sizing (Section 12.4.1) computes shorter runs the same way; this longer one shows drop, not heat, becoming the binding limit.',
     'Sem CH01 feeder check -> 12.4.1'),
    (ch(4), 'because reactances scale with frequency (Section 4.8.17).',
     'because reactances scale with frequency (Section 4.8.10).', 'Sem CH04 harmonics freq scaling -> 4.8.10'),
    (ch(4), 'average-responding meters misread (Section 4.8.13).',
     'average-responding meters misread (Section 4.8.5).', 'Sem CH04 harmonics meters -> 4.8.5'),
    (ch(4), 'eddy losses scale with harmonic frequency squared (Section 7.7.3)',
     'eddy losses scale with harmonic frequency squared (Section 7.7.2)', 'Sem CH04 eddy scaling -> 7.7.2'),
    (ch(4), 'Detuning reactors in banks prevent harmonic resonance with supply inductance (Section 5.6 extended study).',
     'Detuning reactors in banks prevent harmonic resonance with supply inductance (Section 5.6.14).',
     'Sem CH04 detuning -> 5.6.14'),
    (ch(5), 'conducted-emission compliance (Section 5.6.16 filter survey).',
     'conducted-emission compliance (Section 5.6.13 filter survey).', 'Sem CH05 coupling -> filter survey 5.6.13'),
    (ch(5), 'Reflected impedance (Section 5.6 extended study) is the analysis tool',
     'Reflected impedance (Section 5.6.10) is the analysis tool', 'Sem CH05 reflected impedance -> 5.6.10'),
    (ch(5), '(Sections 5.5–5.6 extended studies hazards)',
     '(Section 5.6.14 hazards)', 'Sem CH05 drills hazards -> 5.6.14'),
    (ch(5), 'hysteresis and eddy terms (Section 7.7.3 scalings)',
     'hysteresis and eddy terms (Section 7.7.2 scalings)', 'Sem CH05 bench-Q scalings -> 7.7.2'),
    (ch(6), 'neutral current phasor sum (Section 6.7.4) handles normal cases.',
     'neutral current phasor sum (Section 6.7.2) handles normal cases.', 'Sem CH06 neutral sum -> 6.7.2'),
    (ch(6), 'Transformer vector groups (Section 8.8 extended study) embed conversion',
     'Transformer vector groups (Section 8.8.11) embed conversion', 'Sem CH06 vector groups -> 8.8.11'),
    (ch(7), 'Laminated cores interrupt eddy paths (Section 7.7.4 scaling).',
     'Laminated cores interrupt eddy paths (Section 7.7.2 scaling).', 'Sem CH07 eddy paths -> 7.7.2'),
    (ch(8), 'IS the percent impedance readout (Sections 8.8.13 and 8.8.17).',
     'IS the percent impedance readout (Sections 8.8.8 and 8.8.17).', 'Sem CH08 %Z readout -> 8.8.8'),
    (ch(8), 'fault division (Sections 8.8.13 and 8.8.17 coupling)',
     'fault division (Sections 8.8.9 and 8.8.17 coupling)', 'Sem CH08 %Z fault division -> 8.8.9'),
    (ch(8), 'Inrush (Section 8.8.7) and through-fault mechanical forces (Section 7.7.3) complete',
     'Inrush (Section 8.8.6) and through-fault mechanical forces (Section 7.7.13) complete',
     'Sem CH08 inrush/force -> 8.8.6/7.7.13'),
    (ch(8), 'Distribution transformers peak near 50 percent load (all-day duty, Section 8.8.2).',
     'Distribution transformers peak near 50 percent load (all-day duty, Section 8.8.1).',
     'Sem CH08 all-day duty -> 8.8.1'),
    (ch(8), 'Parallel operation demands identical groups (Section 8.8.3).',
     'Parallel operation demands identical groups (Section 8.8.5).', 'Sem CH08 parallel groups -> 8.8.5'),
    (ch(8), 'Nameplate kVA assumes declared ambient and cooling class (Section 8.8 extended study).',
     'Nameplate kVA assumes declared ambient and cooling class (Section 8.8.12).',
     'Sem CH08 cooling class -> 8.8.12'),
    (ch(8), 'Protection and busbar bracing (Section 7.7.3) size against this figure',
     'Protection and busbar bracing (Section 7.7.13) size against this figure',
     'Sem CH08 bracing -> 7.7.13'),
    (ch(8), 'Regulation curves (Section 8.8 extended study) quantify why taps compensate',
     'Regulation curves (Section 8.8.9) quantify why taps compensate', 'Sem CH08 OLTC regulation -> 8.8.9'),
    (ch(8), 'consistent with `xmax = 0.7746` from Section 8.8 extended study (peak η ≈ 91.17%).',
     'consistent with `xmax = 0.7746` from Section 8.8.10 (peak η ≈ 91.17%).',
     'Sem CH08 xmax -> 8.8.10'),
    (ch(8), '(Section 8.8 extended study cooling classes).', '(Section 8.8.12 cooling classes).',
     'Sem CH08 thermal life -> 8.8.12'),
    (ch(8), 'scale with current squared (Section 7.7.3 force law):',
     'scale with current squared (Section 7.7.13 force law):', 'Sem CH08 force law -> 7.7.13'),
    (ch(8), 'All-day energy consequence (Section 8.8.2 method):',
     'All-day energy consequence (Section 8.8.1 method):', 'Sem CH08 all-day method -> 8.8.1'),
    (ch(9), 'Shunt: droop (Section 9.7.2).', 'Shunt: droop (Section 9.7.1).',
     'Sem CH09 droop -> 9.7.1'),
    (ch(9), 'torque-sufficient floor (Section 9.7.3).',
     'torque-sufficient floor (Section 9.7.12).', 'Sem CH09 starter floor -> 9.7.12'),
    (ch(9), 'against field failure (Section 9.7.7 clinic).',
     'against field failure (Section 9.7.3 clinic).', 'Sem CH09 overspeed -> clinic 9.7.3'),
    (ch(9), 'speed races toward destruction (Section 9.7.7 clinic).',
     'speed races toward destruction (Section 9.7.3 clinic).', 'Sem CH09 runaway -> clinic 9.7.3'),
    (ch(9), 'sparking worsens at the commutator (Section 9.7.5),',
     'sparking worsens at the commutator (Section 9.7.4),', 'Sem CH09 sparking -> commutation 9.7.4'),
    (ch(9), 'Generator terminal droop (Section 9.7.2) deepens',
     'Generator terminal droop (Section 9.7.1) deepens', 'Sem CH09 reaction droop -> 9.7.1'),
    (ch(9), 'Hopkinson back-to-back testing (Section 9.7.17 efficiency methods)',
     'Hopkinson back-to-back testing (Section 9.7.10 efficiency methods)',
     'Sem CH09 Hopkinson -> efficiency tests 9.7.10'),
    (ch(9), 'brushgear misalignment (Section 9.7.5 identification).',
     'brushgear misalignment.', 'Sem CH09 maintenance self-ref removed'),
    (ch(10), 'collapses with frequency, Worked Example 10.5, Section 10.8.15).',
     'collapses with frequency, Worked Example 10.5, Section 10.8.13).', 'Sem CH10 inrush reactance -> skin 10.8.13'),
    (ch(10), 'current-relay changeover (Section 10.8.17) protects',
     'current-relay changeover (Section 10.8.9) protects', 'Sem CH10 changeover -> star-delta 10.8.9'),
    (ch(10), 'Induction single-phase types (Section 10.8.6) differ',
     'Induction single-phase types differ', 'Sem CH10 single-phase self-ref removed'),
    (ch(10), 'Skin effect (Worked Example 10.5, Section 10.8.15) concentrates',
     'Skin effect (Worked Example 10.5) concentrates', 'Sem CH10 skin self-ref removed'),
    (ch(10), 'Drive retrofits (Section 10.8 extended study) attack',
     'Drive retrofits attack', 'Sem CH10 drive retrofits self-ref removed'),
    (ch(10), '(Worked Example 10.5, Section 10.8.15, 25× running reactance)',
     '(Worked Example 10.5, Section 10.8.7, 25× running reactance)',
     'Sem CH10 standstill reactance -> 10.8.7'),
    (ch(10), 'clear the saddle (crawl region, Section 10.8 extended study).',
     'clear the saddle (crawl region, Section 10.8.1).', 'Sem CH10 crawl -> torque-slip 10.8.1'),
    (ch(10), 'Deep-bar transient torque curves (Section 10.8 extended study skin effect) raise',
     'Deep-bar transient torque curves (Section 10.8.13 skin effect) raise', 'Sem CH10 deep-bar -> 10.8.13'),
    (ch(10), '(constant V/f, Section 10.8 extended study).',
     '(constant V/f).', 'Sem CH10 V/f self-ref removed'),
    (ch(11), 'transient hunting (Section 11.4.3) oscillates',
     'transient hunting oscillates', 'Sem CH11 hunting self-ref removed'),
    (ch(11), '(wind turbines, Section 11.4.24 generation mix)',
     '(wind turbines, Section 11.4.15 generation mix)', 'Sem CH11 generation mix -> 11.4.15'),
    (ch(11), 'Rotor swings (hunting, Section 11.4.3) are oscillations',
     'Rotor swings (hunting, Section 11.4.4) are oscillations', 'Sem CH11 rotor swings -> hunting 11.4.4'),
    (ch(11), 'invert the matrix in Section 11.4.24:',
     'invert the matrix above:', 'Sem CH11 selection self-ref fixed'),
    (ch(11), 'exactly as Section 11.4.20 reasoned.',
     'exactly as Section 11.4.7 reasoned.', 'Sem CH11 var support -> V-curves 11.4.7'),
    (ch(11), 'Damper windings (Section 11.4.3) double as the starting cage.',
     'Damper windings (Section 11.4.4) double as the starting cage.', 'Sem CH11 damper windings -> 11.4.4'),
    (ch(11), 'sharing droop (Section 11.4.18).',
     'sharing droop (Section 11.4.6).', 'Sem CH11 governor droop -> 11.4.6'),
    (ch(11), 'Hunting (Section 11.4.3) is oscillation about whatever',
     'Hunting (Section 11.4.4) is oscillation about whatever', 'Sem CH11 hunting oscillation -> 11.4.4'),
    (ch(11), 'suppress hunting oscillations (Section 11.4.3).',
     'suppress hunting oscillations (Section 11.4.4).', 'Sem CH11 stabilisers -> 11.4.4'),
    (ch(11), 'Open-loop honesty limits (Section 11.4.8 clinic) apply',
     'Open-loop honesty limits (Section 11.4.3 clinic) apply', 'Sem CH11 open-loop -> clinic 11.4.3'),
    (ch(11), 'synthesise voltage stiffly (Section 11.4.24 exciter note).',
     'synthesise voltage stiffly (Section 11.4.19 exciter note).', 'Sem CH11 exciter note -> 11.4.19'),
    (ch(11), 'still on the stable sine slope (Section 11.4.3 hunting and damping).',
     'still on the stable sine slope (Section 11.4.4 hunting and damping).',
     'Sem CH11 sine slope -> 11.4.4'),
    (ch(11), '**Engineering check:** V-curve reading (Section 11.4.20):',
     '**Engineering check:** V-curve reading (Section 11.4.7):', 'Sem CH11 V-curve check -> 11.4.7'),
    (ch(11), '(Section 11.4.24 BLDC contrast for PM machines;',
     '(Section 11.4.12 BLDC contrast for PM machines;', 'Sem CH11 BLDC contrast -> 11.4.12'),
    (ch(12), 'Section 12.7.2 inverse-square arithmetic is the last link.',
     'Section 12.7.1 inverse-square arithmetic is the last link.', 'Sem CH12 inverse-square -> 12.7.1'),
    (ch(12), '(Section 8.8 extended study law, same chemistry).',
     '(Section 8.8.12 law, same chemistry).', 'Sem CH12 life law -> 8.8.12'),
    (ch(12), 'Never open-circuit in service (Section 12.7.10):',
     'Never open-circuit in service (Section 12.7.3 clinic):', 'Sem CH12 CT open-circuit -> clinic 12.7.3'),
    (app('A'), 'Forward voltage falls about 2 mV/°C (Section A.5.8).',
     'Forward voltage falls about 2 mV/°C.', 'Sem AppA temp drift self-ref removed'),
    (ch(5), 'Reflected impedance (Section 5.6.10) is the analysis tool',
     'Reflected impedance is the analysis tool', 'Sem CH05 reflected self-ref removed'),
    (ch(8), 'cooling class (Section 8.8.12).', 'cooling class.',
     'Sem CH08 cooling self-ref removed'),
    (ch(9), 'torque-sufficient floor (Section 9.7.12).',
     'torque-sufficient floor.', 'Sem CH09 starter self-ref removed'),
    (ch(11), '8P → 750 (Example 11.5);', '8P → 750;',
     'Sem CH11 pole speeds self-ref removed'),
    (ch(11), 'With `Pmax = 12100.7094 W` (Worked Example 11.9 single-phase skeleton):',
     'With `Pmax = 12100.7094 W`:', 'Sem CH11 Ex11.9 self-ref removed'),
    (ch(12), 'Ratio 200 (Example 12.16 class). Find',
     'Ratio 200. Find', 'Sem CH12 Ex12.16 circular self-ref removed'),
]
for _p, _old, _new, _lab in SEMANTIC_REPS:
    _exp = 5 if _lab.endswith('(x5)') else 1
    rep(_p, _old, _new, _lab, expect=_exp)

# ================= final guards =================
_EXAM = re.compile(r'(?i)\b(examin(ation|er)s?|exam\b|cost marks|zero-mark|AICTE|CSVTU)\b')
for _f in sorted(glob.glob(f'{D}/*.md')):
    _t = load(_f)
    assert '(merged)' not in _t, f'(merged) remains in {_f}'
    _hits = [l[:80] for l in _t.splitlines() if _EXAM.search(l)]
    assert not _hits, f'exam-cram hits remain in {_f}: {_hits[:3]}'
    _low = [l[:60] for l in _t.splitlines()
            if re.match(r'^### (?:\S*\d\S*|NEW) [a-z]', l)]
    assert not _low, f'lowercase headings remain in {_f}: {_low[:3]}'
print(f'\nRELEASE-CANDIDATE POLISH applied {len(applied)} edits')
for _a in applied:
    print(' -', _a)
if len(applied) < 20:
    print('NOTE: fewer than 20 edits applied (expected on idempotent reruns)')

"""Release-candidate gates RC-1..RC-4 (RC-5 = project gates + rebuild,
run separately). Exit 0 only when every check passes.

RC-1 structure: zero '(merged)', clinic sections hold clinic bullets only,
no orphan prose under '## X.Y Deep dives', no verbatim duplicate paragraphs
(>150 chars) within a chapter, no lowercase numbered headings / NEW stubs.
RC-2 Appendix C: strict sequential C.2, at most one Formula pair per entry,
SymPy-value spot checks (P12.12, P11.18, PA.11-14, P3.16), index vs actual
counts, zero raw sup/sub HTML in exported .md, zero ASCII math tokens in C.1.
RC-3 references: every Section/Example ref in print resolves; zero
self-references (a block citing its own section/example number).
RC-4: zero exam-cram regex hits in draft bodies.
"""
import glob
import re
import sys

D = '05_MANUSCRIPT_DRAFTS'
PR = '08_FINAL_BOOK_BUILD/print_ready_chapters'
fails = []


def check(cond, label):
    print(('PASS ' if cond else 'FAIL ') + label)
    if not cond:
        fails.append(label)


def load(p):
    return open(p, encoding='utf-8').read()


drafts = sorted(glob.glob(f'{D}/*.md'))

# ---- RC-1 ----
merged_hits = [(f.split('/')[-1], i + 1) for f in drafts
               for i, l in enumerate(load(f).splitlines()) if '(merged)' in l]
check(not merged_hits, f'RC1a zero (merged) blocks (hits={merged_hits[:5]})')

clinic_bad = []
orphan_bad = []
dup_bad = []
for f in drafts:
    lines = load(f).splitlines()
    # clinic purity: paragraphs inside a clinic section must be bullets
    for i, l in enumerate(lines):
        if l.startswith('### ') and 'common errors clinic' in l.lower():
            j = i + 1
            while j < len(lines) and not lines[j].startswith('#'):
                if lines[j].startswith('**Worked Example'):
                    clinic_bad.append((f.split('/')[-1], j + 1, 'worked example in clinic'))
                j += 1
            body = lines[i + 1:j]
            paras = [p for p in '\n'.join(body).split('\n\n') if p.strip()]
            for p in paras:
                ps = p.lstrip()
                # clinic-native formats: bullets, or CH00-style '**Error N:**' items
                if not (ps.startswith('- ') or ps.startswith('**Error')):
                    clinic_bad.append((f.split('/')[-1], i + 1, p.strip()[:60]))
        if re.match(r'## \S+ Deep dives', l):
            j = i + 1
            while j < len(lines) and not lines[j].startswith('### '):
                if lines[j].strip() and not lines[j].startswith('## '):
                    orphan_bad.append((f.split('/')[-1], j + 1, lines[j].strip()[:60]))
                j += 1
                if j < len(lines) and lines[j].startswith('## '):
                    break
    paras = [re.sub(r'\s+', ' ', x).strip() for x in load(f).split('\n\n')]
    seen = set()
    for para in paras:
        if len(para) > 150:
            if para in seen:
                dup_bad.append((f.split('/')[-1], para[:60]))
            seen.add(para)
check(not clinic_bad, f'RC1b clinic sections hold bullets only (bad={clinic_bad[:5]})')
check(not orphan_bad, f'RC1c zero orphans under Deep dives parents (bad={orphan_bad[:5]})')
check(not dup_bad, f'RC1d zero verbatim duplicate paragraphs >150c (bad={dup_bad[:5]})')

low_bad = [(f.split('/')[-1], i + 1, l.strip()[:60]) for f in drafts
           for i, l in enumerate(load(f).splitlines())
           if re.match(r'^### (?:\S*\d\S*|NEW) [a-z]', l) or '### NEW ' in l]
check(not low_bad, f'RC1e zero lowercase numbered headings / NEW stubs (bad={low_bad[:5]})')

# ---- RC-2 ----
pc = glob.glob(f'{D}/APP_C*.md')[0]
tpc = load(pc)
c2 = tpc.split('## C.2')[1]
entries = []
for m in re.finditer(r'(?m)^- \*\*((?:P\d+|PA)\.\d+)\*\*', c2):
    entries.append((m.group(1), m.start()))
entry_segs = []
for k, (lab, s) in enumerate(entries):
    e = entries[k + 1][1] if k + 1 < len(entries) else len(c2)
    entry_segs.append((lab, c2[s:e]))
dup_f = [lab for lab, seg in entry_segs if seg.count('1. Formula:') > 1]
check(not dup_f, f'RC2a at most one Formula pair per C.2 entry (bad={dup_f})')

# sequential per block
seq_bad = []
pat_block = re.compile(r'(?m)^### (Chapter \d+ problems|Appendix A problems)')
heads_pos = [m.start() for m in pat_block.finditer(c2)] + [len(c2)]
for bi in range(len(heads_pos) - 1):
    seg = c2[heads_pos[bi]:heads_pos[bi + 1]]
    nums = [int(m.group(1)) for m in
            re.finditer(r'(?m)^- \*\*(?:P\d+|PA)\.(\d+)\*\*', seg)]
    if nums != list(range(1, len(nums) + 1)):
        seq_bad.append((seg.splitlines()[0][:40], nums))
check(not seq_bad, f'RC2b C.2 strictly sequential 1..N per block (bad={seq_bad[:3]})')

def seg_of(lab):
    return dict(entry_segs)[lab]

check('9950 Ω' in seg_of('P12.12') and '49950 Ω' in seg_of('P12.12')
      and '1000 Ω/V' in seg_of('P12.12'), 'RC2c P12.12 voltmeter values in AppC')
p1118 = seg_of('P11.18')
check(p1118.count('90774.3072') >= 2 and '90782.8' not in tpc,
      'RC2d P11.18 header+step2 = 90774.3072, no stale 90782.8')
check(all(seg_of(f'PA.{n}').count('1. Formula:') == 1
          and seg_of(f'PA.{n}').count('2. Substitution:') == 1
          for n in (11, 12, 13, 14)), 'RC2e PA.11-PA.14 have Formula+Substitution')
check('79.6875' in seg_of('PA.12') and '-2.0000' in seg_of('PA.13')
      and '103.1864' in seg_of('PA.14'), 'RC2f PA.12/13/14 SymPy values present')
check('C1·cos' in seg_of('P3.16') and 'C1 = 0' in seg_of('P3.16'),
      'RC2g P3.16 sine coefficient naming unambiguous')

# index vs actual draft counts
def ex_count(path):
    return len(re.findall(r'(?m)^\*\*Worked Example ', load(path)))
def dpath(n):
    return glob.glob(f'{D}/CH{n:02d}*.md')[0]
im = re.search(r'(?m)^(CH\d\d: Worked Examples .*)$', tpc)
idx_bad = []
if not im:
    idx_bad.append('index line not found')
else:
    line = im.group(1)
    for m in re.finditer(r'(CH\d\d|Appendix [ABC]): Worked Examples? (?:\d+|A|B)\.1–(?:\d+|A|B)\.(\d+) \((\d+)\)', line):
        lab, last, cnt = m.group(1), int(m.group(2)), int(m.group(3))
        if lab.startswith('CH'):
            actual = ex_count(dpath(int(lab[2:])))
        elif lab == 'Appendix A':
            actual = ex_count(glob.glob(f'{D}/APP_A*.md')[0])
        elif lab == 'Appendix B':
            actual = ex_count(glob.glob(f'{D}/APP_B*.md')[0])
        else:
            continue
        if actual != cnt or actual != last:
            idx_bad.append((lab, cnt, last, actual))
    nqc = len(re.findall(r'(?m)^\*\*QC\d+', tpc))
    mq = re.search(r'Appendix C: QC1–QC(\d+) \((\d+)\)', line)
    if not mq or int(mq.group(2)) != nqc:
        idx_bad.append(('QC', mq.groups() if mq else None, nqc))
check(not idx_bad, f'RC2h Worked Example Index matches actual counts (bad={idx_bad[:5]})')

exp_md = '08_FINAL_BOOK_BUILD/Fundamentals_of_Electrical_Engineering.md'
md_txt = load(exp_md) if glob.glob(exp_md) else ''
check('<sup>' not in md_txt and '<sub>' not in md_txt,
      'RC2i zero raw sup/sub HTML in exported .md')
c1 = tpc.split('## C.2')[0]
ascii_bad = [tok for tok in ('rho', 'mu_r', 'eta', 'beta')
             if re.search(r'`[^`]*\b' + tok + r'\b', c1)]
check(not ascii_bad, f'RC2j zero raw ASCII math tokens in C.1 backticks (bad={ascii_bad})')
check('`R_eq=sum' not in c1 and '`G_eq=sum' not in c1 and '+/-' not in c1,
      'RC2k C.1 sum/+/- cleaned to Unicode')

# ---- RC-3 ----
def codeof(p):
    m = re.match(r'(CH\d\d|APP_[ABC])', p.split('/')[-1])
    return m.group(1)
heads = {}
exmap = {}
for p in sorted(glob.glob(f'{PR}/*.md')):
    code = codeof(p)
    n = 0
    for l in load(p).splitlines():
        m = re.match(r'#{2,3}\s+(\S+)\s+(.*)', l)
        if m:
            heads[(code, m.group(1))] = m.group(2).strip()
        if l.startswith('**Worked Example'):
            n += 1
            exmap[(code, n)] = l.strip()
def fc(ch):
    return 'APP_' + ch if ch in ('A', 'B', 'C') else f'CH{int(ch):02d}'
broken = []
selfrefs = []
for p in sorted(glob.glob(f'{PR}/*.md')):
    code = codeof(p)
    lines = load(p).splitlines()
    cur_sec = None
    block_ex = 0
    total_ex = 0
    for i, l in enumerate(lines):
        mh = re.match(r'#{2,3}\s+(\S+)', l)
        if mh:
            cur_sec = mh.group(1)
            block_ex = 0  # example-block scope ends at the next heading
        if l.startswith('**Worked Example'):
            total_ex += 1
            block_ex = total_ex  # print number = cumulative count in file order
        for m in re.finditer(r'(?:Section|Sections)\s+(\d+|[A-C])\.(\d+(?:\.\d+)?)', l):
            chn, num = m.group(1), m.group(2)
            if (fc(chn), f'{chn}.{num}') not in heads:
                broken.append((code, i + 1, f'Section {chn}.{num}'))
            elif f'{chn}.{num}' == cur_sec and num.count('.') == 2:
                # self-ref only at ### level (parent ## refs to own
                # subsections are ordinary forward references)
                selfrefs.append((code, i + 1, f'Section {chn}.{num}'))
        for m in re.finditer(r'(?:Worked Example|Example)\s+(\d+|[A-C])\.(\d+)', l):
            chn, num = m.group(1), int(m.group(2))
            if (fc(chn), num) not in exmap:
                broken.append((code, i + 1, f'Example {chn}.{num}'))
            elif fc(chn) == code and num == block_ex and block_ex and \
                    not l.startswith('**Worked Example'):
                selfrefs.append((code, i + 1, f'Example {chn}.{num} in own block'))
check(not broken, f'RC3a every print reference resolves (bad={broken[:5]})')
check(not selfrefs, f'RC3b zero self-references (bad={selfrefs[:5]})')

# ---- RC-4 ----
EXAM = re.compile(r'(?i)\b(examin(ation|er)s?|exam\b|cost marks|zero-mark|AICTE|CSVTU)\b')
exam_hits = [(f.split('/')[-1], i + 1, l.strip()[:70]) for f in drafts
             for i, l in enumerate(load(f).splitlines()) if EXAM.search(l)]
check(not exam_hits, f'RC4 zero exam-cram regex hits in drafts (hits={exam_hits[:5]})')

print(f'\nRC GATES: {"ALL PASS" if not fails else str(len(fails)) + " FAILURES"}')
sys.exit(1 if fails else 0)

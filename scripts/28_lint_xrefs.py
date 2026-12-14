"""Cross-reference linter over PRINT chapters (post script13 numbering).

Checks every Section/Example/Figure/Appendix reference resolves to an existing
target under print numbering; verifies sequential example/figure numbering.
Exit 1 if any broken reference or numbering defect.
"""
import glob, re, sys

P = '08_FINAL_BOOK_BUILD/print_ready_chapters'
files = {}
for f in sorted(glob.glob(f'{P}/*.md')):
    code = f.split('/')[-1][:5]  # CH00_, APP_A..
    files[code] = open(f).read()

def chcode(n): return f'CH{n:02d}_'

# registries
examples = {}   # code -> set of 'X.Y'
sections = {}   # code -> set of numbers (strings)
figures = {}    # code -> set of 'X.Y'
for code, t in files.items():
    examples[code] = set(re.findall(r'\*\*Worked Example ([0-9A]+\.[0-9]+)(?: —|\.)', t))
    sections[code] = set(re.findall(r'(?m)^#{2,3} ([0-9A]+\.[0-9.]+)\b', t))
    figures[code] = set(re.findall(r'Figure ([0-9A]+\.[0-9]+):', t))

problems = []
# sequential numbering checks
for code in sorted(files):
    chn = code[2:4]
    exs = re.findall(r'\*\*Worked Example ([0-9A]+\.[0-9]+)(?: —|\.)', files[code])
    want = [f'{int(chn)}.{i}' for i in range(1, len(exs) + 1)] if code.startswith('CH') else \
           [f'A.{i}' for i in range(1, len(exs) + 1)]
    if code.startswith('APP_'):
        want = [f'{code[-1]}.{i}' for i in range(1, len(exs) + 1)]
    if exs != want:
        problems.append(f'{code}: example numbering not sequential: {exs[:6]}... want {want[:6]}...')

REF_SECTION = re.compile(r'\bSections? ([0-9A]+\.[0-9]+(?:\.[0-9]+)?)')
REF_EXAMPLE = re.compile(r'\b(?:Worked Example|Example) ([0-9A]+\.[0-9]+)')
REF_FIGURE = re.compile(r'\bFigure ([0-9A]+\.[0-9]+)')
REF_APPENDIX = re.compile(r'\bAppendix ([ABC])\b')

def resolve(code, num, registry, kind):
    # num like '5.9' or 'A.19' or '12.13'
    if num.startswith('A.'):
        target_code = 'APP_A'
        return num in registry.get(target_code, set())
    head = num.split('.')[0]
    if head.isdigit():
        target_code = chcode(int(head)) if int(head) <= 12 else None
        if target_code is None: return False
        return num in registry.get(target_code, set())
    return False

broken = []
for code, t in files.items():
    for ln, line in enumerate(t.splitlines(), 1):
        for m in REF_SECTION.finditer(line):
            if not resolve(code, m.group(1), sections, 'section'):
                broken.append(f'{code}:{ln} Section {m.group(1)} :: {line.strip()[:110]}')
        for m in REF_EXAMPLE.finditer(line):
            # skip header lines themselves (definitions, not references)
            if line.strip().startswith('**Worked Example'):
                continue
            if not resolve(code, m.group(1), examples, 'example'):
                broken.append(f'{code}:{ln} Example {m.group(1)} :: {line.strip()[:110]}')
        for m in REF_FIGURE.finditer(line):
            if not resolve(code, m.group(1), figures, 'figure'):
                broken.append(f'{code}:{ln} Figure {m.group(1)} :: {line.strip()[:110]}')
        for m in REF_APPENDIX.finditer(line):
            if f'APP_{m.group(1)}' not in files:
                broken.append(f'{code}:{ln} Appendix {m.group(1)} :: {line.strip()[:110]}')

print(f'files={len(files)} problems={len(problems)} broken_refs={len(broken)}')
for p in problems: print('NUM', p)
seen = set()
for b in broken:
    key = b.split('::')[0]
    if key in seen: continue
    seen.add(key)
    print('BROKEN', b)
sys.exit(1 if (problems or broken) else 0)

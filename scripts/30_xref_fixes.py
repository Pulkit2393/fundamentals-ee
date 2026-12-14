"""Fix broken cross-references in drafts (targets verified against print numbering)."""
import glob

def load(p): return open(p).read()
def save(p, t): open(p, 'w').write(t)
def ch(n): return glob.glob(f'05_MANUSCRIPT_DRAFTS/CH{n:02d}*.md')[0]
def app(x): return glob.glob(f'05_MANUSCRIPT_DRAFTS/APP_{x}*.md')[0]

EDITS = [
 (app('B'), "(Section 12.16 extended study)", "(CT secondary-readings deep dive, Section 12.7)", 'AppB 12.16'),
 (app('B'), "Section 12.13 extended study full-scale accuracy", "Section 12.7.9 error language (full-scale accuracy)", 'AppB 12.13a'),
 (app('B'), "Section 12.13 extended study full-scale basis", "Section 12.7.9 error language (full-scale basis)", 'AppB 12.13b'),
 (ch(7), "Example 7.15 parallel pair:", "The parallel-pair calculation:", 'CH07 7.15'),
 (ch(7), "The linear inductance `L = 0.125 H` of Example 7.16 overstates incremental inductance here.",
         "The linear inductance `L = 0.125 H` from the series-reluctance calculation overstates incremental inductance here.", 'CH07 7.16'),
 (ch(8), "(Example 8.20 crest 91.1723% under load)", "(91.1723% crest efficiency under load)", 'CH08 8.20'),
 (ch(11), "(Section 11.9 extended study)", "(Section 11.4.2 hunting and damping)", 'CH11 11.9'),
 (ch(12), "(Section 12.15 extended study luminaire counts)", "(Section 12.5 illumination note)", 'CH12 12.15'),
 (ch(12), "(Example 12.23 energy drills)", "(energy-cost arithmetic)", 'CH12 12.23'),
 (ch(12), "temperature coefficient matching from Section 12.11 extended study.",
         "temperature coefficient matching from Section 12.2.1 shunt practice.", 'CH12 12.11'),
 (ch(6), "(Section 6.13 extended study)", "(deep-dive connection-conversion caution)", 'CH06 6.13'),
 (ch(6), "Examiners penalise branch-current answers drawn from converted equivalents.",
         "Branch-current answers drawn from converted equivalents are wrong.", 'CH06 penalise'),
]
n = 0
for path, old, new, label in EDITS:
    t = load(path)
    if new in t:
        print(f'  skip (done): {label}'); continue
    c = t.count(old)
    assert c >= 1, f'{label}: count {c}'
    save(path, t.replace(old, new)); n += c
    print(f'  applied: {label} (x{c})')
# remaining bare "Section 12.13 extended study" in AppB (2x)
p = app('B'); t = load(p)
if "Section 12.13 extended study" in t:
    c = t.count("Section 12.13 extended study")
    save(p, t.replace("Section 12.13 extended study", "Section 12.7.9 error language"))
    n += c; print(f'  applied: AppB 12.13 bare (x{c})')
print(f'xref draft fixes applied: {n}')

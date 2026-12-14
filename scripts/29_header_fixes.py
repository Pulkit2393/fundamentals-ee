"""Fix nonstandard worked-example headers + prose line starting 'Worked Example'."""
import glob

def load(p): return open(p).read()
def save(p, t): open(p, 'w').write(t)
def ch(n): return glob.glob(f'05_MANUSCRIPT_DRAFTS/CH{n:02d}*.md')[0]

EDITS = [
 (ch(1), "**Worked Example 1.16.**", "**Worked Example 1.16 — joint heating.**", 'CH01 header'),
 (ch(8), "**Worked Example 8.8.**", "**Worked Example 8.8 — regulation from percent values.**", 'CH08 header'),
 (ch(12), "**Worked Example 12.15 (method).**", "**Worked Example 12.15 — installed lumens from target lux.**", 'CH12 header'),
 (ch(5), "Worked Example 5.8 impedance values convert to decibels relative to 50 Hz (50 Ω):",
          "The impedance values of Worked Example 5.8 convert to decibels relative to 50 Hz (50 Ω):", 'CH05 prose start'),
]
n = 0
for path, old, new, label in EDITS:
    t = load(path)
    if new in t:
        print(f'  skip (done): {label}'); continue
    assert t.count(old) == 1, f'{label}: count {t.count(old)}'
    save(path, t.replace(old, new)); n += 1
    print(f'  applied: {label}')
print(f'header fixes applied: {n}')

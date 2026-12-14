"""Recover CH05 span deleted by script23's oversized block replacement.

Span (§5.6.2 Conjugate matching .. tank Rd example) is restored from the
print-ready CH05 (which predates the damage), de-typographed back to draft
conventions, with the Phase-1 fixes baked in:
  * §5.6.3 Bode slope sentence (6.02 dB/octave)
  * tuned-branch Engineering check (parallel = current magnification)
  * tank example steps 3-4 (circulating current 159.2 mA, fp = 98.73 Hz)
  * tank Engineering check de-examined
Idempotent: skips when the restored heading is already in the draft.
"""
import glob, re

draft_p = glob.glob('05_MANUSCRIPT_DRAFTS/CH05*.md')[0]
print_p = glob.glob('08_FINAL_BOOK_BUILD/print_ready_chapters/CH05*.md')[0]
draft = open(draft_p).read()
prd = open(print_p).read()

assert 'p_max = P + |S|' in draft, 'new Ex5.7 must be present before restore'
if '### 5.6.2 Conjugate matching' in draft:
    print('already restored — skip'); raise SystemExit

s0 = prd.index('### 5.6.2 Conjugate matching')
s1 = prd.index('### 5.6.14 Filter Families Survey')
seg = prd[s0:s1].rstrip() + '\n'

# de-typograph print -> draft conventions
seg = re.sub(r'(\w)<sub>([^<]+)</sub>', r'\1_\2', seg)
seg = seg.replace('<sup>2</sup>', '²').replace('<sup>-1</sup>', '⁻¹').replace('<sup>−1</sup>', '⁻¹')
assert '<sub>' not in seg

# bake Phase-1 fixes
fixes = [
 ("Frequency doubling added about `+6 dB/decade` slope regions in simple RL/RC networks.",
  "Each frequency doubling beyond cut-off in a simple RL/RC roll-off costs about `6.02 dB` — the `20 dB/decade` slope of a first-order roll-off expressed per octave."),
 ("**Engineering check:** Series resonance is a current-amplifier; parallel resonance is a voltage-amplifier. ✓",
  "**Engineering check:** Series resonance magnifies component voltage at fixed supply current; a voltage-driven parallel tank magnifies circulating branch current at fixed line voltage. ✓"),
 ("3. Branch (circulating) currents exceed line current by approximately the tank Q factor. With Q = 6.2832 (Section 5.5), a 10 V excitation drives roughly 62.8 V across the tank elements while drawing only `10/394.7841 = 25.33 mA` from the source.\n\n4. That current-versus-voltage magnification trade is the dual of series behaviour and the working principle of tuned amplifiers and RF tanks.\n\n5. Coil loss caps Rd in practice.",
  "3. The 10 V source fixes the tank voltage at 10 V: parallel elements share the line voltage. What magnifies is branch current: the circulating current is approximately `Q × I_line = 6.2832 × 25.33 mA = 159.2 mA` round the L–C loop, while the source supplies only the 25.33 mA loss component through Rd.\n\n4. With coil resistance in the inductive branch, true anti-resonance shifts slightly to `fp = (1/2π)√(1/(LC) − (R/L)²) = 98.73 Hz`, just below the ideal 100 Hz; the Rd formula above uses the ideal-frequency approximation.\n\n5. That current magnification at fixed voltage is the dual of series behaviour and the working principle of tuned amplifiers and RF tanks.\n\n6. Coil loss caps Rd in practice."),
 ("**Engineering check:** Examinations ask for Rd, Q and bandwidth together: `Rd = Q·ω0L = (ω0L)²/R` provides cross-checks. Compute one, verify with another. ✓",
  "**Engineering check:** Cross-checks: `Rd = Q·ω0L = (ω0L)²/R` ties Rd, Q and bandwidth together; compute one and verify with another. ✓"),
]
for old, new in fixes:
    assert seg.count(old) == 1, f'fix anchor not unique/found: {old[:60]}'
    seg = seg.replace(old, new)

anchor = '\n### Extended study: filter families survey'
assert draft.count(anchor) == 1
draft = draft.replace(anchor, '\n\n' + seg + anchor.lstrip('\n').join(['\n### ', '']) if False else '\n\n' + seg + '\n### Extended study: filter families survey')
open(draft_p, 'w').write(draft)
print('restored span chars:', len(seg))
print('examples in draft now:', len(re.findall(r'\*\*Worked Example [\d.]+ — ([^\n*]+)\*\*', draft)))

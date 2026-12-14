"""CH01 archetype-clone replacements (Gate B3): P1.6/P1.7/P1.11 replaced with
distinct topologies (loaded potentiometer divider, three-branch parallel,
opposing-source loop). Runs after script31 (needs synced AppC + manifest JSON),
before script32. Idempotent via text guards. All answers hand-verified:
P1.6: 2000||10000=1666.67; 10*1666.67/4666.67=3.5714 V.
P1.7: G=0.5 S; V=24 V; 6/4/2 A.
P1.11: I=(12-4)/10=0.8 A; V6=4.8 V.
"""
import glob, json, re

D = '05_MANUSCRIPT_DRAFTS'
CH01 = glob.glob(f'{D}/CH01*.md')[0]
APPC = glob.glob(f'{D}/APP_C*.md')[0]
MAPS_PATH = '/tmp/bee_p5_maps.json'

REPL = {
 'P1.6': ("A 10 V source is applied across a 5 kΩ potentiometer track. The wiper is set 40% of the way "
          "from the grounded end, and a 10 kΩ load connects wiper to ground (loaded divider). "
          "Find the wiper voltage. `[B]`",
          '3.5714 V',
          "Loaded divider: the lower arm is the track section in parallel with the load.",
          "`Rlow = 2000∥10000 = 1666.6700 Ω`; `V = 10×1666.6700/(3000 + 1666.6700) = 3.5714 V`",
          "10*(2000*10000/12000)/(3000+2000*10000/12000)"),
 'P1.7': ("A 12 A source feeds three resistors in parallel: 4 Ω, 6 Ω and 12 Ω. "
          "Find each branch current and verify KCL. `[B]`",
          '6.0000 A (4 Ω), 4.0000 A (6 Ω), 2.0000 A (12 Ω)',
          "Parallel branches share one voltage; conductances add: `V = Itotal/Gtotal`.",
          "`G = 0.25 + 0.1667 + 0.0833 = 0.5000 S`; `V = 24.0000 V`; branches `6.0000`, `4.0000`, `2.0000 A`",
          "12/(4*0.5)"),
 'P1.12': ("Two nodes A and B: a 20 V source feeds A through 5 Ω; 10 Ω connects A to B; "
           "5 Ω connects B to ground; a 10 V source feeds B through 10 Ω. Find VA and VB. `[B]`",
           'VA = 15.4545 V; VB = 6.3636 V',
           "Nodal equations at A and B (two unknowns, no supernode needed).",
           "`3VA − VB = 40` and `−VA + 4VB = 10` give `VA = 170/11 = 15.4545 V`, `VB = 6.3636 V`",
           "170/11"),
 'P1.11': ("A single loop contains a 12 V source aiding, a 4 V source opposing, and 4 Ω and 6 Ω "
           "resistors in series. Find the loop current and the voltage across the 6 Ω resistor. `[B]`",
           'I = 0.8000 A; V6 = 4.8000 V',
           "Net emf around the loop: `12 − 4 = 8 V`; current `I = emf/Rtotal`.",
           "`I = 8/10 = 0.8000 A`; `V6 = 0.8000×6 = 4.8000 V`",
           "(12-4)/10"),
}

# 1. draft replacements
lines = open(CH01).read().splitlines()
for lab, (text, ans, f_, s_, e_) in REPL.items():
    if any(text in ln for ln in lines):
        print(f'skip (done): {lab}'); continue
    hits = [i for i, ln in enumerate(lines) if ln.startswith(f'- **{lab}**')]
    assert len(hits) == 1, f'{lab} hits={len(hits)}'
    lines[hits[0]] = f'- **{lab}** {text}'
    print(f'applied: {lab}')
open(CH01, 'w').write('\n'.join(lines) + '\n')

# 2. AppC answer overwrite + drop stale worked lines
alines = open(APPC).read().splitlines()
out, dropped = [], 0
for i, ln in enumerate(alines):
    m = re.match(r'^- \*\*(P1\.\d+)\*\*:? ', ln)
    if m and m.group(1) in REPL:
        out.append(f'- **{m.group(1)}** {REPL[m.group(1)][1]}')
        continue
    _pm = re.match(r'^- \*\*(P1\.\d+)\*\* ', out[-1]) if out else None
    if _pm and _pm.group(1) in REPL and (ln.startswith('1. Formula:') or ln.startswith('2. Substitution:')):
        dropped += 1; continue
    out.append(ln)
open(APPC, 'w').write('\n'.join(out) + '\n')
print(f'AppC answers overwritten; stale worked lines dropped: {dropped}')

# 3. manifest JSON entries
maps = json.load(open(MAPS_PATH))
for lab, (text, ans, f_, s_, e_) in REPL.items():
    maps['manifest'][lab] = {'formula': f_, 'subst': s_, 'expr': e_, 'answer': ans}
    maps['new_answers'][lab] = ans
json.dump(maps, open(MAPS_PATH, 'w'), indent=1, ensure_ascii=False)
print('manifest entries added:', sorted(REPL))
print('SCRIPT34 DONE')

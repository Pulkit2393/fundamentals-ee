"""75 — Deferred V3 items: (a) CH07 big-digit reluctance values rounded to
3 s.f. with consistent chains; (b) CH10 boost wording de-ambiguated;
(c) prune CH06 Ex6.16 third-route duplicate and AppA ExA.24 half-wave vs
bridge duplicate (§A.5.11); (d) CH12 physical regroup — core deep dives
(old 12.7.3,5,6,7,8,9,10,13,15,16,17,18,19,21) become §12.5 before the
annex; old 12.5/12.6 become annex §§12.6/12.7; annex deep dives become
§12.8; summary/problems become 12.9/12.10; every Section 12.x reference
in every draft remapped in one regex pass; §12.0 map rewritten truthfully."""
import re
import pathlib

ROOT = pathlib.Path("05_MANUSCRIPT_DRAFTS")

def load(name):
    return (ROOT / name).read_text(encoding="utf-8")

def save(name, text):
    (ROOT / name).write_text(text, encoding="utf-8")
    print("wrote", name)

def rep(name, old, new, count=1):
    t = load(name)
    assert t.count(old) == count, (name, old[:80], t.count(old))
    save(name, t.replace(old, new))

CH06 = "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md"
CH07 = "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md"
CH10 = "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md"
CH12 = "CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md"
APPA = "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md"

# ---- (a) CH07 reluctance digits ----
for old, new in [
 ("`ℛ = 0.4/(4π×10^-7 × 1000 × 10^-3) = 318309.8862 A-t/Wb`",
  "`ℛ = 0.4/(4π×10^-7 × 1000 × 10^-3) ≈ 3.18×10⁵ A-t/Wb`"),
 ("`Without a gap, Φ = 400/318309.8862 = 1.2566×10^-3 Wb`",
  "`Without a gap, Φ = 400/(3.18×10⁵) ≈ 1.26×10^-3 Wb`"),
 ("**Engineering check:** `B = μH = 1.2566 T` (also `Φ/A`). ✓",
  "**Engineering check:** `B = μH ≈ 1.26 T` (also `Φ/A`). ✓"),
 ("Gap reluctance: `ℛ_gap = 0.001/(4π×10^-7 × 10^-3) = 795774.7155 A-t/Wb`.",
  "Gap reluctance: `ℛ_gap = 0.001/(4π×10^-7 × 10^-3) ≈ 7.96×10⁵ A-t/Wb`."),
 ("Total reluctance: `318309.8862 + 795774.7155 = 1114084.6016 A-t/Wb`.",
  "Total reluctance: `3.18×10⁵ + 7.96×10⁵ ≈ 1.11×10⁶ A-t/Wb`."),
 ("New flux: `Φ = 400/1114084.6016 = 3.5904×10^-4 Wb`.",
  "New flux: `Φ = 400/(1.11×10⁶) ≈ 3.59×10^-4 Wb`."),
 ("Gap share of reluctance: `795774.7155/1114084.6016 = 71.4286%`.",
  "Gap share of reluctance: `7.96×10⁵/1.11×10⁶ ≈ 71.4%`."),
 ("Field intensity in the gap: `B/μ0 = 285714.2857 A/m`.",
  "Field intensity in the gap: `B/μ0 ≈ 2.86×10⁵ A/m`."),
 ("In the iron: `B/(μ0 μr) = 285.7143 A/m`.",
  "In the iron: `B/(μ0 μr) ≈ 286 A/m`."),
 ("`H = 1.0/μ0 = 795774.7 A/m`, share `795774.7 × 0.0005 = 397.89 A-t`. Knee mmf total: `716.20 A-t < 1000`",
  "`H = 1.0/μ0 ≈ 7.96×10⁵ A/m`, share `7.96×10⁵ × 0.0005 ≈ 398 A-t`. Knee mmf total: `≈716 A-t < 1000`"),
]:
    rep(CH07, old, new)

# ---- (b) CH10 boost wording ----
rep(CH10, "so a fixed boost over-fluxes the motor at light load and no load — good drives make boost current-dependent",
    "so a fixed boost over-fluxes the motor whenever current is small (lightly loaded or on no load) — good drives make boost current-dependent")

# ---- (c) prune duplicates ----
def del_span(name, start, end_keep):
    t = load(name)
    pat = re.escape(start) + r".*?" + re.escape(end_keep)
    t2, n = re.subn(pat, end_keep, t, count=1, flags=re.S)
    assert n == 1, (name, start[:60], n)
    save(name, t2)
    print("deleted span in", name, "->", end_keep[:40])

del_span(CH06, "### 6.7.19 Per-phase power audit", "## 6.8 Chapter summary")
del_span(APPA, "### A.5.11 Rectifier arithmetic", "### A.5.12")

# ---- (d) CH12 regroup ----
t = load(CH12)
i5 = t.index("## 12.5 Illumination note")
i6 = t.index("## 12.6 Electrical power sources survey")
i7 = t.index("## 12.7 Deep dives")
i8 = t.index("## 12.8 Chapter summary")
head = t[:i5]
s5 = t[i5:i6]
s6 = t[i6:i7]
d7 = t[i7:i8]
tail = t[i8:]
# split deep-dive subsections
first_sub = re.search(r"(?m)^### 12\.7\.1 ", d7).start()
d7_intro = d7[len("## 12.7 Deep dives"):first_sub]
subs = {}
marks = list(re.finditer(r"(?m)^### 12\.7\.(\d+) ", d7))
for k, m in enumerate(marks):
    end = marks[k + 1].start() if k + 1 < len(marks) else len(d7)
    subs[int(m.group(1))] = d7[m.start():end]
assert sorted(subs) == list(range(1, 22)), sorted(subs)

CORE = {3: 1, 5: 2, 6: 3, 7: 4, 8: 5, 9: 6, 10: 7, 13: 8, 15: 9, 16: 10, 17: 11, 18: 12, 19: 13, 21: 14}
ANNEX = {1: 1, 2: 2, 4: 3, 11: 4, 12: 5, 14: 6, 20: 7}

def renumber(block, oldn, newprefix, newn):
    return re.sub(rf"(?m)^### 12\.7\.{oldn} ", f"### {newprefix}.{newn} ", block, count=1)

core_blocks = "\n".join(renumber(subs[o], o, "12.5", n) for o, n in sorted(CORE.items(), key=lambda kv: kv[1]))
annex_blocks = "\n".join(renumber(subs[o], o, "12.8", n) for o, n in sorted(ANNEX.items(), key=lambda kv: kv[1]))
s5 = s5.replace("## 12.5 Illumination note", "## 12.6 Illumination note (annex)", 1)
s6 = s6.replace("## 12.6 Electrical power sources survey", "## 12.7 Electrical power sources survey (annex)", 1)
tail = tail.replace("## 12.8 Chapter summary", "## 12.9 Chapter summary", 1)
tail = tail.replace("## 12.9 Problems", "## 12.10 Problems", 1)
assembled = (head
    + "## 12.5 Core deep dives\n" + d7_intro
    + core_blocks
    + s5
    + s6
    + "## 12.8 Annex deep dives\n\nAnnex deep dives: illumination design, estimating and tariffs (optional, Section 12.0 map).\n\n"
    + annex_blocks
    + tail)
save(CH12, assembled)

# §12.0 map sentence (truthful under the new physical order)
rep(CH12, "Chapter map: Sections 12.0–12.4 (instruments, metering, protection, earthing) are core. The installations annex is Sections 12.5–12.6 plus the illumination, tariff and estimating subsections of Section 12.7 (12.7.1, 12.7.2, 12.7.4, 12.7.11, 12.7.12, 12.7.14, 12.7.20): examinable where a syllabus lists them, skippable without loss of the measurement thread. The remaining Section 12.7 subsections — Ayrton shunt, accuracy class, multiplier, CT burden, DSO/ADC physics, protection — are core deep dives and are not annex material.",
    "Chapter map: Sections 12.0–12.5 (instruments, metering, protection, earthing and core deep dives — Ayrton shunt, accuracy class, multiplier, CT burden, DSO/ADC physics) are core and come first. The installations annex follows contiguously: Section 12.6 (illumination), Section 12.7 (power-sources survey) and Section 12.8 (annex deep dives: illumination design, estimating, tariffs) — examinable where a syllabus lists them, skippable without loss of the measurement thread.")

# Global Section 12.x reference remap (one regex pass, function lookup)
MAP_SINGLE = {5: "12.6", 6: "12.7", 8: "12.9", 9: "12.10"}
MAP_SUB = {}
for o, n in CORE.items(): MAP_SUB[o] = f"12.5.{n}"
for o, n in ANNEX.items(): MAP_SUB[o] = f"12.8.{n}"

def remap(m):
    maj, minor = int(m.group(1)), m.group(2)
    if minor is not None:
        new = MAP_SUB.get(int(minor))
        return f"Section {new}" if new and maj == 7 else m.group(0)
    new = MAP_SINGLE.get(maj)
    return f"Section {new}" if new else m.group(0)

for f in sorted(ROOT.glob("*.md")):
    txt = load(f.name)
    txt2, n = re.subn(r"Section 12\.(\d+)(?:\.(\d+))?", remap, txt)
    if txt2 != txt:
        save(f.name, txt2)
        print(f"remapped refs in {f.name}")
print("75 DONE")

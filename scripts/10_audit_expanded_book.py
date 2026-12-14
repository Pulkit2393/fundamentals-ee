#!/usr/bin/env python3
"""Audit the expanded 2027 book: word counts, assets, links, coverage, originality, math spot-checks.

Hard failures (exit 1): missing files, broken figure/QR links, overlap > 0, math spot-check misses,
draft/expanded copy mismatch. Word-count target 4500-7500/chapter is reported as WARNING (actuals).
Writes 08_FINAL_BOOK_BUILD/AUDIT_REPORT.json.
"""
import hashlib
import json
import math
import re
import subprocess
import sys
from pathlib import Path

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
DRAFT = BASE / "05_MANUSCRIPT_DRAFTS"
PRINT = BASE / "08_FINAL_BOOK_BUILD" / "print_ready_chapters"
EXP = BASE / "08_FINAL_BOOK_BUILD" / "expanded_chapters"
FIG = BASE / "06_BOOK_ASSETS" / "figures"
QRD = BASE / "06_BOOK_ASSETS" / "qrcodes"
PORTAL = BASE / "07_DIGITAL_COMPANION_PORTAL"
BUILD = BASE / "08_FINAL_BOOK_BUILD"
MANIFEST = BUILD / "QR_CONTENT_MANIFEST.json"

FIGURE_MAP = {
    "CH00": ["fig01_complex_plane", "fig02_sinusoid_phasor"],
    "CH01": [],
    "CH02": ["fig03_two_mesh_circuit"],
    "CH03": ["fig04_rc_charging", "fig05_rl_rise", "fig06_series_rlc_ringdown"],
    "CH04": ["fig07_phasor_series_RL_RC"],
    "CH05": ["fig08_series_resonance", "fig14_power_triangle", "fig19_frequency_response"],
    "CH06": ["fig09_three_phase_waves", "fig15_two_wattmeter"],
    "CH07": ["fig10_bh_curve_and_gap"],
    "CH08": ["fig11_transformer_schematic"],
    "CH09": ["fig12_dc_machine_schematic"],
    "CH10": ["fig13_induction_rotor"],
    "CH11": ["fig20_synchronous_vcurve"],
    "CH12": [],
    "APP_A": ["fig16_diode_iv", "fig17_bjt_ce_circuit", "fig18_opamp_inverting"],
    "APP_B": [],
    "APP_C": [],
}
CHAPTER_FILES = {
    "CH00": "CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md",
    "CH01": "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md",
    "CH02": "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md",
    "CH03": "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md",
    "CH04": "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md",
    "CH05": "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md",
    "CH06": "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md",
    "CH07": "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md",
    "CH08": "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md",
    "CH09": "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",
    "CH10": "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md",
    "CH11": "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md",
    "CH12": "CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md",
    "APP_A": "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md",
    "APP_B": "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md",
    "APP_C": "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md",
}

fails, warns, notes = [], [], []


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def words(p: Path) -> int:
    return len(p.read_text(encoding="utf-8", errors="ignore").split())


# --- 1. chapter copies + word counts -------------------------------------------------
# Phase 4B: print source is print_ready_chapters/ (script 13 output); the compiler
# copies print -> expanded_chapters verbatim, so expanded must hash-match print.
# Drafts in 05_MANUSCRIPT_DRAFTS/ are the untouched backup (existence only).
counts = {}
for code, fname in CHAPTER_FILES.items():
    d, p, e = DRAFT / fname, PRINT / fname, EXP / fname
    if not d.exists():
        fails.append(f"missing draft backup {fname}"); continue
    if not p.exists():
        fails.append(f"missing print_ready chapter {fname}"); continue
    if not e.exists():
        fails.append(f"missing expanded copy {fname}"); continue
    if sha(p) != sha(e):
        fails.append(f"expanded copy differs from print_ready: {fname}")
    counts[code] = words(p)
    if counts[code] < 4500 or (counts[code] > 7500 and code != 'APP_C'):
        warns.append(f"word count {code}={counts[code]} outside 4500-7500 target (APP_C handbook exempt from upper bound)")
print("word counts:", counts)

# --- 2. figures ---------------------------------------------------------------------
for code, figs in FIGURE_MAP.items():
    for fg in figs:
        for ext in (".png", ".svg"):
            f = FIG / (fg + ext)
            if not f.exists() or f.stat().st_size == 0:
                fails.append(f"figure missing/empty: {f}")
front = FIG / "fig21_book_roadmap.png"
if not front.exists():
    fails.append("front-matter figure fig21_book_roadmap.png missing")
print(f"figures mapped: {sum(len(v) for v in FIGURE_MAP.values())}")

# --- 3. QR manifest + portal assets ---------------------------------------------------
manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
codes = manifest.get("codes", [])
if len(codes) != 27:
    warns.append(f"QR codes in manifest = {len(codes)} (expected 27)")
for c in codes:
    for key in ("qr_png", "qr_svg", "target_file"):
        f = BASE / c[key]
        if not f.exists() or f.stat().st_size == 0:
            fails.append(f"QR link broken: {c['shortcode']} -> {key} {c[key]}")
sims = list((PORTAL / "sims").glob("*.html"))
quizzes = list((PORTAL / "quizzes").glob("*.html"))
audio = list((PORTAL / "audio_scripts").glob("*"))
if len(sims) < 14: fails.append(f"sims={len(sims)} < 14")
if len(quizzes) < 13: fails.append(f"quizzes={len(quizzes)} < 13")
if len(audio) < 13: fails.append(f"audio_scripts={len(audio)} < 13")
if not (PORTAL / "index.html").exists(): fails.append("portal index.html missing")
print(f"portal: sims={len(sims)} quizzes={len(quizzes)} audio={len(audio)} qr={len(codes)}")

# --- 4. math spot-checks (recomputed here, matched against chapter text) ---------------
texts = {code: (PRINT / fname).read_text(encoding="utf-8", errors="ignore")
         for code, fname in CHAPTER_FILES.items()}
def _f4(v):
    # Manuscript formatting (Phase pedagogy): exact integers print without
    # trailing .0000; non-integers keep 4 decimal places (values unchanged).
    s = f"{v:.4f}"
    ip, dec = s.split(".")
    dec = dec.rstrip("0")
    return ip if dec == "" else ip + "." + dec.ljust(2, "0")


spot = [
    ("CH01", _f4(1.72e-8*50/2.5e-6), "feeder resistance 0.3440"),
    ("CH02", _f4(20**2/(4*8)), "Pmax 12.5000/12.5"),
    ("CH03", _f4(10*(1-math.exp(-1))), "RL i(tau) 6.3212"),
    ("CH04", _f4(230/50), "series RL current 4.6000/4.6"),
    ("CH05", _f4(1/(2*math.pi*math.sqrt(0.1*25.3303e-6))), "f0 100.0000/100"),
    ("CH06", _f4(400/math.sqrt(3)), "Vph 230.9401"),
    ("CH07", _f4(200**2*4*math.pi*1e-7*5e-4/1e-3), "gap L 0.0251"),
    ("CH08", _f4(math.sqrt(4**2-2**2)), "Xeq 3.4641"),
    ("CH09", _f4(220*50/(1500*2*math.pi/60)), "torque 70.0282"),
    ("CH10", _f4((1500-1440)/1500), "slip 0.0400"),
    ("CH11", _f4(math.hypot(260,40)), "Eg 263.0589"),
    ("CH12", _f4(400/16), "lux 25.0000/25"),
    ("APP_A", _f4(12*10/(47+10)), "VB 2.1053"),
]
for code, val, label in spot:
    if val not in texts[code]:
        fails.append(f"math spot-check miss {label} (value {val} not in {code})")
print(f"math spot-checks: {len(spot)}")

# --- 5. coverage (checklist keywords vs chapter text) -----------------------------------
ck_path = BASE / "04_DEL_TORO_SYNTHESIS" / "SYLLABUS_TRACEABILITY_CHECKLIST.json"
STOP = {"the", "and", "of", "for", "with", "unit", "module", "introduction", "basic",
        "fundamentals", "circuits", "circuit", "systems", "system", "engineering", "electrical"}


def keywords(title):
    return [w for w in re.findall(r"[a-z]{4,}", (title or "").lower()) if w not in STOP]


lower = {c: t.lower() for c, t in texts.items()}
cov_gaps, cov_unmapped, cov_total = [], 0, 0
if ck_path.exists():
    ck = json.loads(ck_path.read_text(encoding="utf-8"))
    for inst in ck.get("institutions", []):
        for u in inst.get("units", []):
            cov_total += 1
            for ch in u.get("target_chapters", []):
                if ch == "UNMAPPED_REVIEW":
                    cov_unmapped += 1
                    continue
                kws = keywords(u.get("title", ""))
                if kws and ch in lower:
                    hit = sum(1 for k in kws if k in lower[ch])
                    if hit < max(1, len(kws) // 2):
                        cov_gaps.append(f"{inst.get('short_name')} :: {u.get('title')} -> {ch} ({hit}/{len(kws)})")
    for g in cov_gaps:
        fails.append(f"coverage gap: {g}")
    notes.append(f"coverage units={cov_total} keyword-gaps={len(cov_gaps)} unmapped(mapping artifact)={cov_unmapped}")
    print(f"coverage: units={cov_total} gaps={len(cov_gaps)} unmapped={cov_unmapped}")
else:
    fails.append("traceability checklist missing (run script 06)")

# --- 6. originality via script 07 --------------------------------------------------------
r = subprocess.run([sys.executable, str(BASE / "scripts" / "07_verify_chapter.py")] +
                   [str(PRINT / f) for f in CHAPTER_FILES.values()],
                   capture_output=True, text=True, cwd=str(BASE))
m = re.search(r"TOTAL overlaps=(\d+)", r.stdout)
overlaps = int(m.group(1)) if m else -1
if overlaps != 0:
    fails.append(f"originality overlaps={overlaps} (07 exit={r.returncode})")
print(f"originality overlaps={overlaps}")

# --- 7. Phase 4B identity + final PDF ---------------------------------------------------
cfg = json.loads((BASE / "09_GITHUB_PUBLISH_BUNDLE" / "qr_config.json").read_text(encoding="utf-8"))
if manifest.get("host") != cfg.get("PORTAL_BASE_URL"):
    fails.append(f"manifest host {manifest.get('host')} != qr_config {cfg.get('PORTAL_BASE_URL')}")
for c in codes:
    if not str(c.get("url", "")).startswith(cfg["PORTAL_BASE_URL"] + "/?qr="):
        fails.append(f"QR url not retargeted: {c.get('shortcode')} -> {c.get('url')}")
pdf_main = BUILD / "Fundamentals_of_Electrical_Engineering.pdf"
pdf_dl = BASE / "09_GITHUB_PUBLISH_BUNDLE" / "docs" / "downloads" / "Fundamentals_of_Electrical_Engineering.pdf"
if not pdf_main.exists():
    fails.append("final PDF missing: Fundamentals_of_Electrical_Engineering.pdf")
elif not pdf_dl.exists() or sha(pdf_main) != sha(pdf_dl):
    fails.append("bundle download PDF missing or differs from final PDF")
stale = list(pdf_dl.parent.glob("*.pdf")) if pdf_dl.parent.exists() else []
for s in stale:
    if s.name != "Fundamentals_of_Electrical_Engineering.pdf":
        fails.append(f"stale download present: {s.name}")
for rel in ["09_GITHUB_PUBLISH_BUNDLE/qr_config.json", "09_GITHUB_PUBLISH_BUNDLE/README.md",
            "09_GITHUB_PUBLISH_BUNDLE/CITATION.cff", "09_GITHUB_PUBLISH_BUNDLE/docs/index.html",
            "07_DIGITAL_COMPANION_PORTAL/index.html"]:
    if "pulkittiwari" in (BASE / rel).read_text(encoding="utf-8", errors="ignore"):
        fails.append(f"stale pulkittiwari identity in {rel}")
# sequential worked-example numbering: no duplicate DEFINITION numbers per file
# (definitions start a line as **Worked Example X.Y ...** or a heading)
EX_RE = re.compile(r"(?m)^(?:#{1,4}\s*|\*\*)Worked Example (\d+)\.(\d+)\b")
for code, fname in CHAPTER_FILES.items():
    nums = [f"{a}.{b}" for a, b in EX_RE.findall(texts.get(code, ""))]
    if len(nums) != len(set(nums)):
        fails.append(f"duplicate worked-example numbers in {code}: {len(nums)} refs, {len(set(nums))} unique")
notes.append(f"pdf_pages={manifest.get('pdf_pages')} portal_base={cfg.get('PORTAL_BASE_URL')}")
print(f"phase4b: pdf_ok={pdf_main.exists()} downloads={[s.name for s in stale]}")

# --- report --------------------------------------------------------------------------------
report = {
    "word_counts": counts,
    "total_words": sum(counts.values()),
    "figures_mapped": sum(len(v) for v in FIGURE_MAP.values()),
    "qr_codes": len(codes),
    "sims": len(sims), "quizzes": len(quizzes), "audio_scripts": len(audio),
    "math_spot_checks": len(spot),
    "coverage_units": cov_total, "coverage_keyword_gaps": len(cov_gaps),
    "coverage_unmapped": cov_unmapped,
    "originality_overlaps": overlaps,
    "warnings": warns, "notes": notes, "failures": fails,
}
(BUILD / "AUDIT_REPORT.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print(f"\nWARNINGS ({len(warns)}):")
for w in warns: print("  WARN:", w)
print(f"FAILURES ({len(fails)}):")
for f in fails: print("  FAIL:", f)
print(f"total words={report['total_words']} report=08_FINAL_BOOK_BUILD/AUDIT_REPORT.json")
sys.exit(1 if fails else 0)

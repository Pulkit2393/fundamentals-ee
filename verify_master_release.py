#!/usr/bin/env python3
"""verify_master_release.py — Phase D orchestrator.

Runs: verify_ch01_ch06.py, verify_full_book.py, RC gates (39), 2026 checks (14),
verify_release_pdf_docx.py, companion script lint. Exit 0 iff every stage exits 0
and no FAIL/WARN lines appear in any stage output.
"""
import subprocess, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
STAGES = [
    ("verify_ch01_ch06 (Pass 1)", [sys.executable, str(ROOT / "verify_ch01_ch06.py")]),
    ("verify_full_book (Pass 2)", [sys.executable, str(ROOT / "verify_full_book.py")]),
    ("RC gates 39", [sys.executable, str(ROOT / "scripts/39_release_candidate_gates.py")]),
    ("2026 checks 14", [sys.executable, str(ROOT / "scripts/14_verify_2026_edition.py")]),
    ("release PDF/DOCX (Phases B+C)", [sys.executable, str(ROOT / "verify_release_pdf_docx.py")]),
    ("companion lint (py_compile)", [sys.executable, "-m", "py_compile",
                                     str(ROOT / "09_GITHUB_PUBLISH_BUNDLE/update_qr_and_rebuild.py"),
                                     str(ROOT / "scripts/11_compile_textbook_pdf.py"),
                                     str(ROOT / "scripts/22_build_docx.py")]),
]
fails = 0
for name, cmd in STAGES:
    print(f"\n===== STAGE: {name} =====", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = (r.stdout or "") + (r.stderr or "")
    bad = [l for l in out.splitlines() if l.startswith("FAIL") or l.startswith("WARN")]
    tail = "\n".join(out.splitlines()[-4:])
    print(tail)
    if r.returncode != 0 or bad:
        fails += 1
        print(f"STAGE FAILED: {name} (exit {r.returncode}, {len(bad)} FAIL/WARN lines)")
        for l in bad[:10]: print("  ", l)
    else:
        print(f"STAGE PASS: {name}")
print()
if fails:
    print(f"MASTER RELEASE: FAILED ({fails} stage(s))")
    sys.exit(1)
print("MASTER RELEASE: ALL STAGES PASS — 0 errors, 0 warnings")
sys.exit(0)

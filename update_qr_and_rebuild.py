#!/usr/bin/env python3
"""Point every printed QR code at a new portal base URL, then rebuild the PDF.

Reads PORTAL_BASE_URL from qr_config.json (this folder), regenerates all 27 QR
PNG/SVG files in 06_BOOK_ASSETS/qrcodes/, rewrites each entry URL in
08_FINAL_BOOK_BUILD/QR_CONTENT_MANIFEST.json, recompiles the textbook PDF via
scripts/11_compile_textbook_pdf.py, and copies the result to
docs/downloads/Fundamentals_of_Electrical_Engineering.pdf.

Usage (from anywhere):  python3 09_GITHUB_PUBLISH_BUNDLE/update_qr_and_rebuild.py
Requires: qrcode + segno (pip install qrcode segno) if the project .pylibs is absent.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

BUNDLE = Path(__file__).resolve().parent
ROOT = BUNDLE.parent
PYLIBS = ROOT / "08_FINAL_BOOK_BUILD" / ".pylibs"
if PYLIBS.exists():
    sys.path.insert(0, str(PYLIBS))

QRDIR = ROOT / "06_BOOK_ASSETS" / "qrcodes"
MANIFEST = ROOT / "08_FINAL_BOOK_BUILD" / "QR_CONTENT_MANIFEST.json"
OUT_PDF = ROOT / "08_FINAL_BOOK_BUILD" / "Fundamentals_of_Electrical_Engineering.pdf"
DOWNLOAD_PDF = BUNDLE / "docs" / "downloads" / "Fundamentals_of_Electrical_Engineering.pdf"


def main() -> int:
    cfg = json.loads((BUNDLE / "qr_config.json").read_text(encoding="utf-8"))
    base = str(cfg["PORTAL_BASE_URL"]).rstrip("/")
    template = str(cfg.get("qr_url_template", "{PORTAL_BASE_URL}/?qr={SHORTCODE}"))

    import qrcode
    import segno

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    codes = manifest.get("codes", [])
    if not codes:
        print("ERROR: no QR codes in manifest", file=sys.stderr)
        return 1
    QRDIR.mkdir(parents=True, exist_ok=True)
    for e in codes:
        url = template.format(PORTAL_BASE_URL=base, SHORTCODE=e["shortcode"])
        e["url"] = url
        qrcode.make(url).save(str(QRDIR / f"{e['shortcode']}.png"))
        segno.make(url).save(str(QRDIR / f"{e['shortcode']}.svg"))
    manifest["host"] = base
    MANIFEST.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"regenerated {len(codes)} QR codes for base {base}")

    env = dict(os.environ)
    env["PYTHONPATH"] = str(PYLIBS) + os.pathsep + env.get("PYTHONPATH", "")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "11_compile_textbook_pdf.py")],
                       cwd=str(ROOT), env=env)
    if r.returncode != 0:
        print("ERROR: PDF compile failed", file=sys.stderr)
        return r.returncode

    DOWNLOAD_PDF.parent.mkdir(parents=True, exist_ok=True)
    for stale in DOWNLOAD_PDF.parent.glob("*.pdf"):
        if stale.name != DOWNLOAD_PDF.name:
            stale.unlink()
            print(f"removed stale download {stale.name}")
    shutil.copy2(OUT_PDF, DOWNLOAD_PDF)
    print(f"PDF rebuilt and copied to {DOWNLOAD_PDF.relative_to(ROOT)} "
          f"({DOWNLOAD_PDF.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

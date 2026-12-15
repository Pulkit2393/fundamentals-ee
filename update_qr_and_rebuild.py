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
        qrcode.make(url, error_correction=qrcode.constants.ERROR_CORRECT_Q,
                    border=4, box_size=12).save(str(QRDIR / f"{e['shortcode']}.png"))
        segno.make(url, error="q").save(str(QRDIR / f"{e['shortcode']}.svg"), border=4)
    manifest["host"] = base
    MANIFEST.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    # Keep qr_config.json slug inventory in sync (audit cross-check source).
    cfg["shortcodes"] = [e["shortcode"] for e in codes]
    (BUNDLE / "qr_config.json").write_text(
        json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"regenerated {len(codes)} QR codes for base {base}")

    env = dict(os.environ)
    env["PYTHONPATH"] = str(PYLIBS) + os.pathsep + env.get("PYTHONPATH", "")
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "11_compile_textbook_pdf.py")],
                       cwd=str(ROOT), env=env)
    if r.returncode != 0:
        print("ERROR: PDF compile failed", file=sys.stderr)
        return r.returncode

    # Sync WOFF2 portal fonts (assets/fonts -> docs/assets/fonts) if present.
    font_src = ROOT / "assets" / "fonts" / "static"
    woff_src = ROOT / "09_GITHUB_PUBLISH_BUNDLE" / "assets" / "fonts"
    if woff_src.exists():
        font_dst = BUNDLE / "docs" / "assets" / "fonts"
        font_dst.mkdir(parents=True, exist_ok=True)
        for wf in woff_src.glob("*.woff2"):
            shutil.copy2(wf, font_dst / wf.name)
        print(f"synced {len(list(woff_src.glob('*.woff2')))} WOFF2 fonts to docs/assets/fonts/")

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

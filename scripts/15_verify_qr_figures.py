#!/usr/bin/env python3
"""QR deep-link + figure verification gate (pymupdf + cv2 QR decoder).

Asserts: slug inventory parity (PDF text = manifest = qr_config = docs router),
router targets exist in docs/, Page-3 counts match docs/, every QR PNG and every
QR image rendered in the PDF decodes to its exact portal URL, every QR box and
printed URL carries a URI link annotation, QR cards are 24 mm and above the
footer, typo strings absent, captions paired with images. Renders crops to /tmp.
Exit 1 on any failure.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "08_FINAL_BOOK_BUILD" / ".pylibs"))
import fitz  # noqa: E402

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
PDF = BASE / "08_FINAL_BOOK_BUILD" / "Fundamentals_of_Electrical_Engineering.pdf"
DL = BASE / "09_GITHUB_PUBLISH_BUNDLE/docs/downloads/Fundamentals_of_Electrical_Engineering.pdf"
DOCS = BASE / "09_GITHUB_PUBLISH_BUNDLE/docs"
fails = []


def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        fails.append(label)


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


doc = fitz.open(str(PDF))
pages_text = [p.get_text() for p in doc]
full = "\n".join(pages_text)
print(f"pages={len(doc)} bytes={PDF.stat().st_size}")
BASE_URL = "https://pulkit2393.github.io/fundamentals-ee"

manifest = json.loads((BASE / "08_FINAL_BOOK_BUILD/QR_CONTENT_MANIFEST.json").read_text(encoding="utf-8"))
cfg = json.loads((BASE / "09_GITHUB_PUBLISH_BUNDLE/qr_config.json").read_text(encoding="utf-8"))
codes = manifest["codes"]
man_slugs = {c["shortcode"] for c in codes}

# 1. slug parity ------------------------------------------------------------------
pdf_slugs = set(re.findall(r"\?qr=([A-Z0-9-]+)", full))
check(pdf_slugs == man_slugs, f"PDF ?qr= slugs == manifest ({len(pdf_slugs)} vs {len(man_slugs)}); diff={sorted(pdf_slugs ^ man_slugs)}")
check(set(cfg.get("shortcodes", [])) == man_slugs, "qr_config shortcodes == manifest slugs")
check(manifest.get("host") == cfg.get("PORTAL_BASE_URL") == BASE_URL, "host/config base URL locked")
idx = (DOCS / "index.html").read_text(encoding="utf-8")
router_slugs = set(re.findall(r'"([A-Z0-9-]+)":\s*\{', idx))
check(router_slugs == man_slugs, f"docs router QR_MAP == manifest (router={len(router_slugs)}); diff={sorted(router_slugs ^ man_slugs)}")
check("location.hash" in idx and "URLSearchParams" in idx, "router parses ?qr= and #hash")
# router targets exist in docs/
router_files = re.findall(r'"file":\s*"([^"]+)"', idx)
missing = [f for f in router_files if not (DOCS / f.split("/")[-1].join([str(DOCS / f.rsplit('/', 1)[0]), ""]) if False else (DOCS / f)).exists() and not (DOCS / Path(f).name).exists()]
missing = [f for f in router_files if not ((DOCS / f).exists() or (DOCS / Path(f).name).exists()
                                          or any((DOCS / d / Path(f).name).exists() for d in ("sims", "quizzes", "audio_scripts")))]
check(not missing, f"all router targets exist in docs/ (missing={missing[:5]})")
for c in codes:
    tf = c.get("target_file", "")
    name = Path(tf).name
    check(any((DOCS / d / name).exists() for d in ("sims", "quizzes", "audio_scripts", ".")),
          f"manifest target exists: {c['shortcode']} -> {name}")

# 2. Page-3 counts vs reality -------------------------------------------------------
n_sims = len(list((DOCS / "sims").glob("*.html")))
n_quiz = len(list((DOCS / "quizzes").glob("*.html")))
n_audio = len(list((DOCS / "audio_scripts").glob("*.html")))  # TTS reader pages (md sources live in 07 portal)
p3 = pages_text[2]
check(n_sims == 14 and "14 simulators" in p3, f"Page3 sims claim matches docs/ ({n_sims})")
check(n_quiz == 13 and "13 quizzes" in p3, f"Page3 quizzes claim matches docs/ ({n_quiz})")
check(n_audio == 13 and "13 audio" in p3, f"Page3 audio claim matches docs/ ({n_audio})")

# 3. QR decode: source PNGs ---------------------------------------------------------
import cv2  # noqa: E402
import numpy as np  # noqa: E402

det = cv2.QRCodeDetector()
bad = []
for c in codes:
    png = BASE / c["qr_png"]
    val, _, _ = det.detectAndDecode(cv2.imread(str(png)))
    if val != c["url"]:
        bad.append((c["shortcode"], val))
check(not bad, f"all {len(codes)} source QR PNGs decode to manifest URLs (bad={bad[:4]})")

# 4. clickable annotations ------------------------------------------------------------
uri_links = []
for pno, page in enumerate(doc):
    for ln in page.get_links():
        if ln.get("kind") == fitz.LINK_URI:
            uri_links.append((pno + 1, ln.get("uri", ""), ln["from"]))
empty = [u for u in uri_links if not u[1]]
check(not empty, "zero empty URI annotations")
bad_uri = [u for u in uri_links if not u[1].startswith(BASE_URL)]
check(not bad_uri, f"all URI annotations point at portal (bad={bad_uri[:4]})")
qr_uri = [u for u in uri_links if "?qr=" in u[1]]
check(len(qr_uri) >= 81, f"?qr= URI annotations: {len(qr_uri)} (>=81 = 27 codes x image+slug+url)")
qr_slug_links = {re.search(r"\?qr=([A-Z0-9-]+)", u[1]).group(1) for u in qr_uri}
check(qr_slug_links == man_slugs, "every slug has URI annotations")

# 5. decode QR images as rendered in the PDF (crop by image-link rects) -------------
IMG_LINK_W = 24 * 72 / 25.4  # 24 mm in points
decoded, decode_fails = 0, []
for pno, page in enumerate(doc):
    for ln in page.get_links():
        if ln.get("kind") != fitz.LINK_URI:
            continue
        r = fitz.Rect(ln["from"])
        w_mm = r.width * 25.4 / 72
        h_mm = r.height * 25.4 / 72
        # image links are square 24 mm QRs (chapter cards + Page-3 master);
        # slug/URL text links are wide/thin rects and must not be treated as
        # QR images. Spec band: both sides within 20-30 mm.
        if not (20 <= w_mm <= 30 and 20 <= h_mm <= 30):
            continue
        exp = ln["uri"]
        val = ""
        for dpi, pad in [(240, 18), (300, 26), (200, 18)]:
            clip = fitz.Rect(max(0, r.x0 - pad), max(0, r.y0 - pad), r.x1 + pad, r.y1 + pad)
            pix = page.get_pixmap(dpi=dpi, clip=clip)
            img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
            if pix.n == 4:
                img = img[:, :, :3]
            val, _, _ = det.detectAndDecode(cv2.cvtColor(img, cv2.COLOR_RGB2BGR))
            if val == exp:
                break
        if val == exp:
            decoded += 1
        else:
            decode_fails.append((pno + 1, exp[:70], val[:40]))
check(decoded >= 28, f"rendered QR images decode in PDF: {decoded} (>=28 incl master)")
check(not decode_fails, f"no rendered-QR decode mismatches (fails={decode_fails[:4]})")

# 6. QR card geometry (spec section 5.1): every strip page (14) + Page-3 master
# has the manifest-expected count of distinct image bboxes 20-30 mm in both
# dimensions, all above the footer (y1 < page_height - 15 mm). -------------------
from collections import Counter  # noqa: E402
EXPECTED_GROUPS = [f"CH{i:02d}" for i in range(13)] + ["APP_A"]
group_counts = Counter(c.get("printed_in", "") for c in codes)
PT_PER_MM = 72 / 25.4
strip_pages = [i + 1 for i, t in enumerate(pages_text) if "Digital Companion" in t]
check(len(strip_pages) == 14, f"QR strip pages: {len(strip_pages)} (expect 14)")


def qr_images_on(pno):
    page = doc[pno - 1]
    footer_lim = page.rect.height - 15 * PT_PER_MM
    found = []
    for it in page.get_image_info():
        bb = it["bbox"]
        w_mm = (bb[2] - bb[0]) / PT_PER_MM
        h_mm = (bb[3] - bb[1]) / PT_PER_MM
        if 20 <= w_mm <= 30 and 20 <= h_mm <= 30:
            found.append((round(w_mm, 1), round(h_mm, 1), bb[3], bb[3] < footer_lim))
    return found


geom_bad = []
for grp, pno in zip(EXPECTED_GROUPS, strip_pages):
    exp_n = group_counts.get(grp, 0)
    got = qr_images_on(pno)
    if len(got) != exp_n:
        geom_bad.append((pno, grp, f"count {len(got)} != expected {exp_n}"))
    for w_mm, h_mm, y1, above in got:
        if not above:
            geom_bad.append((pno, grp, f"y1={y1:.1f} at/below footer limit"))
master = qr_images_on(3)
if len(master) != 1:
    geom_bad.append((3, "MASTER", f"count {len(master)} != 1"))
for w_mm, h_mm, y1, above in master:
    if not above:
        geom_bad.append((3, "MASTER", f"y1={y1:.1f} at/below footer limit"))
check(not geom_bad, f"spec 5.1: strip+master QR bboxes 20-30mm above footer (bad={geom_bad[:5]})")

# 7. text checks -----------------------------------------------------------------------
for s in ["Cho Toolkit", "Scana.co", "|Z (ohm)", "extended-study subsection"]:
    check(s not in full, f"absent: {s!r}")
# spec section 5.3 angle-glyph typos (the angle sign must survive extraction):
TYPO_STRINGS = ["3250°", "42-30°", "7.071128.1301°", "10020°", "57.142920.0000°",
                "10230°", "11.180323.4349°", "40 290°", "Vm/ 2",
                # 2026 refinement pass: concatenated-angle and debug-comment strings
                "of remix,", "M20", "5.400723.16°", "0.22-53.13°",
                "11.1803263.4349°", "50253.1301°", "52-60°", "11.180323.4349°",
                "3.45236.8699°", "330/394.7841", "10^-1", "10·cosφ0",
                "_star-star", "(script sum", "(compute:",
                "^T", "0.9^1.6", "1643.4205 VAR",
                "</sub≥", "</sup≥", "</sub>", "</sup>", "<sub>", "<sup>"]
typo_hits = {s: full.count(s) for s in TYPO_STRINGS if s in full}
check(not typo_hits, f"spec 5.3: zero angle-typo strings (hits={typo_hits})")
import re as _re
check(not _re.search(r"punish that assump(?![a-z])", full),
      "zero truncated-word 'punish that assump' (word-boundary check)")
check(len(re.findall(r"reluctanc(?!e)", full.lower())) == 0, "no clipped 'reluctanc' (non-word)")
check(full.count("Scan a code or click the link to open the simulator or quiz on the companion portal.") == 14,
      "exact QR lead-in line on all 14 strips")
check("QR" in pages_text[2] and BASE_URL in pages_text[2], "Page 3 master QR card present")

# 8. captions paired (spec section 5.2): every "Figure X.Y:" caption found via
# search_for has a wide figure image on the SAME page with vertical gap < 40 pt.
cap_re = re.compile(r"Figure [0-9A]+\.\d+:")
total = ok = 0
bad_caps = []
max_gap = 0.0
for pno, page in enumerate(doc):
    for m in cap_re.finditer(page.get_text()):
        total += 1
        rects = page.search_for(m.group(0))
        if not rects:
            bad_caps.append((pno + 1, m.group(0), "caption not locatable"))
            continue
        cr = rects[0]
        best = None
        for it in page.get_image_info():
            bb = it["bbox"]
            if bb[2] - bb[0] < 120:  # figures are wide; excludes QR cards/icons
                continue
            if bb[3] <= cr.y0 + 4:
                gap = cr.y0 - bb[3]
            elif bb[1] >= cr.y1 - 4:
                gap = bb[1] - cr.y1
            else:
                gap = 0.0
            if best is None or gap < best:
                best = gap
        if best is not None and best < 40:
            ok += 1
            max_gap = max(max_gap, best)
        else:
            bad_caps.append((pno + 1, m.group(0), round(best, 1) if best is not None else None))
check(total == 39 and not bad_caps,
      f"spec 5.2: captions paired same-page gap<40pt: {ok}/{total} max_gap={max_gap:.1f}pt (bad={bad_caps[:4]})")

# 9. bundle parity + fonts -----------------------------------------------------------------
check(DL.exists() and sha(PDF) == sha(DL), "bundle download PDF identical")
fonts = {f[3] for p in doc for f in p.get_fonts()}
check(any("STIXTwoMath" in f for f in fonts) and any("Inter" in f for f in fonts),
      "2026 fonts still embedded")

# crops -------------------------------------------------------------------------------------
def render(pno, name):
    doc[pno - 1].get_pixmap(dpi=110).save(f"/tmp/bee9_{name}.png")
    print(f"crop /tmp/bee9_{name}.png p{pno}")


def find_page(key, start=0):
    for i in range(start, len(doc)):
        if key in pages_text[i]:
            return i + 1
    return None


for pno in [1, 16, 45, 102, 103, 110, 111, 112, 120, 121, 122]:
    render(pno, f"spec_p{pno}")
render(3, "p3_master_qr")
for slug, nm in [("BEE00-TOOLKIT", "qr_ch00"), ("BEE09-DCMOTOR", "qr_ch09"), ("BEE10-SLIP", "qr_ch10")]:
    p = find_page(slug)
    if p: render(p, nm)
for cap, nm in [("Figure 2.1:", "fig21"), ("Figure 5.2:", "fig52"), ("Figure 6.2:", "fig62"),
                ("Figure 7.1:", "fig71"), ("Figure 8.1:", "fig81"), ("Figure 9.1:", "fig91"),
                ("Figure 10.1:", "fig101"), ("Figure 11.1:", "fig111")]:
    p = find_page(cap)
    if p: render(p, nm)

print(f"\n{'ALL CHECKS PASS' if not fails else 'FAILURES: ' + str(fails)}")
sys.exit(1 if fails else 0)

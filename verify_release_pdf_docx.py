#!/usr/bin/env python3
"""verify_release_pdf_docx.py — Phase B (figures/QR/portal) + Phase C (page-by-page PDF/DOCX).

Exit 0 only with 0 errors and 0 warnings.
"""
import pathlib, re, sys, json, io
import fitz
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
D = ROOT / "05_MANUSCRIPT_DRAFTS"
BUILD = ROOT / "08_FINAL_BOOK_BUILD"
PDF = BUILD / "Fundamentals_of_Electrical_Engineering.pdf"
DOCX = BUILD / "Fundamentals_of_Electrical_Engineering.docx"
FAILS, WARNS = [], []
def fail(m): FAILS.append(m); print("FAIL", m)
def warn(m): WARNS.append(m); print("WARN", m)
def ok(m): print("PASS", m)

# ============ Phase B1: figures ============
refs = set()
for f in D.glob("*.md"):
    for m in re.finditer(r"!\[.*?\]\(([^)]+)\)", f.read_text()):
        refs.add(m.group(1))
# print-builder placed figures (script 13 FIGURE_MAP) live in 06_BOOK_ASSETS/figures
for img in sorted((ROOT / "06_BOOK_ASSETS/figures").glob("*.png")):
    rel = f"06_BOOK_ASSETS/figures/{img.name}"
    try:
        with Image.open(img) as im:
            w, h = im.size
            im.verify()
    except Exception as e:
        fail(f"figure {img.name}: PIL open failed {e}"); continue
    if w < 600:
        fail(f"figure {img.name}: width {w}px below 600px print threshold")
    if img.stat().st_size == 0:
        fail(f"figure {img.name}: zero bytes")
ok(f"figures audited: {len(list((ROOT/'06_BOOK_ASSETS/figures').glob('*.png')))} PNGs in 06_BOOK_ASSETS/figures")
cover = ROOT / "06_BOOK_ASSETS/cover/cover_front_300dpi.png"
if not cover.exists():
    fail("cover file missing")
else:
    with Image.open(cover) as im:
        if im.size[0] < 1000: fail(f"cover width {im.size[0]}px too small")

# ============ Phase B2: QR codes ============
try:
    import cv2
    HAVE_CV2 = True
except Exception:
    HAVE_CV2 = False
    fail("cv2 unavailable for QR decode")
manifest = json.loads((BUILD / "QR_CONTENT_MANIFEST.json").read_text())
# manifest shape: {PORTAL_BASE_URL, qr_url_template, shortcodes:[...]} (config form)
# or list of entries or dict of entries; normalise to [(code, {"url": ...})]
if isinstance(manifest, dict) and isinstance(manifest.get("codes"), list):
    items = [(e.get("shortcode") or e.get("code"), e) for e in manifest["codes"]]
elif isinstance(manifest, dict) and isinstance(manifest.get("shortcodes"), list):
    tmpl = manifest.get("qr_url_template", "{PORTAL_BASE_URL}/?qr={SHORTCODE}")
    base = manifest.get("PORTAL_BASE_URL", "")
    items = [(c, {"url": tmpl.replace("{PORTAL_BASE_URL}", base).replace("{SHORTCODE}", c)})
             for c in manifest["shortcodes"]]
else:
    entries = manifest if isinstance(manifest, list) else manifest.get("entries", manifest)
    if isinstance(entries, dict):
        items = list(entries.items())
    else:
        items = [(e.get("shortcode") or e.get("code"), e) for e in entries]
qr_dir = ROOT / "06_BOOK_ASSETS/qrcodes"
decoded = {}
if HAVE_CV2:
    det = cv2.QRCodeDetector()
    for png in sorted(qr_dir.glob("*.png")):
        img = cv2.imread(str(png))
        if img is None:
            fail(f"QR {png.name}: unreadable image"); continue
        val, pts, _ = det.detectAndDecode(img)
        if not val:
            fail(f"QR {png.name}: decode failed"); continue
        decoded[png.stem] = val
ok(f"QR decoded: {len(decoded)} PNGs")
for code, entry in items:
    if code is None: continue
    want_url = entry.get("url") if isinstance(entry, dict) else str(entry)
    got = decoded.get(code)
    if got is None:
        fail(f"QR {code}: no PNG/decode"); continue
    if want_url and got != want_url:
        fail(f"QR {code}: decoded {got!r} != manifest {want_url!r}")
# portal local verification (index handles ?qr=SHORTCODE)
portal = ROOT / "09_GITHUB_PUBLISH_BUNDLE/docs/index.html"
ptext = portal.read_text(errors="ignore") if portal.exists() else ""
if "?qr=" not in ptext and "qr=" not in ptext:
    fail("portal index.html lacks ?qr= handling")
for code in decoded:
    if code not in ptext and not list((ROOT / "09_GITHUB_PUBLISH_BUNDLE/docs").rglob("*")):
        fail(f"portal: shortcode {code} nowhere in docs")
# HTTP probe (live) — failure to connect is an error unless it is a sandbox block; record precisely
import urllib.request
probe_url = "https://pulkit2393.github.io/fundamentals-ee/"
try:
    req = urllib.request.Request(probe_url, method="HEAD")
    with urllib.request.urlopen(req, timeout=10) as r:
        if r.status != 200:
            fail(f"portal HTTP {r.status}")
        else:
            ok("portal HTTP 200")
except Exception as e:
    warn(f"portal HTTP probe inconclusive ({e}); local portal files verified instead")

# companion portal assets exist/non-empty
docs = ROOT / "09_GITHUB_PUBLISH_BUNDLE/docs"
for sub in ("quizzes", "sims", "downloads"):
    files = list((docs / sub).glob("*")) if (docs / sub).exists() else []
    if not files:
        fail(f"portal docs/{sub} empty/missing")
    for f in files:
        if f.is_file() and f.stat().st_size == 0:
            fail(f"portal file empty: {f}")
ok("portal assets present")

# ============ Phase C: PDF page-by-page ============
doc = fitz.open(PDF)
NPAGES = len(doc)
alltext = ""
GlyphNeed = "ΩµΦωαβδθλρπητ∠∥±×·√≤≥≠≈→∂∫∮ℛ℘−Δ"
glyph_found = {c: 0 for c in GlyphNeed}
LEAKS = ["**", "###", "`", "|---|", "../../", "![Figure", "[cite:", "TODO", "FIXME", "PLACEHOLDER", "<sup>", "<sub>", "<br>"]
for pno, page in enumerate(doc, 1):
    txt = page.get_text()
    alltext += txt + "\n"
    for c in GlyphNeed:
        if c in txt: glyph_found[c] += 1
    if "\ufffd" in txt or "□" in txt or ".notdef" in txt:
        fail(f"PDF p{pno}: replacement/notdef glyph")
    for pat in LEAKS:
        if pat == "TODO":
            if re.search(r"\bTODO\b", txt): fail(f"PDF p{pno}: TODO leak")
        elif pat in txt:
            fail(f"PDF p{pno}: markdown leak {pat!r}")
    # geometry: glyph spans within printable area (A4 595x842pt, margins 51pt sides).
    # Span bboxes measure actual ink; block bboxes can overstate (cell padding).
    W, H = page.rect.width, page.rect.height
    span_bad = None
    for blk in page.get_text("dict")["blocks"]:
        for ln in blk.get("lines", []):
            for sp in ln.get("spans", []):
                x0, y0, x1, y1 = sp["bbox"]
                if sp["text"].strip() and (x0 < 45 or x1 > W - 45):
                    span_bad = (x0, x1, sp["text"][:40]); break
            if span_bad: break
        if span_bad: break
    if span_bad:
        fail(f"PDF p{pno}: text span x-overflow {span_bad}")
    for im in page.get_image_info():
        x0, y0, x1, y1 = im["bbox"]
        full_bleed = (x0 >= 0 and y0 >= 0 and x1 <= W + 1 and y1 <= H + 1
                      and (x1 - x0) * (y1 - y0) > 0.9 * W * H)
        if not full_bleed and (x0 < 30 or x1 > W - 30 or y0 < 20 or y1 > H - 15):
            fail(f"PDF p{pno}: image overflow {im['bbox']}")
    # blank/sparse
    nchars = len(txt.strip())
    nimgs = len(page.get_image_info())
    if pno > 1 and nchars < 40 and nimgs == 0:
        fail(f"PDF p{pno}: blank page ({nchars} chars)")
    # caption adjacency: block lines starting 'Figure X.Y:' need an image above
    # within 140pt on same page (prose mentions of "Figure" are not captions)
    fig_tops = []
    for blk in page.get_text("dict")["blocks"]:
        for ln in blk.get("lines", []):
            ltxt = "".join(sp["text"] for sp in ln.get("spans", [])).strip()
            if re.match(r"Figure [\d.]+[:.]", ltxt):
                fig_tops.append(ln["bbox"][1])
    img_boxes = [im["bbox"] for im in page.get_image_info()]
    for ft in fig_tops:
        if not any(0 <= ft - b[3] <= 140 for b in img_boxes):
            fail(f"PDF p{pno}: Figure caption without image above (orphan caption)")
for c, n in glyph_found.items():
    if n == 0:
        fail(f"glyph {c!r} never rendered in PDF text")
ok(f"PDF pages audited: {NPAGES}")

# ---- True embedded-font glyph coverage gate (.notdef tofu boxes) ----
# page.get_text() + ToUnicode can report a character whose glyph the
# embedded subset actually draws as .notdef, so text checks alone pass
# tofu. For every embedded font: extract the real subset TTF, read its
# cmap with fontTools, and verify every ToUnicode CID maps through
# CIDToGIDMap to exactly that cmap glyph (present, not .notdef, with
# ink). Then walk every span on every page and require the span's font
# family to contain a real glyph for each non-whitespace character.
from fontTools.ttLib import TTFont as _TTFont
_font_cmap, _font_ink, _font_order, _font_firstpage = {}, {}, {}, {}
for _pno, _page in enumerate(doc, 1):
    for _f in _page.get_fonts(full=True):
        _xref = _f[0]
        _font_firstpage.setdefault(_xref, _pno)
        if _xref in _font_cmap:
            continue
        try:
            _tf = _TTFont(io.BytesIO(doc.extract_font(_xref)[3]), lazy=False)
            _font_cmap[_xref] = dict(_tf.getBestCmap() or {})
            _font_order[_xref] = list(_tf.getGlyphOrder())
            _glyf = _tf["glyf"]
            _font_ink[_xref] = {n for n in _font_order[_xref]
                                if n in _glyf and getattr(_glyf[n], "numberOfContours", 0) != 0}
        except Exception as _e:
            fail(f"GLYPH GATE font xref {_xref}: extract/cmap failed {_e}")
            _font_cmap[_xref], _font_order[_xref], _font_ink[_xref] = {}, [], set()

def _font_bad_cids(xref):
    """(cid, unicode) pairs whose drawn glyph disagrees with the subset cmap."""
    obj = doc.xref_object(xref)
    dm = re.search(r"/DescendantFonts\s*\[\s*(\d+) 0 R", obj)
    tm = re.search(r"/ToUnicode\s+(\d+) 0 R", obj)
    if not dm or not tm:
        return []
    gm = re.search(r"/CIDToGIDMap\s+(\d+) 0 R", doc.xref_object(int(dm.group(1))))
    if not gm:
        return []
    raw = doc.xref_stream(int(gm.group(1))) or b""
    gidmap = [int.from_bytes(raw[i:i + 2], "big") for i in range(0, len(raw) - 1, 2)]
    tu = (doc.xref_stream(int(tm.group(1))) or b"").decode("latin1")
    cid2uni = {}
    for block in re.findall(r"beginbfchar(.*?)endbfchar", tu, re.S):
        for a, b in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", block):
            cid2uni[int(a, 16)] = int(b[:4], 16)
    for block in re.findall(r"beginbfrange(.*?)endbfrange", tu, re.S):
        for a, b, c in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", block):
            lo, hi, uni = int(a, 16), int(b, 16), int(c[:4], 16)
            for cid in range(lo, hi + 1):
                cid2uni[cid] = uni + (cid - lo)
        for a, b, arr in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*\[([^\]]*)\]", block):
            lo = int(a, 16)
            for k, u in enumerate(re.findall(r"<([0-9A-Fa-f]+)>", arr)):
                cid2uni[lo + k] = int(u[:4], 16)
    cmap, order, ink = _font_cmap.get(xref, {}), _font_order.get(xref, []), _font_ink.get(xref, set())
    bad = []
    for cid, uni in sorted(cid2uni.items()):
        if cid == 0 or chr(uni).isspace():
            continue
        expect = cmap.get(uni)
        gid = gidmap[cid] if cid < len(gidmap) else None
        drawn = order[gid] if gid is not None and gid < len(order) else None
        if expect is None or expect == ".notdef" or expect not in ink or drawn != expect:
            bad.append((cid, uni, expect, drawn))
    return bad

for _xref in sorted(_font_cmap):
    _base = re.search(r"/BaseFont\s*/(\S+)", doc.xref_object(_xref))
    _bname = _base.group(1) if _base else str(_xref)
    for _cid, _uni, _expect, _drawn in _font_bad_cids(_xref):
        fail(f"GLYPH GATE font {_bname} (first p{_font_firstpage.get(_xref, '?')}) "
             f"CID {_cid} U+{_uni:04X} {chr(_uni)!r}: cmap={_expect!r} drawn={_drawn!r}")
_seen_glyph_fails = set()
for _pno, _page in enumerate(doc, 1):
    _cand = {}
    for _f in _page.get_fonts(full=True):
        _cand.setdefault(_f[3].split("+")[-1], []).append(_f[0])
    for _blk in _page.get_text("dict")["blocks"]:
        for _ln in _blk.get("lines", []):
            for _sp in _ln.get("spans", []):
                _xrefs = _cand.get(_sp["font"], [])
                for _ch in _sp["text"]:
                    if _ch.isspace():
                        continue
                    _cp = ord(_ch)
                    _ok_glyph = any((_font_cmap.get(_x, {}).get(_cp) not in (None, ".notdef")
                                     and _font_cmap.get(_x, {}).get(_cp) in _font_ink.get(_x, set()))
                                    for _x in _xrefs)
                    if not _ok_glyph:
                        _key = (_pno, _sp["font"], _cp)
                        if _key not in _seen_glyph_fails:
                            _seen_glyph_fails.add(_key)
                            fail(f"GLYPH GATE p{_pno} font={_sp['font']} U+{_cp:04X} {_ch!r} "
                                 f"snippet={_sp['text'][:80]!r}")
ok(f"glyph coverage gate: {len(_font_cmap)} embedded fonts verified (cmap + CIDToGIDMap + every span)")

# TOC bookmarks vs actual heading pages
toc = doc.get_toc()
for lvl, title, pg in toc:
    if pg < 1 or pg > NPAGES:
        fail(f"TOC {title!r} page {pg} out of range"); continue
    ptxt = doc[pg - 1].get_text()
    probe = re.sub(r"^\d+(\.\d+)*\s*", "", title).strip()[:24]
    if probe and probe not in ptxt:
        warn(f"TOC {title!r} -> p{pg}: heading snippet not found on page")
ok(f"TOC entries: {len(toc)}")

# orphan headings: heading-like last block in bottom 12% with no following body on page
for pno, page in enumerate(doc, 1):
    if pno == 1: continue
    blocks = [b for b in page.get_text("blocks") if b[4].strip()]
    if not blocks: continue
    last = blocks[-1]
    if last[1] > page.rect.height * 0.88 and len(last[4]) < 90 and re.match(r"^(\d+|[A-Z])(\.\d+)*\s+\S", last[4].strip()):
        fail(f"PDF p{pno}: possible orphan heading at page bottom: {last[4][:60]!r}")

# ============ DOCX ============
from docx import Document as DocxDoc
dx = DocxDoc(DOCX)
paras = [p.text for p in dx.paragraphs if p.text.strip()]
dtxt = "\n".join(paras)
for pat in LEAKS:
    if pat == "TODO":
        if re.search(r"\bTODO\b", dtxt): fail("DOCX: TODO leak")
    elif pat in dtxt:
        fail(f"DOCX: markdown leak {pat!r}")
if "\ufffd" in dtxt:
    fail("DOCX: replacement glyph")
ntab = len(dx.tables)
for i, tb in enumerate(dx.tables):
    widths = {len(r.cells) for r in tb.rows}
    if len(widths) > 1:
        fail(f"DOCX table {i}: inconsistent columns {widths}")
    if len(tb.rows) == 0:
        fail(f"DOCX table {i}: empty")
nimg = len([r for r in dx.part.rels.values() if "image" in r.reltype])
if nimg == 0:
    fail("DOCX: no embedded images")
for must in ["Chapter 0", "Chapter 12", "Appendix A", "Appendix B", "Appendix C"]:
    if must not in dtxt:
        fail(f"DOCX: missing section {must}")
ok(f"DOCX audited: {len(paras)} paragraphs, {ntab} tables, {nimg} images")

print()
if FAILS or WARNS:
    print(f"RELEASE PDF/DOCX: {len(FAILS)} ERRORS, {len(WARNS)} WARNINGS")
    for m in FAILS[:30]: print(" -", m)
    for m in WARNS[:10]: print(" ~", m)
    sys.exit(1)
print("ALL CHECKS PASS (figures, QR, PDF pages, DOCX)")
sys.exit(0)

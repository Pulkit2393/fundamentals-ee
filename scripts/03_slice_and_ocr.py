#!/usr/bin/env python3
"""Slice VERIFIED downloads to 2-6 page BEE/BEEE text (.md) in 02_SLICED_BEE_TEXT/.

PDF: PyMuPDF per-page text; window of <=6 pages around first BEE/BEEE match.
Scanned PDFs (avg <80 chars/page) fall back to local Ollama glm-ocr:q8_0
(page image -> text). HTML: +-7000 char window around first BEE match.
Slice header records institution, source URL and SHA-256 provenance.
Updates documents.slice_path + status=SLICED.
"""
import argparse
import base64
import os
import re
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

import requests

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
DB_PATH = BASE / "00_STATE" / "syllabus_registry.sqlite"
SLICE_DIR = BASE / "02_SLICED_BEE_TEXT"
OLLAMA = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
OCR_MODEL = os.environ.get("BEE_OCR_MODEL", "glm-ocr:q8_0")
BEE_RE = re.compile(
    r"basic\s+electrical|elements?\s+of\s+electrical|fundamentals?\s+of\s+electrical|"
    r"electrical\s+technology|\bB\.?E\.?E\.?E\.?\b|\bB\.?E\.?E\.?\b",
    re.I,
)


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def slug(s: str) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "-", s or "inst").strip("-")[:40]
    return s or "inst"


def ocr_page(png_bytes: bytes) -> str:
    payload = {
        "model": OCR_MODEL,
        "prompt": "Extract all text from this syllabus page image verbatim, preserving headings, unit numbers, course codes and lists. Output only the extracted text.",
        "images": [base64.b64encode(png_bytes).decode()],
        "stream": False,
    }
    r = requests.post(f"{OLLAMA}/api/generate", json=payload, timeout=300)
    r.raise_for_status()
    return (r.json().get("response") or "").strip()


def slice_pdf(path: Path) -> tuple[str, str, bool]:
    """Returns (body_md, note, ok). ok=False only if OCR was needed and failed."""
    import fitz
    doc = fitz.open(path)
    n = len(doc)
    pages = [doc[i].get_text() for i in range(n)]
    total_chars = sum(len(p) for p in pages)
    scanned = n > 0 and (total_chars / max(n, 1)) < 80
    def page_score(t: str) -> int:
        low = t.lower()
        s = 2 * len(BEE_RE.findall(t))
        if re.search(r"\bunit\b", low):
            s += 3
        if re.search(r"l\s*:\s*\d.{0,12}t\s*:\s*\d", low):
            s += 2
        if "credit" in low:
            s += 1
        return s

    matches = [i for i, t in enumerate(pages) if BEE_RE.search(t)]
    if not matches:
        matches = [i for i, t in enumerate(pages) if "electrical" in t.lower()][:1]
    if matches:
        # Anchor on the strongest BEE page (detailed syllabus), not the first
        # passing mention (course-list tables mention BEE pages earlier).
        anchor = max(matches, key=lambda i: (page_score(pages[i]), -i))
        start = anchor
        # Include preceding header page only if it has the BEE heading and the
        # anchor page lacks a subject/course-code header.
        if anchor > 0 and BEE_RE.search(pages[anchor - 1]) and not re.search(
                r"course code|subject\s*:", pages[anchor][:1500], re.I):
            start = anchor - 1
        end = min(n, start + 6)
        idxs = list(range(start, end))
    else:
        idxs = list(range(min(n, 6)))
    extra = [i + 1 for i in matches if i not in idxs]
    parts, ocr_ok = [], True
    for i in idxs:
        if scanned:
            try:
                pix = doc[i].get_pixmap(dpi=200)
                txt = ocr_page(pix.tobytes("png"))
                if not txt:
                    ocr_ok = False
                    txt = "[OCR_EMPTY]"
            except Exception as e:
                ocr_ok = False
                txt = f"[OCR_FAILED page {i+1}: {type(e).__name__}: {str(e)[:120]}]"
        else:
            txt = pages[i].strip() or "[no extractable text on page]"
        parts.append(f"## PDF page {i+1}\n\n{txt}")
    doc.close()
    note = (f"pdf_pages={n} scanned={scanned} slice_pages={[i+1 for i in idxs]}"
            + (f" extra_match_pages_not_in_slice={extra}" if extra else ""))
    body = "\n\n".join(parts)
    return body, note, (ocr_ok if scanned else True)


def slice_html(path: Path) -> tuple[str, str, bool]:
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(path.read_bytes(), "html.parser")
    for t in soup(["script", "style", "noscript"]):
        t.decompose()
    text = soup.get_text("\n")
    text = re.sub(r"\n{3,}", "\n\n", text)
    m = BEE_RE.search(text)
    if m and len(text) > 14000:
        a = max(0, m.start() - 7000)
        b = min(len(text), m.start() + 7000)
        window = ("[... window start ...]\n" if a > 0 else "") + text[a:b] + ("\n[... window end ...]" if b < len(text) else "")
        note = f"html_chars={len(text)} window={a}-{b}"
    else:
        window = text
        note = f"html_chars={len(text)} full_text"
    return window, note, True


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tier", action="append", dest="tiers")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--force", action="store_true", help="re-slice SLICED docs too")
    args = ap.parse_args()

    SLICE_DIR.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL;")
    statuses = ("VERIFIED", "SLICED") if args.force else ("VERIFIED",)
    rows = [dict(r) for r in con.execute(
        "SELECT d.id AS doc_id, d.source_url, d.sha256, d.local_path, d.status, d.notes AS doc_notes,"
        " i.id AS inst_id, i.name, i.short_name, i.state, i.tier"
        " FROM documents d JOIN institutions i ON i.id=d.institution_id"
        f" WHERE d.status IN ({','.join('?'*len(statuses))}) ORDER BY i.tier, i.id",
        statuses)]
    if args.tiers:
        rows = [r for r in rows if r["tier"] in args.tiers]
    if args.limit:
        rows = rows[: args.limit]
    print(f"slice: {len(rows)} documents", flush=True)

    n_ok = n_fail = 0
    for r in rows:
        src = BASE / r["local_path"] if r["local_path"] else None
        if not src or not src.exists():
            print(f"  !! doc{r['doc_id']} {r['short_name']}: missing raw file {r['local_path']}", flush=True)
            n_fail += 1
            continue
        is_pdf = src.suffix.lower() == ".pdf"
        try:
            if is_pdf:
                body, note, ok = slice_pdf(src)
            else:
                body, note, ok = slice_html(src)
        except Exception as e:
            print(f"  !! doc{r['doc_id']} {r['short_name']}: slice error {type(e).__name__}: {str(e)[:160]}", flush=True)
            con.execute("UPDATE documents SET notes=? WHERE id=?",
                        ((r["doc_notes"] + f" | slice_error={type(e).__name__}")[:1000], r["doc_id"]))
            con.commit()
            n_fail += 1
            continue
        header = (
            f"# BEE/BEEE slice — {r['short_name']}\n\n"
            f"- Institution: {r['name']}\n"
            f"- Tier: {r['tier']} | State: {r['state']}\n"
            f"- Source URL: {r['source_url']}\n"
            f"- SHA-256: {r['sha256']}\n"
            f"- Raw file: {r['local_path']}\n"
            f"- Slice note: {note}\n"
            f"- Sliced at: {now()}\n\n---\n\n"
        )
        out = SLICE_DIR / f"{r['tier']}__{slug(r['short_name'])}__doc{r['doc_id']}.md"
        out.write_text(header + body, encoding="utf-8")
        rel = str(out.relative_to(BASE))
        if ok:
            con.execute("UPDATE documents SET status='SLICED', slice_path=?, notes=? WHERE id=?",
                        (rel, (r["doc_notes"] + " | " + note)[:1000], r["doc_id"]))
            n_ok += 1
            print(f"  OK doc{r['doc_id']} {r['short_name']}: {note} -> {out.name}", flush=True)
        else:
            con.execute("UPDATE documents SET slice_path=?, notes=? WHERE id=?",
                        (rel, (r["doc_notes"] + " | " + note + " | OCR_INCOMPLETE see slice file")[:1000], r["doc_id"]))
            n_fail += 1
            print(f"  !! doc{r['doc_id']} {r['short_name']}: OCR incomplete ({note}) -> {out.name}", flush=True)
        con.commit()
    print(f"DONE sliced={n_ok} failed_or_incomplete={n_fail}", flush=True)
    con.close()


if __name__ == "__main__":
    main()


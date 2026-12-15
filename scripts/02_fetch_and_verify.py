#!/usr/bin/env python3
"""Fetch DISCOVERED candidate URLs, save raw files, SHA-256, verify BEE/BEEE.

Verification (all must hold for status=VERIFIED):
  1. Bytes downloaded (PDF magic or HTML with syllabus text).
  2. Text matches BEE/BEEE patterns (basic electrical / elements of electrical /
     fundamentals of electrical / electrical technology / BEE / BEEE).
  3. Institution plausibility: institution token in text OR host matches seed domain.
Candidates are tried in score order per institution until one verifies.
Blocked (403/429/CAPTCHA/tiny JS shell) -> MANUAL_FETCH_REQUIRED for that candidate.
Every fetched body is saved under its tier dir with sha256 in the DB.
"""
import argparse
import hashlib
import re
import sqlite3
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
DB_PATH = BASE / "00_STATE" / "syllabus_registry.sqlite"
TIER_DIRS = {
    "priority_state": BASE / "01_RAW_DOWNLOADS" / "01_priority_state",
    "aicte_model": BASE / "01_RAW_DOWNLOADS" / "02_aicte_model",
    "iit": BASE / "01_RAW_DOWNLOADS" / "03_iits",
    "nit": BASE / "01_RAW_DOWNLOADS" / "04_nits",
    "other_state": BASE / "01_RAW_DOWNLOADS" / "05_other_state_univs",
    "discovered": BASE / "01_RAW_DOWNLOADS" / "06_pan_india_discovered",
}
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36 (BEE syllabus harvester)"
BEE_RE = re.compile(
    r"basic\s+electrical|elements?\s+of\s+electrical|fundamentals?\s+of\s+electrical|"
    r"electrical\s+technology|\bB\.?E\.?E\.?E\.?\b|\bB\.?E\.?E\.?\b|basic\s+electrical\s+and\s+electronics",
    re.I,
)
STOP = {"university", "institute", "technology", "technical", "technologies", "national",
        "international", "indian", "india", "engineering", "college", "science", "sciences",
        "electrical", "electronics", "basic", "of", "and", "the", "for", "campus", "city",
        # Common-English / publisher-prone words that occur in unrelated texts
        # ("McGraw Hill", "north south poles", "S Chand Publications").
        "north", "south", "east", "west", "northern", "southern", "eastern", "western",
        "central", "hill", "valley", "park", "lake", "river", "mount", "mountain",
        "fort", "royal", "new", "old", "grand", "upper", "lower", "chand"}
GENERIC_ACRO = {"iit", "nit", "iiit"}


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def slug(s: str) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "-", s or "inst").strip("-")[:40]
    return s or "inst"


def inst_tokens(name: str, short: str) -> tuple[set[str], set[str]]:
    """(long tokens len>=4 not stopwords, acronyms len>=2 uppercase in short)."""
    words = re.findall(r"[A-Za-z]{2,}", f"{short} {name}")
    longs = {w.lower() for w in words if len(w) >= 4 and w.lower() not in STOP}
    acros = {t.lower() for t in re.findall(r"[A-Z]{2,}", short or "")}
    return longs, acros


def inst_hit_fn(text_low: str, name: str, short: str, longs: set[str], acros: set[str]) -> bool:
    """Strong institution match only. Pass if any of:
    - full short-name or full name substring present;
    - distinctive acronym (not iit/nit/iiit) as whole word;
    - >=2 distinct long tokens as whole words;
    - one long token occurring >=3 times as whole word.
    (A single token hit is too weak: e.g. 'S Chand Publications' in references.)"""
    s = (short or "").lower().strip()
    if s and s in text_low:
        return True
    n = (name or "").lower().strip()
    if n and n in text_low:
        return True
    for a in acros:
        if a not in GENERIC_ACRO and len(a) >= 3 and re.search(rf"\b{re.escape(a)}\b", text_low):
            return True
    distinct = 0
    for t in longs:
        c = len(re.findall(rf"\b{re.escape(t)}\b", text_low))
        if c >= 3:
            return True
        if c >= 1:
            distinct += 1
    return distinct >= 2


def download(url: str, timeout: int = 40, cap: int = 60_000_000):
    """Returns (status, content_type, body_bytes, error). One retry on transient errors."""
    err = ""
    for attempt in range(2):
        try:
            r = requests.get(url, timeout=timeout, headers={
                "User-Agent": UA,
                "Accept": "application/pdf,text/html,application/xhtml+xml,*/*;q=0.8",
            }, stream=True)
            body = b""
            for chunk in r.iter_content(65536):
                body += chunk
                if len(body) > cap:
                    body = body[:cap]
                    break
            r.close()
            if r.status_code >= 500 and attempt == 0:
                err = f"HTTP {r.status_code}"
                time.sleep(4)
                continue
            return r.status_code, (r.headers.get("Content-Type") or "")[:80], body, ""
        except Exception as e:
            err = f"{type(e).__name__}: {str(e)[:160]}"
            if attempt == 0:
                time.sleep(4)
    return 0, "", b"", err


def pdf_text(body: bytes) -> tuple[str, int]:
    import fitz  # pymupdf
    doc = fitz.open(stream=body, filetype="pdf")
    parts = []
    for page in doc[:400]:
        parts.append(page.get_text())
    n = len(doc)
    doc.close()
    return "\n".join(parts), n


def html_text(body: bytes) -> str:
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(body, "html.parser")
    for t in soup(["script", "style", "noscript"]):
        t.decompose()
    return soup.get_text("\n")


def blocked_reason(status: int, ctype: str, body: bytes) -> str:
    if status in (401, 403, 429):
        return f"HTTP {status} (login wall / bot block)"
    if not body:
        return "empty body"
    head = body[:4000].decode("utf-8", "ignore").lower()
    if any(k in head for k in ("captcha", "are you a robot", "access denied", "cloudflare", "enable javascript")):
        return "captcha/bot-wall page"
    if len(body) < 2000 and b"<html" in body[:500].lower():
        return "tiny HTML shell (JS portal?)"
    return ""


def process_candidate(doc: dict, inst: dict, rank: int) -> dict:
    """Fetch+verify one candidate. Returns DB update dict."""
    url = doc["source_url"]
    res = {"doc_id": doc["id"], "status": "FETCH_FAILED", "local_path": "", "sha256": "",
           "http_status": 0, "content_type": "", "byte_size": 0, "notes": ""}
    status, ctype, body, err = download(url)
    res.update(http_status=status, content_type=ctype, byte_size=len(body))
    if err and not body:
        res["notes"] = f"download failed: {err}"
        return res
    if len(body) < 500:
        res["status"] = "MANUAL_FETCH_REQUIRED"
        res["notes"] = blocked_reason(status, ctype, body) or f"HTTP {status}, body too small"
        return res
    is_pdf = body[:4] == b"%PDF" or "pdf" in ctype.lower()
    sha = hashlib.sha256(body).hexdigest()
    res["sha256"] = sha
    tier_dir = TIER_DIRS[inst["tier"]]
    tier_dir.mkdir(parents=True, exist_ok=True)
    ext = ".pdf" if is_pdf else ".html"
    fname = f"{slug(inst['short_name'])}__cand{rank}__{sha[:10]}{ext}"
    path = tier_dir / fname
    if not path.exists():
        path.write_bytes(body)
    res["local_path"] = str(path.relative_to(BASE))

    longs, acros = inst_tokens(inst["name"], inst["short_name"])
    host = urlparse(url).netloc.lower()
    domain = (inst["domain"] or "").lower()
    host_match = bool(domain) and (host == domain or host.endswith("." + domain))

    if is_pdf:
        try:
            text, npages = pdf_text(body)
        except Exception as e:
            res["status"] = "FETCH_FAILED"
            res["notes"] = f"pdf parse failed: {type(e).__name__}: {str(e)[:120]}"
            return res
        low = text.lower()
        bee = bool(BEE_RE.search(text))
        inst_hit = inst_hit_fn(low, inst["name"], inst["short_name"], longs, acros)
        scanned = npages > 0 and len(text) / max(npages, 1) < 80
        res["notes"] = f"pages={npages} bee_hit={bee} inst_hit={inst_hit} host_match={host_match} scanned={scanned}"
        if blocked_reason(status, ctype, body) and not bee:
            res["status"] = "MANUAL_FETCH_REQUIRED"
            res["notes"] += " | " + blocked_reason(status, ctype, body)
        elif bee and (inst_hit or host_match):
            res["status"] = "VERIFIED"
        elif bee:
            res["status"] = "FETCHED_UNMATCHED"
            res["notes"] += " | BEE text but institution not matched; treated as wrong-institution candidate"
        else:
            res["status"] = "REJECTED_NOT_BEE"
        return res

    # HTML
    try:
        text = html_text(body)
    except Exception as e:
        res["status"] = "FETCH_FAILED"
        res["notes"] = f"html parse failed: {type(e).__name__}"
        return res
    low = text.lower()
    bee = bool(BEE_RE.search(text))
    inst_hit = inst_hit_fn(low, inst["name"], inst["short_name"], longs, acros)
    blk = blocked_reason(status, ctype, body)
    res["notes"] = f"html_chars={len(text)} bee_hit={bee} inst_hit={inst_hit} host_match={host_match}"
    if blk and not bee:
        res["status"] = "MANUAL_FETCH_REQUIRED"
        res["notes"] += " | " + blk
    elif bee and len(text) >= 2000 and (inst_hit or host_match):
        res["status"] = "VERIFIED"
    elif bee:
        res["status"] = "FETCHED_HTML_INDEX"
        res["notes"] += " | syllabus index/short page; follow links manually (see HANDOVER)"
    else:
        res["status"] = "REJECTED_NOT_BEE"
    return res


def process_institution(inst: dict, docs: list[dict]) -> list[dict]:
    out = []
    verified = False
    for rank, doc in enumerate(docs, 1):
        if verified or rank > 3:
            break
        r = process_candidate(doc, inst, rank)
        r["institution_id"] = inst["id"]
        out.append(r)
        if r["status"] == "VERIFIED":
            verified = True
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tier", action="append", dest="tiers")
    ap.add_argument("--limit", type=int, default=0, help="max institutions this run")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()

    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL;")
    insts = [dict(r) for r in con.execute("SELECT * FROM institutions ORDER BY tier, id")]
    if args.tiers:
        insts = [i for i in insts if i["tier"] in args.tiers]
    todo = []
    for inst in insts:
        docs = [dict(r) for r in con.execute(
            "SELECT * FROM documents WHERE institution_id=? AND status IN ('DISCOVERED','FETCH_FAILED') ORDER BY score DESC, id",
            (inst["id"],))]
        # skip institutions that already have a VERIFIED doc
        if con.execute("SELECT COUNT(*) FROM documents WHERE institution_id=? AND status IN ('VERIFIED','SLICED','PARSED')",
                       (inst["id"],)).fetchone()[0]:
            continue
        if docs:
            todo.append((inst, docs))
    if args.limit:
        todo = todo[: args.limit]
    print(f"fetch: {len(todo)} institutions with DISCOVERED candidates", flush=True)

    n_ver = n_inst = 0
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(process_institution, inst, docs): (inst, docs) for inst, docs in todo}
        for fut in as_completed(futs):
            inst, _docs = futs[fut]
            try:
                results = fut.result()
            except Exception as e:
                print(f"!! {inst['short_name']}: worker error {type(e).__name__}: {str(e)[:160]}", flush=True)
                continue
            n_inst += 1
            best_status = ""
            for r in results:
                con.execute(
                    "UPDATE documents SET status=?, local_path=?, sha256=?, http_status=?,"
                    " content_type=?, byte_size=?, fetched_at=?, notes=? WHERE id=?",
                    (r["status"], r["local_path"], r["sha256"], r["http_status"],
                     r["content_type"], r["byte_size"], now(), r["notes"], r["doc_id"]),
                )
                if r["status"] == "VERIFIED":
                    best_status = "VERIFIED"
                print(f"  {inst['short_name']} doc{r['doc_id']}: {r['status']} http={r['http_status']} "
                      f"bytes={r['byte_size']} sha={r['sha256'][:10]} {r['notes'][:110]}", flush=True)
            con.commit()
            if best_status == "VERIFIED":
                n_ver += 1
    print(f"DONE institutions_done={n_inst} verified={n_ver}", flush=True)
    con.close()


if __name__ == "__main__":
    main()




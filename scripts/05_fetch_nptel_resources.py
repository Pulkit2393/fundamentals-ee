#!/usr/bin/env python3
"""Harvest open NPTEL Basic Electrical Engineering materials (grounding only).

Search-driven (ddgs: bing->yahoo->brave->auto). Downloads saved under
01_RAW_DOWNLOADS/07_nptel_materials/ with a manifest.json (URL + SHA-256 per
file); extracted text slices go to 02_SLICED_BEE_TEXT/nptel__*.md.
Deliberately does NOT write syllabus_registry.sqlite (safe to run while the
Phase-1 parse is running). Manuscript grounding only: no verbatim reuse
(originality enforced separately by scripts/07_verify_chapter.py).
"""
import hashlib
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
OUT_DIR = BASE / "01_RAW_DOWNLOADS" / "07_nptel_materials"
SLICE_DIR = BASE / "02_SLICED_BEE_TEXT"
MANIFEST = OUT_DIR / "manifest.json"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36 (NPTEL BEE harvester)"
QUERIES = [
    "NPTEL Basic Electrical Engineering course syllabus IIT",
    "NPTEL Basic Electrical Technology IIT Madras lecture notes pdf",
    "site:nptel.ac.in Basic Electrical Engineering course",
    "NPTEL Basic Electrical Engineering lecture notes pdf assignments",
    "NPTEL Electrical Technology basic electrical lecture pdf",
]
MAX_FETCH = 28


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def slug(s: str, n: int = 48) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "-", s or "nptel").strip("-")[:n]
    return s or "nptel"


def resolve_href(href: str):
    if href.startswith("http://") or href.startswith("https://"):
        return href
    if href.startswith("//"):
        return "https:" + href
    if href.startswith("/"):
        u = "https://duckduckgo.com" + href
        try:
            r = requests.get(u, timeout=20, headers={"User-Agent": UA}, stream=True)
            loc = r.headers.get("Location", "")
            final = r.url
            r.close()
            if loc.startswith("http"):
                return loc
            if final != u and "duckduckgo.com" not in final:
                return final
        except Exception:
            pass
    return None


def search(query: str, client, max_results: int = 10):
    for backend in ("bing", "yahoo", "brave", "auto"):
        try:
            results = list(client.text(query, max_results=max_results, backend=backend))
        except Exception:
            time.sleep(3)
            continue
        out = []
        for r in results:
            href = (r.get("href") or "").strip()
            url = resolve_href(href) if href else None
            if url:
                out.append((url, (r.get("title") or "").strip(), (r.get("body") or "").strip()))
        if out:
            return backend, out
        time.sleep(1)
    return "", []


def score(url: str, title: str, body: str) -> int:
    txt = f"{url} {title} {body}".lower()
    s = 0
    if "nptel.ac.in" in url.lower():
        s += 6
    if "iit" in txt:
        s += 1
    if ".pdf" in url.lower():
        s += 3
    if "basic electrical" in txt:
        s += 3
    if "syllabus" in txt or "lecture" in txt or "course" in txt:
        s += 2
    if "assignment" in txt:
        s += 1
    if any(x in txt for x in ("slideshare", "scribd", "coursehero")):
        s -= 6
    return s


def download(url: str, timeout: int = 45, cap: int = 40_000_000):
    err = ""
    for attempt in range(2):
        try:
            r = requests.get(url, timeout=timeout, headers={
                "User-Agent": UA, "Accept": "application/pdf,text/html,*/*;q=0.8"}, stream=True)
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
            err = f"{type(e).__name__}: {str(e)[:150]}"
            if attempt == 0:
                time.sleep(4)
    return 0, "", b"", err


def extract_text(body: bytes, is_pdf: bool) -> str:
    if is_pdf:
        import fitz
        doc = fitz.open(stream=body, filetype="pdf")
        parts = [doc[i].get_text() for i in range(min(len(doc), 120))]
        doc.close()
        return "\n".join(parts)[:90000]
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(body, "html.parser")
    for t in soup(["script", "style", "noscript"]):
        t.decompose()
    return re.sub(r"\n{3,}", "\n\n", soup.get_text("\n"))[:90000]


def crawl_nptel_discipline():
    """Fallback when search engines throttle: crawl nptel.ac.in course index.

    Returns list of (url, title, via) for course pages + linked PDFs found by
    following links present on those pages (no guessed URLs).
    """
    from bs4 import BeautifulSoup
    from urllib.parse import urljoin
    base = "https://nptel.ac.in/courses?discipline=108"
    out = [(base, "NPTEL Electrical Engineering course index", "nptel-crawl:index")]
    try:
        r = requests.get(base, timeout=40, headers={"User-Agent": UA})
        if r.status_code != 200:
            return out
        soup = BeautifulSoup(r.text, "html.parser")
        keys = ("basic electrical", "electrical technology", "basic circuits", "circuit theory", "electrical circuits")
        courses = []
        for a in soup.find_all("a", href=True):
            t = a.get_text(" ", strip=True)
            if any(k in t.lower() for k in keys):
                courses.append((urljoin(base, a["href"]), t))
        seen = set()
        for url, title in courses:
            if url in seen:
                continue
            seen.add(url)
            out.append((url, title, "nptel-crawl:discipline"))
            try:
                cr = requests.get(url, timeout=40, headers={"User-Agent": UA})
                if cr.status_code != 200:
                    continue
                csoup = BeautifulSoup(cr.text, "html.parser")
                npdf = 0
                for a in csoup.find_all("a", href=True):
                    h = urljoin(url, a["href"])
                    at = a.get_text(" ", strip=True).lower()
                    if npdf < 6 and (h.lower().endswith(".pdf") or "download" in at or "syllabus" in at):
                        if h not in seen:
                            seen.add(h)
                            out.append((h, f"{title} — linked material", "nptel-crawl:course-page"))
                            npdf += 1
            except Exception:
                continue
            time.sleep(0.8)
    except Exception:
        pass
    return out


def main() -> None:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--crawl-only", action="store_true", help="skip ddgs search, crawl nptel.ac.in directly")
    args = ap.parse_args()
    from ddgs import DDGS
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    SLICE_DIR.mkdir(parents=True, exist_ok=True)
    client = DDGS()
    cand: dict[str, tuple] = {}
    queries = [] if args.crawl_only else QUERIES
    for q in queries:
        backend, results = search(q, client)
        print(f"query [{backend}] {q}: {len(results)} results", flush=True)
        for url, title, body in results:
            sc = score(url, title, body)
            if sc >= 4 and (url not in cand or sc > cand[url][0]):
                cand[url] = (sc, title, f"ddgs:{backend}:{q}")
        time.sleep(1.2)
    ordered = sorted(cand.items(), key=lambda kv: -kv[1][0])[:MAX_FETCH]
    if not ordered:
        print("search yielded 0 candidates; falling back to direct NPTEL crawl", flush=True)
        crawled = crawl_nptel_discipline()
        ordered = [(u, (10, t, v)) for (u, t, v) in crawled][:MAX_FETCH]
        print(f"crawl yielded {len(ordered)} candidates", flush=True)
    print(f"fetching {len(ordered)} NPTEL candidates", flush=True)

    items, seen_sha = [], set()
    for rank, (url, (sc, title, via)) in enumerate(ordered, 1):
        status, ctype, body, err = download(url)
        rec = {"rank": rank, "score": sc, "title": title, "source_url": url, "discovered_via": via,
               "http_status": status, "content_type": ctype, "byte_size": len(body),
               "local_path": "", "sha256": "", "slice_path": "", "status": "FETCH_FAILED", "notes": err}
        if body and len(body) >= 500:
            sha = hashlib.sha256(body).hexdigest()
            rec["sha256"] = sha
            if sha in seen_sha:
                rec["status"] = "DUPLICATE_SHA_SKIPPED"
                items.append(rec)
                print(f"  dup  {title[:60]} ({url[:70]})", flush=True)
                continue
            seen_sha.add(sha)
            is_pdf = body[:4] == b"%PDF" or "pdf" in ctype.lower()
            ext = ".pdf" if is_pdf else ".html"
            fname = f"{slug(title or urlparse(url).path.rsplit('/',1)[-1])}__{sha[:10]}{ext}"
            path = OUT_DIR / fname
            if not path.exists():
                path.write_bytes(body)
            rec["local_path"] = str(path.relative_to(BASE))
            try:
                text = extract_text(body, is_pdf)
                rec["status"] = "FETCHED"
                rec["notes"] = f"chars={len(text)}"
                if text.strip():
                    spath = SLICE_DIR / f"nptel__{slug(title or 'material')}__{sha[:10]}.md"
                    header = (f"# NPTEL BEE material — {title}\n\n- Source URL: {url}\n- SHA-256: {sha}\n"
                              f"- Raw file: {rec['local_path']}\n- Extracted at: {now()}\n\n---\n\n")
                    spath.write_text(header + text, encoding="utf-8")
                    rec["slice_path"] = str(spath.relative_to(BASE))
            except Exception as e:
                rec["status"] = "FETCHED_NO_TEXT"
                rec["notes"] = f"{type(e).__name__}: {str(e)[:140]}"
        items.append(rec)
        print(f"  [{rank}] {rec['status']} score={sc} bytes={len(body)} {url[:95]}", flush=True)
        time.sleep(0.6)

    manifest = {"generated_at": now(), "queries": QUERIES, "items": items}
    MANIFEST.write_text(json.dumps(manifest, indent=1, ensure_ascii=False), encoding="utf-8")
    ok = sum(1 for i in items if i["status"].startswith("FETCHED"))
    print(f"DONE fetched={ok} of {len(items)} -> {OUT_DIR} + manifest.json", flush=True)


if __name__ == "__main__":
    main()


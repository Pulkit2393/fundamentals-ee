#!/usr/bin/env python3
"""Discover BEE/BEEE syllabus URLs per institution via ddgs (DuckDuckGo).

Backends tried in order: bing -> yahoo -> brave -> auto (direct http hrefs).
lite/html backends return opaque /go/v1/ redirect hrefs, so they are avoided;
redirect hrefs are still resolved best-effort when encountered.

Resumable: progress in 00_STATE/crawl_checkpoint.json (saved per institution)
and candidates in syllabus_registry.sqlite (documents, status=DISCOVERED).
"""
import argparse
import json
import re
import sqlite3
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

import requests

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
DB_PATH = BASE / "00_STATE" / "syllabus_registry.sqlite"
CKPT_PATH = BASE / "00_STATE" / "crawl_checkpoint.json"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"
BACKENDS = ["bing", "yahoo", "brave", "auto"]
MIRROR_HOSTS = ("scribd.com", "slideshare.net", "coursehero.com", "studocu", "vdocument", "idoc.pub", "dokumen.pub")


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load_ckpt() -> dict:
    if CKPT_PATH.exists():
        try:
            return json.loads(CKPT_PATH.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"institutions": {}, "updated": ""}


def save_ckpt(ck: dict) -> None:
    ck["updated"] = now()
    tmp = CKPT_PATH.with_suffix(".tmp")
    tmp.write_text(json.dumps(ck, indent=1, ensure_ascii=False), encoding="utf-8")
    tmp.replace(CKPT_PATH)


def resolve_href(href: str) -> str | None:
    if href.startswith("http://") or href.startswith("https://"):
        return href
    if href.startswith("//"):
        href = "https:" + href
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


def search_once(ddgs_client, query: str, max_results: int = 8):
    """Return (backend, [(url,title,body),...]) from first backend yielding http URLs."""
    last_err = ""
    for backend in BACKENDS:
        try:
            results = list(ddgs_client.text(query, max_results=max_results, backend=backend))
        except Exception as e:  # DDGSException, ratelimit, network...
            last_err = f"{backend}: {type(e).__name__}: {str(e)[:120]}"
            time.sleep(3)
            continue
        out = []
        for r in results:
            href = (r.get("href") or "").strip()
            if not href:
                continue
            url = resolve_href(href)
            if not url:
                continue
            out.append((url, (r.get("title") or "").strip(), (r.get("body") or "").strip()))
        if out:
            return backend, out
        last_err = f"{backend}: no http results ({len(results)} raw)"
        time.sleep(1)
    return "", []


def score_candidate(url: str, title: str, body: str, domain: str) -> int:
    txt = f"{url} {title} {body}".lower()
    s = 0
    if ".pdf" in url.lower():
        s += 4
    if "basic electrical" in txt:
        s += 3
    if "beee" in txt or "basic electrical and electronics" in txt:
        s += 3
    if "syllabus" in txt:
        s += 2
    if re.search(r"\bbee\b", txt):
        s += 1
    host = urlparse(url).netloc.lower()
    if domain and (host == domain.lower() or host.endswith("." + domain.lower()) or domain.lower().split(".")[0] in host):
        s += 2
    if any(m in host for m in MIRROR_HOSTS):
        s -= 6
    return s


def queries_for(inst: dict) -> list[str]:
    short = inst["short_name"] or inst["name"]
    domain = inst["domain"] or ""
    if inst["tier"] == "aicte_model":
        return [
            "AICTE model curriculum Basic Electrical Engineering ESC syllabus pdf",
            "AICTE model syllabus UG Electrical Engineering pdf aicte.gov.in",
            "site:aicte.gov.in model curriculum electrical engineering pdf",
        ]
    qs = [
        f"{short} Basic Electrical Engineering syllabus pdf",
        f"{short} BEEE Basic Electrical and Electronics Engineering syllabus pdf",
    ]
    if domain:
        qs.append(f"site:{domain} Basic Electrical Engineering syllabus")
    return qs


def discover_institution(ddgs_client, inst: dict, max_per_inst: int):
    """Returns (candidates[(score,url,title,via)], queries_run, status, error)."""
    domain = inst["domain"] or ""
    best: dict[str, tuple] = {}
    ran: list[str] = []
    err = ""
    for qi, q in enumerate(queries_for(inst)):
        # Skip 3rd (site:) query when we already have a strong candidate.
        if qi >= 2 and best and max(v[0] for v in best.values()) >= 7:
            break
        backend, results = search_once(ddgs_client, q)
        ran.append(f"{backend or 'FAIL'}|{q}")
        if not results:
            err = f"no results for query: {q}"
            time.sleep(2)
            continue
        for url, title, body in results:
            sc = score_candidate(url, title, body, domain)
            if sc < 3:
                continue
            via = f"ddgs:{backend}:{q}"
            if url not in best or sc > best[url][0]:
                best[url] = (sc, url, title, via)
        time.sleep(1.2)
    cands = sorted(best.values(), key=lambda v: -v[0])[:max_per_inst]
    if cands:
        return cands, ran, "DISCOVERED", ""
    return [], ran, ("ERROR" if err and len(ran) >= 2 else "NOT_FOUND"), err


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tier", action="append", dest="tiers", help="tier to process (repeatable); default all")
    ap.add_argument("--limit", type=int, default=0, help="max institutions this run (0=all pending)")
    ap.add_argument("--max-per-inst", type=int, default=3)
    ap.add_argument("--force", action="store_true", help="redo NOT_FOUND/ERROR institutions")
    args = ap.parse_args()

    from ddgs import DDGS

    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL;")
    q = "SELECT * FROM institutions"
    params: list = []
    if args.tiers:
        q += " WHERE tier IN (%s)" % ",".join("?" * len(args.tiers))
        params += args.tiers
    q += " ORDER BY tier, id"
    insts = [dict(r) for r in con.execute(q, params)]
    have_docs = {r[0] for r in con.execute("SELECT DISTINCT institution_id FROM documents")}
    ck = load_ckpt()
    done_ids = {int(k) for k, v in ck["institutions"].items()
                if v.get("status") in ("DISCOVERED", "NOT_FOUND") and not args.force}
    pending = [i for i in insts if i["id"] not in have_docs and i["id"] not in done_ids]
    if args.limit:
        pending = pending[: args.limit]
    print(f"discover: {len(pending)} pending of {len(insts)} institutions", flush=True)

    client = DDGS()
    n_ok = n_none = n_err = 0
    for n, inst in enumerate(pending, 1):
        try:
            cands, ran, status, err = discover_institution(client, inst, args.max_per_inst)
        except Exception as e:
            cands, ran, status, err = [], [], "ERROR", f"{type(e).__name__}: {str(e)[:200]}"
        for sc, url, title, via in cands:
            con.execute(
                "INSERT OR IGNORE INTO documents(institution_id,title,source_url,status,discovered_via,score)"
                " VALUES (?,?,?,?,?,?)",
                (inst["id"], title, url, "DISCOVERED", via, sc),
            )
        con.commit()
        ck["institutions"][str(inst["id"])] = {
            "short": inst["short_name"], "tier": inst["tier"], "status": status,
            "candidates": len(cands), "queries": ran, "error": err, "ts": now(),
        }
        save_ckpt(ck)
        tag = "+" if status == "DISCOVERED" else ("!" if status == "ERROR" else "-")
        print(f"[{n}/{len(pending)}] {tag} {inst['short_name']} ({inst['tier']}): {status} cands={len(cands)}"
              + (f" top={cands[0][1][:90]}" if cands else ""), flush=True)
        if status == "DISCOVERED":
            n_ok += 1
        elif status == "ERROR":
            n_err += 1
            try:
                client = DDGS()
            except Exception:
                pass
        else:
            n_none += 1
    print(f"DONE discovered={n_ok} not_found={n_none} error={n_err}", flush=True)
    con.close()


if __name__ == "__main__":
    main()


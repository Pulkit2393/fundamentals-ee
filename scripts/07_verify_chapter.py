#!/usr/bin/env python3
"""Originality check: word n-gram overlap of a manuscript chapter vs all sources.

Corpus = every slice in 02_SLICED_BEE_TEXT/ (university BEE slices + nptel__*)
plus syllabus text fields from 03_STRUCTURED_JSON/*.json.
A chapter passes only with ZERO shared word n-grams (default n=8) against the
corpus. Shared boilerplate (course names etc.) is far shorter than 8 words, so
any hit indicates copied phrasing that must be rewritten.

Usage: python3 scripts/07_verify_chapter.py FILE [FILE...] [--ngram 8]
Exit code 0 = clean, 1 = overlaps found.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
SLICE_DIR = BASE / "02_SLICED_BEE_TEXT"
JSON_DIR = BASE / "03_STRUCTURED_JSON"
WORD_RE = re.compile(r"[a-z0-9]+")
STOP_LABELS = ("source url", "sha-256", "raw file", "institution", "tier", "state")


def tokens(text: str) -> list[str]:
    return WORD_RE.findall(text.lower())


def shingle(words: list[str], i: int, n: int) -> int:
    return int.from_bytes(hashlib.blake2b(" ".join(words[i:i + n]).encode(), digest_size=8).digest(), "little")


def corpus_texts():
    for p in sorted(SLICE_DIR.glob("*.md")):
        # Skip manuscript drafts if ever copied here; slices only.
        yield p.name, p.read_text(encoding="utf-8", errors="ignore")
    for p in sorted(JSON_DIR.glob("*.json")):
        if p.name == "reference_books_catalog.json":
            continue
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        syl = d.get("syllabus") or {}
        parts = [str(syl.get("course_title") or ""), str(syl.get("source_note") or "")]
        for u in (syl.get("units") or []):
            if isinstance(u, dict):
                parts.append(str(u.get("title") or ""))
                parts.extend(str(t) for t in (u.get("topics") or []))
        parts.extend(str(b) for b in (syl.get("reference_books") or syl.get("textbooks_recommended") or []))
        parts.extend(str(t) for t in (syl.get("lab_topics") or []))
        yield p.name, "\n".join(parts)


def build_index(n: int) -> dict[int, tuple[str, int]]:
    idx: dict[int, tuple[str, int]] = {}
    total = 0
    for name, text in corpus_texts():
        w = tokens(text)
        total += max(0, len(w) - n + 1)
        for i in range(len(w) - n + 1):
            h = shingle(w, i, n)
            if h not in idx:
                idx[h] = (name, i)
    print(f"corpus shingles: {total} ({len(idx)} unique) n={n}", file=sys.stderr)
    return idx


def check_file(path: Path, idx: dict, n: int, max_report: int = 15) -> int:
    text = path.read_text(encoding="utf-8", errors="ignore")
    w = tokens(text)
    hits = []
    seen = set()
    for i in range(len(w) - n + 1):
        h = shingle(w, i, n)
        if h in idx and h not in seen:
            seen.add(h)
            hits.append((i, idx[h]))
    print(f"\n== {path.name}: {len(w)} words, {len(w)-n+1} shingles, overlaps={len(hits)}")
    for pos, (src, spos) in hits[:max_report]:
        print(f"  chapter@{pos}: \"{' '.join(w[pos:pos+n])}\"")
        print(f"    source {src}@{spos}")
    if len(hits) > max_report:
        print(f"  ... and {len(hits)-max_report} more")
    return len(hits)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--ngram", type=int, default=8)
    ap.add_argument("--max-report", type=int, default=15)
    args = ap.parse_args()
    idx = build_index(args.ngram)
    total = 0
    for f in args.files:
        total += check_file(Path(f), idx, args.ngram, args.max_report)
    print(f"\nTOTAL overlaps={total} -> {'CLEAN' if total == 0 else 'REWRITE REQUIRED'}")
    sys.exit(0 if total == 0 else 1)


if __name__ == "__main__":
    main()

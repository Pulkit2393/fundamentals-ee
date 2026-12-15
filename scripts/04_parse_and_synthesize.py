#!/usr/bin/env python3
"""Parse SLICED BEE/BEEE text to structured JSON via local Ollama, then synthesize.

Parse: ONLY slice text is used; units tagged domain=ELECTRICAL|ELECTRONICS.
Primary model qwen4:35b-a3b-nvfp4, fallback qwen3.8:27b-mlx (env-overridable).
Synthesis (coverage matrix, Del Toro blueprint, lab scope, HANDOVER) is derived
programmatically from DB + parsed JSONs only -- no invented syllabus content.
"""
import argparse
import json
import os
import re
import sqlite3
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import requests

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
DB_PATH = BASE / "00_STATE" / "syllabus_registry.sqlite"
JSON_DIR = BASE / "03_STRUCTURED_JSON"
SYNTH_DIR = BASE / "04_DEL_TORO_SYNTHESIS"
OLLAMA = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
MODEL = os.environ.get("BEE_PARSE_MODEL", "qwen4:35b-a3b-nvfp4")
MODEL2 = os.environ.get("BEE_PARSE_MODEL2", "qwen3.8:27b-mlx")

SYSTEM = (
    "You convert one syllabus slice into strict JSON. Rules: use ONLY the provided slice text. "
    "Never invent course titles, codes, credits, units, topics or books; if absent use null or []. "
    "The slice may contain neighbouring subjects (e.g. Mathematics before/after); extract ONLY the "
    "Basic Electrical Engineering / Basic Electrical and Electronics Engineering / Elements of "
    "Electrical Engineering course section and ignore all other subjects. "
    "Tag every unit: domain ELECTRICAL (DC/AC circuits, transformers, electrical machines, power "
    "systems/installations, measuring instruments, electromagnetics) or ELECTRONICS (semiconductor "
    "devices, diodes, BJTs/transistors, op-amps/amplifiers, digital logic). "
    "Split topics into short verbatim topic strings copied or closely paraphrased from the slice."
)
SCHEMA_HINT = (
    'Return ONLY JSON of shape: {"institution": str, "course_title": str|null, '
    '"course_code": str|null, "credits": str|null, "semester": str|null, '
    '"units": [{"unit_no": str|null, "title": str, "topics": [str], "domain": "ELECTRICAL"|"ELECTRONICS"}], '
    '"lab_topics": [str], "reference_books": [str], "source_note": str}'
)

ELECTRONICS_KW = ["diode", "bjt", "transistor", "op-amp", "opamp", "operational amplifier",
                  "logic gate", "digital", "mosfet", "thyristor", "zener", "flip-flop", "pn junction"]
ELECTRICAL_KW = ["kirchhoff", "superposition", "thevenin", "transformer", "induction motor",
                 "synchronous", "alternator", "three phase", "three-phase", "power factor",
                 "transmission", "earthing", "wiring", "ac circuit", "a.c. circuit", "dc circuit", "d.c. circuit"]


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def slug(s: str) -> str:
    s = re.sub(r"[^A-Za-z0-9]+", "-", s or "inst").strip("-")[:40]
    return s or "inst"


def ollama_json(model: str, system: str, prompt: str, timeout: int = 600, num_predict: int = 3072) -> dict:
    r = requests.post(f"{OLLAMA}/api/generate", json={
        "model": model, "system": system, "prompt": prompt,
        "options": {"temperature": 0.1, "num_predict": num_predict},
        "format": "json", "stream": False,
    }, timeout=timeout)
    r.raise_for_status()
    raw = (r.json().get("response") or "").strip()
    # Strip code fences if present despite format=json.
    raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.S)
    try:
        return json.loads(raw)
    except Exception as e:
        raise ValueError(f"{type(e).__name__}: {e} raw_head={raw[:160]!r} raw_len={len(raw)}") from e


def fix_domains(data: dict) -> dict:
    units = data.get("units") or []
    for u in units:
        if not isinstance(u, dict):
            continue
        txt = ((u.get("title") or "") + " " + " ".join(u.get("topics") or [])).lower()
        ekw = any(k in txt for k in ELECTRONICS_KW)
        lkw = any(k in txt for k in ELECTRICAL_KW)
        dom = str(u.get("domain") or "").upper().strip()
        if dom not in ("ELECTRICAL", "ELECTRONICS"):
            u["domain"] = "ELECTRONICS" if (ekw and not lkw) else "ELECTRICAL"
            u["_domain_corrected"] = True
        elif dom == "ELECTRICAL" and ekw and not lkw:
            u["domain"] = "ELECTRONICS"
            u["_domain_corrected"] = True
        elif dom == "ELECTRONICS" and lkw and not ekw:
            u["domain"] = "ELECTRICAL"
            u["_domain_corrected"] = True
    return data


def parse_doc(row: dict) -> tuple[dict | None, str, str]:
    """Returns (parsed_dict|None, model_used, error)."""
    text = (BASE / row["slice_path"]).read_text(encoding="utf-8")
    # Drop the provenance header (up to first ---) but keep a short institution line.
    body = text.split("\n---\n", 1)[-1] if "\n---\n" in text else text
    body = body[:14000]
    prompt = (f"{SCHEMA_HINT}\n\nInstitution (from provenance header): {row['name']}\n\n"
              f"SLICE TEXT:\n{body}")
    short_prompt = prompt + "\n\nKeep each unit to at most 10 short topics so the JSON fits."
    if os.environ.get("BEE_FAST_PARSE"):
        attempts = [(MODEL, short_prompt, 6144), (MODEL2, short_prompt, 6144)]
    else:
        attempts = [(MODEL, prompt, 3072), (MODEL, short_prompt, 6144), (MODEL2, short_prompt, 6144)]
    errs = []
    for model, pmt, npred in attempts:
        try:
            data = ollama_json(model, SYSTEM, pmt, num_predict=npred)
            if isinstance(data, dict) and isinstance(data.get("units"), list) and len(data["units"]) > 0:
                return fix_domains(data), model, ""
            errs.append(f"{model}({npred}): empty/invalid units")
        except Exception as e:
            errs.append(f"{model}({npred}): {type(e).__name__}: {str(e)[:220]}")
    return None, "", " | ".join(errs)[:900]


# ---------------- synthesis: clusters ----------------
ELEC_CLUSTERS = [
    ("DC Circuits & Magnetic Circuits", ["dc network", "d.c. network", "kirchhoff", "superposition",
     "thevenin", "norton", "nodal analysis", "mesh analysis", "star-delta", "star delta",
     "magnetic circuit", "mmf", "reluctance", "ohm's law", "ohms law", "electric circuit", "dc circuit", "d.c. circuit"]),
    ("AC Circuits & Three-Phase Systems", ["a.c. circuit", "ac circuit", "single phase", "single-phase",
     "three phase", "three-phase", "phasor", "resonance", "power factor", "polyphase", "form factor", "rms"]),
    ("Transformers", ["transformer"]),
    ("Electrical Machines", ["induction motor", "dc machine", "d.c. machine", "dc generator", "dc motor",
     "synchronous machine", "synchronous generator", "alternator", "electrical machine", "electric motor"]),
    ("Power Systems, Installations & Safety", ["transmission", "distribution", "power plant", "substation",
     "wiring", "earthing", "illumination", "switchgear", "power system", "domestic", "cable", "fuse"]),
    ("Measuring Instruments", ["measuring instrument", "ammeter", "voltmeter", "wattmeter",
     "energy meter", "multimeter", "measurement of"]),
]
ELEC_TRONIC_CLUSTERS = [
    ("Semiconductor Devices", ["diode", "led", "zener", "bjt", "transistor", "mosfet", "thyristor", "scr", "pn junction", "p-n junction", "semiconductor"]),
    ("Analog Electronics", ["op-amp", "opamp", "operational amplifier", "amplifier", "oscillator", "555 timer", "ic 555"]),
    ("Digital Electronics", ["logic gate", "digital", "boolean", "flip-flop", "flip flop", "counter", "encoder", "decoder", "multiplexer", "number system"]),
]


ELEC_PRIORITY = ["Transformers", "Electrical Machines", "Power Systems, Installations & Safety",
                 "Measuring Instruments", "AC Circuits & Three-Phase Systems", "DC Circuits & Magnetic Circuits"]
ELECT_PRIORITY = ["Semiconductor Devices", "Analog Electronics", "Digital Electronics"]


def _best_cluster(title_low: str, topics_low: str, clusters: list, priority: list[str]) -> str | None:
    """Highest keyword-hit cluster (title hits weigh double); ties broken by priority."""
    best, best_key = None, None
    for name, kws in clusters:
        hits = 2 * sum(1 for k in kws if k in title_low) + sum(1 for k in kws if k in topics_low)
        if hits == 0:
            continue
        key = (hits, -priority.index(name) if name in priority else -99)
        if best_key is None or key > best_key:
            best, best_key = name, key
    return best


def assign_cluster(unit: dict) -> tuple[str, str]:
    """Returns (cluster_name, domain). Scored, title-weighted assignment within domain first."""
    title_low = (unit.get("title") or "").lower()
    topics_low = " ".join(unit.get("topics") or []).lower()
    dom = str(unit.get("domain") or "ELECTRICAL").upper()
    if dom == "ELECTRONICS":
        got = _best_cluster(title_low, topics_low, ELEC_TRONIC_CLUSTERS, ELECT_PRIORITY)
        if got:
            return got, dom
        got = _best_cluster(title_low, topics_low, ELEC_CLUSTERS, ELEC_PRIORITY)
        return (got or "Other (verbatim in JSON)"), dom
    got = _best_cluster(title_low, topics_low, ELEC_CLUSTERS, ELEC_PRIORITY)
    if got:
        return got, dom
    got = _best_cluster(title_low, topics_low, ELEC_TRONIC_CLUSTERS, ELECT_PRIORITY)
    return (got or "Other (verbatim in JSON)"), dom


def norm_topic(t: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", (t or "").lower())).strip()


def load_parsed(con) -> list[dict]:
    rows = [dict(r) for r in con.execute(
        "SELECT d.id AS doc_id, d.source_url, d.sha256, d.slice_path, d.json_path,"
        " i.name, i.short_name, i.state, i.tier FROM documents d JOIN institutions i ON i.id=d.institution_id"
        " WHERE d.status='PARSED' ORDER BY i.tier, i.short_name")]
    out = []
    for r in rows:
        p = BASE / r["json_path"] if r["json_path"] else None
        if not p or not p.exists():
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        r["data"] = data.get("syllabus") or {}
        r["units"] = r["data"].get("units") or []
        out.append(r)
    return out


def evidence_level(pct: float) -> str:
    if pct >= 75:
        return "CORE (HIGH >=75%)"
    if pct >= 40:
        return "MODERATE (40-74%)"
    if pct > 0:
        return "BRIDGE (1-39%)"
    return "ABSENT in parsed set"


def cluster_stats(parsed: list[dict]) -> dict:
    stats: dict[str, dict] = {}
    for r in parsed:
        for u in r["units"]:
            if not isinstance(u, dict):
                continue
            cname, dom = assign_cluster(u)
            st = stats.setdefault(cname, {"domain": dom, "docs": set(), "units": 0,
                                          "topics": Counter(), "topic_disp": {}, "insts": []})
            st["docs"].add(r["doc_id"])
            st["units"] += 1
            if r["short_name"] not in st["insts"]:
                st["insts"].append(r["short_name"])
            for t in (u.get("topics") or []):
                nt = norm_topic(str(t))
                if nt:
                    st["topics"][nt] += 1
                    st["topic_disp"].setdefault(nt, str(t).strip())
    return stats


def funnel(con) -> dict:
    """Per-tier counts: seeded institutions, docs by stage, manual-queue institutions."""
    out = {}
    tiers = [r[0] for r in con.execute("SELECT DISTINCT tier FROM institutions ORDER BY tier")]
    for tier in tiers:
        seeded = con.execute("SELECT COUNT(*) FROM institutions WHERE tier=?", (tier,)).fetchone()[0]
        def c(sql, p=(tier,)):
            return con.execute(sql, p).fetchone()[0]
        verified = c("SELECT COUNT(*) FROM documents d JOIN institutions i ON i.id=d.institution_id "
                     "WHERE i.tier=? AND d.status IN ('VERIFIED','SLICED','PARSED')")
        sliced = c("SELECT COUNT(*) FROM documents d JOIN institutions i ON i.id=d.institution_id "
                   "WHERE i.tier=? AND d.status IN ('SLICED','PARSED')")
        parsed = c("SELECT COUNT(*) FROM documents d JOIN institutions i ON i.id=d.institution_id "
                   "WHERE i.tier=? AND d.status='PARSED'")
        manual_insts = c("SELECT COUNT(*) FROM institutions i WHERE i.tier=? AND NOT EXISTS "
                         "(SELECT 1 FROM documents d WHERE d.institution_id=i.id "
                         "AND d.status IN ('VERIFIED','SLICED','PARSED'))")
        out[tier] = {"seeded": seeded, "verified": verified, "sliced": sliced,
                     "parsed": parsed, "manual_institutions": manual_insts}
    return out


def esc(s) -> str:
    return str(s if s is not None else "").replace("|", "\\|").replace("\n", " ")


def build_matrix(con, parsed: list[dict]) -> str:
    N = len(parsed)
    L = [f"# Master Syllabus Coverage Matrix — BEE/BEEE (Pan-India)\n",
         f"Generated {now()}. Denominator N={N} parsed syllabi (03_STRUCTURED_JSON). "
         "Every row traces to a raw file in 01_RAW_DOWNLOADS/ with SHA-256 in 00_STATE/syllabus_registry.sqlite.\n"]
    L.append("## A. Harvest funnel by tier\n")
    L.append("| Tier | Institutions seeded | Verified syllabi | Sliced | Parsed | Institutions in manual queue |")
    L.append("|---|---|---|---|---|---|")
    for tier, f in funnel(con).items():
        L.append(f"| {tier} | {f['seeded']} | {f['verified']} | {f['sliced']} | {f['parsed']} | {f['manual_institutions']} |")
    L.append("\n## B. Coverage by state\n")
    L.append("| State/UT | Seeded institutions | Verified syllabi | Parsed syllabi |")
    L.append("|---|---|---|---|")
    for (state,) in con.execute("SELECT DISTINCT state FROM institutions ORDER BY state"):
        seeded = con.execute("SELECT COUNT(*) FROM institutions WHERE state=?", (state,)).fetchone()[0]
        ver = con.execute("SELECT COUNT(*) FROM documents d JOIN institutions i ON i.id=d.institution_id "
                          "WHERE i.state=? AND d.status IN ('VERIFIED','SLICED','PARSED')", (state,)).fetchone()[0]
        par = con.execute("SELECT COUNT(*) FROM documents d JOIN institutions i ON i.id=d.institution_id "
                          "WHERE i.state=? AND d.status='PARSED'", (state,)).fetchone()[0]
        L.append(f"| {esc(state)} | {seeded} | {ver} | {par} |")
    stats = cluster_stats(parsed)
    L.append("\n## C. Topic-cluster coverage (unit assignment by keyword cluster; see blueprint for evidence)\n")
    L.append("| Cluster | Domain | Syllabi with >=1 unit | % of parsed | Units | Evidence |")
    L.append("|---|---|---|---|---|---|")
    order = [n for n, _ in ELEC_CLUSTERS] + [n for n, _ in ELEC_TRONIC_CLUSTERS] + ["Other (verbatim in JSON)"]
    for name in order:
        st = stats.get(name)
        n = len(st["docs"]) if st else 0
        pct = (100.0 * n / N) if N else 0.0
        L.append(f"| {esc(name)} | {st['domain'] if st else ''} | {n}/{N} | {pct:.1f}% | {st['units'] if st else 0} | {evidence_level(pct)} |")
    L.append("\n## D. Per-syllabus inventory (parsed)\n")
    L.append("| Institution | Tier | Course title (verbatim) | Code | Credits | ELECTRICAL units | ELECTRONICS units | SHA-256 (12) | JSON |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for r in parsed:
        d = r["data"]
        e_units = sum(1 for u in r["units"] if isinstance(u, dict) and str(u.get("domain", "")).upper() == "ELECTRICAL")
        x_units = sum(1 for u in r["units"] if isinstance(u, dict) and str(u.get("domain", "")).upper() == "ELECTRONICS")
        L.append(f"| {esc(r['short_name'])} | {r['tier']} | {esc(d.get('course_title'))} | {esc(d.get('course_code'))} "
                 f"| {esc(d.get('credits'))} | {e_units} | {x_units} | {(r['sha256'] or '')[:12]} | {esc(Path(r['json_path']).name)} |")
    L.append("")
    return "\n".join(L)


def build_blueprint(parsed: list[dict]) -> str:
    N = len(parsed)
    stats = cluster_stats(parsed)
    L = [f"# Del Toro Book Blueprint — Basic Electrical Engineering (BEE)\n",
         f"Generated {now()} from N={N} parsed syllabi. Provenance rule: every chapter claim below lists only "
         "verbatim unit topics found in 03_STRUCTURED_JSON/ files, each traced to a SHA-256-verified raw file. "
         "ELECTRICAL chapters form the 100%-coverage core; ELECTRONICS chapters are an optional bridge for "
         "combined BEEE adoptions. Evidence levels: CORE >=75% of parsed syllabi, MODERATE 40-74%, BRIDGE 1-39%.\n"]

    def chapter(num, name, part):
        st = stats.get(name)
        n = len(st["docs"]) if st else 0
        pct = (100.0 * n / N) if N else 0.0
        L.append(f"### {part} Chapter {num}: {name}\n")
        L.append(f"- Evidence: {n}/{N} parsed syllabi ({pct:.1f}%) — {evidence_level(pct)}.")
        L.append(f"- Source institutions ({len(st['insts']) if st else 0}): {', '.join(st['insts']) if st and st['insts'] else '—'}.")
        if st and st["topics"]:
            L.append("- Verbatim topic evidence (topic — in k syllabi, counting distinct syllabi containing the topic is approximated by unit-topic occurrences):")
            for nt, cnt in st["topics"].most_common(12):
                L.append(f"  - {esc(st['topic_disp'][nt])} ({cnt})")
        else:
            L.append("- Verbatim topic evidence: none in parsed set.")
        L.append("")

    L.append("## Part I — Core Electrical Engineering (ELECTRICAL domain; required for 100% BEE coverage)\n")
    for i, (name, _k) in enumerate(ELEC_CLUSTERS, 1):
        chapter(i, name, "Part I")
    L.append("## Part II — Optional Electronics Bridge (ELECTRONICS domain; for combined BEEE syllabi)\n")
    for i, (name, _k) in enumerate(ELEC_TRONIC_CLUSTERS, 1):
        chapter(i, name, "Part II")
    # Reference books frequency.
    L.append("## Part III — Reference Books (frequency across parsed JSONs; verbatim strings)\n")
    book_counts, book_disp, book_insts = Counter(), {}, defaultdict(set)
    for r in parsed:
        seen = set()
        for b in (r["data"].get("reference_books") or []):
            nb = norm_topic(str(b))
            if nb and nb not in seen:
                seen.add(nb)
                book_counts[nb] += 1
                book_disp.setdefault(nb, str(b).strip())
                book_insts[nb].add(r["short_name"])
    if book_counts:
        for nb, cnt in book_counts.most_common(25):
            L.append(f"- {esc(book_disp[nb])} — cited by {cnt} syllabi ({', '.join(sorted(book_insts[nb]))})")
    else:
        L.append("- No reference books parsed in any slice.")
    L.append("\n## Appendix — Other / Unclassified Units (verbatim; review before fixing chapter list)\n")
    others = []
    for r in parsed:
        for u in r["units"]:
            if isinstance(u, dict) and assign_cluster(u)[0] == "Other (verbatim in JSON)":
                others.append(f"- {r['short_name']}: [{u.get('domain')}] {esc(u.get('title'))}")
    L.extend(others if others else ["- None."])
    L.append("")
    return "\n".join(L)


def build_lab(parsed: list[dict]) -> str:
    L = [f"# Lab and Numerical Scope — BEE/BEEE (from parsed JSONs only)\n",
         f"Generated {now()} from N={len(parsed)} parsed syllabi. Lab items are the lab_topics arrays parsed "
         "from each slice; institutions with no lab section in the slice say so explicitly.\n"]
    L.append("## A. Lab topic frequency (distinct syllabi citing the topic)\n")
    counts, disp, insts = Counter(), {}, defaultdict(set)
    for r in parsed:
        seen = set()
        for t in (r["data"].get("lab_topics") or []):
            nt = norm_topic(str(t))
            if nt and nt not in seen:
                seen.add(nt)
                counts[nt] += 1
                disp.setdefault(nt, str(t).strip())
                insts[nt].add(r["short_name"])
    if counts:
        for nt, cnt in counts.most_common(30):
            L.append(f"- {esc(disp[nt])} — {cnt} syllabi ({', '.join(sorted(insts[nt]))})")
    else:
        L.append("- No lab_topics parsed in any syllabus slice.")
    L.append("\n## B. Per-institution lab lists (verbatim)\n")
    L.append("| Institution | Lab topics in parsed slice | Topics |")
    L.append("|---|---|---|")
    for r in parsed:
        labs = r["data"].get("lab_topics") or []
        joined = "; ".join(str(x) for x in labs)[:400]
        L.append(f"| {esc(r['short_name'])} | {len(labs)} | {esc(joined) if labs else '— none in slice —'} |")
    L.append("\n## C. Numerical / problem scope (topic strings mentioning numericals/problems/calculations)\n")
    num_counts, num_disp = Counter(), {}
    for r in parsed:
        seen = set()
        for u in r["units"]:
            if not isinstance(u, dict):
                continue
            for t in (u.get("topics") or []):
                if re.search(r"numerical|problem|calculation", str(t), re.I):
                    nt = norm_topic(str(t))
                    if nt not in seen:
                        seen.add(nt)
                        num_counts[nt] += 1
                        num_disp.setdefault(nt, str(t).strip())
    if num_counts:
        for nt, cnt in num_counts.most_common(25):
            L.append(f"- {esc(num_disp[nt])} — {cnt} syllabi")
    else:
        L.append("- No topic string explicitly mentions numericals/problems (many syllabi imply problems via 'analysis' topics; see blueprint verbatim topics).")
    L.append("")
    return "\n".join(L)


def build_handover(con, parsed: list[dict]) -> str:
    L = [f"# HANDOVER — Pan-India BEE/BEEE Syllabus Harvest (Phase 1)\n",
         f"Generated {now()} by scripts/04_parse_and_synthesize.py --synthesize-only compatible run.\n",
         "## 0. How this was built\n",
         "- Discovery: `scripts/01_discover_urls.py` (ddgs; bing->yahoo->brave->auto; checkpoint in crawl_checkpoint.json).",
         "- Fetch+verify: `scripts/02_fetch_and_verify.py` (SHA-256 per file; BEE-pattern + strong institution match required for VERIFIED).",
         "- Slice: `scripts/03_slice_and_ocr.py` (PyMuPDF 6-page windows; glm-ocr:q8_0 fallback for scanned PDFs).",
         f"- Parse: `scripts/04_parse_and_synthesize.py` (primary {MODEL}, fallback {MODEL2} via local Ollama; ELECTRICAL/ELECTRONICS tagging).",
         "- DB: 00_STATE/syllabus_registry.sqlite (tables institutions, documents). No syllabus claim exists without a VERIFIED raw file + SHA-256.\n"]
    L.append("## 1. Verified counts by tier\n")
    L.append("| Tier | Seeded | Verified syllabi | Sliced | Parsed | Manual-queue institutions |")
    L.append("|---|---|---|---|---|---|")
    for tier, f in funnel(con).items():
        L.append(f"| {tier} | {f['seeded']} | {f['verified']} | {f['sliced']} | {f['parsed']} | {f['manual_institutions']} |")
    tot_seed = con.execute("SELECT COUNT(*) FROM institutions").fetchone()[0]
    tot_par = len(parsed)
    L.append(f"\nTotals: {tot_seed} institutions seeded; {tot_par} syllabi parsed to JSON.\n")
    L.append("## 2. Verified counts by state/UT (seeded -> verified -> parsed)\n")
    L.append("| State/UT | Seeded | Verified | Parsed |")
    L.append("|---|---|---|---|")
    for (state,) in con.execute("SELECT DISTINCT state FROM institutions ORDER BY state"):
        seeded = con.execute("SELECT COUNT(*) FROM institutions WHERE state=?", (state,)).fetchone()[0]
        ver = con.execute("SELECT COUNT(*) FROM documents d JOIN institutions i ON i.id=d.institution_id WHERE i.state=? AND d.status IN ('VERIFIED','SLICED','PARSED')", (state,)).fetchone()[0]
        par = con.execute("SELECT COUNT(*) FROM documents d JOIN institutions i ON i.id=d.institution_id WHERE i.state=? AND d.status='PARSED'", (state,)).fetchone()[0]
        L.append(f"| {esc(state)} | {seeded} | {ver} | {par} |")
    L.append("\n## 3. Verified syllabi provenance (source URL + SHA-256)\n")
    L.append("| Institution | State | Tier | Source URL | SHA-256 | Slice | JSON |")
    L.append("|---|---|---|---|---|---|---|")
    for r in con.execute(
        "SELECT i.short_name,i.state,i.tier,d.source_url,d.sha256,d.slice_path,d.json_path,d.status"
        " FROM documents d JOIN institutions i ON i.id=d.institution_id"
        " WHERE d.status IN ('VERIFIED','SLICED','PARSED') ORDER BY i.tier,i.state,i.short_name"):
        L.append(f"| {esc(r[0])} | {esc(r[1])} | {r[2]} | {esc(r[3])} | {r[4]} | {esc(r[5])} | {esc(r[6])} |")
    # Manual queue.
    L.append("\n## 4. MANUAL_FETCH_REQUIRED queue (no verified syllabus yet)\n")
    L.append("Fetch these exact URLs manually (browser), save under the tier dir in 01_RAW_DOWNLOADS/, "
             "then re-run fetch verification by inserting the URL as a DISCOVERED document (see resume commands).\n")
    ck = {}
    ckp = BASE / "00_STATE" / "crawl_checkpoint.json"
    if ckp.exists():
        try:
            ck = json.loads(ckp.read_text(encoding="utf-8")).get("institutions", {})
        except Exception:
            ck = {}
    cats = {"A_blocked": [], "B_unmatched_or_failed": [], "C_not_discovered": [], "D_discovery_pending": []}
    for inst in con.execute("SELECT * FROM institutions ORDER BY tier, state, short_name"):
        iid = inst["id"]
        if con.execute("SELECT COUNT(*) FROM documents WHERE institution_id=? AND status IN ('VERIFIED','SLICED','PARSED')", (iid,)).fetchone()[0]:
            continue
        docs = list(con.execute("SELECT * FROM documents WHERE institution_id=? ORDER BY score DESC, id", (iid,)))
        blocked = [d for d in docs if d["status"] == "MANUAL_FETCH_REQUIRED"]
        portal = inst["portal_url"] or "(no portal seeded — search institution name)"
        if blocked:
            for d in blocked:
                cats["A_blocked"].append((inst, d["source_url"], f"HTTP {d['http_status']} {d['notes']}", portal))
        elif docs:
            d = docs[0]
            cats["B_unmatched_or_failed"].append((inst, d["source_url"], f"{d['status']}: {d['notes']}", portal))
        elif str(iid) in ck and ck[str(iid)].get("status") == "NOT_FOUND":
            cats["C_not_discovered"].append((inst, ck[str(iid)].get("queries", []), ck[str(iid)].get("error", ""), portal))
        elif str(iid) in ck and ck[str(iid)].get("status") == "ERROR":
            cats["C_not_discovered"].append((inst, ck[str(iid)].get("queries", []), "discovery ERROR (retry): " + str(ck[str(iid)].get("error", "")), portal))
        else:
            cats["D_discovery_pending"].append((inst, "", "", portal))
    L.append("### 4A. Blocked candidates (403/CAPTCHA/login wall — fetch manually at URL or via portal)\n")
    L.append("| Institution | State | Tier | Portal | Blocked URL | Reason |")
    L.append("|---|---|---|---|---|---|")
    for inst, url, reason, portal in cats["A_blocked"]:
        L.append(f"| {esc(inst['short_name'])} | {esc(inst['state'])} | {inst['tier']} | {esc(portal)} | {esc(url)} | {esc(reason)} |")
    L.append("\n### 4B. Candidates fetched but unmatched / rejected / failed (verify manually; do not cite until re-verified)\n")
    L.append("| Institution | State | Tier | Portal | Best candidate URL | Status/notes |")
    L.append("|---|---|---|---|---|---|")
    for inst, url, reason, portal in cats["B_unmatched_or_failed"]:
        L.append(f"| {esc(inst['short_name'])} | {esc(inst['state'])} | {inst['tier']} | {esc(portal)} | {esc(url)} | {esc(reason)} |")
    L.append("\n### 4C. No syllabus candidate discovered (try portal syllabus page / suggested searches)\n")
    L.append("| Institution | State | Tier | Portal | Suggested searches (already tried, see checkpoint) |")
    L.append("|---|---|---|---|---|")
    for inst, queries, err, portal in cats["C_not_discovered"]:
        q = "; ".join(queries) if isinstance(queries, list) else str(queries)
        L.append(f"| {esc(inst['short_name'])} | {esc(inst['state'])} | {inst['tier']} | {esc(portal)} | {esc(q)} {esc(err)} |")
    L.append(f"\n### 4D. Discovery pending ({len(cats['D_discovery_pending'])})\n")
    for inst, _u, _r, portal in cats["D_discovery_pending"]:
        L.append(f"- {inst['short_name']} ({inst['state']}, {inst['tier']}) — portal: {portal}")
    L.append("\n## 5. Resume commands\n")
    L.append("```bash")
    L.append("python3 scripts/00_seed_universities.py")
    L.append("python3 scripts/01_discover_urls.py            # resumable via crawl_checkpoint.json")
    L.append("python3 scripts/02_fetch_and_verify.py          # add --tier/--limit as needed")
    L.append("python3 scripts/03_slice_and_ocr.py")
    L.append("python3 scripts/04_parse_and_synthesize.py      # parse + synthesize")
    L.append("python3 scripts/04_parse_and_synthesize.py --synthesize-only")
    L.append("```\n")
    L.append("Manual insert template (after downloading a syllabus PDF by hand):\n")
    L.append("```sql")
    L.append("-- INSERT INTO documents(institution_id,title,source_url,status) VALUES (<inst_id>,'manual BEE syllabus','<exact URL>','DISCOVERED');")
    L.append("-- then run 02_fetch_and_verify.py (it re-downloads + hashes for provenance) or copy the file into the tier dir and set status/slice via 03.")
    L.append("```\n")
    L.append("## 6. Known issues\n")
    L.append("- Some portals return HTTP 403 to automated fetchers (see 4A); those require manual browser download — recorded, never bypassed or guessed.")
    L.append("- The local proxy cannot reach a small set of university hosts (tunnel 502); affected candidates sit in 4B as FETCH_FAILED and retry on the next fetch run.")
    L.append("- IIT/NIT syllabi fetched here are whole first-year/BE scheme PDFs; only the BEE/BEEE slice pages were parsed. Absence of a BEE course in the slice is reported in the JSON notes, not filled by analogy.")
    L.append("")
    return "\n".join(L)


def synthesize(con) -> dict:
    SYNTH_DIR.mkdir(parents=True, exist_ok=True)
    JSON_DIR.mkdir(parents=True, exist_ok=True)
    parsed = load_parsed(con)
    (SYNTH_DIR / "MASTER_SYLLABUS_COVERAGE_MATRIX.md").write_text(build_matrix(con, parsed), encoding="utf-8")
    (SYNTH_DIR / "DEL_TORO_BOOK_BLUEPRINT.md").write_text(build_blueprint(parsed), encoding="utf-8")
    (SYNTH_DIR / "LAB_AND_NUMERICAL_SCOPE.md").write_text(build_lab(parsed), encoding="utf-8")
    (BASE / "00_STATE" / "HANDOVER.md").write_text(build_handover(con, parsed), encoding="utf-8")
    return {"parsed": len(parsed)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tier", action="append", dest="tiers")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--synthesize-only", action="store_true")
    args = ap.parse_args()
    JSON_DIR.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL;")
    if not args.synthesize_only:
        rows = [dict(r) for r in con.execute(
            "SELECT d.id AS doc_id, d.source_url, d.sha256, d.slice_path, d.notes AS doc_notes,"
            " i.name, i.short_name, i.state, i.tier FROM documents d JOIN institutions i ON i.id=d.institution_id"
            " WHERE d.status='SLICED' ORDER BY i.tier, i.id")]
        if args.tiers:
            rows = [r for r in rows if r["tier"] in args.tiers]
        if args.limit:
            rows = rows[: args.limit]
        print(f"parse: {len(rows)} sliced documents (models: {MODEL} -> {MODEL2})", flush=True)
        n_ok = n_fail = 0
        for r in rows:
            data, model, err = parse_doc(r)
            if data is None:
                con.execute("UPDATE documents SET notes=? WHERE id=?",
                            ((r["doc_notes"] + f" | parse_error={err}")[:1000], r["doc_id"]))
                con.commit()
                n_fail += 1
                print(f"  !! {r['short_name']} doc{r['doc_id']}: PARSE FAILED {err}", flush=True)
                continue
            out = JSON_DIR / f"{r['tier']}__{slug(r['short_name'])}__doc{r['doc_id']}.json"
            wrapper = {
                "provenance": {
                    "institution": r["name"], "short_name": r["short_name"], "state": r["state"], "tier": r["tier"],
                    "course_title_raw": data.get("course_title"), "source_url": r["source_url"],
                    "sha256": r["sha256"], "slice_path": r["slice_path"],
                    "parsed_at": now(), "model": model,
                },
                "syllabus": data,
            }
            out.write_text(json.dumps(wrapper, indent=1, ensure_ascii=False), encoding="utf-8")
            rel = str(out.relative_to(BASE))
            con.execute("UPDATE documents SET status='PARSED', json_path=?, notes=? WHERE id=?",
                        (rel, (r["doc_notes"] + f" | parsed_by={model}")[:1000], r["doc_id"]))
            con.commit()
            n_ok += 1
            e_units = sum(1 for u in (data.get("units") or []) if isinstance(u, dict) and u.get("domain") == "ELECTRICAL")
            x_units = sum(1 for u in (data.get("units") or []) if isinstance(u, dict) and u.get("domain") == "ELECTRONICS")
            print(f"  OK {r['short_name']} doc{r['doc_id']}: units={len(data.get('units') or [])} "
                  f"ELECTRICAL={e_units} ELECTRONICS={x_units} via {model} -> {out.name}", flush=True)
        print(f"parse DONE ok={n_ok} failed={n_fail}", flush=True)
    res = synthesize(con)
    print(f"synthesize DONE parsed_syllabi={res['parsed']} -> 04_DEL_TORO_SYNTHESIS/ + 00_STATE/HANDOVER.md", flush=True)
    con.close()


if __name__ == "__main__":
    main()


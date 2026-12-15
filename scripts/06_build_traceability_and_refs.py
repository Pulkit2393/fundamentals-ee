#!/usr/bin/env python3
"""Build Phase-2 grounding artifacts from the final parsed syllabus set.

Outputs:
  03_STRUCTURED_JSON/reference_books_catalog.json
  04_DEL_TORO_SYNTHESIS/SYLLABUS_TRACEABILITY_CHECKLIST.json
  04_DEL_TORO_SYNTHESIS/REFERENCE_BOOKS_AND_NPTEL_MAP.md
  04_DEL_TORO_SYNTHESIS/EDITORIAL_STYLE_BIBLE_2027.md
  04_DEL_TORO_SYNTHESIS/MASTER_BOOK_OUTLINE_2027.md
Run AFTER Phase-1 parse + audit + synthesis (04 --synthesize-only).
Book-chapter routing is by keyword cluster; every parsed unit gets a target
chapter and scope tag ([Core: CSVTU & AICTE] / [Pan-India State Core] /
[Analytical Extension: IIT / NIT] / [Combined BEEE Bridge]).
"""
import importlib.util
import json
import re
import sqlite3
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
DB_PATH = BASE / "00_STATE" / "syllabus_registry.sqlite"
JSON_DIR = BASE / "03_STRUCTURED_JSON"
SYNTH = BASE / "04_DEL_TORO_SYNTHESIS"
NPTEL_MANIFEST = BASE / "01_RAW_DOWNLOADS" / "07_nptel_materials" / "manifest.json"

CHAPTERS = {
    "CH00": "CH00_MATHEMATICAL_AND_PHYSICAL_TOOLKIT.md",
    "CH01": "CH01_FUNDAMENTAL_LAWS_AND_DC_CIRCUITS.md",
    "CH02": "CH02_DC_NETWORK_THEOREMS_AND_SYSTEMATIC_ANALYSIS.md",
    "CH03": "CH03_ENERGY_STORAGE_AND_TRANSIENT_RESPONSE.md",
    "CH04": "CH04_SINUSOIDAL_STEADY_STATE_AND_PHASOR_ANALYSIS.md",
    "CH05": "CH05_AC_POWER_RESONANCE_AND_FREQUENCY_RESPONSE.md",
    "CH06": "CH06_POLYPHASE_THREE_PHASE_CIRCUITS.md",
    "CH07": "CH07_MAGNETIC_CIRCUITS_AND_COUPLED_INDUCTANCE.md",
    "CH08": "CH08_SINGLE_PHASE_AND_THREE_PHASE_TRANSFORMERS.md",
    "CH09": "CH09_ELECTROMECHANICAL_ENERGY_CONVERSION_AND_DC_MACHINES.md",
    "CH10": "CH10_THREE_PHASE_AND_SINGLE_PHASE_INDUCTION_MOTORS.md",
    "CH11": "CH11_SYNCHRONOUS_MACHINES_AND_SPECIAL_MOTORS.md",
    "CH12": "CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md",
    "APP_A": "APP_A_COMBINED_BEEE_SEMICONDUCTOR_AND_DIGITAL_BRIDGE.md",
    "APP_B": "APP_B_COMPLETE_LABORATORY_MANUAL_AND_BENCH_PROCEDURES.md",
    "APP_C": "APP_C_FORMULA_HANDBOOK_AND_SOLVED_ANSWER_KEY.md",
}


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load04():
    spec = importlib.util.spec_from_file_location("p04", BASE / "scripts" / "04_parse_and_synthesize.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def book_key(s: str) -> str:
    s = (s or "").lower()
    s = re.sub(r"\s+by\s+.+$", "", s)  # drop trailing author segment
    s = re.sub(r"\b\d+(st|nd|rd|th)\s+edition\b", " ", s)
    s = re.sub(r"\b(19|20)\d\d\b", " ", s)
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def unit_text(u: dict) -> str:
    return (((u.get("title") or "") + " " + " ".join(u.get("topics") or []))).lower()


def target_chapters(u: dict, cluster: str) -> list[str]:
    txt = unit_text(u)
    dom = str(u.get("domain") or "").upper()
    if dom == "ELECTRONICS" or cluster in ("Semiconductor Devices", "Analog Electronics", "Digital Electronics"):
        return ["APP_A"]
    if cluster == "DC Circuits & Magnetic Circuits":
        out = ["CH01"]
        if any(k in txt for k in ("superposition", "thevenin", "norton", "maximum power", "reciprocity", "substitution theorem", "tellegen", "two-port", "two port", "theorem")):
            out.append("CH02")
        if any(k in txt for k in ("inductor", "capacitor", "transient", "time constant", "natural response", "forced response")):
            out.append("CH03")
        if any(k in txt for k in ("magnetic", "mmf", "reluctance", "flux", "core loss", "hysteresis")):
            out.append("CH07")
        return out
    if cluster == "AC Circuits & Three-Phase Systems":
        out = ["CH04"]
        if any(k in txt for k in ("power factor", "resonance", "reactive power", "maximum power", "q factor", "bandwidth")):
            out.append("CH05")
        if any(k in txt for k in ("three phase", "three-phase", "polyphase", "phase sequence", "star", "delta")):
            out.append("CH06")
        return out
    if cluster == "Transformers":
        return ["CH08"]
    if cluster == "Electrical Machines":
        if any(k in txt for k in ("induction motor", "squirrel", "slip")):
            return ["CH10"]
        if any(k in txt for k in ("synchronous", "alternator")):
            return ["CH11"]
        return ["CH09"]
    if cluster in ("Power Systems, Installations & Safety", "Measuring Instruments"):
        return ["CH12"]
    # Other: broad keyword fallback (specific machine/system rules first, then circuits).
    rules = [("CH10", ("induction motor", "squirrel cage", "slip ring")),
             ("CH11", ("synchronous", "alternator", "stepper", "reluctance motor", "universal motor",
                       "servo", "control system", "feedback")),
             ("CH09", ("dc machine", "dc generator", "dc motor", "armature", "commutator")),
             ("CH08", ("transformer",)),
             ("CH07", ("magnetic circuit", "coupled", "mutual inductance", "mmf", "reluctance",
                       "electromagnetism", "hysteresis", "eddy current")),
             ("CH06", ("three phase", "three-phase", "polyphase", "phase sequence")),
             ("CH05", ("resonance", "power factor", "reactive power", "bandwidth", "q factor")),
             ("CH02", ("thevenin", "norton", "superposition", "theorem", "reciprocity",
                       "two-port", "two port", "port parameters", "quadripole", "tellegen",
                       "substitution theorem", "maximum power transfer", "star-delta", "delta-star")),
             ("CH03", ("transient", "time constant", "first order", "second order", "natural response",
                       "forced response", "source-free", "step response", "charging", "discharging",
                       "rl circuit", "rc circuit", "rlc", "laplace")),
             ("CH04", ("phasor", "impedance", "admittance", "sinusoidal", "steady state",
                       "alternating current", "ac circuit", "a.c. circuit", "rms", "form factor",
                       "signal measures", "average value")),
             ("CH12", ("measurement", "measuring instrument", "wattmeter", "ammeter", "voltmeter",
                       "energy meter", "earthing", "grounding", "wiring", "installation", "safety",
                       "batter", "electrochemical", "estimating", "costing", "tariff",
                       "illumination", "lighting", "utility supply", "energy conservation",
                       "load estimation")),
             ("APP_B", ("laborator", "bench procedur", "experiment")),
             ("APP_A", ("diode", "transistor", "op-amp", "opamp", "operational amplifier",
                        "logic gate", "digital", "mosfet", "thyristor", "zener", "flip-flop")),
             ("CH00", ("overview of electrical", "mathematical", "complex number", "determinant",
                       "calculus", "differential equation")),
             ("CH01", ("kirchhoff", "ohm's law", "ohms law", "basic concepts", "basic laws",
                       "dc circuit", "d.c. circuit", "direct current", "electrical source",
                       "source transformation", "dependent source", "materials", "conductor",
                       "insulator", "prerequisite")),
             ("CH01", ("circuit",))]
    for ch, kws in rules:
        if any(k in txt for k in kws):
            return [ch]
    return ["UNMAPPED_REVIEW"]


def scope_tags(inst: dict, u: dict) -> list[str]:
    if inst["tier"] in ("priority_state", "aicte_model"):
        tags = ["[Core: CSVTU & AICTE]"]
    elif inst["tier"] in ("iit", "nit"):
        tags = ["[Analytical Extension: IIT / NIT]"]
    else:
        tags = ["[Pan-India State Core]"]
    if str(u.get("domain") or "").upper() == "ELECTRONICS":
        tags.append("[Combined BEEE Bridge]")
    return tags


def esc(s) -> str:
    return str(s if s is not None else "").replace("|", "\\|").replace("\n", " ")


def build_checklist(p04, con, parsed: list[dict]) -> dict:
    institutions = []
    topic_union: dict[str, dict] = {}
    chapter_units: dict[str, list] = defaultdict(list)
    for r in parsed:
        d = r["data"]
        units_out = []
        for u in r["units"]:
            if not isinstance(u, dict):
                continue
            cluster, dom = p04.assign_cluster(u)
            targets = target_chapters(u, cluster)
            entry = {
                "unit_no": u.get("unit_no"), "title": u.get("title"), "domain": dom,
                "cluster": cluster, "topics": u.get("topics") or [],
                "target_chapters": targets, "scope_tags": scope_tags(r, u),
            }
            units_out.append(entry)
            for ch in targets:
                chapter_units[ch].append((r["short_name"], entry))
            for t in (u.get("topics") or []):
                nt = p04.norm_topic(str(t))
                if not nt:
                    continue
                tu = topic_union.setdefault(nt, {"topic": str(t).strip(), "institutions": set(),
                                                  "domains": set(), "targets": set()})
                tu["institutions"].add(r["short_name"])
                tu["domains"].add(dom)
                tu["targets"].update(targets)
        institutions.append({
            "institution": r["name"], "short_name": r["short_name"], "state": r["state"], "tier": r["tier"],
            "course_title": d.get("course_title"), "course_code": d.get("course_code"), "credits": d.get("credits"),
            "source_url": r["source_url"], "sha256": r["sha256"], "json_file": Path(r["json_path"]).name if r.get("json_path") else "",
            "units": units_out,
            "lab_topics": d.get("lab_topics") or [],
            "reference_books": d.get("reference_books") or d.get("textbooks_recommended") or [],
        })
    not_traced = []
    for inst in con.execute("SELECT * FROM institutions ORDER BY tier, state, short_name"):
        if con.execute("SELECT COUNT(*) FROM documents WHERE institution_id=? AND status='PARSED'", (inst["id"],)).fetchone()[0]:
            continue
        top = con.execute("SELECT status, notes, source_url FROM documents WHERE institution_id=? ORDER BY id DESC LIMIT 1", (inst["id"],)).fetchone()
        reason = f"{top[0]}: {top[1]}" if top else "no documents yet"
        not_traced.append({"institution": inst["name"], "short_name": inst["short_name"], "state": inst["state"],
                           "tier": inst["tier"], "portal_url": inst["portal_url"] or "",
                           "reason": reason, "latest_url": (top[2] if top else "")})
    union_list = []
    for nt, tu in sorted(topic_union.items()):
        union_list.append({"topic_norm": nt, "topic": tu["topic"], "institutions": sorted(tu["institutions"]),
                           "domains": sorted(tu["domains"]), "target_chapters": sorted(tu["targets"])})
    return {
        "generated_at": now(), "parsed_syllabi": len(parsed),
        "institutions": institutions, "topic_union": union_list,
        "chapter_unit_counts": {k: len(v) for k, v in sorted(chapter_units.items())},
        "not_yet_traced": not_traced,
    }, chapter_units


def build_book_catalog(parsed: list[dict]) -> list[dict]:
    groups: dict[str, dict] = {}
    for r in parsed:
        books = r["data"].get("reference_books") or r["data"].get("textbooks_recommended") or []
        seen = set()
        for b in books:
            k = book_key(str(b))
            if not k or k in seen:
                continue
            seen.add(k)
            g = groups.setdefault(k, {"key": k, "display": str(b).strip(), "shown": Counter(), "cited_by": []})
            g["shown"][str(b).strip()] += 1
            g["cited_by"].append({"institution": r["short_name"], "tier": r["tier"],
                                  "course_title": r["data"].get("course_title")})
    out = []
    for k, g in groups.items():
        disp = g["shown"].most_common(1)[0][0]
        out.append({"key": k, "title": disp, "citations": len(g["cited_by"]), "cited_by": g["cited_by"]})
    out.sort(key=lambda x: (-x["citations"], x["title"].lower()))
    return out


def build_refs_map(catalog: list[dict], checklist: dict) -> str:
    L = [f"# Reference Books and NPTEL Map — BEE 2027\n",
         f"Generated {now()}. Sources: reference_books/textbooks_recommended fields inside "
         f"{checklist['parsed_syllabi']} parsed syllabi (03_STRUCTURED_JSON) + NPTEL manifest "
         f"(01_RAW_DOWNLOADS/07_nptel_materials/manifest.json, written by scripts/05).\n",
         "## 1. Most-cited reference books (benchmarks for sequence, depth, notation, problem archetypes)\n"]
    L.append("| Citations | Title (most common verbatim form) | Cited by |")
    L.append("|---|---|---|")
    for b in catalog[:40]:
        insts = ", ".join(sorted({c["institution"] for c in b["cited_by"]}))
        L.append(f"| {b['citations']} | {esc(b['title'])} | {esc(insts)} |")
    L.append(f"\nFull deduplicated catalog: {len(catalog)} titles in 03_STRUCTURED_JSON/reference_books_catalog.json "
             "(normalization drops edition/year and trailing author segments; counts are per-syllabus citations).\n")
    L.append("## 2. NPTEL materials harvested (grounding only — no verbatim reuse; see scripts/07)\n")
    if NPTEL_MANIFEST.exists():
        man = json.loads(NPTEL_MANIFEST.read_text(encoding="utf-8"))
        L.append("| # | Title | Source URL | Status | SHA-256 | Slice |")
        L.append("|---|---|---|---|---|---|")
        for it in man.get("items", []):
            L.append(f"| {it.get('rank')} | {esc(it.get('title'))} | {esc(it.get('source_url'))} | {it.get('status')} "
                     f"| {(it.get('sha256') or '')[:12]} | {esc(it.get('slice_path'))} |")
    else:
        L.append("- Manifest not found. Run: python3 scripts/05_fetch_nptel_resources.py")
    L.append("\n## 3. How benchmarks were used (editorial rule)\n")
    L.append("- Topic sequence and relative depth were benchmarked against the most-cited books above and the NPTEL lecture structure.")
    L.append("- Every sentence, analogy, derivation narrative, worked example and problem in 05_MANUSCRIPT_DRAFTS/ is freshly authored and then n-gram-checked against all harvested texts by scripts/07_verify_chapter.py (zero 8-word overlaps allowed).")
    L.append("- Bibliographic strings above are factual citations (titles/authors), not reproduced content.")
    L.append("")
    return "\n".join(L)


STYLE_BIBLE = """# Editorial Style Bible — BEE Textbook 2027 (Del Toro depth, zero-prerequisite design)

## Self-contained promise
Every chapter teaches every tool it uses. Chapter 0 teaches all mathematics/physics
prerequisites (SI units, complex numbers, phasor algebra, determinants and Cramer's
rule, differentiation/integration, first- and second-order linear differential
equations). No external book, formula sheet or prerequisite note is ever required.

## Scope tags (exact exam scope, printed at each section head)
- `[Core: CSVTU & AICTE]` — mandatory: present in CSVTU Bhilai and/or AICTE Model Curriculum; teach first, in full depth.
- `[Pan-India State Core]` — required by other state technical universities in the harvested union; teach in full.
- `[Analytical Extension: IIT / NIT]` — deeper analytical treatment found at IITs/NITs; teach fully, mark derivations as extension depth.
- `[Combined BEEE Bridge]` — ELECTRONICS-domain material from combined BEEE syllabi (diode/BJT/op-amp/digital); teach in Appendix A so standalone-BEE readers can skip without losing coherence.

## Notation (fixed throughout; benchmarked against the most-cited references)
- Voltage `v`, current `i`, resistance `R` (ohm), conductance `G = 1/R` (siemens).
- Inductance `L` (henry), capacitance `C` (farad); reactances `X_L = omega L`, `X_C = 1/(omega C)`.
- Phasors: write phasor voltage as bold-underline in print; in Markdown use `**V**` for phasor, `v` for instantaneous value, `V_m` peak, `V_rms` rms. Angles in degrees unless radians stated.
- Power: `P` average (watt), `Q` reactive (var), `S = P + jQ` apparent (VA), power factor `cos(phi)`.
- Magnetic: flux `Phi` (weber), flux density `B` (tesla), field intensity `H` (A/m), mmf `F = NI` (A-t), reluctance `R_m` (A-t/Wb), permeance `P_m = 1/R_m`.
- Transformer ratios referred to secondary with prime notation (`R2'`, `X2'`); per-unit only where tagged extension.
- Machines: torque `T`, slip `s`, synchronous speed `n_s`, rotor speed `n_r = (1-s)n_s`.
- Every derived formula is followed by a units/dimension check line.

## Worked-example format (every numerical result computed in Python with sympy/cmath first)
1. Given (circuit/data restated) 2. Find 3. Method in words 4. Calculation lines
5. Result boxed in a sentence with units 6. Sanity check (limits, sign, magnitude).

## Problems
End of each chapter: Section A (conceptual, no calculator), Section B (standard university level),
Section C (extension/competitive level). All answers computed and verified in Python; full key in Appendix C.
Difficulty is tagged per problem. No problem statement is copied from any source; archetypes only are shared.

## Language
Short sentences. One idea per sentence. Everyday analogy first, equation second, formal name third.
British/Indian university spelling. Define every symbol at first use in each chapter.

## Originality gate
`python3 scripts/07_verify_chapter.py <chapter>` must report zero 8-word overlaps against
02_SLICED_BEE_TEXT + 03_STRUCTURED_JSON corpora before a chapter is accepted.
"""


def build_outline(checklist: dict, chapter_units: dict) -> str:
    L = [f"# Master Book Outline 2027 — Basic Electrical Engineering\n",
         f"Generated {now()} from {checklist['parsed_syllabi']} parsed syllabi; "
         f"{len(checklist['topic_union'])} distinct topics in the union; {len(checklist['not_yet_traced'])} institutions not yet traced (see checklist JSON).\n"]
    L.append("## Chapter map (units routed by cluster; see SYLLABUS_TRACEABILITY_CHECKLIST.json for per-unit routing)\n")
    L.append("| Chapter file | Routed units | Institutions contributing | Example units (verbatim titles) |")
    L.append("|---|---|---|---|")
    for code in ["CH00", "CH01", "CH02", "CH03", "CH04", "CH05", "CH06", "CH07", "CH08", "CH09", "CH10", "CH11", "CH12", "APP_A", "APP_B", "APP_C"]:
        pairs = chapter_units.get(code, [])
        insts = sorted({s for s, _ in pairs})
        ex = "; ".join(esc(e["title"]) for _, e in pairs[:3])
        note = "prerequisite toolkit, no syllabus units routed" if code == "CH00" else ("" if pairs else "no units routed in parsed set")
        L.append(f"| {CHAPTERS[code]} | {len(pairs)} | {esc(', '.join(insts))} | {ex} {note} |")
    unmapped = chapter_units.get("UNMAPPED_REVIEW", [])
    L.append(f"\nUNMAPPED_REVIEW units needing editorial routing: {len(unmapped)}")
    for short, e in unmapped[:20]:
        L.append(f"- {esc(short)}: {esc(e['title'])} [{e['domain']}]")
    L.append("\n## Lab route\n")
    lab_n = sum(len(i["lab_topics"]) for i in checklist["institutions"])
    L.append(f"- Appendix B (APP_B) carries the union of {lab_n} parsed lab-topic entries across {checklist['parsed_syllabi']} syllabi; per-experiment bench procedures are freshly authored.")
    L.append("\n## Reading order\n")
    L.append("CH00 -> CH01 -> CH02 -> CH03 -> CH04 -> CH05 -> CH06 -> CH07 -> CH08 -> CH09 -> CH10 -> CH11 -> CH12 -> APP_A (bridge, optional for BEE-only) -> APP_B (lab) -> APP_C (formula handbook + answer key).")
    L.append("")
    return "\n".join(L)


def main() -> None:
    SYNTH.mkdir(parents=True, exist_ok=True)
    p04 = load04()
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    parsed = p04.load_parsed(con)
    print(f"traceability: {len(parsed)} parsed syllabi", flush=True)
    checklist, chapter_units = build_checklist(p04, con, parsed)
    catalog = build_book_catalog(parsed)
    (JSON_DIR / "reference_books_catalog.json").write_text(
        json.dumps({"generated_at": now(), "parsed_syllabi": len(parsed), "books": catalog}, indent=1, ensure_ascii=False), encoding="utf-8")
    (SYNTH / "SYLLABUS_TRACEABILITY_CHECKLIST.json").write_text(
        json.dumps(checklist, indent=1, ensure_ascii=False), encoding="utf-8")
    (SYNTH / "REFERENCE_BOOKS_AND_NPTEL_MAP.md").write_text(build_refs_map(catalog, checklist), encoding="utf-8")
    (SYNTH / "EDITORIAL_STYLE_BIBLE_2027.md").write_text(STYLE_BIBLE, encoding="utf-8")
    (SYNTH / "MASTER_BOOK_OUTLINE_2027.md").write_text(build_outline(checklist, chapter_units), encoding="utf-8")
    print(f"DONE books={len(catalog)} topics_union={len(checklist['topic_union'])} "
          f"not_yet_traced={len(checklist['not_yet_traced'])} chapter_counts={checklist['chapter_unit_counts']}", flush=True)
    con.close()


if __name__ == "__main__":
    main()


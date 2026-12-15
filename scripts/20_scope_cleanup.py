#!/usr/bin/env python3
"""Scope-tag cleanup + Coverage Note box removal (2026 refinement pass).

Canonical-draft transforms, idempotent:
- "[Analytical Extension: IIT / NIT]" -> "[Advanced Extension]" everywhere.
- "[Core: CSVTU & AICTE]" / "[Pan-India State Core]" tokens removed:
  heading suffixes, chapter-opener scope-line prefixes (descriptive text
  kept), and any remaining inline occurrences.
- "### Coverage note: ..." heading blocks deleted together with the
  paragraph that follows them.
Regional traceability remains only in the Page-2 coverage statement and
on the companion portal, per mission.
"""
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "05_MANUSCRIPT_DRAFTS"

CORE = "[Core: CSVTU & AICTE]"
PAN = "[Pan-India State Core]"
ANALYTICAL = "[Analytical Extension: IIT / NIT]"
ADVANCED = "[Advanced Extension]"


def clean_tags(text: str) -> str:
    text = text.replace(ANALYTICAL, ADVANCED)
    # Opener scope lines: "[Tag] — description" / "[Tag] description" at line start.
    text = re.sub(rf"^{re.escape(CORE)}\s*—\s*", "", text, flags=re.M)
    text = re.sub(rf"^{re.escape(PAN)}\s*—\s*", "", text, flags=re.M)
    text = re.sub(rf"^{re.escape(CORE)}\s+", "", text, flags=re.M)
    text = re.sub(rf"^{re.escape(PAN)}\s+", "", text, flags=re.M)
    # Heading suffixes and any remaining inline tokens (with preceding space).
    text = text.replace(f" {CORE}", "").replace(f" {PAN}", "")
    text = text.replace(CORE, "").replace(PAN, "")
    # Empty backtick pairs left where tags were backtick-wrapped (APP_B headings,
    # opener scope lines). Fence lines (```) are untouched.
    out_lines = []
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            out_lines.append(line)
            continue
        line = re.sub(r"^``\s*—\s*", "", line)
        line = re.sub(r"^``\s+", "", line)
        line = re.sub(r"\s*``\s*—\s*", " — ", line)
        line = re.sub(r"\s*``\s*$", "", line)
        out_lines.append(line)
    return "\n".join(out_lines)


def drop_coverage_boxes(lines: list[str]) -> tuple[list[str], int]:
    out, dropped, i = [], 0, 0
    while i < len(lines):
        if re.match(r"^### Coverage note:", lines[i]):
            dropped += 1
            i += 1
            # skip blank lines, then the following paragraph block
            while i < len(lines) and not lines[i].strip():
                i += 1
            while i < len(lines) and lines[i].strip():
                i += 1
            continue
        out.append(lines[i])
        i += 1
    return out, dropped


def capitalize_openers(text: str) -> str:
    """Capitalize opener scope paragraphs left lowercase by tag-prefix removal."""
    lines = text.splitlines()
    lines_changed = False
    for i, line in enumerate(lines):
        if line.startswith("# "):
            for j in range(i + 1, len(lines)):
                s = lines[j].strip()
                if not s:
                    continue
                if s.startswith("#") or s.startswith("**Worked"):
                    break
                if s[0].islower():
                    stripped = lines[j].lstrip()
                    lines[j] = stripped[0].upper() + stripped[1:]
                    lines_changed = True
    return "\n".join(lines)


def main() -> int:
    total_boxes = 0
    for f in sorted(SRC.glob("*.md")):
        raw = f.read_text(encoding="utf-8")
        text = capitalize_openers(clean_tags(raw))
        lines, dropped = drop_coverage_boxes(text.splitlines())
        total_boxes += dropped
        new = "\n".join(lines)
        if raw.endswith("\n") and not new.endswith("\n"):
            new += "\n"
        # collapse 3+ blank lines left by deletions to a single blank line
        new = re.sub(r"\n{3,}", "\n\n", new)
        if new != raw:
            f.write_text(new, encoding="utf-8")
            print(f"{f.name[:5]}: coverage_boxes={dropped}")
    # verification counts on the result
    leftovers = {}
    for pat in (CORE, PAN, ANALYTICAL):
        leftovers[pat] = sum(p.read_text(encoding="utf-8").count(pat) for p in SRC.glob("*.md"))
    adv = sum(p.read_text(encoding="utf-8").count(ADVANCED) for p in SRC.glob("*.md"))
    cov = sum(p.read_text(encoding="utf-8").count("Coverage note") for p in SRC.glob("*.md"))
    print(f"boxes_dropped={total_boxes} leftovers={leftovers} advanced_markers={adv} coverage_note_left={cov}")
    return 1 if any(leftovers.values()) or cov else 0


if __name__ == "__main__":
    sys.exit(main())

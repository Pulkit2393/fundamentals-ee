"""72 — Regenerate the AppC worked-example index in PRINT numbering.
Run after scripts/13 (which renumbers examples sequentially in the print
copies). The draft index (script 71) uses stable draft IDs; this replaces
the index paragraph in the print-ready AppC only, so the PDF index matches
the PDF headings a reader actually sees. Counts are identical either way."""
import re
import pathlib

PR = pathlib.Path("08_FINAL_BOOK_BUILD/print_ready_chapters")

def compress(nums):
    if not nums:
        return "(none)"
    if nums[-1] - nums[0] == len(nums) - 1 and len(nums) > 1:
        return f"{nums[0]}–{nums[-1]}"
    return ", ".join(str(n) for n in nums)

def segment(path, label, prefix):
    text = path.read_text(encoding="utf-8")
    nums = sorted({int(m.group(1)) for m in re.finditer(r"Worked Example " + prefix + r"\.(\d+) —", text)})
    listed = compress(nums)
    if "–" in listed:
        listed = f"{prefix}.{listed.split('–')[0]}–{prefix}.{listed.split('–')[1]}"
    else:
        listed = ", ".join(f"{prefix}.{p}" for p in listed.split(", ")) if listed != "(none)" else "(none)"
    return f"{label}: Worked Examples {listed} ({len(nums)})."

segs = []
for i in range(13):
    f = sorted(PR.glob(f"CH{i:02d}_*.md"))[0]
    segs.append(segment(f, f"CH{i:02d}", str(i)))
segs.append(segment(sorted(PR.glob("APP_A_*.md"))[0], "Appendix A", "A"))
segs.append(segment(sorted(PR.glob("APP_B_*.md"))[0], "Appendix B", "B"))
segs.append("Appendix C: QC1–QC13 (13).")
new_index = " ".join(segs)

appc = sorted(PR.glob("APP_C_*.md"))[0]
t = appc.read_text(encoding="utf-8")
t2, n = re.subn(r"^CH00: Worked Examples.*$", new_index, t, count=1, flags=re.M)
assert n == 1, n
appc.write_text(t2, encoding="utf-8")
print("PRINT INDEX:\n" + new_index)
print("72 DONE")

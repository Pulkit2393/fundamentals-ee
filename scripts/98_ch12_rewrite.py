#!/usr/bin/env python3
"""98: CH12 Pass-2 edits — 12.0 map fix, 12.4.1 P1.19 drop-limit fix, digital instrumentation core section, annex wall-off."""
import pathlib

P = pathlib.Path("05_MANUSCRIPT_DRAFTS/CH12_ELECTRICAL_MEASUREMENTS_INSTALLATIONS_AND_SAFETY.md")
t = P.read_text()
def rep(old, new, n=1):
    global t
    assert t.count(old) == n, (old[:70], t.count(old))
    t = t.replace(old, new)

# --- 1. Chapter map in 12.0 (titles, no stale numbers) ------------------------------------
s = t.index("Chapter map:")
e = t.index("\n", s)
old_line = t[s:e]
new_line = ("Chapter map: the core thread runs instruments and range extension (moving-coil/moving-iron, shunts, multipliers), "
            "power and energy metering with resistance bridges, domestic installations and protection (wiring anatomy, fuses/MCBs, "
            "earthing and touch voltage, residual-current protection), the core measurement deep dives (Ayrton shunt, accuracy class, "
            "CT burden, insulation testing, safe isolation) and modern digital instrumentation — all examinable core. "
            "The university syllabus annex then follows contiguously at the end (illumination, power-sources survey, estimating format, tariffs): "
            "tagged `[University / BEEE Syllabus Annex]`, fully examinable where syllabi require it, and safe to skip without breaking the core thread.")
t = t[:s] + new_line + t[e:]

# --- 2. 12.4.1 drop-limit claim fix ---------------------------------------------------------
s = t.index("Voltage drop limits conductor length")
e = t.index("\n", s)
old175 = t[s:e]
new175 = ("Voltage drop limits conductor length for a given size. Customary building practice allows about 3% drop on lighting circuits and about 5% on power circuits. "
          "The Chapter 1 feeder design (Problem P1.19) deliberately imposes a tighter 1% limit with margin to spare — do not quote its 1% as the customary allowance, nor the customary 5% as its design spec.")
t = t[:s] + new175 + t[e:]

# --- 3. Promote + expand digital instrumentation (old 12.5.14 block) -------------------------
s = t.index("### 12.5.14 Modern digital instrumentation")
e = t.index("## 12.6 Illumination note (annex)")
block = t[s:e].rstrip() + "\n"
t = t[:s] + t[e:]
EXPAND = """
**ADC sampling and Nyquist aliasing.** An ADC samples at `fs`; components above `fs/2` fold back as false low frequencies (aliasing). Rule: `fs > 2·f_max` for the highest significant component. *Worked alias:* sampling a 900 Hz sine at `fs = 1000 Hz` produces a false **100 Hz** tone (`900 = 1000 − 100`: the sampler cannot tell 900 Hz from 100 Hz advancing backward). Anti-alias filtering before the ADC, or a decisively higher `fs`, is a measurement-design decision — no amount of post-processing un-folds an alias.

**Oscilloscope probe compensation (×10 probe).** The probe tip is `R1 = 9 MΩ` in parallel with trimmer `C1`, feeding the scope input `R2 = 1 MΩ ∥ C2`. The divider is flat at all frequencies iff the two time constants match:

```
        C1                 C2
  o---||---+----------||---+--- scope input
       R1=9MΩ        R2=1MΩ
  signal            signal at scope = Vsig · R2/(R1+R2) at DC (resistive divider, ×1/10)
```

DC division is set by resistances (`R2/(R1+R2) = 1/10`); high-frequency division is set by capacitances (`C2/(C1+C2)`). Flat response needs both ratios equal, i.e. **`R1·C1 = R2·C2`** (then `C1 = C2/9`: about 11 pF trim for 100 pF input). Under-compensated (`C1` too small): square-wave corners round off (high frequencies under-read). Over-compensated: corners spike/overshoot. This is why every lab scope has a compensation trimmer and a 1 kHz cal output.

**Differential/isolation safety.** A bench DSO's ground clip is bonded to mains earth. Clipping it to a live node shorts that node to earth — sparks, trips, destroyed probes. Measuring mains-referenced or floating circuits needs a differential probe (rated for the common-mode voltage) or an isolation transformer, chosen before connecting anything.

**Kelvin four-wire sensing.** Measuring milliohm shunts or motor winding `Ra`, force leads carry the test current and separate sense leads (high-impedance voltmeter, ~no current, no drop) read the voltage at the element itself:

```
 force+ o----[lead R]----+----[element R]----+----[lead R]----o force-
                         |   sense taps on element only   |
 sense+ o----------------+                      +----------------o sense-
 (voltmeter draws ~0 A → no error from lead resistance)
```

Two-wire measurement folds lead resistance into the result — fatal at milliohms, invisible at kilohms. Four-wire eliminates it by construction.
"""
block = block.replace("### 12.5.14 Modern digital instrumentation", "## Modern digital instrumentation")
block = block.rstrip() + "\n" + EXPAND + "\n"
rep("## 12.6 Illumination note (annex)", block + "\n## 12.6 Illumination note (annex)")

# --- 4. Annex wall-off tags ---------------------------------------------------------------------
rep("## 12.6 Illumination note (annex)", "## Illumination note `[University / BEEE Syllabus Annex]`")
rep("## 12.7 Electrical power sources survey (annex)", "## Electrical power sources survey `[University / BEEE Syllabus Annex]`")
rep("## 12.8 Annex deep dives", "## Annex deep dives `[University / BEEE Syllabus Annex]`")

P.write_text(t)
print("98 DONE")

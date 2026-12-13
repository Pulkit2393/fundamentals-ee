# Fundamentals of Electrical Engineering

**First-Principles Theory, Electromechanical Systems & Interactive Circuit Labs — Interactive Edition (2027)**
by Pulkit Tiwari

![Coverage](https://img.shields.io/badge/Coverage-CSVTU_%26_AICTE_100%25-brightgreen)
![Simulators](https://img.shields.io/badge/Interactive_Sims-14-blue)
![Quizzes](https://img.shields.io/badge/Chapter_Quizzes-13-blue)
![Edition](https://img.shields.io/badge/Edition-Interactive_2027-orange)
![Book Licence](https://img.shields.io/badge/Licence-CC_BY--NC--ND_4.0-lightgrey)
![Code Licence](https://img.shields.io/badge/Code-MIT-lightgrey)

A self-contained Basic Electrical Engineering (BEE/BEEE) textbook for first-year
B.Tech students. The book needs **no external textbook, formula sheet, or solution
manual**: mathematics is taught in a dedicated toolkit chapter, every derivation is
stepped, every numerical value was verified computationally (SymPy) before printing,
and a full laboratory manual plus formula handbook with answer key are bound in.

**Read / download:** [Interactive Edition PDF](docs/downloads/Fundamentals_of_Electrical_Engineering_Interactive_Edition.pdf)
· **Companion portal:** <https://pulkittiwari.github.io/fundamentals-ee/>
(scan any chapter QR code — it deep-links with `?qr=SHORTCODE`)

## Coverage

Full scope of **CSVTU Bhilai** and the **AICTE Model Curriculum**, plus the union of
harvested pan-India syllabi (RTU Kota, all IITs, all NITs, state technical
universities). Sections are tagged for exam scope:

- `[Core: CSVTU & AICTE]` — mandated core
- `[Pan-India State Core]` — common across state universities
- `[Analytical Extension: IIT / NIT]` — deeper analysis
- `[Combined BEEE Bridge]` — electronics opening (Appendix A)

Chapters: 0 Toolkit · 1 DC laws · 2 Network theorems · 3 Transients · 4 Phasors ·
5 AC power & resonance · 6 Three-phase · 7 Magnetics · 8 Transformers ·
9 DC machines · 10 Induction motors · 11 Synchronous & special motors ·
12 Measurements, installations & safety · Appendices A (BEEE bridge),
B (laboratory manual), C (formula handbook & answer key).

Provenance: every syllabus topic traces to a verified source file with SHA-256
recorded in the project registry; blocked portals are listed for manual fetch.
The text itself is 100% original (automated 8-gram overlap check reports zero).

## Interactive simulators (QR table)

Printed QR codes use shortcodes such as `BEE04-PHASOR`. Typing
`?qr=BEE04-PHASOR` at the portal URL scrolls to and highlights the exact resource.

| Shortcode | Simulator | Chapter |
|---|---|---|
| BEE00-COMPLEX | Complex-number adder sim | CH00 |
| BEE01-MESH | Two-mesh solver sim | CH01 |
| BEE02-THEVENIN | Thevenin explorer sim | CH02 |
| BEE03-RC | RC/RL transient sim | CH03 |
| BEE04-PHASOR | Phasor adder sim | CH04 |
| BEE05-RESONANCE | Resonance sweep sim | CH05 |
| BEE05-PFCORRECT | Power-factor correction sim | CH05 |
| BEE06-THREEPHASE | Three-phase waves sim | CH06 |
| BEE07-BHCURVE | B-H saturation sim | CH07 |
| BEE08-TRANSFORMER | Transformer ratio sim | CH08 |
| BEE09-DCMOTOR | DC motor torque sim | CH09 |
| BEE10-SLIP | Induction slip sim | CH10 |
| BEE12-TWOWATT | Two-wattmeter sim | CH12 |
| BEE0A-DIODE | Diode and op-amp bridge sim | APP_A |

Plus 13 self-grading chapter quizzes (CH00–CH12) and 13 five-minute audio revision
scripts, all linked from the chapter QR panels in the PDF.

## Repository layout

```
09_GITHUB_PUBLISH_BUNDLE/          <- this repository root
├── README.md                      <- you are here
├── CITATION.cff                   <- GitHub citation metadata
├── LICENSE_BOOK.txt               <- CC BY-NC-ND 4.0 (book, figures)
├── LICENSE_CODE.txt               <- MIT (sims, quizzes, scripts)
├── qr_config.json                 <- PORTAL_BASE_URL (single source of truth)
├── update_qr_and_rebuild.py       <- regenerate QRs + rebuild PDF after URL changes
└── docs/                          <- GitHub Pages root
    ├── index.html                 <- portal (?qr=SHORTCODE router built in)
    ├── sims/                      <- 14 interactive simulators
    ├── quizzes/                   <- 13 self-grading quizzes
    ├── audio_scripts/             <- 13 revision scripts
    └── downloads/                 <- textbook PDF
```

## Run locally

```bash
cd docs && python3 -m http.server 8000
# open http://localhost:8000/  (try http://localhost:8000/?qr=BEE04-PHASOR)
```

## Change the portal URL (custom domain)

Edit `PORTAL_BASE_URL` in `qr_config.json`, then run
`python3 update_qr_and_rebuild.py` from the project root. It regenerates all 27 QR
codes, refreshes the manifest, recompiles the PDF, and re-copies the download.

## How to cite

> Tiwari, Pulkit (2027). *Fundamentals of Electrical Engineering: First-Principles
> Theory, Electromechanical Systems & Interactive Circuit Labs.* Interactive
> Edition. https://pulkittiwari.github.io/fundamentals-ee/

BibTeX:

```bibtex
@book{tiwari2027fundamentals,
  author    = {Tiwari, Pulkit},
  title     = {Fundamentals of Electrical Engineering: First-Principles Theory,
               Electromechanical Systems \& Interactive Circuit Labs},
  edition   = {Interactive Edition},
  year      = {2027},
  url       = {https://pulkittiwari.github.io/fundamentals-ee/},
  note      = {Book: CC BY-NC-ND 4.0; code: MIT}
}
```

GitHub's **Cite this repository** button reads `CITATION.cff`.

## Licence

Book content and figures: **CC BY-NC-ND 4.0** (`LICENSE_BOOK.txt`).
Simulators, quizzes and scripts: **MIT** (`LICENSE_CODE.txt`).

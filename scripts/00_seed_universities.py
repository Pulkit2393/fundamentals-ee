#!/usr/bin/env python3
"""Seed the syllabus registry DB with the pan-India institution list.

Creates dirs + sqlite schema + institution rows. Idempotent (INSERT OR IGNORE).
Institution names/domains here are operational seeds only; no syllabus claim.
"""
import sqlite3
from pathlib import Path

BASE = Path.home() / "Desktop" / "BEE_Book_Project"
STATE_DIR = BASE / "00_STATE"
DB_PATH = STATE_DIR / "syllabus_registry.sqlite"

TIER_DIRS = {
    "priority_state": BASE / "01_RAW_DOWNLOADS" / "01_priority_state",
    "aicte_model": BASE / "01_RAW_DOWNLOADS" / "02_aicte_model",
    "iit": BASE / "01_RAW_DOWNLOADS" / "03_iits",
    "nit": BASE / "01_RAW_DOWNLOADS" / "04_nits",
    "other_state": BASE / "01_RAW_DOWNLOADS" / "05_other_state_univs",
    "discovered": BASE / "01_RAW_DOWNLOADS" / "06_pan_india_discovered",
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS institutions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    short_name TEXT,
    state TEXT,
    tier TEXT NOT NULL,
    domain TEXT DEFAULT '',
    portal_url TEXT DEFAULT '',
    notes TEXT DEFAULT '',
    created_at TEXT DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    institution_id INTEGER NOT NULL REFERENCES institutions(id),
    title TEXT DEFAULT '',
    source_url TEXT NOT NULL,
    local_path TEXT DEFAULT '',
    sha256 TEXT DEFAULT '',
    status TEXT NOT NULL DEFAULT 'DISCOVERED',
    discovered_via TEXT DEFAULT '',
    score INTEGER DEFAULT 0,
    http_status INTEGER DEFAULT 0,
    content_type TEXT DEFAULT '',
    byte_size INTEGER DEFAULT 0,
    fetched_at TEXT DEFAULT '',
    slice_path TEXT DEFAULT '',
    json_path TEXT DEFAULT '',
    notes TEXT DEFAULT '',
    UNIQUE(institution_id, source_url)
);
CREATE INDEX IF NOT EXISTS idx_doc_inst ON documents(institution_id);
CREATE INDEX IF NOT EXISTS idx_doc_status ON documents(status);
CREATE INDEX IF NOT EXISTS idx_inst_tier ON institutions(tier);
"""

def connect() -> sqlite3.Connection:
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.execute("PRAGMA journal_mode=WAL;")
    con.executescript(SCHEMA)
    return con

PRIORITY = [
    # (name, short_name, state, domain, notes)
    ("Chhattisgarh Swami Vivekanand Technical University, Bhilai", "CSVTU Bhilai", "Chhattisgarh", "csvtu.ac.in", "Priority state university"),
    ("Lakhmi Chand Institute of Technology, Bilaspur", "LCIT Bilaspur", "Chhattisgarh", "", "Autonomous; affiliated to CSVTU (domain to confirm via search)"),
    ("Rajasthan Technical University, Kota", "RTU Kota", "Rajasthan", "rtu.ac.in", "Priority state university"),
    ("Bikaner Technical University", "BTU Bikaner", "Rajasthan", "", "Priority state university (domain to confirm via search)"),
]

AICTE = [
    ("AICTE Model Curriculum for UG (incl. NEP 2020 ESC Basic Electrical Engineering)", "AICTE Model", "All India", "aicte.gov.in", "Two candidate PDFs expected: BE Electrical model syllabus + ESC-BEE model"),
]

IITS = [
    ("Indian Institute of Technology Bombay", "IIT Bombay", "Maharashtra", "iitb.ac.in", ""),
    ("Indian Institute of Technology Delhi", "IIT Delhi", "Delhi", "iitd.ac.in", ""),
    ("Indian Institute of Technology Madras", "IIT Madras", "Tamil Nadu", "iitm.ac.in", ""),
    ("Indian Institute of Technology Kanpur", "IIT Kanpur", "Uttar Pradesh", "iitk.ac.in", ""),
    ("Indian Institute of Technology Kharagpur", "IIT Kharagpur", "West Bengal", "iitkgp.ac.in", ""),
    ("Indian Institute of Technology Roorkee", "IIT Roorkee", "Uttarakhand", "iitr.ac.in", ""),
    ("Indian Institute of Technology Guwahati", "IIT Guwahati", "Assam", "iitg.ac.in", ""),
    ("Indian Institute of Technology Hyderabad", "IIT Hyderabad", "Telangana", "iith.ac.in", ""),
    ("Indian Institute of Technology (BHU) Varanasi", "IIT (BHU)", "Uttar Pradesh", "iitbhu.ac.in", ""),
    ("Indian Institute of Technology (ISM) Dhanbad", "IIT (ISM) Dhanbad", "Jharkhand", "iitism.ac.in", ""),
    ("Indian Institute of Technology Ropar", "IIT Ropar", "Punjab", "iitrpr.ac.in", ""),
    ("Indian Institute of Technology Indore", "IIT Indore", "Madhya Pradesh", "iiti.ac.in", ""),
    ("Indian Institute of Technology Patna", "IIT Patna", "Bihar", "iitp.ac.in", ""),
    ("Indian Institute of Technology Gandhinagar", "IIT Gandhinagar", "Gujarat", "iitgn.ac.in", ""),
    ("Indian Institute of Technology Jodhpur", "IIT Jodhpur", "Rajasthan", "iitj.ac.in", ""),
    ("Indian Institute of Technology Mandi", "IIT Mandi", "Himachal Pradesh", "iitmandi.ac.in", ""),
    ("Indian Institute of Technology Bhubaneswar", "IIT Bhubaneswar", "Odisha", "iitbbs.ac.in", ""),
    ("Indian Institute of Technology Tirupati", "IIT Tirupati", "Andhra Pradesh", "iittp.ac.in", ""),
    ("Indian Institute of Technology Palakkad", "IIT Palakkad", "Kerala", "iitpkd.ac.in", ""),
    ("Indian Institute of Technology Goa", "IIT Goa", "Goa", "iitgoa.ac.in", ""),
    ("Indian Institute of Technology Bhilai", "IIT Bhilai", "Chhattisgarh", "iitbhilai.ac.in", ""),
    ("Indian Institute of Technology Jammu", "IIT Jammu", "Jammu & Kashmir", "iitjammu.ac.in", ""),
    ("Indian Institute of Technology Dharwad", "IIT Dharwad", "Karnataka", "iitdh.ac.in", ""),
]

NITS = [
    ("National Institute of Technology Tiruchirappalli", "NIT Trichy", "Tamil Nadu", "nitt.edu", ""),
    ("National Institute of Technology Karnataka, Surathkal", "NITK Surathkal", "Karnataka", "nitk.ac.in", ""),
    ("National Institute of Technology Warangal", "NIT Warangal", "Telangana", "nitw.ac.in", ""),
    ("National Institute of Technology Rourkela", "NIT Rourkela", "Odisha", "nitrkl.ac.in", ""),
    ("National Institute of Technology Calicut", "NIT Calicut", "Kerala", "nitc.ac.in", ""),
    ("National Institute of Technology Kurukshetra", "NIT Kurukshetra", "Haryana", "nitkkr.ac.in", ""),
    ("National Institute of Technology Jalandhar", "NIT Jalandhar", "Punjab", "nitj.ac.in", ""),
    ("Malaviya National Institute of Technology Jaipur", "MNIT Jaipur", "Rajasthan", "mnit.ac.in", ""),
    ("Visvesvaraya National Institute of Technology Nagpur", "VNIT Nagpur", "Maharashtra", "vnit.ac.in", ""),
    ("Motilal Nehru National Institute of Technology Allahabad", "MNNIT Allahabad", "Uttar Pradesh", "mnnit.ac.in", ""),
    ("Maulana Azad National Institute of Technology Bhopal", "MANIT Bhopal", "Madhya Pradesh", "manit.ac.in", ""),
    ("Sardar Vallabhbhai National Institute of Technology Surat", "SVNIT Surat", "Gujarat", "svnit.ac.in", ""),
    ("National Institute of Technology Durgapur", "NIT Durgapur", "West Bengal", "nitdgp.ac.in", ""),
    ("National Institute of Technology Jamshedpur", "NIT Jamshedpur", "Jharkhand", "nitjsr.ac.in", ""),
    ("National Institute of Technology Hamirpur", "NIT Hamirpur", "Himachal Pradesh", "nith.ac.in", ""),
    ("National Institute of Technology Srinagar", "NIT Srinagar", "Jammu & Kashmir", "nitsri.ac.in", ""),
    ("National Institute of Technology Agartala", "NIT Agartala", "Tripura", "nita.ac.in", ""),
    ("National Institute of Technology Meghalaya", "NIT Meghalaya", "Meghalaya", "nitmeghalaya.in", ""),
    ("National Institute of Technology Mizoram", "NIT Mizoram", "Mizoram", "nitmz.ac.in", ""),
    ("National Institute of Technology Nagaland", "NIT Nagaland", "Nagaland", "nitnagaland.ac.in", ""),
    ("National Institute of Technology Andhra Pradesh", "NIT Andhra Pradesh", "Andhra Pradesh", "nitandhra.ac.in", "Tadepalligudem"),
    ("National Institute of Technology Arunachal Pradesh", "NIT Arunachal", "Arunachal Pradesh", "nitap.ac.in", ""),
    ("National Institute of Technology Sikkim", "NIT Sikkim", "Sikkim", "nitsikkim.ac.in", ""),
    ("National Institute of Technology Uttarakhand", "NIT Uttarakhand", "Uttarakhand", "nituk.ac.in", "Srinagar (Garhwal)"),
    ("National Institute of Technology Puducherry", "NIT Puducherry", "Puducherry", "nitpy.ac.in", "Karaikal"),
    ("National Institute of Technology Goa", "NIT Goa", "Goa", "nitgoa.ac.in", ""),
    ("National Institute of Technology Patna", "NIT Patna", "Bihar", "nitp.ac.in", ""),
    ("National Institute of Technology Raipur", "NIT Raipur", "Chhattisgarh", "nitrr.ac.in", ""),
    ("National Institute of Technology Silchar", "NIT Silchar", "Assam", "nits.ac.in", ""),
    ("National Institute of Technology Manipur", "NIT Manipur", "Manipur", "nitmanipur.ac.in", ""),
    ("National Institute of Technology Delhi", "NIT Delhi", "Delhi", "nitdelhi.ac.in", ""),
]

STATE_UNIVS = [
    ("Jawaharlal Nehru Technological University Anantapur", "JNTUA", "Andhra Pradesh", "jntua.ac.in", ""),
    ("Jawaharlal Nehru Technological University Kakinada", "JNTUK", "Andhra Pradesh", "jntuk.ac.in", ""),
    ("North Eastern Regional Institute of Science and Technology, Nirjuli", "NERIST", "Arunachal Pradesh", "nerist.ac.in", "Deemed university"),
    ("Assam Science and Technology University", "ASTU", "Assam", "astu.ac.in", ""),
    ("Dibrugarh University", "Dibrugarh Univ", "Assam", "dibru.ac.in", ""),
    ("Gauhati University", "Gauhati Univ", "Assam", "gauhati.ac.in", ""),
    ("Patna University", "Patna Univ", "Bihar", "", ""),
    ("Pt. Ravishankar Shukla University, Raipur", "PRSU Raipur", "Chhattisgarh", "prsu.ac.in", ""),
    ("Goa University", "Goa Univ", "Goa", "unigoa.ac.in", ""),
    ("Gujarat Technological University", "GTU", "Gujarat", "gtu.ac.in", ""),
    ("Maharaja Sayajirao University of Baroda", "MSU Baroda", "Gujarat", "msubaroda.ac.in", ""),
    ("Kurukshetra University", "KUK", "Haryana", "kuk.ac.in", ""),
    ("Maharshi Dayanand University, Rohtak", "MDU Rohtak", "Haryana", "mdu.ac.in", ""),
    ("Himachal Pradesh Technical University, Hamirpur", "HPTU", "Himachal Pradesh", "", ""),
    ("Ranchi University", "Ranchi Univ", "Jharkhand", "ranchiuniversity.ac.in", ""),
    ("Birla Institute of Technology, Mesra", "BIT Mesra", "Jharkhand", "bitmesra.ac.in", "Deemed university"),
    ("Visvesvaraya Technological University, Belagavi", "VTU Belagavi", "Karnataka", "vtu.ac.in", ""),
    ("Bangalore University", "Bangalore Univ", "Karnataka", "bangaloreuniversity.ac.in", ""),
    ("APJ Abdul Kalam Technological University, Thiruvananthapuram", "KTU Kerala", "Kerala", "ktu.edu.in", ""),
    ("Cochin University of Science and Technology", "CUSAT", "Kerala", "cusat.ac.in", ""),
    ("University of Kerala", "Kerala Univ", "Kerala", "keralauniversity.ac.in", ""),
    ("Rajiv Gandhi Proudyogiki Vishwavidyalaya, Bhopal", "RGPV Bhopal", "Madhya Pradesh", "rgpv.ac.in", ""),
    ("Devi Ahilya Vishwavidyalaya, Indore", "DAVV Indore", "Madhya Pradesh", "davv.ac.in", ""),
    ("University of Mumbai", "Mumbai Univ", "Maharashtra", "mu.ac.in", ""),
    ("Savitribai Phule Pune University", "SPPU Pune", "Maharashtra", "unipune.ac.in", ""),
    ("Dr. Babasaheb Ambedkar Technological University, Lonere", "DBATU Lonere", "Maharashtra", "dbatu.ac.in", ""),
    ("Rashtrasant Tukadoji Maharaj Nagpur University", "RTMNU Nagpur", "Maharashtra", "rtmnu.ac.in", ""),
    ("Manipur University", "Manipur Univ", "Manipur", "manipuruniv.ac.in", ""),
    ("North-Eastern Hill University, Shillong", "NEHU", "Meghalaya", "nehu.ac.in", "Central university"),
    ("Mizoram University", "Mizoram Univ", "Mizoram", "mizoramuniversity.ac.in", "Central university"),
    ("Nagaland University", "Nagaland Univ", "Nagaland", "nagalanduniversity.ac.in", "Central university"),
    ("Biju Patnaik University of Technology, Rourkela", "BPUT", "Odisha", "bput.ac.in", ""),
    ("Odisha University of Technology and Research, Bhubaneswar", "OUTR", "Odisha", "outr.ac.in", ""),
    ("Utkal University, Bhubaneswar", "Utkal Univ", "Odisha", "utkaluniversity.ac.in", ""),
    ("I.K. Gujral Punjab Technical University, Kapurthala", "PTU Kapurthala", "Punjab", "ptuni.ac.in", ""),
    ("Guru Nanak Dev University, Amritsar", "GNDU Amritsar", "Punjab", "gndu.ac.in", ""),
    ("Thapar Institute of Engineering and Technology, Patiala", "Thapar Patiala", "Punjab", "tiet.ac.in", "Deemed university"),
    ("University of Rajasthan, Jaipur", "Univ Rajasthan", "Rajasthan", "uniraj.ac.in", ""),
    ("MBM University, Jodhpur", "MBM Jodhpur", "Rajasthan", "", "Ex-MBM Engg College; new university"),
    ("Sikkim University", "Sikkim Univ", "Sikkim", "sikkimuniversity.ac.in", "Central university"),
    ("Anna University, Chennai", "Anna Univ", "Tamil Nadu", "annauniv.edu", ""),
    ("Jawaharlal Nehru Technological University Hyderabad", "JNTUH", "Telangana", "jntuh.ac.in", ""),
    ("Osmania University, Hyderabad", "Osmania Univ", "Telangana", "osmania.ac.in", ""),
    ("Tripura University", "Tripura Univ", "Tripura", "tripurauniv.in", "Central university"),
    ("Dr. A.P.J. Abdul Kalam Technical University, Lucknow", "AKTU Lucknow", "Uttar Pradesh", "aktu.ac.in", ""),
    ("Madan Mohan Malaviya University of Technology, Gorakhpur", "MMMUT Gorakhpur", "Uttar Pradesh", "mmmut.ac.in", ""),
    ("Harcourt Butler Technical University, Kanpur", "HBTU Kanpur", "Uttar Pradesh", "hbtu.ac.in", ""),
    ("University of Lucknow", "Lucknow Univ", "Uttar Pradesh", "lkouniv.ac.in", ""),
    ("Uttarakhand Technical University, Dehradun", "UTU Dehradun", "Uttarakhand", "uktech.ac.in", ""),
    ("Kumaun University, Nainital", "Kumaun Univ", "Uttarakhand", "", ""),
    ("Maulana Abul Kalam Azad University of Technology, Kolkata", "MAKAUT", "West Bengal", "makautwb.ac.in", ""),
    ("Jadavpur University, Kolkata", "Jadavpur Univ", "West Bengal", "jadavpuruniversity.in", ""),
    ("University of Kalyani", "Kalyani Univ", "West Bengal", "kalyaniuniversity.ac.in", ""),
    ("Delhi Technological University", "DTU Delhi", "Delhi", "dtu.ac.in", ""),
    ("Netaji Subhas University of Technology, Delhi", "NSUT Delhi", "Delhi", "nsut.ac.in", ""),
    ("Guru Gobind Singh Indraprastha University, Delhi", "GGSIPU Delhi", "Delhi", "ipu.ac.in", ""),
    ("Indira Gandhi Delhi Technical University for Women", "IGDTUW", "Delhi", "igdtuw.ac.in", ""),
    ("Panjab University, Chandigarh", "PU Chandigarh", "Chandigarh", "pu.ac.in", ""),
    ("University of Jammu", "Jammu Univ", "Jammu & Kashmir", "jammuuniversity.ac.in", ""),
    ("University of Kashmir, Srinagar", "Kashmir Univ", "Jammu & Kashmir", "", ""),
    ("University of Ladakh", "Univ Ladakh", "Ladakh", "universityofladakh.ac.in", ""),
    ("Pondicherry University", "Pondicherry Univ", "Puducherry", "pondiuni.edu.in", "Central university"),
    ("Dr. B. R. Ambedkar Institute of Technology, Port Blair", "DBRAIT Port Blair", "Andaman & Nicobar Islands", "", "UT has no state technical university; institute affiliated to Pondicherry University"),
    ("Lakshadweep University", "Lakshadweep Univ", "Lakshadweep", "", "UT has no engineering university of its own; record portal for completeness"),
    ("Government Engineering College, Silvassa", "GEC Silvassa", "Dadra & Nagar Haveli and Daman & Diu", "", "Affiliated to GTU Ahmedabad"),
]

DISCOVERED = [
    ("Banaras Hindu University, Varanasi", "BHU", "Uttar Pradesh", "bhu.ac.in", "Central university (IIT-BHU seeded separately)"),
    ("Aligarh Muslim University", "AMU", "Uttar Pradesh", "amu.ac.in", "Central university"),
    ("Jamia Millia Islamia, New Delhi", "Jamia Millia", "Delhi", "jmi.ac.in", "Central university"),
    ("University of Hyderabad", "UoH", "Telangana", "uohyd.ac.in", "Central university"),
    ("Tezpur University", "Tezpur Univ", "Assam", "tezu.ac.in", "Central university"),
    ("University of Allahabad", "Allahabad Univ", "Uttar Pradesh", "allduniv.ac.in", "Central university"),
    ("Indian Institute of Engineering Science and Technology, Shibpur", "IIEST Shibpur", "West Bengal", "iiests.ac.in", "Deemed; ex-BESU, in NIT-Council orbit"),
    ("Birla Institute of Technology and Science, Pilani", "BITS Pilani", "Rajasthan", "bits-pilani.ac.in", "Deemed university"),
    ("Vellore Institute of Technology", "VIT Vellore", "Tamil Nadu", "vit.ac.in", "Deemed university"),
    ("SRM Institute of Science and Technology, Kattankulathur", "SRM", "Tamil Nadu", "srmist.edu.in", "Deemed university"),
    ("Manipal Academy of Higher Education", "MAHE Manipal", "Karnataka", "manipal.edu", "Deemed university"),
    ("Amrita Vishwa Vidyapeetham, Coimbatore", "Amrita", "Tamil Nadu", "amrita.edu", "Deemed university"),
]

TIER_LISTS = [
    ("priority_state", PRIORITY),
    ("aicte_model", AICTE),
    ("iit", IITS),
    ("nit", NITS),
    ("other_state", STATE_UNIVS),
    ("discovered", DISCOVERED),
]

def main() -> None:
    for d in TIER_DIRS.values():
        d.mkdir(parents=True, exist_ok=True)
    for extra in [BASE / "02_SLICED_BEE_TEXT", BASE / "03_STRUCTURED_JSON",
                  BASE / "04_DEL_TORO_SYNTHESIS", BASE / "scripts"]:
        extra.mkdir(parents=True, exist_ok=True)
    con = connect()
    total = 0
    for tier, rows in TIER_LISTS:
        for name, short, state, domain, notes in rows:
            portal = f"https://{domain}" if domain else ""
            con.execute(
                "INSERT OR IGNORE INTO institutions(name, short_name, state, tier, domain, portal_url, notes)"
                " VALUES (?,?,?,?,?,?,?)",
                (name, short, state, tier, domain, portal, notes),
            )
            total += 1
        print(f"{tier}: {len(rows)} seeded")
    con.commit()
    n = con.execute("SELECT COUNT(*) FROM institutions").fetchone()[0]
    print(f"TOTAL institutions in DB: {n} (last run attempted {total} inserts)")
    for tier, cnt in con.execute("SELECT tier, COUNT(*) FROM institutions GROUP BY tier ORDER BY tier"):
        print(f"  {tier}: {cnt}")
    # Sanity: per-tier expected counts
    assert len(IITS) == 23, len(IITS)
    assert len(NITS) == 31, len(NITS)
    print("Seed OK ->", DB_PATH)
    con.close()

if __name__ == "__main__":
    main()


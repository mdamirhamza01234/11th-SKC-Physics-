"""Copies the chapter PDFs from the repo root into www/pdfs/ under the names the app expects.
Matching is done on the original file names (e.g. "SKC Kinematics (1).pdf"), so no renaming is needed."""
import glob, os, re, shutil, sys

CHAPTERS = [  # (number, expected name, regex on lower-cased original file name)
    (1,  "01-mathematical-tools", r"mathematic|math.*tool"),
    (2,  "02-vector",             r"vector"),
    (3,  "03-unit-dimensions",    r"unit.*dimension|units? and (measurement|dimension)"),
    (4,  "04-error-measurement",  r"error"),
    (5,  "05-kinematics",         r"kinematic"),
    (6,  "06-nlm",                r"newton|laws of motion|\bnlm\b"),
    (7,  "07-circular-motion",    r"circular"),
    (8,  "08-work-power-energy",  r"work.*power|power.*energy"),
    (9,  "09-center-of-mass",     r"cent(re|er) of mass|\bcom\b"),
    (10, "10-rotation-motion",    r"rotation"),
    (11, "11-gravitation",        r"gravitation"),
    (12, "12-mech-solid",         r"propert\w* of so|solid"),
    (13, "13-mech-liquid",        r"fluid|liquid"),
    (14, "14-gas-law",            r"\bgas"),
    (15, "15-ktg-thermodynamics", r"ktg|thermodynamic"),
    (16, "16-heat-transfer",      r"heat"),
    (17, "17-wave",               r"\bwave"),
    (18, "18-shm",                r"simple harmonic|\bshm\b"),
]

# 12th chapters are matched FIRST and their files are removed from the pool, so that
# e.g. "Electromagnetic Waves" / "Wave Optics" can never be picked for 11th "Wave".
CHAPTERS_12 = [
    (101, "c12-01-capacitors",          r"capacitor"),
    (102, "c12-02-current-electricity", r"current electricity"),
    (103, "c12-03-magnetism",           r"\bmagnetism"),
    (104, "c12-04-emi",                 r"electromagnetic induction|\bemi\b"),
    (105, "c12-05-alternating-current", r"alternating"),
    (106, "c12-06-em-waves",            r"electromagnetic waves?|\bem waves?"),
    (107, "c12-07-ray-optics",          r"ray optics"),
    (108, "c12-08-wave-optics",         r"wave optics"),
    (109, "c12-09-modern-physics",      r"modern physics"),
    (110, "c12-10-semiconductor",       r"semiconductor"),
]

os.makedirs("www/pdfs", exist_ok=True)
pdfs = sorted(glob.glob("*.pdf"))
print("PDFs found in repo root:", len(pdfs))
for p in pdfs: print("  -", p)

used = set()
missing = []

def place(n, name, rx):
    dst = f"www/pdfs/{name}.pdf"
    exact = f"{name}.pdf"
    src = exact if exact in pdfs else None
    if not src:
        hits = [p for p in pdfs if p not in used and re.search(rx, p.lower())]
        src = hits[0] if hits else None
    if src:
        used.add(src)
        shutil.copyfile(src, dst)
        print(f"Chapter {n:3d} -> {src}")
    else:
        missing.append(n)
        print(f"::warning::Chapter {n}: no matching PDF found")

for n, name, rx in CHAPTERS_12: place(n, name, rx)
for n, name, rx in CHAPTERS:    place(n, name, rx)

if missing:
    print("Chapters without a PDF:", missing)

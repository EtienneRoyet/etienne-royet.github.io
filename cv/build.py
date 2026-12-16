"""Génère etienne-royet-cv.pdf (racine du dépôt) à partir de cv/cv.html.

Usage : python cv/build.py
Nécessite Chrome ou Edge, et le réseau (police Manrope via Google Fonts).
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "cv.html"
OUT = HERE.parent / "etienne-royet-cv.pdf"

CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "google-chrome", "chromium", "chromium-browser", "msedge",
]


def find_browser():
    for c in CANDIDATES:
        if Path(c).exists() or shutil.which(c):
            return c
    sys.exit("Chrome ou Edge introuvable")


def main():
    browser = find_browser()
    if OUT.exists():
        OUT.unlink()
    with tempfile.TemporaryDirectory() as profile:
        subprocess.run([
            browser, "--headless=new", "--disable-gpu", "--no-first-run",
            f"--user-data-dir={profile}",
            "--no-pdf-header-footer",
            "--virtual-time-budget=8000",  # laisse le temps à la police de charger
            f"--print-to-pdf={OUT}",
            SRC.as_uri(),
        ], check=True, capture_output=True)
    if not OUT.exists():
        sys.exit("PDF non généré")

    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError:
        print(f"{OUT.name} généré (pypdf absent : métadonnées non renseignées)")
        return
    reader = PdfReader(OUT)
    writer = PdfWriter(clone_from=reader)
    writer.add_metadata({
        "/Title": "Étienne Royet — CV — Développeur backend senior",
        "/Author": "Étienne Royet",
        "/Subject": "Développeur backend senior · Java, Node.js, TypeScript · architectures distribuées · agentic engineering",
        "/Keywords": "Java, Node.js, TypeScript, AWS, Azure, Kinesis, event-driven, architecture, release management, Claude Code, agentic engineering",
    })
    with open(OUT, "wb") as f:
        writer.write(f)
    print(f"{OUT.name} : {len(reader.pages)} page(s)")


if __name__ == "__main__":
    main()

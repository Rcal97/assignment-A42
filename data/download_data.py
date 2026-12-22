"""Scarica il dataset UCI "Molecular Biology (Promoter Gene Sequences)" in data/raw/.

Fonte: UCI Machine Learning Repository, dataset 67,
DOI 10.24432/C5S01D, licenza CC BY 4.0.
"""
import hashlib
import urllib.request
import zipfile
from datetime import date
from pathlib import Path

URL = "https://archive.ics.uci.edu/static/public/67/molecular+biology+promoter+gene+sequences.zip"
RAW_DIR = Path(__file__).resolve().parent / "raw"
ZIP_PATH = RAW_DIR / "promoter_gene_sequences.zip"


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print(f"Data di accesso: {date.today().isoformat()}")
    print(f"Scarico: {URL}")
    urllib.request.urlretrieve(URL, ZIP_PATH)
    sha256 = hashlib.sha256(ZIP_PATH.read_bytes()).hexdigest()
    print(f"SHA-256 dell'archivio: {sha256}")
    with zipfile.ZipFile(ZIP_PATH) as zf:
        zf.extractall(RAW_DIR)
        print("File estratti in data/raw/:")
        for name in zf.namelist():
            print(" -", name)


if __name__ == "__main__":
    main()

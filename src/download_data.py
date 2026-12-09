"""Download Match Charting Project files into data/raw/."""
from pathlib import Path
import urllib.request

BASE = "https://raw.githubusercontent.com/JeffSackmann/tennis_MatchChartingProject/master/"
FILES = [
    "charting-m-matches.csv",
    "charting-m-points-2010s.csv",
    "charting-m-points-2020s.csv",
]

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

for name in FILES:
    dest = RAW_DIR / name
    if dest.exists():
        print(f"skip {name} (already downloaded)")
        continue
    print(f"downloading {name} ...")
    urllib.request.urlretrieve(BASE + name, dest)
    print(f"  saved {dest.stat().st_size / 1e6:.1f} MB")
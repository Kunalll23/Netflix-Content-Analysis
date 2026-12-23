from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "Data" / "Raw" / "netflix_titles.csv"
CLEAN = ROOT / "Data" / "Processed" / "netflix_cleaned.csv"
DB = ROOT / "Database" / "netflix.db"
OUT = ROOT / "Output"
CHARTS = OUT / "Charts"

def prepare_output():
    OUT.mkdir(parents=True, exist_ok=True)
    CHARTS.mkdir(parents=True, exist_ok=True)
    CLEAN.parent.mkdir(parents=True, exist_ok=True)
    DB.parent.mkdir(parents=True, exist_ok=True)

def load_raw():
    import pandas as pd
    if not RAW.exists():
        raise FileNotFoundError(f"Dataset missing: {RAW}\nDownload it from Kaggle and place it in Data/Raw/.")
    df = pd.read_csv(RAW)
    required = ["show_id","type","title","director","cast","country","date_added",
                "release_year","rating","duration","listed_in","description"]
    missing = sorted(set(required) - set(df.columns))
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    return df

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data_sample" / "city_level_indicators_sample.csv"
OUT_DIR = BASE_DIR / "results_sample"
OUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH)

df["value_raw"] = df["value"]
df["value_numeric"] = pd.to_numeric(df["value"], errors="coerce")

def check_status(row):
    if pd.isna(row["value_numeric"]):
        return "需复核"
    return "可计算"

df["clean_status"] = df.apply(check_status, axis=1)

df.to_csv(OUT_DIR / "city_level_indicators_cleaned_sample.csv", index=False, encoding="utf-8-sig")

quality = (
    df.groupby(["indicator_group", "clean_status"])
      .size()
      .reset_index(name="count")
)

quality.to_csv(OUT_DIR / "data_quality_summary_sample.csv", index=False, encoding="utf-8-sig")

print("清洗完成")
print("样例记录数：", len(df))
print("可计算记录数：", (df["clean_status"] == "可计算").sum())
print("需复核记录数：", (df["clean_status"] == "需复核").sum())

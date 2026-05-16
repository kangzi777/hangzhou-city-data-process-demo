import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
IN_PATH = BASE_DIR / "results_sample" / "city_level_indicators_cleaned_sample.csv"
OUT_DIR = BASE_DIR / "results_sample"
OUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(IN_PATH)
df = df[df["clean_status"] == "可计算"].copy()

stats = (
    df.groupby("indicator_name")["value_numeric"]
      .agg(["count", "mean", "std", "min", "max"])
      .reset_index()
)

stats.to_csv(OUT_DIR / "descriptive_statistics_sample.csv", index=False, encoding="utf-8-sig")

corr_input = df.pivot_table(index="year", columns="indicator_name", values="value_numeric", aggfunc="first")
corr = corr_input.corr()
corr.to_csv(OUT_DIR / "correlation_matrix_sample.csv", encoding="utf-8-sig")

print("描述性统计完成")
print(stats.head())

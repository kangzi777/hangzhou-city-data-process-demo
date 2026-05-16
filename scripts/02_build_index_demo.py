import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
IN_PATH = BASE_DIR / "results_sample" / "city_level_indicators_cleaned_sample.csv"
OUT_DIR = BASE_DIR / "results_sample"
OUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(IN_PATH)
df = df[df["clean_status"] == "可计算"].copy()

def minmax_scale(s):
    if s.max() == s.min():
        return s * 0
    return (s - s.min()) / (s.max() - s.min())

df["standardized_value"] = (
    df.groupby("indicator_name")["value_numeric"]
      .transform(minmax_scale)
)

index_demo = (
    df.groupby(["indicator_group", "year"])["standardized_value"]
      .mean()
      .reset_index(name="group_index")
)

wide = index_demo.pivot(index="year", columns="indicator_group", values="group_index").reset_index()
wide.to_csv(OUT_DIR / "city_index_demo_sample.csv", index=False, encoding="utf-8-sig")

print("指数示例计算完成")
print(wide)

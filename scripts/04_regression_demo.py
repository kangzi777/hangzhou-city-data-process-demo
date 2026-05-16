import numpy as np
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
IN_PATH = BASE_DIR / "results_sample" / "city_index_demo_sample.csv"
OUT_DIR = BASE_DIR / "results_sample"
OUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(IN_PATH)

# 该回归仅用于展示流程：使用解释变量示例指数解释被解释变量示例指数
x_col = "解释变量示例"
y_col = "被解释变量示例"

df = df.dropna(subset=[x_col, y_col]).copy()

if len(df) < 3:
    raise ValueError("样例数据过少，无法进行回归示例。")

X = np.column_stack([np.ones(len(df)), df[x_col].values])
y = df[y_col].values

beta = np.linalg.inv(X.T @ X) @ X.T @ y
y_hat = X @ beta

ss_res = np.sum((y - y_hat) ** 2)
ss_tot = np.sum((y - y.mean()) ** 2)
r2 = 1 - ss_res / ss_tot if ss_tot != 0 else np.nan

result = pd.DataFrame({
    "term": ["intercept", x_col],
    "coefficient": beta
})

summary = pd.DataFrame({
    "metric": ["n", "r_squared"],
    "value": [len(df), r2]
})

result.to_csv(OUT_DIR / "regression_coefficients_sample.csv", index=False, encoding="utf-8-sig")
summary.to_csv(OUT_DIR / "regression_summary_sample.csv", index=False, encoding="utf-8-sig")

print("回归示例完成")
print(result)
print(summary)

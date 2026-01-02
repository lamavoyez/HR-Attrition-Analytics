import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CLEAN_FILE = PROJECT_ROOT / "data" / "clean" / "hr_attrition_clean.csv"

df = pd.read_csv(CLEAN_FILE)

overall = df["attrition_flag"].mean()
by_band = df.groupby("salary_band")["attrition_flag"].mean().sort_values(ascending=False)

print(f"Overall attrition rate: {overall:.2%}")
print("\nAttrition by salary band:")
print((by_band * 100).round(2).astype(str) + "%")

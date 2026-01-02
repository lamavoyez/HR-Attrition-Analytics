import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CLEAN_FILE = PROJECT_ROOT / "data" / "clean" / "hr_attrition_clean.csv"

df = pd.read_csv(CLEAN_FILE)

jobrole_attrition = (
    df.groupby("jobrole")["attrition_flag"]
      .mean()
      .sort_values(ascending=False)
)

print("Attrition by Job Role:")
print((jobrole_attrition * 100).round(2).astype(str) + "%")

import pandas as pd
from pathlib import Path

# -------- Paths --------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = PROJECT_ROOT / "data" / "raw" / "HR_Attrition.csv"
CLEAN_FILE = PROJECT_ROOT / "data" / "clean" / "hr_attrition_clean.csv"

# -------- Load data --------
df = pd.read_csv(RAW_FILE)

print("Original shape:", df.shape)

# -------- Standardize column names --------
df.columns = [c.strip().replace(" ", "_").lower() for c in df.columns]

# -------- Remove duplicates --------
df = df.drop_duplicates()

# -------- Drop useless columns --------
drop_cols = [
    "employeecount",
    "employeenumber",
    "over18",
    "standardhours"
]
df = df.drop(columns=drop_cols, errors="ignore")

# -------- Convert target variable --------
df["attrition_flag"] = df["attrition"].map({"Yes": 1, "No": 0})

# -------- Convert Yes/No columns --------
for col in df.columns:
    if df[col].dtype == "object":
        unique_vals = set(df[col].dropna().unique())
        if unique_vals.issubset({"Yes", "No"}):
            df[col] = df[col].map({"Yes": 1, "No": 0})

# -------- Create salary band --------
def salary_band(x):
    if x < 3000:
        return "Low"
    elif x < 7000:
        return "Medium"
    else:
        return "High"

df["salary_band"] = df["monthlyincome"].apply(salary_band)

# -------- Create tenure group --------
df["tenure_group"] = pd.cut(
    df["yearsatcompany"],
    bins=[0, 2, 5, 10, 40],
    labels=["0-2", "3-5", "6-10", "10+"]
)

# -------- Save clean data --------
df.to_csv(CLEAN_FILE, index=False)

print("Clean data saved to:", CLEAN_FILE)
print("Clean shape:", df.shape)

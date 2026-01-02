import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]
CLEAN_FILE = PROJECT_ROOT / "data" / "clean" / "hr_attrition_clean.csv"

# Load clean data
df = pd.read_csv(CLEAN_FILE)

# Basic stats
print("Total employees:", len(df))
print("Attrition rate:")
print(df['attrition_flag'].value_counts(normalize=True))

# Attrition by Overtime
overtime = df.groupby('overtime')['attrition_flag'].mean()
print("\nAttrition by Overtime:")
print(overtime)

# Attrition by Salary Band
salary = df.groupby('salary_band')['attrition_flag'].mean()
print("\nAttrition by Salary Band:")
print(salary)

# Plot: Attrition by Salary Band
salary.plot(kind='bar')
plt.ylabel('Attrition Rate')
plt.xlabel('Salary Band')

# العنوان
plt.title('Attrition Rate by Salary Band', pad=20)

# INSIGHT TEXT 
plt.text(
    x=0.5,
    y=0.26,  
    s="Insight: Low salary employees show the highest attrition (~28%),\n"
      "indicating compensation as a key driver of turnover.",
    ha='center'
)

plt.tight_layout()
plt.show()
# -------------------------
# Attrition by Job Role
# -------------------------
jobrole_attrition = df.groupby('jobrole')['attrition_flag'].mean().sort_values(ascending=False)

print("\nAttrition by Job Role:")
print(jobrole_attrition)

jobrole_attrition.plot(kind='barh', title='Attrition Rate by Job Role')
plt.xlabel('Attrition Rate')
plt.tight_layout()
plt.show()
# -------------------------
# Attrition by Job Satisfaction
# -------------------------
jobsat_attrition = df.groupby('jobsatisfaction')['attrition_flag'].mean()

print("\nAttrition by Job Satisfaction:")
print(jobsat_attrition)

jobsat_attrition.plot(kind='bar', title='Attrition Rate by Job Satisfaction')
plt.xlabel('Job Satisfaction Level')
plt.ylabel('Attrition Rate')
plt.tight_layout()
plt.show()
# -------------------------
# Attrition by Tenure Group
# -------------------------
tenure_attrition = df.groupby('tenure_group')['attrition_flag'].mean()

print("\nAttrition by Tenure Group:")
print(tenure_attrition)

tenure_attrition.plot(kind='bar', title='Attrition Rate by Tenure Group')
plt.xlabel('Tenure Group (Years)')
plt.ylabel('Attrition Rate')
plt.tight_layout()
plt.show()

# HR Attrition Analytics Dashboard

## 📌 Project Overview
Employee attrition is a critical challenge for organizations due to its impact on productivity, morale, and recruitment costs.  
This project analyzes employee attrition data to identify key risk drivers and provides actionable insights to support HR decision-making.

The project combines **Python-based data analysis** with an **interactive Power BI dashboard** to deliver executive-level insights.

---

## 🎯 Business Objectives
- Measure overall employee attrition rate.
- Identify high-risk employee segments.
- Understand the impact of compensation, job role, and job satisfaction on attrition.
- Provide data-driven recommendations to improve employee retention.

---

## 🧩 Dataset
- **Source:** IBM HR Employee Attrition Dataset (Kaggle)
- **Records:** 1,470 employees
- **Key Features:** Salary, Job Role, Job Satisfaction, Tenure, Department, Attrition status

---

## 🛠 Tools & Technologies
- **Python:** Pandas, NumPy, Matplotlib
- **Data Analysis:** Exploratory Data Analysis (EDA)
- **Visualization:** Power BI
- **Version Control:** Git & GitHub

---

## 🔍 Key Analyses & Insights

### 1️. Overall Attrition
- Overall attrition rate: **16.12%**

### 2️. Attrition by Salary Band
- Employees in the **low salary band** show the highest attrition rate (~28.6%).
- Attrition risk is nearly **2.5x higher** compared to high salary employees.

### 3️. Attrition by Job Role
- **Sales Representatives** exhibit the highest attrition rate (~40%).
- Certain operational roles show significantly higher turnover risk.

### 4️. Attrition by Job Satisfaction
- Employees with **low job satisfaction** have nearly **double the attrition rate** compared to highly satisfied employees.

---

## 📊 Power BI Dashboard
The interactive dashboard includes:
- KPI cards for overall attrition, average salary, and average tenure.
- Attrition analysis by salary band, job role, and job satisfaction.
- Interactive filters by department, gender, and job role.

📁 Dashboard file:  
`dashboard/HR_Attrition_Dashboard.pbix`

---

## 💡 Recommendations
- Review and adjust compensation structures for low salary bands.
- Implement targeted retention strategies for high-risk job roles.
- Improve employee engagement and satisfaction through manager coaching and regular feedback programs.

---

## 📂 Project Structure
```text
HR-Attrition-Analytics/
├─ data/
│  ├─ raw/
│  └─ clean/
├─ python/
│  ├─ clean_hr.py
│  ├─ insights_salary.py
│  ├─ insights_jobrole.py
│  └─ insights_jobsatisfaction.py
├─ dashboard/
│  └─ HR_Attrition_Dashboard.pbix
├─ report/
│  └─ insights_recommendations.md
└─ README.md
🚀 How to Run the Project
1️⃣ Clone the repository
bash
Copy code
git clone https://github.com/your-username/HR-Attrition-Analytics.git
2️⃣ Install dependencies
bash
Copy code
pip install pandas matplotlib
3️⃣ Run data cleaning and analysis scripts
bash
Copy code
python python/clean_hr.py
python python/insights_salary.py
python python/insights_jobrole.py
python python/insights_jobsatisfaction.py
4️⃣ Open the Power BI dashboard
Launch Power BI Desktop

Open dashboard/HR_Attrition_Dashboard.pbix

👩‍💼 Author
Lama Alqahtani
Aspiring Data Analyst | Business Analytics 

📎 License
This project is for educational and portfolio purposes.
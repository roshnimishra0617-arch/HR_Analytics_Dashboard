
import warnings
warnings.filterwarnings("ignore")

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys

# -----------------------------------------
# 1. DASHBOARD CONFIGURATION
# -----------------------------------------

sns.set_theme(style="whitegrid", context="notebook")

plt.rcParams["figure.facecolor"] = "#F4F6FA"
plt.rcParams["axes.facecolor"] = "white"
plt.rcParams["font.family"] = "DejaVu Sans"

# -----------------------------------------
# 2. LOAD DATASET
# -----------------------------------------

try:
    df = pd.read_csv("employee_data.csv")
    print("Dataset loaded successfully!")
except FileNotFoundError:
    print("ERROR: employee_data.csv not found!")
    sys.exit()

# Check required columns
required_columns = ["Gender", "Department", "Salary"]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    print("Missing columns:", missing_columns)
    sys.exit()

# -----------------------------------------
# 3. DATA CLEANING
# -----------------------------------------

df.drop_duplicates(inplace=True)

df["Salary"] = pd.to_numeric(df["Salary"], errors="coerce")
df["Gender"] = df["Gender"].astype("string").str.strip()
df["Department"] = df["Department"].astype("string").str.strip()

df.dropna(subset=required_columns, inplace=True)

df = df[
    (df["Gender"] != "") &
    (df["Department"] != "") &
    (df["Salary"] >= 0)
]

if df.empty:
    print("No valid employee records found!")
    sys.exit()

# -----------------------------------------
# 4. CALCULATE HR KPIs
# -----------------------------------------

total_employees = len(df)
average_salary = df["Salary"].mean()
total_departments = df["Department"].nunique()
median_salary = df["Salary"].median()

gender_count = df["Gender"].value_counts()
department_count = df["Department"].value_counts()

salary_by_department = (
    df.groupby("Department")["Salary"].mean().sort_values()
)

print("\n========== HR ANALYTICS SUMMARY ==========")
print("Total Employees:", total_employees)
print("Average Salary:", round(average_salary, 2))
print("Total Departments:", total_departments)
print("Median Salary:", round(median_salary, 2))
print("\nDepartment-wise Employees:\n", department_count)
print("\nAverage Salary by Department:\n", salary_by_department)

# -----------------------------------------
# 5. CREATE PROFESSIONAL DASHBOARD
# -----------------------------------------

fig = plt.figure(figsize=(16, 10))

fig.suptitle(
    "HR ANALYTICS DASHBOARD",
    fontsize=25,
    fontweight="bold",
    color="#172554",
    y=0.98
)

fig.text(
    0.5, 0.935,
    "Employee Workforce | Department | Gender | Salary Insights",
    ha="center",
    fontsize=12,
    color="#64748B"
)

gs = fig.add_gridspec(
    3, 2,
    left=0.07,
    right=0.95,
    top=0.85,
    bottom=0.08,
    hspace=0.48,
    wspace=0.30,
    height_ratios=[0.65, 1.4, 1.4]
)

# -----------------------------------------
# 6. KPI CARDS
# -----------------------------------------

kpi_ax = fig.add_subplot(gs[0, :])
kpi_ax.axis("off")

kpis = [
    ("TOTAL EMPLOYEES", f"{total_employees:,}"),
    ("AVERAGE SALARY", f"{average_salary:,.2f}"),
    ("DEPARTMENTS", str(total_departments)),
    ("MEDIAN SALARY", f"{median_salary:,.2f}")
]

positions = [0.125, 0.375, 0.625, 0.875]

for x, (label, value) in zip(positions, kpis):

    kpi_ax.text(
        x, 0.65, value,
        ha="center",
        va="center",
        fontsize=21,
        fontweight="bold",
        color="#1D4ED8",
        transform=kpi_ax.transAxes
    )

    kpi_ax.text(
        x, 0.20, label,
        ha="center",
        va="center",
        fontsize=10,
        fontweight="bold",
        color="#64748B",
        transform=kpi_ax.transAxes
    )

# -----------------------------------------
# 7. GENDER DISTRIBUTION
# -----------------------------------------

ax1 = fig.add_subplot(gs[1, 0])

colors = sns.color_palette("Set2", len(gender_count))

ax1.pie(
    gender_count,
    labels=gender_count.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=colors,
    wedgeprops={"width": 0.42, "edgecolor": "white"},
    pctdistance=0.78
)

ax1.set_title(
    "Gender Distribution",
    fontsize=15,
    fontweight="bold",
    pad=15
)

# -----------------------------------------
# 8. DEPARTMENT-WISE EMPLOYEES
# -----------------------------------------

ax2 = fig.add_subplot(gs[1, 1])

dept_plot = department_count.sort_values()

sns.barplot(
    x=dept_plot.values,
    y=dept_plot.index,
    hue=dept_plot.index,
    palette="viridis",
    legend=False,
    ax=ax2
)

ax2.set_title(
    "Employees by Department",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax2.set_xlabel("Number of Employees")
ax2.set_ylabel("Department")

# -----------------------------------------
# 9. SALARY DISTRIBUTION
# -----------------------------------------

ax3 = fig.add_subplot(gs[2, 0])

sns.histplot(
    data=df,
    x="Salary",
    kde=True,
    color="#3B82F6",
    bins=20,
    ax=ax3
)

ax3.axvline(
    average_salary,
    color="#DC2626",
    linestyle="--",
    linewidth=2,
    label="Average Salary"
)

ax3.set_title(
    "Employee Salary Distribution",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax3.set_xlabel("Salary")
ax3.set_ylabel("Employee Count")
ax3.legend()

# -----------------------------------------
# 10. DEPARTMENT-WISE AVERAGE SALARY
# -----------------------------------------

ax4 = fig.add_subplot(gs[2, 1])

sns.barplot(
    x=salary_by_department.values,
    y=salary_by_department.index,
    hue=salary_by_department.index,
    palette="coolwarm",
    legend=False,
    ax=ax4
)

ax4.set_title(
    "Average Salary by Department",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax4.set_xlabel("Average Salary")
ax4.set_ylabel("Department")

# -----------------------------------------
# 11. FINAL FORMATTING
# -----------------------------------------

for ax in [ax2, ax3, ax4]:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

plt.savefig(
    "HR_Analytics_Dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nHR ANALYTICS DASHBOARD GENERATED SUCCESSFULLY!")
print("Dashboard saved as HR_Analytics_Dashboard.png")

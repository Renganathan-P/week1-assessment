
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os


marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [90, 88, 95],
    [55, 60, 70]
])

print("Array Shape:", marks.shape)

student_avg = np.mean(marks, axis=1)
print("Student Averages:", student_avg)

subject_avg = np.mean(marks, axis=0)
print("Subject Averages:", subject_avg)

grace_marks = marks + 5
print("Marks After Grace:", grace_marks)

weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(marks, weights)
print("Weighted Scores:", weighted_scores)


df = pd.read_csv("../data/employees.csv")

print("\n--- Employee Information ---")
df.info()

print("\n--- Statistical Summary ---")
print(df.describe())

print("\n--- Using loc ---")
print(df.loc[0:2, ["name", "salary"]])

print("\n--- Using iloc ---")
print(df.iloc[0:3, 0:3])

print("\n--- Employees with salary above 50000 ---")
print(df[df["salary"] > 50000])


dirty_df = df.copy()

dirty_df.loc[1, "salary"] = None
dirty_df.loc[3, "salary"] = None

dirty_df = pd.concat(
    [dirty_df, dirty_df.iloc[[0]]],
    ignore_index=True
)

print("\nBefore Cleaning:")
print("Rows:", len(dirty_df))
print("Missing salaries:", dirty_df["salary"].isnull().sum())
print("Duplicates:", dirty_df.duplicated().sum())

dirty_df["salary"] = pd.to_numeric(
    dirty_df["salary"], errors="coerce"
)

dirty_df = dirty_df.drop_duplicates()

dirty_df["salary"] = dirty_df["salary"].fillna(
    dirty_df["salary"].median()
)

print("\nAfter Cleaning:")
print("Rows:", len(dirty_df))
print("Missing salaries:", dirty_df["salary"].isnull().sum())
print("Duplicates:", dirty_df.duplicated().sum())

dirty_df.to_csv("../data/cleaned_employees.csv", index=False)


summary = dirty_df.groupby("department").agg(
    headcount=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

print("\n--- Department Summary ---")
print(summary)


departments = pd.DataFrame({
    "department": ["Sales", "HR", "IT", "Finance", "Marketing"],
    "head": ["Arun", "Priya", "Rahul", "Karthik", "Unknown"],
    "budget": [100000, 80000, 200000, 150000, 70000]
})

departments.to_csv("../data/departments.csv", index=False)

print("\n--- Inner Join ---")
print(pd.merge(dirty_df, departments, on="department", how="inner"))

print("\n--- Left Join ---")
print(pd.merge(dirty_df, departments, on="department", how="left"))

print("\n--- Outer Join ---")
outer = pd.merge(dirty_df, departments, on="department", how="outer")
print(outer)

print("\nDepartments without employees:")
print(outer[outer["id"].isna()]["department"].unique())


os.makedirs("../reports/figures", exist_ok=True)

chart_df = pd.read_csv("../data/employees.csv")

chart_df["salary"] = chart_df["salary"].fillna(
    chart_df["salary"].median()
)

chart_df = chart_df.drop_duplicates()


avg_salary = chart_df.groupby("department")["salary"].mean()

plt.figure()
avg_salary.plot(kind="bar", label="Average Salary")
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()
plt.tight_layout()
plt.savefig("../reports/figures/bar_chart.png")
plt.show()

print("Insight: The bar chart compares average salaries across departments.")


plt.figure()
plt.hist(chart_df["salary"], bins=5, label="Salary")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()
plt.tight_layout()
plt.savefig("../reports/figures/histogram.png")
plt.show()

print("Insight: The histogram shows how employee salaries are distributed.")


plt.figure()
plt.scatter(chart_df["id"], chart_df["salary"], label="Employees")
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("../reports/figures/scatter_plot.png")
plt.show()

print("Insight: The scatter plot shows salary differences between employees.")


plt.figure()

sorted_df = chart_df.sort_values("id")

plt.plot(
    sorted_df["id"],
    sorted_df["salary"],
    marker="o",
    label="Salary"
)

plt.title("Employee Salary Trend")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("../reports/figures/line_chart.png")
plt.show()

print("Insight: The line chart shows salary changes across employee IDs.")

print("\nAll four charts saved successfully!")

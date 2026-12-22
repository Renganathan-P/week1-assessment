#!/usr/bin/env python
# coding: utf-8

# # Employee Data Analysis
# 
# ## Week 1 - Weekly Assessment
# 
# ### Objective
# To analyze employee data using Python, NumPy, Pandas, and Matplotlib.

# 

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("../data/employees.csv")
df

# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("../data/employees.csv")

df

# 
# Explore the employee dataset using Pandas.

# In[3]:



print("First 5 Employees:")
display(df.head())

print("\nDataset Information:")
df.info()

print("\nStatistical Summary:")
display(df.describe())

print("\nEmployees by Department:")
display(df["department"].value_counts())

# ## 2. Data Filtering
# 
# Filter employee records using Pandas loc, iloc, and conditions.

# In[4]:



print("Employees earning above 50000:")
display(df.loc[df["salary"] > 50000])

print("First 3 employees:")
display(df.iloc[:3])

print("Employees from Chennai:")
display(df[df["city"] == "Chennai"])

print("IT Department:")
display(df[df["department"] == "IT"])

# ## 3. Department-wise Salary Analysis
# 
# Calculate employee count, average salary, and maximum salary for each department.

# In[5]:



department_summary = df.groupby("department").agg(
    employee_count=("id", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)

display(department_summary)

# ## 4. Data Visualization
# 
# Visualize the average salary of employees in each department using Matplotlib.

# In[6]:



avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
avg_salary.plot(kind="bar")

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.xticks(rotation=0)
plt.tight_layout()

plt.show()

# In[7]:


plt.figure(figsize=(8, 5))

plt.hist(df["salary"], bins=5, edgecolor="black")

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.show()

# In[8]:


plt.figure(figsize=(8, 5))

plt.scatter(df["salary"], df["id"], label="Employees")

plt.title("Employee Salary vs ID")
plt.xlabel("Salary")
plt.ylabel("Employee ID")
plt.legend()

plt.tight_layout()
plt.show()

# In[9]:


plt.figure(figsize=(8, 5))

plt.plot(df["name"], df["salary"], marker="o", label="Salary")

plt.title("Employee Salary Comparison")
plt.xlabel("Employee Name")
plt.ylabel("Salary")
plt.xticks(rotation=45)
plt.legend()

plt.tight_layout()
plt.show()

# ## 5. Performance Measurement
# 
# Measure the execution time of a Pandas operation using timeit.

# In[10]:


%timeit df.groupby("department")["salary"].mean()

# ## 6. Key Findings
# 
# 1. The dataset contains 8 employees across 4 departments.
# 2. The IT department has the highest number of employees.
# 3. Finance has the highest average salary.
# 4. Chennai has the highest number of employees.
# 5. Employee salaries vary across departments, with Karthik earning the highest salary.

# 

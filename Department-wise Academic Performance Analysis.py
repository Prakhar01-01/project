
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

# Group students by department
grouped = df.groupby("Department")

# Department-wise average marks
average = grouped["Internal_Marks"].mean()

print("Department-wise Average Marks:")
print(average)

# Department with highest average
print("Highest Average Marks:", average.max())

print("Best Department(s):")
print(average[average == average.max()])

# Pie chart
average.plot(kind="pie", autopct="%1.1f%%")

plt.title("Department-wise Average Marks")
plt.ylabel("")
plt.show()
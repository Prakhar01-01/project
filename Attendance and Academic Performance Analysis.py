import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

# Average attendance
print("Average Attendance:",
      df["Attendance"].mean())

# Eligibility classification
df["Eligibility"] = df["Attendance"].apply(
    lambda x: "Eligible" if x >= 85
    else "Not Eligible"
)

print(df)

# Students below 75% attendance
print("Students below 75% attendance:")
print(df[df["Attendance"] < 75])

# Bar chart
df.plot(x="Name",
        y=["Attendance", "Internal_Marks"],
        kind="barh")

plt.title("Attendance and Internal Marks")
plt.xlabel("Values")
plt.ylabel("Student Name")
plt.show()
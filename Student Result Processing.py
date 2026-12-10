import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

subjects = ["Subject1", "Subject2", "Subject3"]

# Calculate total and percentage
df["Total"] = df[subjects].sum(axis=1)

df["Percentage"] = (df["Total"] / 300) * 100

# Grade classification
def grade(p):
    if p >= 90:
        return "A+"
    elif p >= 80:
        return "A"
    elif p >= 70:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 50:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(grade)

# Identify failed students
df["Result"] = df[subjects].min(axis=1).apply(
    lambda x: "Fail" if x < 50 else "Pass"
)

print(df)

print("Failed Students:")
print(df[df["Result"] == "Fail"])

# Pie chart
df["Grade"].value_counts().plot(
    kind="pie", autopct="%1.1f%%"
)

plt.title("Grade Distribution")
plt.ylabel("")
plt.show()
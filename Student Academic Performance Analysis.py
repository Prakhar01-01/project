import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

# Calculate total and average marks
df["Total"] = df[
    ["Internal1", "Internal2", "Internal3"]
].sum(axis=1)

df["Average Internal Marks"] = df[
    ["Internal1", "Internal2", "Internal3"]
].mean(axis=1)

print(df)

# Highest and lowest performers
print("Highest Average:")
print(df.loc[df["Average Internal Marks"].idxmax()])

print("Lowest Average:")
print(df.loc[df["Average Internal Marks"].idxmin()])

# Histogram
plt.hist(df["Average Internal Marks"],
         bins=5, edgecolor="black")

plt.title("Distribution of Average Internal Marks")
plt.xlabel("Average Internal Marks")
plt.ylabel("Number of Students")
plt.show()
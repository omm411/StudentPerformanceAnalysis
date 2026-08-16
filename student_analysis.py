# ==========================================
# Data Cleaning & Visualization Project
# Name: Om Bhaushaheb Shinde
# Internship: Thiranex
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("student_records.csv")

print("========== FIRST 5 ROWS ==========")
print(df.head())

print("\n========== DATASET INFORMATION ==========")
print(df.info())

print("\n========== SUMMARY ==========")
print(df.describe())

# Missing Values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Duplicate Rows
print("\n========== DUPLICATE ROWS ==========")
print(df.duplicated().sum())

# Remove Duplicates
df = df.drop_duplicates()

# Fill Missing Values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Marks"] = df["Marks"].fillna(df["Marks"].median())

print("\n========== AFTER CLEANING ==========")
print(df.isnull().sum())

# Remove Outliers
df = df[df["Marks"] <= 100]

# Save Cleaned Dataset
df.to_csv("processed_student_records.csv", index=False)

print("\nCleaned dataset saved successfully!")

# -----------------------------
# Bar Chart
# -----------------------------
plt.figure(figsize=(6,4))
sns.countplot(x="Gender", data=df)
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()

# -----------------------------
# Pie Chart
# -----------------------------
plt.figure(figsize=(5,5))
df["Gender"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)
plt.ylabel("")
plt.title("Gender Percentage")
plt.show()

# -----------------------------
# Histogram
# -----------------------------
plt.figure(figsize=(6,4))
plt.hist(df["Marks"], bins=5, edgecolor="black")
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Students")
plt.show()

# -----------------------------
# Box Plot
# -----------------------------
plt.figure(figsize=(6,4))
sns.boxplot(y=df["Marks"])
plt.title("Marks Box Plot")
plt.show()

# -----------------------------
# Heatmap
# -----------------------------
plt.figure(figsize=(5,4))
sns.heatmap(df.corr(numeric_only=True),
            annot=True,
            cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()

print("\nProject Completed Successfully!")
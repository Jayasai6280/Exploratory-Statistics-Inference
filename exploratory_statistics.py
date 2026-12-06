
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import f_oneway
import os

# Step 1: Load dataset with input validation
file_name = "student_performance.csv"

if not os.path.exists(file_name):
    raise FileNotFoundError("Dataset file not found!")

df = pd.read_csv(file_name)

required_columns = ["Group", "Study_Hours", "Test_Score"]

if not all(column in df.columns for column in required_columns):
    raise ValueError("Dataset is missing required columns!")

if df[required_columns].isnull().any().any():
    raise ValueError("Dataset contains missing values!")

if df.empty:
    raise ValueError("Dataset is empty!")

if not df["Study_Hours"].map(lambda x: isinstance(x, (int, float))).all():
    raise ValueError("Study_Hours must contain numeric values!")

if not df["Test_Score"].map(lambda x: isinstance(x, (int, float))).all():
    raise ValueError("Test_Score must contain numeric values!")

print("Dataset loaded and validated successfully!")
print("\nDataset Information:")
print(df.info())

# Step 2: Descriptive statistics
print("\nDescriptive Statistics:")
print(df.describe())

# Step 3: Calculate skewness
print("\nSkewness:")
print(df[["Study_Hours", "Test_Score"]].skew())

# Step 4: Scatter plot
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x="Study_Hours",
    y="Test_Score",
    hue="Group",
    s=80
)
plt.title("Study Hours vs Test Scores")
plt.savefig("scatter_plot.png")
plt.show()

# Step 5: Boxplot
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Group", y="Test_Score")
plt.title("Test Score Distribution by Group")
plt.savefig("boxplot.png")
plt.show()

# Step 6: ANOVA test
group_a = df[df["Group"] == "A"]["Test_Score"]
group_b = df[df["Group"] == "B"]["Test_Score"]
group_c = df[df["Group"] == "C"]["Test_Score"]

f_stat, p_value = f_oneway(group_a, group_b, group_c)

print("\nANOVA Results:")
print("F-statistic:", f_stat)
print("P-value:", p_value)

if p_value < 0.05:
    print("Conclusion: Significant difference between group means.")
else:
    print("Conclusion: No significant difference between group means.")

print("\nExploratory Statistics Analysis Completed!")

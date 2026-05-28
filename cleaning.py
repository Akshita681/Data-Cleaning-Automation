import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data.csv")

print("Original Data:")
print(df)

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

# Generate summary report
report = df.describe()

with open("report.txt", "w") as f:
    f.write(str(report))

# Create chart
df["Salary"].plot(kind="bar")
plt.title("Salary Report")
plt.xlabel("Employee")
plt.ylabel("Salary")
plt.show()

print("\nData Cleaning Completed!")
print("Cleaned data saved as cleaned_data.csv")
print("Report saved as report.txt")

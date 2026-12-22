import pandas as pd
import numpy as np

# Load Titanic dataset
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

df = pd.read_csv(url)
df.to_csv("titanic.csv", index=False)

# Display original data
print("\nORIGINAL DATASET")
print(df.head())

# Inspect dataset
print("\nDATASET INFORMATION")
print(df.info())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Fare"] = df["Fare"].fillna(df["Fare"].median())
df["Embarked"] = df["Embarked"].fillna(
    df["Embarked"].mode()[0]
)

# Remove Cabin column
df = df.drop(columns=["Cabin"])

# Correct data types
df["Age"] = df["Age"].astype(float)
df["Survived"] = df["Survived"].astype(int)

print("\nCLEANED DATASET")
print(df.head())

# Filter passengers
print("\nSURVIVED PASSENGERS")
print(df[df["Survived"] == 1].head())

# Sort passengers
print("\nSORTED BY FARE")
print(df.sort_values("Fare", ascending=False).head())

# Group and aggregate
print("\nGENDER-WISE SURVIVAL")
print(df.groupby("Sex")["Survived"].mean())

print("\nCLASS-WISE ANALYSIS")
print(df.groupby("Pclass").agg({
    "Age": "mean",
    "Fare": "mean",
    "Survived": "sum"
}))

# NumPy vectorised operation
fares = df["Fare"].to_numpy()

numpy_result = fares * 2

# Python loop comparison
loop_result = []

for fare in fares:
    loop_result.append(fare * 2)

print("\nNUMPY RESULT")
print(numpy_result[:5])

print("\nPYTHON LOOP RESULT")
print(loop_result[:5])

print("\nBoth results are equal:",
      np.allclose(numpy_result, loop_result))

# Save cleaned dataset
df.to_csv("cleaned_titanic.csv", index=False)

print("\nExperiment 2 completed successfully!")
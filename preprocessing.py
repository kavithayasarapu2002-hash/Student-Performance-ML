import pandas as pd

data = {
    "Hours_Studied": [2, 4, 5, 6, 8],
    "Marks": [40, 50, 60, 70, 90]
}

df = pd.DataFrame(data)

print("Original Dataset:")
print(df)

print("\nDataset Information:")
print(df.info())

print("\nAverage Marks:")
print(df["Marks"].mean())
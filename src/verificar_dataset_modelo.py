import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_modelo.csv"
)

print(df.info())

print("\nValores nulos:")
print(df.isna().sum())

print("\nPercentual de nulos:")
print(
    round(
        df.isna().mean() * 100,
        2
    )
)
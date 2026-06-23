import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_modelo.csv"
)

df["area"] = (
    df["area"]
    .astype(str)
    .str.replace(".", "", regex=False)
)

df["area"] = pd.to_numeric(
    df["area"],
    errors="coerce"
)

print(df["area"].head(20))

print("\nTipo:")
print(df["area"].dtype)

print("\nResumo:")
print(df["area"].describe())
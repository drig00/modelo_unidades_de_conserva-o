import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_mestre.csv"
)

print("\nUCs únicas:")
print(df["codigo_uc"].nunique())

print("\nPeríodo:")
print(df["ano"].min(), "-", df["ano"].max())

print("\nConselho Gestor:")
print(
    df["conselho_gestor"]
    .value_counts()
)

print("\nPlano de Manejo:")
print(
    df["plano_manejo"]
    .value_counts()
)


print("\nConselho Gestor x Plano de Manejo")
print(
    pd.crosstab(
        df["conselho_gestor"],
        df["plano_manejo"],
        margins=True
    )
)


print("\nPercentuais")
print(
    pd.crosstab(
        df["conselho_gestor"],
        df["plano_manejo"],
        normalize="index"
    ).round(4) * 100
)
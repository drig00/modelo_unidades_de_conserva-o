import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_mestre.csv"
)

# Último registro de cada UC
df = (
    df.sort_values(["codigo_uc", "ano", "semestre"])
      .groupby("codigo_uc")
      .tail(1)
)

tabela = pd.crosstab(
    df["esfera_administrativa"],
    df["conselho_gestor"],
    normalize="index"
) * 100

print(tabela.round(2))
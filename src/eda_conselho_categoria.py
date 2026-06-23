import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_mestre.csv"
)

df = (
    df.sort_values(["codigo_uc", "ano", "semestre"])
      .groupby("codigo_uc")
      .tail(1)
)

tabela = pd.crosstab(
    df["categoria_manejo"],
    df["conselho_gestor"],
    normalize="index"
) * 100

print(
    tabela
    .sort_values("Sim", ascending=False)
    .round(2)
)
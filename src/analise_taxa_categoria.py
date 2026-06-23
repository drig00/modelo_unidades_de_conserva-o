import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_modelo.csv"
)

resultado = (
    df.groupby("categoria_manejo")
      .agg(
          total_ucs=("ganhou_conselho", "count"),
          ganharam=("ganhou_conselho", "sum")
      )
)

resultado["taxa_sucesso"] = (
    resultado["ganharam"]
    / resultado["total_ucs"]
    * 100
)

resultado = resultado.sort_values(
    "taxa_sucesso",
    ascending=False
)

print(resultado.round(2))
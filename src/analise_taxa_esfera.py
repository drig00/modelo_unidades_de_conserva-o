import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_modelo.csv"
)

resultado = (
    df.groupby("esfera_administrativa")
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

print(resultado.round(2))
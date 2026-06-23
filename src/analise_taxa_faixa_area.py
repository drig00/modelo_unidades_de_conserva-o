import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_ml.csv"
)

df["faixa_area"] = pd.qcut(
    df["log_area"],
    q=4,
    labels=[
        "Pequena",
        "Média",
        "Grande",
        "Muito Grande"
    ]
)

resultado = (
    df.groupby("faixa_area")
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
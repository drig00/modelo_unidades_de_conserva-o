import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_ml.csv"
)

df["faixa_idade"] = pd.cut(
    df["idade_uc"],
    bins=[0,10,20,30,40,50,100],
    labels=[
        "0-10",
        "11-20",
        "21-30",
        "31-40",
        "41-50",
        "50+"
    ]
)

resultado = (
    df.groupby("faixa_idade")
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
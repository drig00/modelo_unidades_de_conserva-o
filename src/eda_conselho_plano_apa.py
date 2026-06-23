import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_mestre.csv"
)

df = (
    df.sort_values(
        ["codigo_uc", "ano", "semestre"]
    )
    .groupby("codigo_uc")
    .tail(1)
)

for categoria, grupo in df.groupby("categoria_manejo"):

    tabela = pd.crosstab(
        grupo["conselho_gestor"],
        grupo["plano_manejo"],
        normalize="index"
    ) * 100

    print("\n" + "="*80)
    print(categoria)

    print(
        tabela.round(2)
    )
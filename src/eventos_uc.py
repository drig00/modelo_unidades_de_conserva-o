import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_mestre.csv"
)

df = df.sort_values(
    ["codigo_uc", "ano", "semestre"]
)

eventos = []

for codigo_uc, grupo in df.groupby("codigo_uc"):

    grupo = grupo.sort_values(
        ["ano", "semestre"]
    )

    nome_uc = grupo["nome_uc"].iloc[0]

    # Primeiro Conselho Gestor
    conselho_sim = grupo[
        grupo["conselho_gestor"] == "Sim"
    ]

    if len(conselho_sim) > 0:
        primeiro_conselho = conselho_sim.iloc[0]["ano"]
    else:
        primeiro_conselho = pd.NA

    # Primeiro Plano de Manejo
    plano_sim = grupo[
        grupo["plano_manejo"] == "Sim"
    ]

    if len(plano_sim) > 0:
        primeiro_plano = plano_sim.iloc[0]["ano"]
    else:
        primeiro_plano = pd.NA

    eventos.append({
        "codigo_uc": codigo_uc,
        "nome_uc": nome_uc,
        "primeiro_conselho": primeiro_conselho,
        "primeiro_plano": primeiro_plano
    })

eventos_df = pd.DataFrame(eventos)

eventos_df.to_csv(
    "data/processed/eventos_uc.csv",
    index=False
)

print(eventos_df.head())

print("\nShape:")
print(eventos_df.shape)


import pandas as pd

df = pd.read_csv(
    "data/processed/eventos_uc.csv"
)

print(df.head())

print("\nPossuem Conselho:")
print(
    df["primeiro_conselho"]
    .notna()
    .sum()
)

print("\nPossuem Plano:")
print(
    df["primeiro_plano"]
    .notna()
    .sum()
)
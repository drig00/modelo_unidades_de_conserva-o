import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_mestre.csv"
)

df = df.sort_values(
    ["codigo_uc", "ano", "semestre"]
)

resultado = []

for codigo_uc, grupo in df.groupby("codigo_uc"):

    grupo = grupo.sort_values(
        ["ano", "semestre"]
    )

    nome_uc = grupo["nome_uc"].iloc[0]

    ano_ganho_conselho = pd.NA
    ano_ganho_plano = pd.NA

    historico_conselho = grupo[
        ["ano", "conselho_gestor"]
    ].values

    historico_plano = grupo[
        ["ano", "plano_manejo"]
    ].values

    # Conselho
    for i in range(1, len(historico_conselho)):

        anterior = historico_conselho[i - 1][1]
        atual = historico_conselho[i][1]

        if anterior == "Não" and atual == "Sim":

            ano_ganho_conselho = historico_conselho[i][0]
            break

    # Plano
    for i in range(1, len(historico_plano)):

        anterior = historico_plano[i - 1][1]
        atual = historico_plano[i][1]

        if anterior == "Não" and atual == "Sim":

            ano_ganho_plano = historico_plano[i][0]
            break

    resultado.append({
        "codigo_uc": codigo_uc,
        "nome_uc": nome_uc,
        "ano_ganho_conselho": ano_ganho_conselho,
        "ano_ganho_plano": ano_ganho_plano
    })

resultado = pd.DataFrame(resultado)

resultado.to_csv(
    "data/processed/transicoes_temporais.csv",
    index=False
)

print(resultado.head())

print("\nGanharam Conselho:")
print(
    resultado["ano_ganho_conselho"]
    .notna()
    .sum()
)

print("\nGanharam Plano:")
print(
    resultado["ano_ganho_plano"]
    .notna()
    .sum()
)

df = pd.read_csv(
    "data/processed/transicoes_temporais.csv"
)

casos = df.dropna(
    subset=[
        "ano_ganho_conselho",
        "ano_ganho_plano"
    ]
)
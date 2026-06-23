import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_mestre.csv"
)

df = df.sort_values(
    ["codigo_uc", "ano", "semestre"]
)

registros = []

for codigo_uc, grupo in df.groupby("codigo_uc"):

    # ==========================================
    # VARIÁVEL ALVO
    # ==========================================

    historico_conselho = grupo["conselho_gestor"].tolist()

    ganhou_conselho = 0

    if "Não" in historico_conselho and "Sim" in historico_conselho:

        primeira_nao = historico_conselho.index("Não")
        primeira_sim = historico_conselho.index("Sim")

        if primeira_sim > primeira_nao:
            ganhou_conselho = 1

    # ==========================================
    # PRIMEIRA LINHA
    # ==========================================

    primeira_linha = grupo.iloc[0]

    # ==========================================
    # ÁREA
    # ==========================================

    area = grupo["area_biomas"].dropna()

    if len(area) > 0:
        area = area.iloc[0]
    else:
        area = None

    # ==========================================
    # STATUS EM 2018
    # ==========================================

    dados_2018 = grupo[
        grupo["ano"] == 2018
    ]

    if len(dados_2018) > 0:

        conselho_2018 = (
            dados_2018.iloc[0]["conselho_gestor"]
        )

        plano_2018 = (
            dados_2018.iloc[0]["plano_manejo"]
        )

    else:

        conselho_2018 = "Não"

        plano_2018 = "Não"

    conselho_2018 = (
        1 if conselho_2018 == "Sim"
        else 0
    )

    plano_2018 = (
        1 if plano_2018 == "Sim"
        else 0
    )

    # ==========================================
    # REGISTRO
    # ==========================================

    registros.append({

        "codigo_uc": codigo_uc,

        "categoria_manejo":
            primeira_linha["categoria_manejo"],

        "esfera_administrativa":
            primeira_linha["esfera_administrativa"],

        "categoria_iucn":
            primeira_linha["categoria_iucn"],

       "uf":
            str(primeira_linha["uf"]).split(",")[0].strip(),
            
        "ano_criacao":
            primeira_linha["ano_criacao"],

        "area":
            area,

        "conselho_2018":
            conselho_2018,

        "plano_2018":
            plano_2018,

        "ganhou_conselho":
            ganhou_conselho
    })

dataset_modelo = pd.DataFrame(
    registros
)

dataset_modelo.to_csv(
    "data/processed/dataset_modelo.csv",
    index=False
)

print(dataset_modelo.info())

print("\nDistribuição da classe:")
print(
    dataset_modelo["ganhou_conselho"]
    .value_counts()
)

print("\nPrimeiras linhas:")
print(
    dataset_modelo.head()
)
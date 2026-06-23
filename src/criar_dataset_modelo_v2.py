import pandas as pd
import numpy as np

# ==================================================
# LEITURA
# ==================================================

df = pd.read_csv(
    "data/processed/dataset_modelo.csv"
)

# ==================================================
# IDADE DA UC
# ==================================================

df["idade_uc"] = (
    2026 - df["ano_criacao"]
)

# ==================================================
# IDADE EM 2018
# ==================================================

df["idade_em_2018"] = (
    2018 - df["ano_criacao"]
)

df["idade_em_2018"] = (
    df["idade_em_2018"]
    .clip(lower=0)
)

# ==================================================
# TRATAMENTO DA ÁREA
# ==================================================

df["area"] = (
    df["area"]
    .astype(str)
    .str.replace(".", "", regex=False)
)

df["area"] = pd.to_numeric(
    df["area"],
    errors="coerce"
)

df["area"] = df["area"].fillna(
    df["area"].median()
)

# ==================================================
# LOG DA ÁREA
# ==================================================

df["log_area"] = np.log1p(
    df["area"]
)

# ==================================================
# CATEGORIA + ESFERA
# ==================================================

df["categoria_esfera"] = (
    df["categoria_manejo"]
    + "_"
    + df["esfera_administrativa"]
)

# ==================================================
# FAIXA DE IDADE ATUAL
# ==================================================

df["faixa_idade"] = pd.cut(

    df["idade_uc"],

    bins=[
        0,
        10,
        20,
        30,
        40,
        50,
        999
    ],

    labels=[
        "0-10",
        "11-20",
        "21-30",
        "31-40",
        "41-50",
        "50+"
    ]
)

# ==================================================
# FAIXA DE IDADE EM 2018
# ==================================================

df["faixa_idade_2018"] = pd.cut(

    df["idade_em_2018"],

    bins=[
        0,
        10,
        20,
        30,
        40,
        50,
        999
    ],

    labels=[
        "0-10",
        "11-20",
        "21-30",
        "31-40",
        "41-50",
        "50+"
    ]
)

# ==================================================
# FAIXA DE ÁREA
# ==================================================

df["faixa_area"] = pd.qcut(

    df["area"],

    q=4,

    labels=[
        "Pequena",
        "Média",
        "Grande",
        "Muito Grande"
    ]
)

# ==================================================
# NULOS
# ==================================================

df["categoria_iucn"] = (
    df["categoria_iucn"]
    .fillna("Desconhecida")
)

df["ano_criacao"] = (
    df["ano_criacao"]
    .fillna(
        df["ano_criacao"].median()
    )
)

# ==================================================
# SALVAR
# ==================================================

df.to_csv(
    "data/processed/dataset_ml_v2.csv",
    index=False
)

# ==================================================
# VERIFICAÇÃO
# ==================================================

print(df.info())

print("\nDistribuição da classe:")
print(
    df["ganhou_conselho"]
    .value_counts()
)

print("\nPrimeiras linhas:")
print(
    df.head()
)
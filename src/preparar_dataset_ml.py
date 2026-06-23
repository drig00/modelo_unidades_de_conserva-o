import numpy as np
import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_modelo.csv"
)

# ==================================================
# AREA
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

# ==================================================
# IDADE
# ==================================================

df["idade_uc"] = (
    2026 - df["ano_criacao"]
)

# ==================================================
# NULOS
# ==================================================

df["categoria_iucn"] = (
    df["categoria_iucn"]
    .fillna("Desconhecido")
)

df["idade_uc"] = (
    df["idade_uc"]
    .fillna(
        df["idade_uc"].median()
    )
)

df["area"] = (
    df["area"]
    .fillna(
        df["area"].median()
    )
)

# ==================================================
# LOG DA AREA
# ==================================================

df["log_area"] = np.log1p(
    df["area"]
)

# ==================================================
# COLUNAS FINAIS
# ==================================================

colunas_finais = [

    "categoria_manejo",
    "esfera_administrativa",
    "categoria_iucn",
    "uf",

    "idade_uc",
    "area",
    "log_area",

    "ganhou_conselho"
]

df = df[colunas_finais]

# ==================================================
# SALVAR
# ==================================================

df.to_csv(
    "data/processed/dataset_ml.csv",
    index=False
)

print(df.info())

print("\nDistribuição da classe:")
print(
    df["ganhou_conselho"]
    .value_counts()
)

print("\nPrimeiras linhas:")
print(df.head())
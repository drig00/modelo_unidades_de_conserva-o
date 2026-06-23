from pathlib import Path
import pandas as pd


def ler_arquivo(caminho):

    if caminho.suffix.lower() == ".xlsx":
        return pd.read_excel(caminho)

    encodings = [
        "utf-8-sig",
        "utf-8",
        "latin1",
        "cp1252"
    ]

    for encoding in encodings:
        try:
            return pd.read_csv(
                caminho,
                sep=";",
                encoding=encoding
            )

        except Exception:
            pass

    raise ValueError(
        f"Não foi possível ler {caminho.name}"
    )


COLUNAS_ALVO = [
    "Código UC",
    "Nome da UC",
    "NOME DA UC",
    "Conselho Gestor",
    "Plano de Manejo",
    "Esfera Administrativa",
    "Categoria de Manejo",
    "Categoria IUCN",
    "UF",
    "Ano de criação",
    "Ano de Criação",
    "Área (ha)",
    "Área soma biomas",
    "Área Ato Legal de Criação",
]

PASTA_DADOS = Path("data/raw")

for arquivo in sorted(PASTA_DADOS.glob("*")):

    df = ler_arquivo(arquivo)

    print("\n" + "=" * 80)
    print(arquivo.name)

    for coluna in COLUNAS_ALVO:

        if coluna in df.columns:
            print(f"✓ {coluna}")
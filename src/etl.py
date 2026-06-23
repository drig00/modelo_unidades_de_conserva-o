from pathlib import Path
import pandas as pd
import re


def ler_arquivo(caminho):
    """
    Lê arquivos CSV ou XLSX utilizando
    diferentes encodings quando necessário.
    """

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


def extrair_ano_semestre(nome_arquivo):
    """
    Extrai ano e semestre do nome do arquivo.

    Exemplo:
    cnuc_2025_2-semestre.csv
    -> ano=2025, semestre=2
    """

    match = re.search(
        r"cnuc_(\d{4})_(\d)-semestre",
        nome_arquivo
    )

    if match:
        return int(match.group(1)), int(match.group(2))

    return pd.NA, pd.NA


def padronizar_colunas(df):
    """
    Padroniza nomes de colunas que mudaram
    ao longo dos anos.
    """

    mapa_colunas = {

        # Identificação
        "Código UC": "codigo_uc",

        # Nome
        "Nome da UC": "nome_uc",
        "NOME DA UC": "nome_uc",

        # Características
        "Esfera Administrativa": "esfera_administrativa",
        "Categoria de Manejo": "categoria_manejo",
        "Categoria IUCN": "categoria_iucn",
        "UF": "uf",

        # Ano de criação
        "Ano de criação": "ano_criacao",
        "Ano de Criação": "ano_criacao",

        # Governança
        "Conselho Gestor": "conselho_gestor",
        "Plano de Manejo": "plano_manejo",

        # Área
        "Área (ha)": "area_2018",
        "Área soma biomas": "area_biomas",
        "Área Ato Legal de Criação": "area_ato_legal",
    }

    return df.rename(columns=mapa_colunas)


COLUNAS_FINAIS = [
    "codigo_uc",
    "nome_uc",
    "esfera_administrativa",
    "categoria_manejo",
    "categoria_iucn",
    "uf",
    "ano_criacao",
    "conselho_gestor",
    "plano_manejo",
    "area_2018",
    "area_biomas",
    "area_ato_legal",
    "ano",
    "semestre"
]


PASTA_RAW = Path("data/raw")
PASTA_PROCESSED = Path("data/processed")

PASTA_PROCESSED.mkdir(
    parents=True,
    exist_ok=True
)

dfs = []

for arquivo in sorted(PASTA_RAW.glob("*")):

    print(f"Lendo: {arquivo.name}")

    try:

        df = ler_arquivo(arquivo)

        df = padronizar_colunas(df)

        ano, semestre = extrair_ano_semestre(
            arquivo.name
        )

        df["ano"] = ano
        df["semestre"] = semestre

        # Garante que todas as colunas existam
        for coluna in COLUNAS_FINAIS:

            if coluna not in df.columns:
                df[coluna] = pd.NA

        df = df[COLUNAS_FINAIS]

        dfs.append(df)

    except Exception as e:

        print(
            f"Erro ao processar {arquivo.name}: {e}"
        )


dataset_mestre = pd.concat(
    dfs,
    ignore_index=True
)

arquivo_saida = (
    PASTA_PROCESSED /
    "dataset_mestre.csv"
)

dataset_mestre.to_csv(
    arquivo_saida,
    index=False
)

print("\n" + "=" * 60)
print("DATASET MESTRE CRIADO COM SUCESSO")
print("=" * 60)

print("\nShape:")
print(dataset_mestre.shape)

print("\nColunas:")
print(dataset_mestre.columns.tolist())

print("\nInformações:")
print(dataset_mestre.info())

print("\nArquivo salvo em:")
print(arquivo_saida)
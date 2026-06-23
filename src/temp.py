from pathlib import Path
import pandas as pd

arquivo = Path("data/raw/cnuc_2025_2-semestre.csv")

df = pd.read_csv(
    arquivo,
    sep=";",
    encoding="utf-8-sig"
)

a = pd.to_numeric(df["Área soma biomas"], errors="coerce")
b = pd.to_numeric(df["Área Ato Legal de Criação"], errors="coerce")

print("Linhas:", len(df))
print("Iguais:", (a == b).sum())
print("Diferentes:", (a != b).sum())
import pandas as pd
from datetime import datetime

ANO_ATUAL = 2026

df = pd.read_csv(
    "data/processed/dataset_mestre.csv"
)

df = (
    df.sort_values(["codigo_uc", "ano", "semestre"])
      .groupby("codigo_uc")
      .tail(1)
)

df["ano_criacao"] = pd.to_numeric(
    df["ano_criacao"],
    errors="coerce"
)

df["idade_uc"] = (
    ANO_ATUAL -
    df["ano_criacao"]
)

com_conselho = df[
    df["conselho_gestor"] == "Sim"
]["idade_uc"]

sem_conselho = df[
    df["conselho_gestor"] == "Não"
]["idade_uc"]

print("\nIdade média - COM Conselho")
print(com_conselho.mean())

print("\nIdade média - SEM Conselho")
print(sem_conselho.mean())

print("\nIdade mediana - COM Conselho")
print(com_conselho.median())

print("\nIdade mediana - SEM Conselho")
print(sem_conselho.median())
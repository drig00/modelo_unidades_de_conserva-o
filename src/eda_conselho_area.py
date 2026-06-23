import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_mestre.csv"
)

df = (
    df.sort_values(["codigo_uc", "ano", "semestre"])
      .groupby("codigo_uc")
      .tail(1)
)

# Converter área para número
df["area_biomas"] = pd.to_numeric(
    df["area_biomas"],
    errors="coerce"
)

com_conselho = df[
    df["conselho_gestor"] == "Sim"
]["area_biomas"]

sem_conselho = df[
    df["conselho_gestor"] == "Não"
]["area_biomas"]

print("\nÁrea média - COM Conselho")
print(com_conselho.mean())

print("\nÁrea média - SEM Conselho")
print(sem_conselho.mean())

print("\nÁrea mediana - COM Conselho")
print(com_conselho.median())

print("\nÁrea mediana - SEM Conselho")
print(sem_conselho.median())
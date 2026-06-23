import pandas as pd

df = pd.read_csv(
    "data/processed/transicoes_temporais.csv"
)

# Apenas UCs que ganharam os dois
df = df.dropna(
    subset=[
        "ano_ganho_conselho",
        "ano_ganho_plano"
    ]
)

conselho_antes = (
    df["ano_ganho_conselho"]
    < df["ano_ganho_plano"]
).sum()

mesmo_ano = (
    df["ano_ganho_conselho"]
    == df["ano_ganho_plano"]
).sum()

plano_antes = (
    df["ano_ganho_conselho"]
    > df["ano_ganho_plano"]
).sum()

total = len(df)

print(f"UCs com os dois eventos: {total}")

print("\nConselho antes do Plano:")
print(conselho_antes)

print("\nMesmo ano:")
print(mesmo_ano)

print("\nPlano antes do Conselho:")
print(plano_antes)

print("\nPercentuais")

print(
    f"Conselho antes: {conselho_antes/total*100:.2f}%"
)

print(
    f"Mesmo ano: {mesmo_ano/total*100:.2f}%"
)

print(
    f"Plano antes: {plano_antes/total*100:.2f}%"
)
import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_mestre.csv"
)

# Ordena cronologicamente
df = df.sort_values(
    ["codigo_uc", "ano", "semestre"]
)

total_ucs = 0

ganharam_conselho = 0

sempre_sim = 0
sempre_nao = 0
misto = 0

for codigo_uc, grupo in df.groupby("codigo_uc"):

    total_ucs += 1

    historico = grupo["conselho_gestor"].tolist()

    valores = set(historico)

    # Sempre teve plano
    if valores == {"Sim"}:
        sempre_sim += 1

    # Nunca teve plano
    elif valores == {"Não"}:
        sempre_nao += 1

    # Mudou ao longo do tempo
    else:
        misto += 1

    # Detecta transição Não -> Sim
    if "Não" in historico and "Sim" in historico:

        primeira_nao = historico.index("Não")
        primeira_sim = historico.index("Sim")

        if primeira_sim > primeira_nao:
            ganharam_conselho += 1

print("\nRESULTADOS")
print("=" * 50)

print(f"UCs analisadas: {total_ucs}")

print(f"\nGanharam Plano de Manejo: {ganharam_conselho}")

print(f"\nSempre Sim: {sempre_sim}")
print(f"Sempre Não: {sempre_nao}")
print(f"Misto: {misto}")

print("\nPercentuais")

print(
    f"Sempre Sim: {(sempre_sim/total_ucs)*100:.2f}%"
)

print(
    f"Sempre Não: {(sempre_nao/total_ucs)*100:.2f}%"
)

print(
    f"Misto: {(misto/total_ucs)*100:.2f}%"
)

print(
    f"Ganharam Plano: {(ganharam_conselho/total_ucs)*100:.2f}%"
)
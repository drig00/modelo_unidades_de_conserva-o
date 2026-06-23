import pandas as pd

df = pd.read_csv(
    "data/processed/dataset_mestre.csv"
)

# Mantém apenas o registro mais recente de cada UC
df = (
    df.sort_values(
        ["codigo_uc", "ano", "semestre"]
    )
    .groupby("codigo_uc")
    .tail(1)
)

resultado = []

for categoria, grupo in df.groupby("categoria_manejo"):

    total = len(grupo)

    conselho_sim = (
        grupo["conselho_gestor"] == "Sim"
    ).sum()

    plano_sim = (
        grupo["plano_manejo"] == "Sim"
    ).sum()

    resultado.append({
        "categoria": categoria,
        "total_ucs": total,
        "%_conselho": round(
            conselho_sim / total * 100,
            2
        ),
        "%_plano": round(
            plano_sim / total * 100,
            2
        )
    })

resultado = pd.DataFrame(resultado)

resultado = resultado.sort_values(
    "%_conselho",
    ascending=False
)

print(resultado)

resultado.to_csv(
    "data/processed/categoria_conselho_plano.csv",
    index=False
)
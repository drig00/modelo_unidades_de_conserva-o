# dashboard.py

import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
import numpy as np

modelo = joblib.load("models/random_forest.pkl")
# ==================================================
# CONFIGURAÇÃO
# ==================================================

st.set_page_config(page_title="Unidades de Conservação", layout="wide")

# ==================================================
# TÍTULO
# ==================================================

st.title("Análise de Conselhos Gestores em Unidades de Conservação")

st.markdown("""
Este dashboard apresenta análises sobre
Unidades de Conservação brasileiras e um
modelo de Machine Learning para estimar
a probabilidade de existência de conselho gestor.
""")

# ==================================================
# LEITURA DOS DADOS
# ==================================================

df = pd.read_csv("data/processed/dataset_ml_v2.csv")

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.header("Filtros")

uf = st.sidebar.multiselect("UF", sorted(df["uf"].dropna().unique()))

categoria = st.sidebar.multiselect("Categoria", sorted(df["categoria_manejo"].unique()))

esfera = st.sidebar.multiselect("Esfera", sorted(df["esfera_administrativa"].unique()))

# ==================================================
# FILTROS
# ==================================================

df_filtrado = df.copy()

if uf:
    df_filtrado = df_filtrado[df_filtrado["uf"].isin(uf)]

if categoria:
    df_filtrado = df_filtrado[df_filtrado["categoria_manejo"].isin(categoria)]

if esfera:
    df_filtrado = df_filtrado[df_filtrado["esfera_administrativa"].isin(esfera)]

# ==================================================
# ABAS
# ==================================================

aba1, aba2, aba3 = st.tabs(["Visão Geral", "Análise", "Predição"])

# ==================================================
# ABA 1
# ==================================================

with aba1:

    st.subheader("Indicadores Gerais")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total de UCs", len(df_filtrado))

    with col2:
        st.metric("Com Conselho", int(df_filtrado["ganhou_conselho"].sum()))

    with col3:
        st.metric("Sem Conselho", int((df_filtrado["ganhou_conselho"] == 0).sum()))

    with col4:
        st.metric(
            "Taxa de Sucesso", f"{df_filtrado['ganhou_conselho'].mean()*100:.1f}%"
        )

    st.subheader("Taxa por Esfera Administrativa")

    taxa_esfera = (
        df_filtrado.groupby("esfera_administrativa")["ganhou_conselho"]
        .mean()
        .reset_index()
    )

    taxa_esfera["ganhou_conselho"] *= 100

    fig = px.bar(
        taxa_esfera,
        x="esfera_administrativa",
        y="ganhou_conselho",
        labels={"ganhou_conselho": "Taxa (%)"},
    )

    st.plotly_chart(fig, use_container_width=True)

# ==================================================
# ABA 2
# ==================================================

with aba2:

    # ==================================================
    # TAXA POR CATEGORIA
    # ==================================================

    st.subheader("Taxa de Conselho por Categoria de Manejo")

    taxa_categoria = (
        df_filtrado.groupby("categoria_manejo")["ganhou_conselho"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    taxa_categoria["ganhou_conselho"] *= 100

    fig = px.bar(
        taxa_categoria,
        x="ganhou_conselho",
        y="categoria_manejo",
        orientation="h",
        labels={"ganhou_conselho": "Taxa (%)", "categoria_manejo": ""},
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==================================================
    # TAXA POR FAIXA DE IDADE
    # ==================================================

    st.subheader("Taxa de Conselho por Faixa de Idade")

    taxa_idade = (
        df_filtrado.groupby("faixa_idade")["ganhou_conselho"].mean().reset_index()
    )

    taxa_idade["ganhou_conselho"] *= 100

    fig = px.bar(
        taxa_idade,
        x="faixa_idade",
        y="ganhou_conselho",
        labels={"faixa_idade": "Faixa de Idade", "ganhou_conselho": "Taxa (%)"},
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==================================================
    # TAXA POR FAIXA DE ÁREA
    # ==================================================

    st.subheader("Taxa de Conselho por Tamanho da Área")

    taxa_area = (
        df_filtrado.groupby("faixa_area")["ganhou_conselho"].mean().reset_index()
    )

    taxa_area["ganhou_conselho"] *= 100

    fig = px.bar(
        taxa_area,
        x="faixa_area",
        y="ganhou_conselho",
        labels={"faixa_area": "Faixa de Área", "ganhou_conselho": "Taxa (%)"},
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==================================================
    # TOP 10 ESTADOS
    # ==================================================

    st.subheader("Top 10 Estados com Maior Taxa de Conselho")

    ranking_uf = (
        df_filtrado.groupby("uf")["ganhou_conselho"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    ranking_uf["ganhou_conselho"] *= 100

    fig = px.bar(
        ranking_uf,
        x="ganhou_conselho",
        y="uf",
        orientation="h",
        labels={"ganhou_conselho": "Taxa (%)", "uf": "UF"},
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==================================================
    # PIORES ESTADOS
    # ==================================================

    st.subheader("10 Estados com Menor Taxa de Conselho")

    ranking_uf_baixo = (
        df_filtrado.groupby("uf")["ganhou_conselho"]
        .mean()
        .sort_values()
        .head(10)
        .reset_index()
    )

    ranking_uf_baixo["ganhou_conselho"] *= 100

    fig = px.bar(
        ranking_uf_baixo,
        x="ganhou_conselho",
        y="uf",
        orientation="h",
        labels={"ganhou_conselho": "Taxa (%)", "uf": "UF"},
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==================================================
    # DISTRIBUIÇÃO DAS ÁREAS
    # ==================================================

    st.subheader("Distribuição das Áreas")

    fig = px.histogram(df_filtrado, x="log_area", nbins=40)

    st.plotly_chart(fig, use_container_width=True)
# ==================================================
# ABA 3
# ==================================================

iucn_dict = {
    "Category Ia": "Category Ia - Reserva Natural Estrita",
    "Category II": "Category II - Parque Nacional",
    "Category III": "Category III - Monumento Natural",
    "Category IV": "Category IV - Manejo de Habitat/Espécies",
    "Category V": "Category V - Paisagem Protegida",
    "Category VI": "Category VI - Uso Sustentável",
    "Desconhecida": "Desconhecida",
}

with aba3:

    st.subheader("Predição de Conselho Gestor")

    categoria = st.selectbox(
        "Categoria de Manejo", sorted(df["categoria_manejo"].unique())
    )

    esfera = st.selectbox(
        "Esfera Administrativa", sorted(df["esfera_administrativa"].unique())
    )

    opcoes_iucn = sorted(df["categoria_iucn"].dropna().unique())

    categoria_iucn_exibicao = st.selectbox(
        "Categoria Internacional de Proteção (IUCN)",
        opcoes_iucn,
        format_func=lambda x: iucn_dict.get(x, x),
    )
    categoria_iucn = categoria_iucn_exibicao
    st.caption("""
        Classificação internacional da IUCN que indica
        o grau de proteção ambiental da unidade.
        """)

    uf_pred = st.selectbox("UF", sorted(df["uf"].unique()))

    idade = st.number_input("Idade da UC", min_value=0, max_value=200, value=20)

    area = st.number_input("Área", min_value=1.0, value=10000.0)

    idade_2018 = max(idade - 8, 0)

    log_area = np.log1p(area)

    faixa_idade = pd.cut(
        [idade],
        bins=[0, 10, 20, 30, 40, 50, 999],
        labels=["0-10", "11-20", "21-30", "31-40", "41-50", "50+"],
    )[0]

    faixa_idade_2018 = pd.cut(
        [idade_2018],
        bins=[0, 10, 20, 30, 40, 50, 999],
        labels=["0-10", "11-20", "21-30", "31-40", "41-50", "50+"],
    )[0]

    faixa_area = pd.qcut(
        df["area"], q=4, labels=["Pequena", "Média", "Grande", "Muito Grande"]
    )

    limites = df["area"].quantile([0.25, 0.50, 0.75]).values

    if area <= limites[0]:
        faixa_area = "Pequena"
    elif area <= limites[1]:
        faixa_area = "Média"
    elif area <= limites[2]:
        faixa_area = "Grande"
    else:
        faixa_area = "Muito Grande"

    if st.button("Calcular Probabilidade"):
        entrada = pd.DataFrame(
            [
                {
                    "categoria_manejo": categoria,
                    "esfera_administrativa": esfera,
                    "categoria_iucn": categoria_iucn,
                    "uf": uf_pred,
                    "idade_uc": idade,
                    "idade_em_2018": idade_2018,
                    "area": area,
                    "log_area": log_area,
                    "categoria_esfera": categoria + "_" + esfera,
                    "faixa_idade": faixa_idade,
                    "faixa_idade_2018": faixa_idade_2018,
                    "faixa_area": faixa_area,
                }
            ]
        )

        prob = modelo.predict_proba(
            entrada
        )[0][1]

        st.metric(
            "Probabilidade de possuir conselho gestor",
            f"{prob*100:.1f}%"
        )

        if prob >= 0.70:

            st.success(
                "Alta probabilidade de possuir conselho gestor."
            )

        elif prob >= 0.40:

            st.warning(
                "Probabilidade intermediária de possuir conselho gestor."
            )

        else:

            st.error(
                "Baixa probabilidade de possuir conselho gestor."
            )

    st.divider()

    with st.expander("O que é a classificação IUCN?"):

        st.markdown("""
    ### Classificação Internacional IUCN

    A IUCN (União Internacional para Conservação da Natureza)
    é uma organização internacional que classifica áreas
    protegidas conforme seu nível de proteção ambiental.

    **Category Ia**
    → Reserva Natural Estrita

    **Category II**
    → Parque Nacional

    **Category III**
    → Monumento Natural

    **Category IV**
    → Manejo de Habitat e Espécies

    **Category V**
    → Paisagem Protegida

    **Category VI**
    → Uso Sustentável dos Recursos Naturais

    Essa classificação é utilizada internacionalmente para
    indicar o grau de proteção ambiental e as atividades
    permitidas em cada Unidade de Conservação.
        """)


combinadas = df[df["uf"].str.contains(",", na=False)]

print("Quantidade:", len(combinadas))

print(combinadas["uf"].value_counts())

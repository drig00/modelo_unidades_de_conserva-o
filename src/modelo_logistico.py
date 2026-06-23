import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.ensemble import GradientBoostingClassifier


# ==================================================
# LEITURA
# ==================================================

df = pd.read_csv(
    "data/processed/dataset_ml.csv"
)

# ==================================================
# X E y
# ==================================================

X = df.drop(
    columns=["ganhou_conselho"]
)

y = df["ganhou_conselho"]

# ==================================================
# COLUNAS
# ==================================================

colunas_categoricas = [
    "categoria_manejo",
    "esfera_administrativa",
    "categoria_iucn",
    "uf"
]

colunas_numericas = [
    "idade_uc",
    "area",
    "log_area"
]

# ==================================================
# PREPROCESSAMENTO
# ==================================================

preprocessador = ColumnTransformer(

    transformers=[

        (
            "cat",
            OneHotEncoder(
                handle_unknown="ignore"
            ),
            colunas_categoricas
        ),

        (
            "num",
            SimpleImputer(strategy="median"),
            colunas_numericas
        )
    ]
)

# ==================================================
# PIPELINE
# ==================================================

pipeline = Pipeline(

    steps=[

        ("preprocessamento", preprocessador),
    
        (
            "modelo",
            GradientBoostingClassifier(
                n_estimators=300,
                learning_rate=0.05,
                max_depth=3,
                random_state=42
            )
        )
    ]
)

# ==================================================
# TRAIN TEST SPLIT
# ==================================================

X_train, X_test, y_train, y_test = train_test_split(

    X,
    y,

    test_size=0.20,

    random_state=42,

    stratify=y
)

# ==================================================
# TREINAMENTO
# ==================================================

pipeline.fit(
    X_train,
    y_train
)


modelo = pipeline.named_steps["modelo"]

X_transformado = pipeline.named_steps[
    "preprocessamento"
]

nomes_colunas = X_transformado.get_feature_names_out()

importancias = pd.Series(
    modelo.feature_importances_,
    index=nomes_colunas
)

print(
    importancias
    .sort_values(ascending=False)
    .head(20)
)
# ==================================================
# PREVISÕES
# ==================================================

y_pred = pipeline.predict(
    X_test
)

# ==================================================
# RESULTADOS
# ==================================================

importances = pipeline.named_steps["modelo"].feature_importances_

feature_names = (
    pipeline.named_steps["preprocessamento"]
    .get_feature_names_out()
)

importancia = pd.Series(
    importances,
    index=feature_names
)

print(
    importancia
    .sort_values(ascending=False)
    .head(20)
)


print("\nCLASSIFICATION REPORT")
print("=" * 60)

print(
    classification_report(
        y_test,
        y_pred
    )
)
print(np.unique(y_pred, return_counts=True))
print(
    df.groupby("categoria_manejo")["ganhou_conselho"]
      .mean()
      .sort_values(ascending=False)
)
print("\nMATRIZ DE CONFUSÃO")
print(confusion_matrix(y_test, y_pred))
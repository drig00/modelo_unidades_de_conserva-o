import pandas as pd
import numpy as np

from sklearn.model_selection import (
    train_test_split,
    cross_val_score
)

from sklearn.compose import ColumnTransformer

from sklearn.preprocessing import OneHotEncoder

from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    classification_report,
    confusion_matrix
)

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
            SimpleImputer(
                strategy="median"
            ),
            colunas_numericas
        )
    ]
)

# ==================================================
# PIPELINE
# ==================================================

pipeline = Pipeline(

    steps=[

        (
            "preprocessamento",
            preprocessador
        ),

        (
            "modelo",
            RandomForestClassifier(

                n_estimators=300,

                max_depth=10,

                class_weight="balanced",

                random_state=42,

                n_jobs=-1
            )
        )
    ]
)

# ==================================================
# TRAIN / TEST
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

# ==================================================
# PREVISÕES
# ==================================================

y_pred = pipeline.predict(
    X_test
)

# ==================================================
# RESULTADOS
# ==================================================

print("\nCLASSIFICATION REPORT")
print("=" * 60)

print(
    classification_report(
        y_test,
        y_pred
    )
)

print("\nMATRIZ DE CONFUSÃO")

print(
    confusion_matrix(
        y_test,
        y_pred
    )
)

print("\nDISTRIBUIÇÃO DAS PREVISÕES")

print(
    np.unique(
        y_pred,
        return_counts=True
    )
)

# ==================================================
# CROSS VALIDATION - F1
# ==================================================

print("\nCROSS VALIDATION - F1")
print("=" * 60)

scores_f1 = cross_val_score(

    pipeline,

    X,
    y,

    cv=5,

    scoring="f1",

    n_jobs=-1
)

print("F1 por Fold:")
print(scores_f1)

print("\nF1 Médio:")
print(scores_f1.mean())

# ==================================================
# CROSS VALIDATION - RECALL
# ==================================================

print("\nCROSS VALIDATION - RECALL")
print("=" * 60)

scores_recall = cross_val_score(

    pipeline,

    X,
    y,

    cv=5,

    scoring="recall",

    n_jobs=-1
)

print("Recall por Fold:")
print(scores_recall)

print("\nRecall Médio:")
print(scores_recall.mean())

# ==================================================
# IMPORTÂNCIA DAS VARIÁVEIS
# ==================================================

modelo = pipeline.named_steps["modelo"]

nomes_features = (
    pipeline
    .named_steps["preprocessamento"]
    .get_feature_names_out()
)

importancias = pd.Series(

    modelo.feature_importances_,

    index=nomes_features

).sort_values(ascending=False)

print("\nTOP 20 VARIÁVEIS MAIS IMPORTANTES")
print("=" * 60)

print(
    importancias.head(20)
)
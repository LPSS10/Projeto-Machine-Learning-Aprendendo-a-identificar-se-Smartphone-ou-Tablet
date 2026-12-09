import pandas as pd
import streamlit as st
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

st.set_page_config(
    page_title="Classificador: Smartphone vs. Tablet",
    page_icon="📱",
    layout="centered",
)

st.title("📱 Classificador de Dispositivos com Machine Learning")
st.markdown(
    "Este aplicativo treina um modelo de **Árvore de Decisão** para identificar "
    "se um dispositivo é um **Smartphone** ou um **Tablet** com base em suas características."
)


@st.cache_data
def carregar_dados(caminho: str) -> pd.DataFrame:
    return pd.read_excel(caminho)


@st.cache_resource
def treinar_modelo(
    X_train: pd.DataFrame, y_train: pd.Series
) -> DecisionTreeClassifier:
    modelo = DecisionTreeClassifier(random_state=42)
    modelo.fit(X_train, y_train)
    return modelo


# 1. Carregamento dos dados
try:
    df = carregar_dados("dataset_tablet_smartphone.xlsx")
except Exception as erro:
    st.error(f"Não foi possível carregar `dataset_tablet_smartphone.xlsx`: {erro}")
    st.stop()

st.subheader("📊 Base de Dados Utilizada")
st.dataframe(df, width="stretch")

# 2. Separação entre atributos (X) e alvo (y)
features = ["Possui_Sistema_Android", "Roda_Fortnite_Mobile", "Cabe_no_bolso"]
X = df[features]
y = df["Portatil"]

contagem_classes = y.value_counts()
pode_estratificar = len(contagem_classes) > 1 and contagem_classes.min() >= 2

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y if pode_estratificar else None,
)

# 3. Treinamento do modelo
modelo = treinar_modelo(X_train, y_train)

# 4. Avaliação do modelo
y_pred = modelo.predict(X_test)
acuracia = accuracy_score(y_test, y_pred)

st.subheader("📈 Métricas de Eficiência do Algoritmo")
col_metrica, col_matriz = st.columns(2)

with col_metrica:
    st.metric(label="Acurácia no Conjunto de Teste", value=f"{acuracia:.0%}")
    st.caption(
        f"Amostras de treino: {len(X_train)} | Amostras de teste: {len(X_test)}"
    )

with col_matriz:
    st.write("**Matriz de Confusão:**")
    classes = sorted(y.unique())
    matriz = confusion_matrix(y_test, y_pred, labels=classes)
    df_matriz = pd.DataFrame(
        matriz,
        index=[f"Real: {c}" for c in classes],
        columns=[f"Previsto: {c}" for c in classes],
    )
    st.dataframe(df_matriz, width="stretch")

with st.expander("Ver Relatório de Classificação Completo"):
    relatorio = classification_report(
        y_test, y_pred, output_dict=True, zero_division=0
    )
    st.dataframe(pd.DataFrame(relatorio).transpose(), width="stretch")

# 5. Interface interativa para novas previsões
st.divider()
st.subheader("🔍 Testar Nova Previsão")
st.write(
    "Selecione as características do aparelho para que o modelo faça a classificação:"
)

col1, col2, col3 = st.columns(3)

with col1:
    android = st.selectbox(
        "Possui Sistema Android?",
        options=[1, 0],
        format_func=lambda x: "Sim (1)" if x == 1 else "Não (0)",
    )

with col2:
    fortnite = st.selectbox(
        "Roda Fortnite Mobile?",
        options=[1, 0],
        format_func=lambda x: "Sim (1)" if x == 1 else "Não (0)",
    )

with col3:
    bolso = st.selectbox(
        "Cabe no bolso?",
        options=[1, 0],
        format_func=lambda x: "Sim (1)" if x == 1 else "Não (0)",
    )

if st.button("Classificar Dispositivo", type="primary", width="stretch"):
    entrada = pd.DataFrame(
        [[android, fortnite, bolso]],
        columns=features,
    )
    previsao = modelo.predict(entrada)[0]
    probabilidades = modelo.predict_proba(entrada)[0]
    confianca = float(max(probabilidades))

    icone = "📱" if str(previsao).lower() == "smartphone" else "📟"
    st.success(
        f"{icone} **Resultado da Previsão:** {previsao} "
        f"(Confiança: {confianca:.0%})"
    )

    df_probs = pd.DataFrame(
        {
            "Classe": modelo.classes_,
            "Probabilidade": [f"{p:.1%}" for p in probabilidades],
        }
    )
    st.dataframe(df_probs, hide_index=True, width="stretch")
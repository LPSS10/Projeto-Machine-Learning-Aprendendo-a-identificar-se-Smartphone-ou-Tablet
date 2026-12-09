# 📱 Classificador de Dispositivos: Smartphone vs. Tablet

[![Demo ao Vivo](https://img.shields.io/badge/Demo%20ao%20Vivo-Acessar%20App%20Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://nsiwyrvfrpxs4nim7fjfpx.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.5%2B-F7931E?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.38%2B-FF4B4B?logo=streamlit&logoColor=white)
![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-brightgreen)

Projeto de **Machine Learning Supervisionado** desenvolvido para classificar dispositivos eletrônicos portáteis (**Smartphone** ou **Tablet**) a partir de atributos binários de hardware, compatibilidade e portabilidade, disponibilizado em uma aplicação web interativa construída com **Streamlit**.

> 📖 **Quer rodar o projeto na sua máquina?** Consulte o guia completo passo a passo em **[EXECUCAO.md](./EXECUCAO.md)**.

---

## 🖼️ Demonstração

| Base de Dados e Métricas | Relatório de Classificação |
| :---: | :---: |
| ![Base de Dados e Métricas](assets/print-1.png) | ![Relatório de Classificação](assets/print-2.png) |

| Previsão: Smartphone | Previsão: Tablet |
| :---: | :---: |
| ![Previsão Smartphone](assets/print-3.png) | ![Previsão Tablet](assets/print-4.png) |

---

## 🎯 Problema e Objetivo

A distinção entre smartphones de tela grande e tablets compactos depende da combinação entre fator de forma, sistema operacional e capacidade de processamento para aplicações exigentes. Este projeto implementa um fluxo ponta a ponta de ciência de dados para:

1. **Ingestão e Estruturação:** Leitura de dados tabulares estruturados em planilha Excel (`dataset_tablet_smartphone.xlsx`).
2. **Modelagem Preditiva:** Treinamento de um classificador baseado em **Árvore de Decisão (`DecisionTreeClassifier`)** com divisão estratificada entre treino e teste.
3. **Avaliação de Desempenho:** Cálculo automatizado de Acurácia, Matriz de Confusão e Relatório de Classificação (*Precision*, *Recall* e *F1-Score*).
4. **Inferência Interativa:** Interface web para simulação de novos cenários de entrada e visualização da probabilidade/confiança da predição em tempo real.

---

## 🏗️ Arquitetura do Fluxo de Dados

```text
[dataset_tablet_smartphone.xlsx]
               │
               ▼
   Carregamento & Cache (Pandas)
               │
               ▼
  Split Estratificado (70% Treino / 30% Teste)
               │
               ▼
  Treinamento: DecisionTreeClassifier (Scikit-Learn)
               │
        ┌──────┴──────┐
        ▼             ▼
Métricas de Teste   Inferência Interativa (Streamlit UI)
```

---

## 📊 Dicionário de Dados

A base `dataset_tablet_smartphone.xlsx` possui **15 amostras** e **4 colunas** (3 *features* preditoras e 1 variável *target*):

| Atributo | Papel | Tipo | Descrição | Valores Permitidos |
| :--- | :--- | :--- | :--- | :--- |
| `Possui_Sistema_Android` | Feature (`X`) | Binário (`int`) | Indica se o dispositivo executa o sistema operacional Android | `0` (Não) \| `1` (Sim) |
| `Roda_Fortnite_Mobile` | Feature (`X`) | Binário (`int`) | Indica suporte e capacidade para rodar Fortnite Mobile | `0` (Não) \| `1` (Sim) |
| `Cabe_no_bolso` | Feature (`X`) | Binário (`int`) | Indica se as dimensões físicas permitem transporte no bolso | `0` (Não) \| `1` (Sim) |
| `Portatil` | Target (`y`) | Categórico (`str`) | Categoria final do aparelho | `Smartphone` (7) \| `Tablet` (8) |

---

## 📈 Métricas e Avaliação do Modelo

Durante a execução, o pipeline avalia a capacidade de generalização do modelo no conjunto de teste (`test_size=0.3`, `random_state=42`, `stratify=y`) exibindo:

- **Acurácia Global:** Proporção de acertos sobre o total de amostras de teste.
- **Matriz de Confusão:** Cruzamento entre classes reais e classes previstas (`Smartphone` vs. `Tablet`).
- **Relatório de Classificação:** Detalhamento de *Precision*, *Recall* e *F1-Score* por classe.
- **Confiança da Previsão:** Probabilidade estimada pelo nó folha da árvore (`predict_proba`) para cada simulação feita pelo usuário.

---

## 🗂️ Estrutura do Repositório

```text
Projeto-Machine-Learning-Aprendendo-a-identificar-se-Smartphone-ou-Tablet/
├── assets/                             # Capturas de tela da aplicação
├── app.py                              # Aplicação principal (pipeline ML + interface Streamlit)
├── dataset_tablet_smartphone.xlsx      # Base de dados de treinamento e validação
├── requirements.txt                    # Dependências para deploy no Streamlit Cloud
├── pyproject.toml                      # Metadados e dependências do projeto
├── .gitignore                          # Arquivos e pastas ignorados pelo Git (.venv, caches)
├── EXECUCAO.md                         # Manual detalhado de instalação, execução e troubleshooting
└── README.md                           # Documentação geral do projeto
```

---

## 🛠️ Stack Tecnológica

- **Linguagem:** Python 3.12+
- **Análise e Manipulação de Dados:** Pandas, OpenPyXL
- **Machine Learning:** Scikit-Learn
- **Interface Web:** Streamlit
- **Gerenciamento de Ambiente:** `uv` / Poetry / `venv`

---

## 🚀 Roadmap de Evolução

- [ ] Ampliar o volume de amostras e incorporar variáveis numéricas contínuas (tamanho de tela em polegadas, peso em gramas e capacidade da bateria em mAh).
- [ ] Implementar comparação entre múltiplos algoritmos (Random Forest, Regressão Logística e KNN) com validação cruzada (*k-fold*).
- [ ] Adicionar visualização gráfica da árvore de decisão treinada (`plot_tree`) diretamente na interface.
- [ ] Criar suíte de testes unitários com `pytest` para validar o carregamento do dataset e o contrato de saída das predições.

---

## 👤 Autor

**Luís Paulo da Silva de Siqueira**  
GitHub: [@LPSS10](https://github.com/LPSS10)
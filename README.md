# Classificador de Dispositivos: Smartphone vs. Tablet

Projeto de Machine Learning supervisionado desenvolvido para classificar dispositivos eletrônicos portáteis (**Smartphone** ou **Tablet**) a partir de características de hardware, uso e portabilidade, disponibilizado por meio de uma interface web interativa com **Streamlit**.

---

## Objetivo do Projeto

Demonstrar o fluxo completo de um problema de classificação binária:
1. Carregamento e exploração de dados tabulares (`dataset_tablet_smartphone.xlsx`).
2. Treinamento e avaliação de um modelo de classificação com métricas de desempenho.
3. Disponibilização do modelo em uma aplicação web simples para predições em tempo real.

---

## Estrutura do Dataset

A base de dados (`dataset_tablet_smartphone.xlsx`) contém **15 registros** e **4 atributos**:

| Coluna | Tipo | Descrição | Valores |
| :--- | :--- | :--- | :--- |
| `Possui_Sistema_Android` | Binária (int) | Indica se o aparelho utiliza sistema operacional Android | `0` (Não) / `1` (Sim) |
| `Roda_Fortnite_Mobile` | Binária (int) | Indica compatibilidade/desempenho para rodar Fortnite Mobile | `0` (Não) / `1` (Sim) |
| `Cabe_no_bolso` | Binária (int) | Indica se o fator de forma permite transporte no bolso | `0` (Não) / `1` (Sim) |
| `Portatil` *(Target)* | Categórica | Classe do dispositivo | `Smartphone` (7) / `Tablet` (8) |

---

## Tecnologias Utilizadas

* **Linguagem:** Python 3.12+
* **Manipulação de Dados:** Pandas, OpenPyXL
* **Machine Learning:** Scikit-Learn
* **Visualização & Interface Web:** Streamlit, Matplotlib
* **Gerenciamento de Dependências:** Poetry

---

## Estrutura de Pastas

```text
├── app.py                              # Aplicação web interativa (Streamlit)
├── dataset_tablet_smartphone.xlsx      # Base de dados utilizada no treinamento
├── pyproject.toml                      # Configuração do projeto e dependências (Poetry)
└── README.md                           # Documentação do projeto
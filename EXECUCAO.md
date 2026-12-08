# ⚙️ Guia de Execução e Operação (`EXECUCAO.md`)

Este documento descreve todas as etapas necessárias para configurar o ambiente, instalar as dependências, executar a aplicação web e validar o funcionamento do classificador **Smartphone vs. Tablet** localmente.

---

## 📋 1. Pré-requisitos

Antes de iniciar, certifique-se de ter instalado em seu sistema operacional:

* **Python 3.12 ou superior**
* **Git** (para clonar o repositório)
* Um gerenciador de pacotes/ambientes Python: **`uv`** (recomendado), **Poetry** ou **`pip` + `venv`**.

---

## 📥 2. Clonagem do Repositório

Abra o terminal (PowerShell no Windows, Terminal no Linux/macOS) e execute:

```bash
git clone https://github.com/LPSS10/Projeto-Machine-Learning-Aprendendo-a-identificar-se-Smartphone-ou-Tablet.git
cd Projeto-Machine-Learning-Aprendendo-a-identificar-se-Smartphone-ou-Tablet
```

---

## 🛠️ 3. Configuração do Ambiente e Instalação

Escolha **uma** das três opções abaixo conforme a ferramenta disponível na sua máquina:

### Opção A: Usando `uv` (Mais rápido — Recomendado)

```powershell
# 1. Cria o ambiente virtual isolado
uv venv

# 2. Instala as dependências diretamente no ambiente virtual
uv pip install --python .venv\Scripts\python.exe pandas openpyxl scikit-learn streamlit
```

*(No Linux/macOS, substitua `.venv\Scripts\python.exe` por `.venv/bin/python`.)*

### Opção B: Usando `pip` e `venv` padrão do Python

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install pandas openpyxl scikit-learn streamlit
```

**Linux / macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas openpyxl scikit-learn streamlit
```

### Opção C: Usando Poetry

```bash
poetry install
```

---

## ▶️ 4. Executando a Aplicação

Com as dependências instaladas, inicie o servidor local do Streamlit:

**Via executável direto do `.venv` (Windows):**
```powershell
.venv\Scripts\streamlit.exe run app.py
```

**Via ambiente ativado ou `uv` / Poetry:**
```bash
# Com venv ativado:
streamlit run app.py

# Ou com uv:
uv run streamlit run app.py

# Ou com Poetry:
poetry run streamlit run app.py
```

### Acesso no Navegador
* Na **primeira execução**, o Streamlit pode solicitar um e-mail no terminal; basta pressionar **`Enter`** para pular.
* A aplicação abrirá automaticamente no navegador no endereço padrão:  
  👉 **`http://localhost:8501`**
* Para encerrar o servidor, volte ao terminal e pressione **`Ctrl + C`**.

---

## 🧪 5. Roteiro de Validação Funcional

Após abrir a interface no navegador, verifique se todas as etapas abaixo funcionam conforme esperado:

1. **Carregamento da Base:** A tabela *"Base de Dados Utilizada"* exibe os 15 registros e 4 colunas do arquivo `dataset_tablet_smartphone.xlsx`.
2. **Métricas do Modelo:** O painel exibe a **Acurácia no Conjunto de Teste**, a **Matriz de Confusão** e o expander **Relatório de Classificação Completo**.
3. **Teste de Inferência:** Na seção *"Testar Nova Previsão"*, teste os cenários abaixo:

| Android (`Possui_Sistema_Android`) | Fortnite (`Roda_Fortnite_Mobile`) | Bolso (`Cabe_no_bolso`) | Resultado Esperado |
| :--- | :--- | :--- | :--- |
| `Sim (1)` | `Sim (1)` | `Sim (1)` | **Smartphone** |
| `Sim (1)` | `Sim (1)` | `Não (0)` | **Tablet** |
| `Não (0)` | `Não (0)` | `Sim (1)` | **Smartphone** |

---

## 🔧 6. Solução de Problemas Comuns (Troubleshooting)

### Erro: `A execução de scripts foi desabilitada neste sistema` (PowerShell)
Ao tentar rodar `.venv\Scripts\Activate.ps1`, o Windows pode bloquear o script por política de segurança.
* **Solução 1 (sem alterar políticas):** Execute o Streamlit diretamente pelo caminho do executável:
  ```powershell
  .venv\Scripts\streamlit.exe run app.py
  ```
* **Solução 2 (liberar scripts locais para o usuário atual):**
  ```powershell
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  ```

### Erro: `FileNotFoundError: [Errno 2] No such file or directory: 'dataset_tablet_smartphone.xlsx'`
O comando `streamlit run app.py` foi executado fora da pasta raiz do projeto.
* **Solução:** Navegue até a pasta que contém o `app.py` e o `.xlsx` antes de iniciar:
  ```powershell
  cd "Projeto-Machine-Learning-Aprendendo-a-identificar-se-Smartphone-ou-Tablet"
  ```

### Erro: `Missing optional dependency 'openpyxl'`
* **Solução:** Instale explicitamente o pacote de leitura de planilhas Excel no ambiente virtual:
  ```powershell
  uv pip install --python .venv\Scripts\python.exe openpyxl
  ```
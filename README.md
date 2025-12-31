# Gerenciador de Finanças Pessoais (CLI)

Sistema de controle financeiro via terminal desenvolvido em Python. O projeto utiliza um banco de dados relacional (SQLite) para garantir a persistência segura das informações, implementando todas as operações fundamentais de sistemas (CRUD).

## 🚀 Funcionalidades

- **Novo Gasto (Create):** Registro de despesas com input de descrição e valor, incluindo validação de dados numéricos.
- **Ver Extrato (Read):** Listagem de todos os gastos registrados, formatados em tabela com alinhamento visual e formatação de moeda (R$).
- **Atualizar Gasto (Update):** Permite corrigir a descrição ou o valor de um lançamento existente através do ID.
- **Remover Gasto (Delete):** Exclusão segura de registros do banco de dados utilizando o ID único do lançamento.

## 🛠️ Tecnologias Utilizadas

- **Python 3.12:** Lógica de programação e interface de linha de comando.
- **SQLite3:** Banco de dados SQL serverless para persistência local dos dados.
- **Git & GitHub:** Versionamento de código e portfólio.
- **VS Code / Pop!\_OS:** Ambiente de desenvolvimento.

## ⚙️ Como Executar o Projeto

1.  **Clone o repositório:**

    ```bash
    git clone git@github.com:andrebonfim/financas-cli-python.git
    ```

2.  **Entre na pasta e configure o ambiente virtual:**

    ```bash
    cd financas-cli-python
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Inicialize o Banco de Dados:**
    Este comando cria o arquivo `financas.db` e a estrutura das tabelas.

    ```bash
    python3 setup_banco.py
    ```

4.  **Execute o Sistema:**
    ```bash
    python3 main.py
    ```

## 📂 Estrutura de Arquivos

- `main.py`: Arquivo principal com a lógica do Menu e operações CRUD.
- `setup_banco.py`: Script responsável por criar a tabela no banco de dados.
- `financas.db`: Arquivo do banco de dados SQLite (gerado automaticamente, ignorado pelo Git).

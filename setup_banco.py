import sqlite3

# 1. CONNECTION
conexao = sqlite3.connect("financas.db")

# 2. CURSOR
cursor = conexao.cursor()

# 3. SQL
cursor.execute("""
    CREATE TABLE IF NOT EXISTS gastos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        descricao TEXT NOT NULL,
        valor REAL NOT NULL,
        data DATE DEFAULT CURRENT_DATE
    )
""")

# 4. COMMIT
conexao.commit()

# 5. CLOSE CONNECTION
conexao.close()

print("Banco de dados e tabela 'gastos' configurados com sucesso!")
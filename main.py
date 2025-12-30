import sqlite3

def nova_transacao():
  print("\n--- NOVO GASTO ---")

  # 1. INPUT
  descricao = input("O que você comprou? ")

  try:
      valor = float(input("Quanto custou? (Ex: 25.50): "))
  except ValueError:
      print("Erro: O valor precisa ser um número (use ponto em vez de vírgula).")
      return

  # 2. CONNECTION
  conexao = sqlite3.connect("financas.db")
  cursor = conexao.cursor()

  # 3. SQL
  cursor.execute("INSERT INTO gastos (descricao, valor) VALUES (?, ?)", (descricao, valor))

  # 4. SAVE AND CLOSE
  conexao.commit()
  conexao.close()

  print(f"Sucesso! Gasto '{descricao}' de R$ {valor:.2f} registrado")

# MAIN PROGRAM
if __name__ == "__main__":
  while True:
      nova_transacao()

      continuar = input("Lançar outro gasto? (s/n): ").lower()
      if continuar != 's':
         print("Saindo... Até mais!")
         break
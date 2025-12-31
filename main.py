from os import curdir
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

def ver_extrato():
   print("\n--- EXTRATO DE GASTOS ---")
   conexao = sqlite3.connect("financas.db")
   cursor = conexao.cursor()

   # SELECT
   cursor.execute("SELECT * FROM gastos")
   gastos = cursor.fetchall()

   for gasto in gastos:
      print(f"ID: {gasto[0]} | Data: {gasto[3]} | {gasto[1]:<15} | R$ {gasto[2]:.2f}")

   conexao.close()
   input("\nPressione Enter para voltar...")

def remover_gasto():
      print("\n--- REMOVER GASTO ---")

      ver_extrato()

      try:
          id_gasto = int(input("\nDigite o ID do gasto que deseja apagar: "))
      except ValueError:
          print("Erro: O ID precisa ser um número inteiro.")
          return
      conexao = sqlite3.connect("financas.db")
      cursor = conexao.cursor()

      # DELETE
      cursor.execute("DELETE FROM gastos WHERE id = ?", (id_gasto,))
      
      if cursor.rowcount > 0:
          conexao.commit()
          print(f"Sucesso! O gasto de ID {id_gasto} foi deletado.")
      else:
          print(f"Aviso: Não encontrei nenhum gasto com o ID {id_gasto}.")

      conexao.close()        

def atualizar_gasto():
    print("\n--- ATUALIZAR GASTO")
    ver_extrato()

    try:
        id_gasto = int(input("\nDigite o ID do gasto que quer editar: "))
    except ValueError:
        print("Erro: ID inválido.")
        return
    
    nova_descricao = input("Digite a nova descrição: ")
    try: 
        novo_valor = float(input("Digite o novo valor (Ex: 50.00): "))
    except ValueError:
        print("Erro: Valor inválido.")
        return
    
    conexao = sqlite3.connect("financas.db")
    cursor = conexao.cursor()

    cursor.execute("""
        UPDATE gastos
        SET descricao = ?, valor = ?
        WHERE id = ?
    """, (nova_descricao, novo_valor, id_gasto))

    if cursor.rowcount > 0:
        conexao.commit()
        print(f"Sucesso! Gasto atualizado para '{nova_descricao}' - R$ {novo_valor:.2f}.")
    else:
        print(f"Erro: ID {id_gasto} não encontrado.")

    conexao.close()

# MAIN PROGRAM
if __name__ == "__main__":
  while True:
      print("\n--- MENU PRINCIPAL ---")
      print("1. Novo Gasto")
      print("2. Ver Extrato")
      print("3. Remover Gasto")
      print("4. Atualizar Gasto")
      print("5. Sair")

      opcao = input("Escolha uma opção (1-4): ")

      if opcao == '1':
          nova_transacao()
      elif opcao == '2':
          ver_extrato()
      elif opcao == '3':
          remover_gasto()
      elif opcao == '4':
          atualizar_gasto()
      elif opcao == '5':
          print("Até mais!")
          break
      else: 
          print("Opção inválida!")
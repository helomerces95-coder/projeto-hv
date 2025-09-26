from carteira import *
def menu():
    while True:
        print("\n=== 🤑💲 Gerenciador de Finanças 🤑💲 ===")
        print("1. Adicionar Receita") 
        print("2. Adicionar Despesa")
        print("3. Mostrar transações ")
        print("4. Mostrar saldo atual")
        print("5. Sair")
        0
        opcao = input("Para iniciar o gerenciamento de vossas finanças, inicie, escolhendo uma opção de acordo o menu:") 
        
        if opcao == "1":
            valor = float(input("Digite o valor da receita: ")) 
            descricao = input("Digite uma descrição (opcional, para melhor visualizar): ") 
            Carteira.adicionar_transacao("receita", valor, descricao) 
            print("Receita adicionada com sucesso!")

        elif opcao == "2":
            valor = float(input("Digite o valor da despesa: ")) 
            descricao = input("Digite uma descrição (opcional, para melhor visualizar): ") 
            Carteira.adicionar_transacao("despesa", valor, descricao) 
            print("Despesa adicionada com sucesso!")
            
        elif opcao == "3":
            transacoes = Carteira.listar_transacoes() 
            if not transacoes:
                print("Nenhuma transação foi cadastrada.")
            else:
                print("\n=== HISTÓRICO DE TRANSAÇÕES ===")
                for t in transacoes:
                    print(f"{t['tipo'].upper()}: R$ {t['valor']:.2f} - {t['descricao']}") # convevrte o tipo para maiúsc e formata o valor com 2 casas decimais
       
        elif opcao == "4":
            saldo = Carteira.calcular_saldo() 
            print(f"Seu saldo atual é: R$ {saldo:.2f}")
       
        elif opcao == "5":
            print("Saindo do gerenciador de finanças.✔✨") 
            break

menu()
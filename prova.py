

































































































































































# MENU PRINCIPAL
while True:

    print("\n===== SISTEMA DE ATLETAS DA ESCOLINHA DE VÔLEI =====")
    print("1. Cadastrar atleta")
    print("2. Listar atletas")
    print("3. Consultar estatísticas")
    print("4. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_atleta()

    elif opcao == "2":
        listar_atletas()

    elif opcao == "3":
        consultar_estatisticas()

    elif opcao == "4":
        print("\nPrograma encerrado.")
        break

    else:
        print("\nOpção inválida. Escolha uma opção de 1 a 4.")
def cadastrar_atleta():

    # Recebe e valida a altura
    while True:
        try:
            altura = int(input("Digite a altura do atleta (140cm à 230cm): "))

            if altura < 140:
                print("O atleta deve possuir entre 140cm e 230cm.")
            elif altura > 230:
                print("O atleta deve possuir entre 140cm e 230cm.")
            else:
                break

        except ValueError:
            print("Erro: digite apenas números para a altura.")

    # Escolha da posicao
    print("\nPosição do atleta:")
    print("1. Levantador")
    print("2. Ponteiro")
    print("3. Central")
    print("4. Líbero")

    escolha = input("Escolha: ")

    if escolha == "1":
        posicao = "Levantador"

    elif escolha == "2":
        posicao = "Ponteiro"

    elif escolha == "3":
        posicao = "Central"

    elif escolha == "4":
        posicao = "Líbero"

    else:
        print("Posição inválida.")
        return

    # Salva sem apagar os registros anteriores
    with open("atletas.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{altura};{posicao}\n")

    print("\nAtleta cadastrado com sucesso!")



































































































































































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
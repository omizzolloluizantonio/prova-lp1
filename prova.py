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


def listar_atletas():

    # Tenta abrir o arquivo
    try:
        with open("atletas.txt", "r", encoding="utf-8") as arquivo:
            linhas = arquivo.readlines()

    except FileNotFoundError:
        print("\nNenhum atleta cadastrado ainda.")
        return

    # Verifica se o arquivo está vazio
    if len(linhas) == 0:
        print("\nNenhum atleta cadastrado ainda.")
        return

    print("\n===== ATLETAS CADASTRADOS =====")

    atleta = 1

    for linha in linhas:

        altura, posicao = linha.strip().split(";")

        print(
            f"Atleta {atleta} - Altura: {altura} cm - Posição: {posicao}"
        )

        atleta += 1


def consultar_estatisticas():

    # Tenta abrir o arquivo
    try:
        with open("atletas.txt", "r", encoding="utf-8") as arquivo:
            linhas = arquivo.readlines()

    except FileNotFoundError:
        print("\nNenhum atleta cadastrado ainda.")
        return

    # Verifica se não existem avaliações
    if len(linhas) == 0:
        print("\nNenhum atleta cadastrado ainda.")
        return

    # Contadores
    total = 0

    levantador = 0
    ponteiro = 0
    central = 0
    libero = 0

    # Dados do maior e menor
    maior_altura = None
    menor_altura = None

    altura_maior = ""
    altura_menor = ""

    # Percorre todas as avaliações
    for linha in linhas:

        altura, posicao = linha.strip().split(";")

        altura = int(altura)

        total += 1

        # Conta cada tipo de avaliação
        if posicao == "Levantador":
            levantador += 1

        elif posicao == "Ponteiro":
            ponteiro += 1

        elif posicao == "Central":
            central += 1

        elif posicao == "Líbero":
            libero += 1

        # Verifica o atleta maior
        if maior_altura is None or altura > maior_altura:
            maior_altura = altura
            altura_maior = posicao

        # Verifica o atleta menor
        if menor_altura is None or altura < menor_altura:
            menor_altura = altura
            altura_menor = posicao

    # Exibe os resultados
    print("\n===== ESTATÍSTICAS =====")

    print("Total de atletas:", total)

    print("Levantador:", levantador)
    print("Ponteiro:", ponteiro)
    print("Central:", central)
    print("Líbero:", libero)

    print("\nAtleta mais alto:")
    print("Altura:", maior_altura, "cm")
    print("Posição:", altura_maior)

    print("\nAtleta mais baixo:")
    print("Altura:", menor_altura, "cm")
    print("Posição:", altura_menor)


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
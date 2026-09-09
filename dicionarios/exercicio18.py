def cadastrar_produto(produtos):
    produto = {
        "nome": input("Nome: "),
        "preco": float(input("Preço: ")),
        "estoque": int(input("Estoque: "))
    }

    produtos.append(produto)
    print("Produto cadastrado!")


def listar_produtos(produtos):
    for produto in produtos:
        print(produto)


def buscar_produto(produtos):
    nome = input("Nome do produto: ")

    for produto in produtos:
        if produto["nome"] == nome:
            print(produto)
            return

    print("Produto não encontrado!")


def atualizar_estoque(produtos):
    nome = input("Nome do produto: ")

    for produto in produtos:
        if produto["nome"] == nome:
            quantidade = int(input("Quantidade (+ aumenta / - diminui): "))

            if produto["estoque"] + quantidade >= 0:
                produto["estoque"] += quantidade
                print("Estoque atualizado!")
            else:
                print("O estoque não pode ficar negativo!")
            return

    print("Produto não encontrado!")


def remover_produto(produtos):
    nome = input("Nome do produto: ")

    for produto in produtos:
        if produto["nome"] == nome:
            produtos.remove(produto)
            print("Produto removido!")
            return

    print("Produto não encontrado!")


def sistema():
    produtos = []

    while True:
        print("\n===== SISTEMA DE PRODUTOS =====")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Buscar produto")
        print("4 - Atualizar estoque")
        print("5 - Remover produto")
        print("6 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            cadastrar_produto(produtos)

        elif opcao == "2":
            listar_produtos(produtos)

        elif opcao == "3":
            buscar_produto(produtos)

        elif opcao == "4":
            atualizar_estoque(produtos)

        elif opcao == "5":
            remover_produto(produtos)

        elif opcao == "6":
            print("Programa encerrado!")
            break

        else:
            print("Opção inválida!")


sistema()
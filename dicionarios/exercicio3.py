def adicionar_informacoes():
    pessoa = {
        "nome": input("Digite o nome: "),
        "idade": int(input("Digite a idade: "))
    }

    pessoa["email"] = input("Digite o e-mail: ")
    pessoa["endereco"] = input("Digite o endereço: ")
    pessoa["telefone"] = input("Digite o telefone: ")

    print("\nINFORMAÇÕES CADASTRADAS:")

    print("Nome:", pessoa["nome"])
    print("Idade:", pessoa["idade"])
    print("E-mail:", pessoa["email"])
    print("Endereço:", pessoa["endereco"])
    print("Telefone:", pessoa["telefone"])


adicionar_informacoes()
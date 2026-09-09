def cadastro_pessoa():
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    telefone = input("Digite o telefone: ")
    endereco = input("Digite o endereço: ")
    cidade = input("Digite a cidade: ")

    pessoa = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone,
        "endereco": endereco,
        "cidade": cidade
    }

    print("\n===== CADASTRO =====")
    print("Nome:", pessoa["nome"])
    print("Idade:", pessoa["idade"])
    print("Telefone:", pessoa["telefone"])
    print("Endereço:", pessoa["endereco"])
    print("Cidade:", pessoa["cidade"])


cadastro_pessoa()
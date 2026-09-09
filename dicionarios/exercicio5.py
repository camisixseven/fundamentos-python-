def cadastro_dinamico():
    dados = {}

    quantidade = int(input("Quantas informações deseja cadastrar? "))

    for i in range(quantidade):
        chave = input(f"\nDigite o nome da chave {i + 1}: ")
        valor = input(f"Digite o valor da chave {chave}: ")

        dados[chave] = valor

    print("\nDADOS CADASTRADOS:")

    for chave, valor in dados.items():
        print(chave, ":", valor)


cadastro_dinamico()
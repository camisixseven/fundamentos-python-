def consultar_cliente():
    cliente = {
        "nome": input("Digite o nome do cliente: "),
        "idade": int(input("Digite a idade: ")),
        "telefone": input("Digite o telefone: "),
        "email": input("Digite o e-mail: "),
        "cidade": input("Digite a cidade: ")
    }

    informacao = input("\nDigite o nome da informação que deseja consultar: ")

    resultado = cliente.get(informacao)

    if resultado is not None:
        print("Informação:", resultado)
    else:
        print("Informação não encontrada.")


consultar_cliente()
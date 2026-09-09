def remover_informacao():
    funcionario = {
        "nome": input("Digite o nome: "),
        "idade": int(input("Digite a idade: ")),
        "cargo": input("Digite o cargo: "),
        "salario": float(input("Digite o salário: R$ ")),
        "telefone": input("Digite o telefone: ")
    }

    print("\n1. DICIONÁRIO ANTES DA REMOÇÃO:")
    print(funcionario)

    telefone_removido = funcionario.pop("telefone")

    print("\n2. TELEFONE REMOVIDO:")
    print(telefone_removido)

    print("\n3. DICIONÁRIO DEPOIS DA REMOÇÃO:")
    print(funcionario)


remover_informacao()
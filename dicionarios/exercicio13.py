def limpar_cadastro():
    funcionario = {
        "nome": input("Digite o nome: "),
        "idade": int(input("Digite a idade: ")),
        "cargo": input("Digite o cargo: "),
        "salario": float(input("Digite o salário: R$ ")),
        "telefone": input("Digite o telefone: ")
    }

    print("\nDicionário antes da remoção:")
    print(funcionario)

    chave = input("\nDigite a chave que deseja remover: ")

    if chave in funcionario:
        del funcionario[chave]
        print("\nChave removida com sucesso!")
    else:
        print("\nEssa chave não existe.")

    print("\nDicionário atualizado:")
    print(funcionario)


limpar_cadastro()
def alterar_informacoes():
    aluno = {
        "nome": input("Digite o nome: "),
        "idade": int(input("Digite a idade: ")),
        "telefone": input("Digite o telefone: "),
        "endereco": input("Digite o endereço: "),
        "cidade": input("Digite a cidade: "),
        "nota": float(input("Digite a nota: ")),
        "turma": input("Digite a turma: "),
        "curso": input("Digite o curso: ")
    }

    print("\nANTES DAS ALTERAÇÕES:")
    print(aluno)

    nova_idade = int(input("\nDigite a nova idade: "))
    nova_cidade = input("Digite a nova cidade: ")

    aluno["idade"] = nova_idade
    aluno["cidade"] = nova_cidade

    print("\nDEPOIS DAS ALTERAÇÕES:")
    print(aluno)


alterar_informacoes()
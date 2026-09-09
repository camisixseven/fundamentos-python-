def verificar_aprovacao():
    aluno = {
        "nome": input("Digite o nome do aluno: "),
        "media": float(input("Digite a média: ")),
        "frequencia": float(input("Digite a frequência (%): "))
    }

    if aluno["media"] >= 6 and aluno["frequencia"] >= 75:
        print("\nAluno aprovado!")
    else:
        print("\nAluno reprovado!")

    print("Nome:", aluno["nome"])
    print("Média:", aluno["media"])
    print("Frequência:", aluno["frequencia"], "%")


verificar_aprovacao()
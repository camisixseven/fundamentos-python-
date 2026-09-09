def cadastro_notas():
    aluno = {}

    aluno["nome"] = input("Digite o nome do aluno: ")

    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    nota3 = float(input("Digite a terceira nota: "))

    aluno["nota1"] = nota1
    aluno["nota2"] = nota2
    aluno["nota3"] = nota3

    media = (nota1 + nota2 + nota3) / 3

    aluno["media"] = media

    print("\nDADOS DO ALUNO:")
    print("Nome:", aluno["nome"])
    print("Nota 1:", aluno["nota1"])
    print("Nota 2:", aluno["nota2"])
    print("Nota 3:", aluno["nota3"])
    print("Média:", aluno["media"])


cadastro_notas()
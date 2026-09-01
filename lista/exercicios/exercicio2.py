def inserir_aluno(alunos, nome, posicao):
    alunos.insert(posicao, nome)
    return alunos


alunos = ["camila", "niki", "rosolina"]

nome = input("Digite o nome do novo aluno: ")
posicao = int(input("Digite a posição em que o aluno será inserido: "))

inserir_aluno(alunos, nome, posicao)

print("Lista de alunos:", alunos)

inserir_aluno(alunos, nome, posicao)
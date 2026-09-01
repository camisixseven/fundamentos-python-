def adicionar_convidados(convidados, novos_convidados):
    convidados.extend(novos_convidados)
    return convidados


convidados = ["Ana", "Bruno", "Carlos"]
novos_convidados = []

quantidade = int(input("Quantos novos convidados você deseja adicionar? "))

for i in range(quantidade):
    nome = input("Digite o nome do novo convidado: ")
    novos_convidados.append(nome)
    print(f"Lista de convidados:{novos_convidados}")

adicionar_convidados(convidados, novos_convidados)


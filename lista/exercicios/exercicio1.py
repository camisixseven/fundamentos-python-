def adicionar_nome(nomes, nome):
    nomes.append(nome)
    return nomes


nomes = []

nome = input("Digite um nome: ")

adicionar_nome(nomes, nome)

print("Lista de nomes:", nomes)

adicionar_nome(nomes, nome)